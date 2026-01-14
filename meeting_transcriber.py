#!/usr/bin/env python3
"""
Meeting Transcriber - Automated Meeting Transcription System
Records system audio, transcribes, identifies speakers, and saves to NotebookLM format
"""

import os
import sys
import json
import wave
import time
import threading
from datetime import datetime
from pathlib import Path
from functools import wraps

try:
    import sounddevice as sd
    import numpy as np
    from openai import OpenAI
    import openai  # For specific exception types
except ImportError:
    print("ERROR: Required packages not installed.")
    print("Please run: pip install sounddevice numpy openai")
    sys.exit(1)


def load_config():
    """Load configuration from config.py if it exists, otherwise use defaults."""
    config = {
        'SAMPLE_RATE': 16000,
        'CHANNELS': 1,
        'WHISPER_MODEL': 'whisper-1',
        'GPT_MODEL': 'gpt-4-turbo',
        'OUTPUT_DIRECTORY': Path.home() / 'Desktop' / 'meeting-transcriptions',
        'SAVE_AUDIO_FILES': True,
        'ENABLE_SPEAKER_IDENTIFICATION': True,
        'MAX_RECORDING_HOURS': 4,
        'API_TIMEOUT': 120,  # seconds
        'API_MAX_RETRIES': 3,
    }
    
    config_path = Path(__file__).parent / 'config.py'
    if config_path.exists():
        try:
            # Read config file and extract values
            config_globals = {}
            with open(config_path, 'r') as f:
                exec(f.read(), config_globals)
            
            # Update config with any values defined in config.py
            for key in config:
                if key in config_globals:
                    config[key] = config_globals[key]
            
            print(f"✅ Loaded configuration from {config_path}")
        except Exception as e:
            print(f"⚠️  Error loading config.py: {e}")
            print("   Using default configuration...")
    
    return config


# Load configuration at module level
CONFIG = load_config()


class ProgressIndicator:
    """
    P3.1 FIX: Progress indicator for long-running operations.
    Shows a spinner animation during API calls.
    """
    SPINNER_CHARS = ['⠋', '⠙', '⠹', '⠸', '⠼', '⠴', '⠦', '⠧', '⠇', '⠏']
    
    def __init__(self, message="Processing"):
        self.message = message
        self.running = False
        self.thread = None
        self.start_time = None
    
    def _spin(self):
        idx = 0
        while self.running:
            elapsed = time.time() - self.start_time
            spinner = self.SPINNER_CHARS[idx % len(self.SPINNER_CHARS)]
            sys.stdout.write(f"\r{spinner} {self.message}... ({elapsed:.0f}s)")
            sys.stdout.flush()
            idx += 1
            time.sleep(0.1)
    
    def start(self):
        self.running = True
        self.start_time = time.time()
        self.thread = threading.Thread(target=self._spin, daemon=True)
        self.thread.start()
    
    def stop(self, success=True):
        self.running = False
        if self.thread:
            self.thread.join(timeout=0.5)
        elapsed = time.time() - self.start_time
        # Clear the line and show result
        sys.stdout.write("\r" + " " * 60 + "\r")
        sys.stdout.flush()


def format_duration(seconds):
    """Format seconds as HH:MM:SS or MM:SS"""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    if hours > 0:
        return f"{hours:02d}:{minutes:02d}:{secs:02d}"
    return f"{minutes:02d}:{secs:02d}"


def retry_with_backoff(max_retries=None, initial_delay=2, backoff_factor=2):
    """
    Decorator for retrying API calls with exponential backoff.
    
    P2.1 FIX: Implements retry logic for transient failures.
    """
    if max_retries is None:
        max_retries = CONFIG.get('API_MAX_RETRIES', 3)
    
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            delay = initial_delay
            
            for attempt in range(max_retries + 1):
                try:
                    return func(*args, **kwargs)
                
                # P2.2 FIX: Catch specific exception types
                except openai.RateLimitError as e:
                    last_exception = e
                    if attempt < max_retries:
                        print(f"\n⚠️  Rate limited. Retrying in {delay}s... (attempt {attempt + 1}/{max_retries})")
                        time.sleep(delay)
                        delay *= backoff_factor
                    
                except openai.APITimeoutError as e:
                    last_exception = e
                    if attempt < max_retries:
                        print(f"\n⚠️  API timeout. Retrying in {delay}s... (attempt {attempt + 1}/{max_retries})")
                        time.sleep(delay)
                        delay *= backoff_factor
                        
                except openai.APIConnectionError as e:
                    last_exception = e
                    if attempt < max_retries:
                        print(f"\n⚠️  Connection error. Retrying in {delay}s... (attempt {attempt + 1}/{max_retries})")
                        time.sleep(delay)
                        delay *= backoff_factor
                        
                except openai.APIStatusError as e:
                    # 5xx errors are retryable, 4xx are not (except 429 which is RateLimitError)
                    if e.status_code >= 500:
                        last_exception = e
                        if attempt < max_retries:
                            print(f"\n⚠️  Server error ({e.status_code}). Retrying in {delay}s... (attempt {attempt + 1}/{max_retries})")
                            time.sleep(delay)
                            delay *= backoff_factor
                    else:
                        # 4xx errors - don't retry
                        raise
                        
                except (openai.AuthenticationError, openai.PermissionDeniedError) as e:
                    # Auth errors - don't retry
                    raise
            
            # All retries exhausted
            if last_exception:
                raise last_exception
                
        return wrapper
    return decorator


class MeetingTranscriber:
    def __init__(self, api_key=None):
        """Initialize the transcriber with OpenAI API key"""
        self.api_key = api_key or os.getenv('OPENAI_API_KEY')
        if not self.api_key:
            raise ValueError("OpenAI API key required. Set OPENAI_API_KEY environment variable or pass as argument")
        
        # P2.3 FIX: Add timeout to OpenAI client
        self.client = OpenAI(
            api_key=self.api_key,
            timeout=CONFIG.get('API_TIMEOUT', 120)
        )
        self.sample_rate = CONFIG['SAMPLE_RATE']
        self.channels = CONFIG['CHANNELS']
        self.recording = False
        self.audio_data = []
        self.max_samples = CONFIG['MAX_RECORDING_HOURS'] * 3600 * self.sample_rate
        self.recording_start_time = None
        
        # Create output directory
        output_dir = CONFIG['OUTPUT_DIRECTORY']
        if isinstance(output_dir, str):
            output_dir = Path(output_dir)
        self.output_dir = output_dir
        self.output_dir.mkdir(exist_ok=True)
    
    def _show_recording_duration(self):
        """P3.1 FIX: Background thread to show recording duration."""
        last_display = 0
        while self.recording:
            elapsed = time.time() - self.recording_start_time
            # Update display every 10 seconds
            if int(elapsed) >= last_display + 10:
                last_display = int(elapsed) - (int(elapsed) % 10)
                duration_str = format_duration(elapsed)
                print(f"⏱️  Recording: {duration_str}")
            time.sleep(1)
        
    def start_recording(self):
        """Start recording audio from system"""
        print("\n🎙️  RECORDING STARTED")
        print("=" * 50)
        print("Press Ctrl+C to stop recording...")
        print(f"Max recording time: {CONFIG['MAX_RECORDING_HOURS']} hours")
        print("=" * 50)
        
        self.recording = True
        self.audio_data = []
        self.total_samples = 0
        self.recording_start_time = time.time()
        
        # P3.1 FIX: Start duration display thread
        duration_thread = threading.Thread(target=self._show_recording_duration, daemon=True)
        duration_thread.start()
        
        def callback(indata, frames, time_info, status):
            if status:
                print(f"Status: {status}")
            if self.recording:
                self.audio_data.append(indata.copy())
                self.total_samples += frames
                
                # Check memory limit
                if self.total_samples >= self.max_samples:
                    print(f"\n⚠️  Maximum recording time ({CONFIG['MAX_RECORDING_HOURS']} hours) reached.")
                    self.recording = False
        
        try:
            with sd.InputStream(samplerate=self.sample_rate, 
                               channels=self.channels,
                               callback=callback):
                while self.recording:
                    sd.sleep(100)
        except KeyboardInterrupt:
            pass
        finally:
            self.recording = False
            if self.recording_start_time:
                elapsed = time.time() - self.recording_start_time
                print(f"\n⏹️  Recording stopped. Total duration: {format_duration(elapsed)}")
    
    def stop_recording(self):
        """Stop recording and return audio data"""
        self.recording = False
        
        # P1.3 FIX: Validate audio data before concatenation
        if not self.audio_data:
            print("❌ No audio data recorded!")
            return None
        
        # Filter out any empty arrays
        valid_chunks = [chunk for chunk in self.audio_data if chunk.size > 0]
        if not valid_chunks:
            print("❌ No valid audio data recorded!")
            return None
        
        # Combine all audio chunks
        audio_array = np.concatenate(valid_chunks, axis=0)
        
        # Validate the result
        if audio_array.size == 0:
            print("❌ Audio array is empty after concatenation!")
            return None
            
        return audio_array
    
    def save_audio(self, audio_array, filename):
        """Save audio array to WAV file"""
        print(f"\n💾 Saving audio to {filename}...")
        
        # Validate output path (security fix)
        output_path = Path(filename).resolve()
        output_dir_resolved = self.output_dir.resolve()
        if not str(output_path).startswith(str(output_dir_resolved)):
            raise ValueError(f"Invalid output path: {filename}")
        
        # Convert to int16
        audio_int16 = (audio_array * 32767).astype(np.int16)
        
        with wave.open(str(output_path), 'w') as wf:
            wf.setnchannels(self.channels)
            wf.setsampwidth(2)  # 16-bit
            wf.setframerate(self.sample_rate)
            wf.writeframes(audio_int16.tobytes())
        
        # Calculate file size
        file_size = os.path.getsize(output_path)
        size_mb = file_size / (1024 * 1024)
        print(f"✅ Audio saved: {filename} ({size_mb:.1f} MB)")
        return filename
    
    @retry_with_backoff()
    def _call_whisper_api(self, audio_file):
        """Internal method for Whisper API call with retry support."""
        with open(audio_file, 'rb') as f:
            return self.client.audio.transcriptions.create(
                model=CONFIG['WHISPER_MODEL'],
                file=f,
                response_format="verbose_json",
                timestamp_granularities=["segment"]
            )
    
    def transcribe_audio(self, audio_file):
        """Transcribe audio using Whisper API"""
        # Get file size for estimation
        file_size = os.path.getsize(audio_file)
        size_mb = file_size / (1024 * 1024)
        est_time = max(30, size_mb * 2)  # Rough estimate: 2 seconds per MB, min 30s
        
        print(f"\n📝 Transcribing audio with Whisper...")
        print(f"   File size: {size_mb:.1f} MB (estimated time: {format_duration(est_time)})")
        
        # P3.1 FIX: Show progress spinner
        progress = ProgressIndicator("Transcribing")
        progress.start()
        
        try:
            transcript = self._call_whisper_api(audio_file)
            progress.stop(success=True)
            print("✅ Transcription complete!")
            return transcript
            
        # P2.2 FIX: Catch specific exceptions
        except openai.AuthenticationError as e:
            progress.stop(success=False)
            print(f"❌ Authentication error: Invalid API key")
            return None
        except openai.RateLimitError as e:
            progress.stop(success=False)
            print(f"❌ Rate limit exceeded after retries: {e}")
            return None
        except openai.APITimeoutError as e:
            progress.stop(success=False)
            print(f"❌ API timeout after retries: {e}")
            return None
        except openai.APIConnectionError as e:
            progress.stop(success=False)
            print(f"❌ Connection error after retries: {e}")
            return None
        except openai.APIStatusError as e:
            progress.stop(success=False)
            print(f"❌ API error ({e.status_code}): {e.message}")
            return None
        except FileNotFoundError as e:
            progress.stop(success=False)
            print(f"❌ Audio file not found: {audio_file}")
            return None
        except IOError as e:
            progress.stop(success=False)
            print(f"❌ Error reading audio file: {e}")
            return None
    
    @retry_with_backoff()
    def _call_gpt_api(self, messages):
        """Internal method for GPT API call with retry support."""
        return self.client.chat.completions.create(
            model=CONFIG['GPT_MODEL'],
            messages=messages,
            temperature=0.3
        )
    
    def identify_speakers(self, transcript_data):
        """Use GPT-4 to identify and differentiate speakers"""
        # Check if speaker identification is enabled
        if not CONFIG['ENABLE_SPEAKER_IDENTIFICATION']:
            print("\n👥 Speaker identification disabled in config")
            if hasattr(transcript_data, 'text'):
                return transcript_data.text
            return transcript_data.get('text', '')
        
        print("\n👥 Identifying speakers with GPT-4...")
        
        # Extract text from transcript
        if hasattr(transcript_data, 'text'):
            full_text = transcript_data.text
        else:
            full_text = transcript_data.get('text', '')
        
        # Get segments with timestamps if available
        segments = []
        if hasattr(transcript_data, 'segments'):
            segments = transcript_data.segments
        elif 'segments' in transcript_data:
            segments = transcript_data['segments']
        
        # Build segment text with timestamps
        segment_text = ""
        for i, segment in enumerate(segments):
            start = segment.get('start', 0) if isinstance(segment, dict) else getattr(segment, 'start', 0)
            text = segment.get('text', '') if isinstance(segment, dict) else getattr(segment, 'text', '')
            segment_text += f"[{start:.1f}s] {text}\n"
        
        prompt = f"""Analyze this meeting transcription and identify different speakers based on:
- Topic changes
- Speaking patterns
- Context clues
- Natural conversation flow

Format the output as a structured transcription with speaker labels (Speaker 1, Speaker 2, etc.).
If you can infer likely roles (e.g., "Presenter", "Participant"), note that.

Transcription:
{segment_text if segment_text else full_text}

Provide the formatted transcription with speaker labels:"""
        
        messages = [
            {"role": "system", "content": "You are an expert at analyzing meeting transcriptions and identifying different speakers based on context, topic changes, and conversation flow."},
            {"role": "user", "content": prompt}
        ]
        
        # P3.1 FIX: Show progress spinner
        progress = ProgressIndicator("Analyzing speakers")
        progress.start()
        
        try:
            response = self._call_gpt_api(messages)
            progress.stop(success=True)
            formatted_transcript = response.choices[0].message.content
            print("✅ Speaker identification complete!")
            return formatted_transcript
            
        # P2.2 FIX: Catch specific exceptions
        except openai.AuthenticationError as e:
            progress.stop(success=False)
            print(f"❌ Authentication error: Invalid API key")
            print("Returning original transcript without speaker labels...")
            return full_text
        except openai.RateLimitError as e:
            progress.stop(success=False)
            print(f"❌ Rate limit exceeded after retries")
            print("Returning original transcript without speaker labels...")
            return full_text
        except openai.APITimeoutError as e:
            progress.stop(success=False)
            print(f"❌ API timeout after retries")
            print("Returning original transcript without speaker labels...")
            return full_text
        except openai.APIConnectionError as e:
            progress.stop(success=False)
            print(f"❌ Connection error after retries")
            print("Returning original transcript without speaker labels...")
            return full_text
        except openai.APIStatusError as e:
            progress.stop(success=False)
            print(f"❌ API error ({e.status_code}): {e.message}")
            print("Returning original transcript without speaker labels...")
            return full_text
    
    def save_transcript(self, transcript_text):
        """Save transcript to file with date-based naming"""
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        filename = self.output_dir / f"meeting_transcript_{timestamp}.txt"
        
        # Validate output path (security fix)
        output_path = Path(filename).resolve()
        output_dir_resolved = self.output_dir.resolve()
        if not str(output_path).startswith(str(output_dir_resolved)):
            raise ValueError(f"Invalid output path: {filename}")
        
        print(f"\n💾 Saving transcript to {filename}...")
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(f"Meeting Transcription\n")
            f.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("=" * 70 + "\n\n")
            f.write(transcript_text)
        
        # Show file size
        file_size = os.path.getsize(output_path)
        size_kb = file_size / 1024
        print(f"✅ Transcript saved: {filename} ({size_kb:.1f} KB)")
        print(f"\n📋 File ready for NotebookLM upload!")
        print(f"   Location: {filename}")
        return filename
    
    def run(self):
        """Main execution flow"""
        print("\n" + "=" * 70)
        print("🎯 MEETING TRANSCRIBER")
        print("=" * 70)
        print("\nThis will:")
        print("  1. Record audio from your microphone")
        print("  2. Transcribe the meeting")
        if CONFIG['ENABLE_SPEAKER_IDENTIFICATION']:
            print("  3. Identify different speakers")
        print("  4. Save transcript for NotebookLM")
        print("\nPress Enter to start recording (Ctrl+C to stop)...")
        input()
        
        # Start recording in a thread
        recording_thread = threading.Thread(target=self.start_recording)
        recording_thread.start()
        
        try:
            recording_thread.join()
        except KeyboardInterrupt:
            self.stop_recording()
        
        # Get audio data
        audio_array = self.stop_recording()
        if audio_array is None:
            print("No audio recorded. Exiting.")
            return
        
        # Save audio file (if enabled)
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        audio_file = self.output_dir / f"recording_{timestamp}.wav"
        
        if CONFIG['SAVE_AUDIO_FILES']:
            self.save_audio(audio_array, str(audio_file))
        else:
            # Save to temp location for transcription, delete after
            import tempfile
            with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as tmp:
                audio_file = tmp.name
            self.save_audio(audio_array, audio_file)
        
        # Transcribe
        transcript = self.transcribe_audio(str(audio_file))
        
        # Clean up temp file if not saving audio
        if not CONFIG['SAVE_AUDIO_FILES']:
            try:
                os.unlink(audio_file)
            except OSError:
                pass
        
        if not transcript:
            print("Transcription failed. Exiting.")
            return
        
        # Identify speakers
        formatted_transcript = self.identify_speakers(transcript)
        
        # Save final transcript
        output_file = self.save_transcript(formatted_transcript)
        
        print("\n" + "=" * 70)
        print("✅ COMPLETE!")
        print("=" * 70)
        print(f"\n📁 Your transcript is ready at:")
        print(f"   {output_file}")
        print(f"\n📌 Next steps:")
        print(f"   1. Go to NotebookLM: https://notebooklm.google.com")
        print(f"   2. Create or open a notebook")
        print(f"   3. Upload the .txt file as a source")
        print("\n")


def main():
    """Entry point"""
    # Check for API key
    api_key = os.getenv('OPENAI_API_KEY')
    
    if not api_key:
        print("\n❌ ERROR: OpenAI API key not found!")
        print("\nPlease set your API key:")
        print("  macOS/Linux: export OPENAI_API_KEY='your-key-here'")
        print("  Windows: set OPENAI_API_KEY=your-key-here")
        print("\nOr add it to your shell profile (~/.bashrc, ~/.zshrc, etc.)")
        sys.exit(1)
    
    try:
        transcriber = MeetingTranscriber(api_key=api_key)
        transcriber.run()
    except KeyboardInterrupt:
        print("\n\n👋 Exiting...")
        sys.exit(0)
    except openai.AuthenticationError:
        print("\n❌ Invalid API key. Please check your OPENAI_API_KEY.")
        sys.exit(1)
    except ValueError as e:
        print(f"\n❌ Configuration error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()

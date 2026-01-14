# Meeting Transcriber - System Architecture

## 📊 System Flow Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                    USER STARTS SCRIPT                       │
│              (Double-click launcher file)                   │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│                  INITIALIZATION PHASE                       │
│  • Check Python packages installed                         │
│  • Verify OpenAI API key exists                           │
│  • Create output directory if needed                       │
│  • Configure audio settings (16kHz, mono)                 │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│                   RECORDING PHASE                           │
│  ┌────────────────────────────────────────────────┐       │
│  │  1. User presses Enter to start                │       │
│  │  2. Microphone captures audio stream           │       │
│  │  3. Audio buffered in memory                   │       │
│  │  4. User joins/conducts meeting                │       │
│  │  5. User presses Ctrl+C to stop                │       │
│  └────────────────────────────────────────────────┘       │
│                                                             │
│  Output: Raw audio data in memory                         │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│                   AUDIO PROCESSING                          │
│  ┌────────────────────────────────────────────────┐       │
│  │  1. Convert numpy array to WAV format          │       │
│  │  2. Save as: recording_YYYY-MM-DD_HH-MM-SS.wav│       │
│  │  3. Store in ~/Desktop/meeting-transcriptions/ │       │
│  └────────────────────────────────────────────────┘       │
│                                                             │
│  Output: .wav file on disk                                │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│              TRANSCRIPTION PHASE (Whisper API)              │
│  ┌────────────────────────────────────────────────┐       │
│  │  1. Upload audio file to OpenAI                │       │
│  │  2. Whisper API processes audio                │       │
│  │  3. Receives transcription with segments       │       │
│  │  4. Each segment has timestamp + text          │       │
│  └────────────────────────────────────────────────┘       │
│                                                             │
│  API Call: whisper-1 model                                │
│  Cost: ~$0.006/minute                                     │
│  Output: JSON with segments + timestamps                  │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│           SPEAKER IDENTIFICATION (GPT-4 API)                │
│  ┌────────────────────────────────────────────────┐       │
│  │  1. Format transcript segments with timestamps │       │
│  │  2. Send to GPT-4 with analysis prompt        │       │
│  │  3. AI analyzes:                               │       │
│  │     • Topic changes                            │       │
│  │     • Speaking patterns                        │       │
│  │     • Context clues                            │       │
│  │     • Conversation flow                        │       │
│  │  4. Returns speaker-labeled transcript         │       │
│  └────────────────────────────────────────────────┘       │
│                                                             │
│  API Call: gpt-4-turbo-preview                            │
│  Cost: ~$0.01-0.03/transcript                             │
│  Output: Formatted text with "Speaker 1:", "Speaker 2:"   │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│                  FORMATTING & SAVING                        │
│  ┌────────────────────────────────────────────────┐       │
│  │  1. Add header with date/time                  │       │
│  │  2. Format speaker-labeled conversation        │       │
│  │  3. Save as .txt file:                         │       │
│  │     meeting_transcript_YYYY-MM-DD_HH-MM-SS.txt│       │
│  │  4. Store in ~/Desktop/meeting-transcriptions/ │       │
│  └────────────────────────────────────────────────┘       │
│                                                             │
│  Output: NotebookLM-ready .txt file                       │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│                  COMPLETION & NEXT STEPS                    │
│  • Display file location to user                          │
│  • Show NotebookLM upload instructions                    │
│  • User uploads .txt to NotebookLM manually               │
└─────────────────────────────────────────────────────────────┘
```

---

## 🏗️ Component Architecture

```
┌──────────────────────────────────────────────────────────┐
│                   MeetingTranscriber                     │
│                    (Main Python Class)                   │
├──────────────────────────────────────────────────────────┤
│                                                          │
│  Properties:                                             │
│  • api_key         - OpenAI authentication              │
│  • client          - OpenAI client instance             │
│  • sample_rate     - 16000 Hz (Whisper optimal)        │
│  • channels        - 1 (mono)                           │
│  • recording       - Boolean state flag                 │
│  • audio_data      - In-memory audio buffer             │
│  • output_dir      - ~/Desktop/meeting-transcriptions/  │
│                                                          │
├──────────────────────────────────────────────────────────┤
│                                                          │
│  Methods:                                                │
│                                                          │
│  1. start_recording()                                   │
│     • Initializes audio stream                          │
│     • Captures microphone input                         │
│     • Stores chunks in memory                           │
│     • Runs until Ctrl+C                                 │
│                                                          │
│  2. stop_recording()                                    │
│     • Stops audio stream                                │
│     • Combines audio chunks                             │
│     • Returns numpy array                               │
│                                                          │
│  3. save_audio(audio_array, filename)                  │
│     • Converts to int16 PCM                             │
│     • Writes WAV file to disk                           │
│     • Returns file path                                 │
│                                                          │
│  4. transcribe_audio(audio_file)                       │
│     • Uploads to OpenAI Whisper API                     │
│     • Gets transcript with segments                     │
│     • Returns JSON response                             │
│                                                          │
│  5. identify_speakers(transcript_data)                 │
│     • Formats segments with timestamps                  │
│     • Sends to GPT-4 with prompt                        │
│     • Receives speaker-labeled text                     │
│     • Returns formatted string                          │
│                                                          │
│  6. save_transcript(transcript_text)                   │
│     • Adds header metadata                              │
│     • Writes to .txt file                               │
│     • Returns file path                                 │
│                                                          │
│  7. run()                                               │
│     • Main execution orchestrator                       │
│     • Calls all methods in sequence                     │
│     • Handles errors gracefully                         │
│                                                          │
└──────────────────────────────────────────────────────────┘
```

---

## 🔌 External Dependencies

```
┌─────────────────────────────────────────────┐
│         Python Standard Library             │
│  • os, sys, json, wave, threading           │
│  • datetime, pathlib                        │
└─────────────────────────────────────────────┘
              │
              ▼
┌─────────────────────────────────────────────┐
│         Third-Party Packages                │
├─────────────────────────────────────────────┤
│  sounddevice  - Audio I/O                  │
│  numpy        - Array processing            │
│  openai       - API client                  │
│  pydub        - Audio manipulation          │
└─────────────────────────────────────────────┘
              │
              ▼
┌─────────────────────────────────────────────┐
│          External Services                  │
├─────────────────────────────────────────────┤
│  OpenAI Whisper API                        │
│  • Model: whisper-1                        │
│  • Input: Audio file (WAV)                 │
│  • Output: JSON transcript                 │
│  • Cost: $0.006/minute                     │
│                                             │
│  OpenAI GPT-4 API                          │
│  • Model: gpt-4-turbo-preview              │
│  • Input: Text prompt                      │
│  • Output: Formatted transcript            │
│  • Cost: $0.01-0.03/request                │
└─────────────────────────────────────────────┘
```

---

## 📁 File System Structure

```
~/Desktop/
│
├── meeting-transcriber/              # Main project directory
│   ├── meeting_transcriber.py       # Core Python script (main)
│   ├── requirements.txt              # Dependencies list
│   ├── start_transcriber.sh         # Mac/Linux launcher
│   ├── start_transcriber.bat        # Windows launcher
│   ├── test_setup.py                # Setup verification
│   ├── README.md                    # Full documentation
│   ├── QUICK_REFERENCE.md           # Cheat sheet
│   ├── PROJECT_SUMMARY.md           # Overview guide
│   ├── ARCHITECTURE.md              # This file
│   └── config.example.py            # Config template
│
└── meeting-transcriptions/           # Auto-created output folder
    ├── recording_2025-01-14_10-30-00.wav        # Audio file
    ├── meeting_transcript_2025-01-14_10-30-00.txt  # Transcript
    ├── recording_2025-01-14_14-15-30.wav
    └── meeting_transcript_2025-01-14_14-15-30.txt
```

---

## 🔄 Data Flow

```
Microphone Audio
      ↓
[sounddevice captures stream]
      ↓
NumPy Array (in memory)
      ↓
[Convert to WAV]
      ↓
.wav file on disk
      ↓
[Upload to OpenAI]
      ↓
Whisper API Processing
      ↓
JSON Transcript
(segments + timestamps)
      ↓
[Send to GPT-4]
      ↓
GPT-4 Analysis
      ↓
Speaker-Labeled Text
      ↓
[Format & Save]
      ↓
.txt file (NotebookLM-ready)
      ↓
[User uploads]
      ↓
NotebookLM Source
```

---

## 🎯 Decision Points

```
1. START
   ├─ API key set? ──NO──> Exit with error
   └─ API key set? ──YES─> Continue

2. DEPENDENCIES
   ├─ Packages installed? ──NO──> Install via pip
   └─ Packages installed? ──YES─> Continue

3. RECORDING
   ├─ Microphone accessible? ──NO──> Error message
   └─ Microphone accessible? ──YES─> Record

4. TRANSCRIPTION
   ├─ API call success? ──NO──> Retry / Error
   └─ API call success? ──YES─> Continue

5. SPEAKER ID
   ├─ GPT-4 available? ──NO──> Use plain transcript
   └─ GPT-4 available? ──YES─> Add speaker labels

6. SAVE
   └─ Always succeeds (creates directory if needed)
```

---

## 🔐 Security Considerations

### Data Flow Security

```
Local Machine                 Cloud (OpenAI)
───────────────              ─────────────────
Audio recorded               
    ↓
Saved locally (.wav)         
    ↓
[ENCRYPTED HTTPS]  ────────> Whisper API
                              • Processes audio
                              • Generates transcript
                   <──────── Returns JSON
Transcript received
    ↓
[ENCRYPTED HTTPS]  ────────> GPT-4 API
                              • Analyzes text
                              • Identifies speakers
                   <──────── Returns formatted text
Final .txt saved
    ↓
User uploads to NotebookLM
```

### Privacy Notes
- ✅ Audio files stay on your computer
- ✅ HTTPS encryption for API calls
- ✅ OpenAI processes but doesn't train on your data (API)
- ✅ You control file deletion
- ⚠️ Audio is sent to OpenAI for processing
- ⚠️ Transcripts sent to GPT-4 for analysis
- ⚠️ NotebookLM upload is manual (you control what gets uploaded)

---

## ⚡ Performance Characteristics

### Time Breakdown (1-hour meeting)

```
Operation              Time        Notes
─────────────────────  ──────────  ────────────────────────
Recording              60 minutes  Real-time (during meeting)
Save audio            ~2 seconds   Write WAV to disk
Whisper API          ~3-5 minutes  Upload + transcribe
GPT-4 analysis       ~30-60 sec    Speaker identification
Save transcript      ~1 second     Write .txt to disk
─────────────────────────────────────────────────────────
Total processing:    ~4-6 minutes  After recording stops
```

### Resource Usage

```
Component          RAM      CPU     Disk Space
─────────────────  ───────  ──────  ──────────
Recording          ~50MB    5-10%   0 (in memory)
Audio file         0        0       ~10MB/hour
Processing         ~100MB   10-20%  Temp files
Final transcript   0        0       ~50KB
```

---

## 🧩 Extension Points

Want to customize? Here's where to modify:

### 1. Different AI Models
**File:** `meeting_transcriber.py`
**Line:** ~90 (WHISPER_MODEL) and ~140 (GPT_MODEL)
```python
# Use cheaper GPT-3.5 for speaker ID
response = self.client.chat.completions.create(
    model="gpt-3.5-turbo",  # Change this
    ...
)
```

### 2. Custom Output Format
**File:** `meeting_transcriber.py`
**Method:** `save_transcript()`
```python
def save_transcript(self, transcript_text):
    # Add custom formatting here
    formatted = f"# MEETING NOTES\n\n{transcript_text}"
    ...
```

### 3. Auto-Upload to NotebookLM
**Would require:** Browser automation (Selenium/Playwright)
**Challenge:** NotebookLM has no public API yet
**Alternative:** Wait for official API release

### 4. Real-Time Streaming
**Would require:** Different architecture
**Challenge:** Whisper API doesn't support streaming
**Alternative:** Use AssemblyAI or Deepgram APIs

---

## 🎓 Technical Deep Dive

### Why These Technologies?

**SoundDevice:**
- Cross-platform audio I/O
- Low latency
- Direct NumPy integration
- Actively maintained

**Whisper API:**
- State-of-the-art accuracy
- 100+ language support
- Automatic language detection
- Reasonable pricing ($0.006/min)

**GPT-4 for Speaker ID:**
- Context-aware analysis
- Better than traditional diarization
- Can infer roles/relationships
- Handles complex conversations

**NumPy:**
- Fast array operations
- Audio data manipulation
- Standard in Python audio processing

**OpenAI Python SDK:**
- Official library
- Type hints
- Good error handling
- Well documented

---

This architecture provides a robust, extensible foundation for meeting transcription with excellent accuracy and reasonable cost.

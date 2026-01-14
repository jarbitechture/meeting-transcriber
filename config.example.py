# Meeting Transcriber Configuration (Optional)
# Copy this to config.py to customize settings

from pathlib import Path

# Audio Settings
SAMPLE_RATE = 16000  # 16kHz recommended for Whisper
CHANNELS = 1  # 1=Mono, 2=Stereo (Mono recommended)

# OpenAI API Settings
WHISPER_MODEL = "whisper-1"  # Whisper model to use
GPT_MODEL = "gpt-4-turbo"  # Model for speaker identification
# Alternatives: "gpt-4o" (newest), "gpt-3.5-turbo" (cheaper, less accurate)

# API Reliability Settings
API_TIMEOUT = 120  # Seconds to wait for API response
API_MAX_RETRIES = 3  # Number of retries on transient failures

# Output Settings
OUTPUT_DIRECTORY = Path.home() / "Desktop" / "meeting-transcriptions"
SAVE_AUDIO_FILES = True  # Keep original audio recordings

# Processing Options
ENABLE_SPEAKER_IDENTIFICATION = True  # Use GPT-4 for speaker labels
MAX_RECORDING_HOURS = 4  # Maximum recording duration (prevents memory issues)

# ============================================================
# EXAMPLES - uncomment to use
# ============================================================

# Custom output directory
# OUTPUT_DIRECTORY = Path.home() / "Documents" / "Meetings"

# Cheaper GPT model (less accurate speaker ID, ~60% cost savings)
# GPT_MODEL = "gpt-3.5-turbo"

# Newest GPT model (most accurate)
# GPT_MODEL = "gpt-4o"

# Skip speaker identification entirely (fastest, cheapest)
# ENABLE_SPEAKER_IDENTIFICATION = False

# Don't save audio files to save disk space
# SAVE_AUDIO_FILES = False

# Allow longer recordings (8 hours max)
# MAX_RECORDING_HOURS = 8

# Increase timeout for slow connections
# API_TIMEOUT = 180

# More retries for unreliable networks
# API_MAX_RETRIES = 5

# Meeting Transcriber - Setup & Usage Guide

Automated meeting transcription system that records audio, transcribes with Whisper, identifies speakers with GPT-4, and saves formatted output for NotebookLM.

---

## 🚀 Quick Start

### Prerequisites
1. **Python 3.8+** installed
2. **OpenAI API Key** (get one at https://platform.openai.com/api-keys)

### Installation

#### Step 1: Install Python Dependencies
```bash
cd ~/Desktop/meeting-transcriber
pip install -r requirements.txt
```

#### Step 2: Set Up OpenAI API Key

**macOS/Linux:**
```bash
export OPENAI_API_KEY='sk-your-api-key-here'
```

To make it permanent, add to your shell profile:
```bash
# Add to ~/.zshrc (macOS) or ~/.bashrc (Linux)
echo 'export OPENAI_API_KEY="sk-your-api-key-here"' >> ~/.zshrc
source ~/.zshrc
```

**Windows:**
```cmd
set OPENAI_API_KEY=sk-your-api-key-here
```

To make it permanent (Windows):
1. Search "Environment Variables" in Start Menu
2. Click "Edit system environment variables"
3. Click "Environment Variables" button
4. Under "User variables", click "New"
5. Variable name: `OPENAI_API_KEY`
6. Variable value: `sk-your-api-key-here`

---

## 🎯 Usage

### Running a Transcription Session

1. **Start the script:**
   ```bash
   python meeting_transcriber.py
   ```

2. **Press Enter** when ready to start recording

3. **Join your meeting** (Zoom, Teams, Google Meet, etc.)

4. **Press Ctrl+C** when the meeting ends to stop recording

5. **Wait for processing:**
   - Audio will be transcribed
   - Speakers will be identified
   - Output file will be saved

6. **Upload to NotebookLM:**
   - Go to https://notebooklm.google.com
   - Create or open a notebook
   - Upload the generated .txt file as a source

### Output Location
Transcripts are saved to:
```
~/Desktop/meeting-transcriptions/meeting_transcript_YYYY-MM-DD_HH-MM-SS.txt
```

---

## 🔧 System Audio Capture (Advanced)

The script currently records from your **default microphone**. To capture system audio (speakers), you need additional setup:

### macOS - System Audio Capture

**Option 1: BlackHole (Recommended)**
1. Install BlackHole: https://existential.audio/blackhole/
2. Set up Multi-Output Device in Audio MIDI Setup
3. Route meeting audio through BlackHole

**Option 2: Loopback (Paid)**
- Professional solution: https://rogueamoeba.com/loopback/

### Windows - System Audio Capture

**Option 1: Virtual Audio Cable**
1. Install VB-CABLE: https://vb-audio.com/Cable/
2. Set as default recording device

**Option 2: Stereo Mix**
1. Right-click speaker icon → Sounds
2. Recording tab → Enable "Stereo Mix"
3. Set as default recording device

---

## 💡 Features

✅ **Audio Recording** - Captures meeting audio
✅ **Whisper Transcription** - High-accuracy speech-to-text
✅ **Speaker Identification** - GPT-4 differentiates speakers
✅ **NotebookLM Ready** - Formatted .txt output with timestamps
✅ **Cross-Platform** - Works on Mac and Windows
✅ **Date-Named Files** - Automatic timestamp naming

---

## 🎨 Example Workflow

```bash
# Before meeting
cd ~/Desktop/meeting-transcriber
python meeting_transcriber.py

# During meeting
[Press Enter to start]
[Meeting happens...]
[Press Ctrl+C to stop]

# After meeting
[Script processes audio]
[Transcript saved to Desktop/meeting-transcriptions/]

# Upload to NotebookLM
1. Visit notebooklm.google.com
2. Upload the .txt file
3. Use as source for questions/summaries
```

---

## 📋 Transcript Format

Generated transcripts include:
- Date and timestamp header
- Speaker labels (Speaker 1, Speaker 2, etc.)
- Conversation flow with context
- Ready for NotebookLM source upload

---

## 🐛 Troubleshooting

### "No module named 'sounddevice'"
```bash
pip install sounddevice numpy
```

### "OpenAI API key not found"
- Verify key is set: `echo $OPENAI_API_KEY` (Mac/Linux) or `echo %OPENAI_API_KEY%` (Windows)
- Check key is valid at https://platform.openai.com/api-keys

### No audio recorded
- Check microphone permissions
- Verify default audio input device
- Test with: `python -c "import sounddevice as sd; print(sd.query_devices())"`

### "Permission denied" errors
- Ensure you have microphone access in System Preferences (Mac) or Privacy Settings (Windows)

---

## 💰 Costs

**OpenAI API Usage:**
- Whisper: ~$0.006 per minute of audio
- GPT-4: ~$0.01-0.03 per transcript (speaker identification)

**Example:** 1-hour meeting ≈ $0.40-0.45

---

## 🔐 Privacy & Security

- Audio files are stored locally on your computer
- API calls are sent to OpenAI for processing
- Transcripts remain on your machine
- Delete audio/transcript files after uploading to NotebookLM if desired

---

## 📞 Support

For issues or questions:
1. Check troubleshooting section above
2. Verify all prerequisites are installed
3. Test microphone access and API key

---

## 🚀 Next Steps

1. Install dependencies: `pip install -r requirements.txt`
2. Set OpenAI API key
3. Run your first test: `python meeting_transcriber.py`
4. Upload transcript to NotebookLM
5. Use before every meeting!

---

**Ready to transcribe your next meeting!** 🎉

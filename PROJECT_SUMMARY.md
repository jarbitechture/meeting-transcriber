# 🎯 Meeting Transcriber - Complete System

**Automated meeting transcription with speaker identification for NotebookLM**

---

## 📦 What You Got

A complete, production-ready meeting transcription system that:

1. ✅ **Records audio** from your microphone during meetings
2. ✅ **Transcribes** using OpenAI's Whisper API (high accuracy)
3. ✅ **Identifies speakers** using GPT-4 AI analysis
4. ✅ **Saves formatted transcripts** ready for NotebookLM upload
5. ✅ **Works on Mac and Windows** with simple launchers
6. ✅ **Auto-names files** with date/time stamps

---

## 📂 Project Structure

```
meeting-transcriber/
├── meeting_transcriber.py      # Main Python script
├── requirements.txt             # Python dependencies
├── start_transcriber.sh        # Mac/Linux launcher
├── start_transcriber.bat       # Windows launcher
├── test_setup.py               # Setup verification tool
├── README.md                   # Full documentation
├── QUICK_REFERENCE.md          # Cheat sheet
├── config.example.py           # Optional config template
└── PROJECT_SUMMARY.md          # This file
```

**Output folder created on first run:**
```
~/Desktop/meeting-transcriptions/
├── meeting_transcript_2025-01-14_10-30-00.txt
├── meeting_transcript_2025-01-14_14-15-30.txt
└── recording_2025-01-14_10-30-00.wav
```

---

## 🚀 Getting Started (5 Steps)

### 1. Get OpenAI API Key
- Visit: https://platform.openai.com/api-keys
- Create new key (starts with `sk-`)
- Copy it for next step

### 2. Set API Key

**Mac/Linux:**
```bash
export OPENAI_API_KEY='sk-your-key-here'

# Make it permanent:
echo 'export OPENAI_API_KEY="sk-your-key-here"' >> ~/.zshrc
source ~/.zshrc
```

**Windows:**
```cmd
set OPENAI_API_KEY=sk-your-key-here

# Or set permanently in System → Environment Variables
```

### 3. Install Dependencies
```bash
cd ~/Desktop/meeting-transcriber
pip install -r requirements.txt
```

### 4. Test Your Setup
```bash
python test_setup.py
```

This verifies:
- ✅ Python packages installed
- ✅ API key configured
- ✅ Microphone accessible
- ✅ OpenAI connection working

### 5. Run Your First Transcription!

**Mac/Linux:**
```bash
./start_transcriber.sh
```

**Windows:**
```
Double-click: start_transcriber.bat
```

---

## 🎬 How to Use

### Basic Workflow

1. **Before Meeting:**
   - Double-click launcher (or run from terminal)
   - Press Enter when ready

2. **During Meeting:**
   - Join your meeting (Zoom, Teams, Meet, etc.)
   - Let it record (audio indicator will show)
   - Speak normally

3. **After Meeting:**
   - Press `Ctrl+C` to stop recording
   - Wait 1-3 minutes for processing
   - Transcript saved automatically!

4. **Upload to NotebookLM:**
   - Go to https://notebooklm.google.com
   - Open or create notebook
   - Upload the .txt file as a source
   - Ask questions about the meeting!

### Example Session
```
$ ./start_transcriber.sh

🎯 MEETING TRANSCRIBER
======================================
Press Enter to start recording...
[Press Enter]

🎙️  RECORDING STARTED
Press Ctrl+C to stop recording...
[Meeting happens for 45 minutes]
[Press Ctrl+C]

⏹️  Recording stopped
💾 Saving audio...
✅ Audio saved

📝 Transcribing with Whisper...
✅ Transcription complete!

👥 Identifying speakers...
✅ Speaker identification complete!

💾 Saving transcript...
✅ Transcript saved:
   ~/Desktop/meeting-transcriptions/meeting_transcript_2025-01-14_14-30-00.txt

✅ COMPLETE!
📁 File ready for NotebookLM upload!
```

---

## 🎛️ Key Features Explained

### 1. Audio Recording
- **Format:** 16kHz mono WAV (optimized for Whisper)
- **Source:** Default microphone
- **Quality:** Lossless PCM encoding
- **Duration:** Unlimited (until you stop it)

### 2. Transcription (Whisper API)
- **Accuracy:** 95%+ for clear audio
- **Languages:** Auto-detected (100+ languages)
- **Timestamps:** Segment-level timing included
- **Cost:** ~$0.006 per minute (~$0.27/hour)

### 3. Speaker Identification (GPT-4)
- **Method:** AI analysis of context, topics, patterns
- **Output:** Speaker 1, Speaker 2, etc.
- **Smart:** Infers roles (Presenter, Participant)
- **Cost:** ~$0.01-0.03 per transcript

### 4. NotebookLM Integration
- **Format:** Clean .txt with headers
- **Naming:** Date-stamped automatically
- **Structure:** Speaker-labeled conversations
- **Compatible:** Direct upload as source

---

## 💰 Cost Breakdown

### Per Meeting Costs (OpenAI API)

| Meeting Length | Whisper Cost | GPT-4 Cost | Total    |
|---------------|-------------|-----------|----------|
| 15 minutes    | $0.09       | ~$0.02    | ~$0.11   |
| 30 minutes    | $0.18       | ~$0.02    | ~$0.20   |
| 1 hour        | $0.36       | ~$0.03    | ~$0.39   |
| 2 hours       | $0.72       | ~$0.04    | ~$0.76   |

**Monthly estimate:**
- 10 meetings/month (1 hour each) ≈ $4.00
- 20 meetings/month (30 min each) ≈ $4.00

*Way cheaper than dedicated transcription services!*

---

## 🔧 System Audio Capture (Optional)

By default, the script records from your **microphone**. If you want to capture **system audio** (speakers):

### Mac Setup

**Option 1: BlackHole (Free)**
1. Install: https://existential.audio/blackhole/
2. Open "Audio MIDI Setup"
3. Create "Multi-Output Device"
4. Add BlackHole + Your Speakers
5. Set as default output in meetings

**Option 2: Loopback ($99)**
- Professional: https://rogueamoeba.com/loopback/

### Windows Setup

**Option 1: Stereo Mix (Built-in)**
1. Right-click speaker icon
2. Sounds → Recording tab
3. Enable "Stereo Mix"
4. Set as default recording device

**Option 2: VB-CABLE (Free)**
1. Download: https://vb-audio.com/Cable/
2. Install and set as recording device

---

## 🐛 Troubleshooting Guide

### "No module named 'sounddevice'"
```bash
pip install -r requirements.txt
```

### "OpenAI API key not found"
```bash
# Check if set:
echo $OPENAI_API_KEY  # Mac/Linux
echo %OPENAI_API_KEY%  # Windows

# Set it:
export OPENAI_API_KEY='sk-xxx'  # Mac/Linux
set OPENAI_API_KEY=sk-xxx       # Windows
```

### "No audio recorded"
- Check microphone permissions (System Settings)
- Test mic: `python -c "import sounddevice as sd; print(sd.query_devices())"`
- Verify default input device

### "Permission denied" errors
- Mac: System Settings → Privacy → Microphone → Add Terminal
- Windows: Settings → Privacy → Microphone → Allow desktop apps

### Transcription quality issues
- Use headset microphone for better audio
- Reduce background noise
- Ensure stable internet (API calls)
- Speak clearly and avoid talking over each other

---

## 🎯 Pro Tips

### 1. Test Before Important Meetings
```bash
# Quick 30-second test
./start_transcriber.sh
[Say some test phrases]
[Ctrl+C after 30 seconds]
[Verify transcript looks good]
```

### 2. Set Permanent API Key
Add to `~/.zshrc` (Mac) or Environment Variables (Windows) so you never have to set it again.

### 3. Create Desktop Shortcut
- **Mac:** Drag `start_transcriber.sh` to Dock
- **Windows:** Right-click `start_transcriber.bat` → Send to Desktop

### 4. Combine with NotebookLM Workflow
1. Run transcriber for every meeting
2. Upload to same NotebookLM notebook
3. Ask cross-meeting questions!
4. Generate meeting summaries
5. Create action item lists

### 5. Customize Settings
Copy `config.example.py` to `config.py` and adjust:
- Output directory
- GPT model (use 3.5 for cheaper speaker ID)
- Keep/delete audio files
- Timestamp formats

---

## 📊 Output Format Example

```
Meeting Transcription
Date: 2025-01-14 14:30:00
======================================================================

Speaker 1 (Presenter): Good afternoon everyone. Let's start with 
the Q4 roadmap review. As you can see from the slides, we've 
completed 85% of our planned features...

Speaker 2 (Participant): Thanks for the update. I have a question 
about the API integration timeline. Are we still on track for 
February release?

Speaker 1 (Presenter): Great question. Yes, the API team confirmed 
yesterday that we're ahead of schedule. We should have beta testing 
ready by end of January...

[Continues with full meeting conversation]
```

---

## 🚀 Next Steps

### You're All Set! Here's What to Do:

1. ✅ **Test Setup**
   ```bash
   python test_setup.py
   ```

2. ✅ **Run First Test**
   ```bash
   ./start_transcriber.sh  # Mac/Linux
   start_transcriber.bat   # Windows
   ```

3. ✅ **Upload to NotebookLM**
   - Go to notebooklm.google.com
   - Create notebook
   - Upload transcript

4. ✅ **Use Before Every Meeting!**
   - One-click launch
   - Automatic processing
   - NotebookLM-ready output

---

## 📚 Documentation Files

- **README.md** - Complete setup & usage guide
- **QUICK_REFERENCE.md** - Cheat sheet for daily use
- **PROJECT_SUMMARY.md** - This comprehensive overview
- **config.example.py** - Optional customization template

---

## 🎉 You're Ready!

You now have a professional meeting transcription system that:
- ✅ Records automatically
- ✅ Transcribes accurately
- ✅ Identifies speakers intelligently
- ✅ Integrates with NotebookLM seamlessly
- ✅ Costs less than $0.50 per hour
- ✅ Works on any platform

**Start transcribing your meetings today!**

---

## 💡 Ideas for Advanced Use

1. **Team Knowledge Base:** Upload all meeting transcripts to shared NotebookLM
2. **Action Item Extraction:** Ask NotebookLM to find all action items
3. **Meeting Analytics:** Track discussion topics over time
4. **Training Material:** Create onboarding docs from recorded training sessions
5. **Interview Transcripts:** Use for user research interviews

---

**Questions? Issues?**
- Check troubleshooting section
- Review README.md
- Test each component with `test_setup.py`

**Happy Transcribing! 🎉**

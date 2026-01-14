# Quick Reference Card
## Meeting Transcriber Cheat Sheet

### 🚀 Quick Launch
**Mac/Linux:**
```bash
cd ~/Desktop/meeting-transcriber
./start_transcriber.sh
```

**Windows:**
```
Double-click: start_transcriber.bat
```

---

### 🎯 Workflow
1. **Start** → Run launcher script
2. **Wait** → Press Enter when ready
3. **Record** → Join meeting, let it run
4. **Stop** → Press Ctrl+C when done
5. **Process** → Wait for transcription
6. **Upload** → Add .txt to NotebookLM

---

### 📁 Output Files
**Location:** `~/Desktop/meeting-transcriptions/`

**Format:** `meeting_transcript_YYYY-MM-DD_HH-MM-SS.txt`

---

### ⚡ Keyboard Shortcuts
- **Start Recording:** Press Enter
- **Stop Recording:** Ctrl+C (Cmd+C on Mac)

---

### 🔧 Common Commands

**Install Dependencies:**
```bash
pip install -r requirements.txt
```

**Set API Key (Mac/Linux):**
```bash
export OPENAI_API_KEY='sk-your-key-here'
```

**Set API Key (Windows):**
```cmd
set OPENAI_API_KEY=sk-your-key-here
```

**Test Microphone:**
```bash
python -c "import sounddevice as sd; print(sd.query_devices())"
```

---

### 💰 Cost Estimate
- **1 hour meeting:** ~$0.40-0.45
- **Whisper API:** $0.006/minute
- **GPT-4 API:** $0.01-0.03/transcript

---

### 🐛 Quick Fixes

**No audio recorded?**
- Check microphone permissions
- Verify input device selected

**API key error?**
- Check key: `echo $OPENAI_API_KEY`
- Get key: https://platform.openai.com/api-keys

**Module not found?**
- Run: `pip install -r requirements.txt`

---

### 📤 NotebookLM Upload
1. Go to https://notebooklm.google.com
2. Open or create notebook
3. Click "Add source"
4. Upload the .txt file
5. Use for AI-powered Q&A!

---

### 🎛️ Advanced: System Audio

**Mac:** Install BlackHole
- https://existential.audio/blackhole/

**Windows:** Enable Stereo Mix
- Sound Settings → Recording → Stereo Mix

---

### 📞 Need Help?
1. Check README.md
2. Review troubleshooting section
3. Test each component separately

---

**Pro Tip:** Set API key in your shell profile (~/.zshrc) so you don't have to set it each time!

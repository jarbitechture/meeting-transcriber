# 📋 Installation Checklist

Use this checklist to set up your Meeting Transcriber system.

---

## ✅ Pre-Installation

- [ ] **Python 3.8+** installed on your system
  - Check: `python3 --version` (Mac/Linux) or `python --version` (Windows)
  - Download: https://www.python.org/downloads/

- [ ] **pip** (Python package manager) available
  - Check: `pip --version` or `pip3 --version`
  - Usually comes with Python

- [ ] **Terminal/Command Prompt** access
  - Mac: Applications → Utilities → Terminal
  - Windows: Start → cmd or PowerShell

---

## ✅ Step 1: Get OpenAI API Key

- [ ] Go to https://platform.openai.com/api-keys
- [ ] Sign in or create account
- [ ] Click "Create new secret key"
- [ ] Copy the key (starts with `sk-`)
- [ ] Store it securely (you'll need it next)

**Your API Key:** `sk-___________________________________`

---

## ✅ Step 2: Set Environment Variable

### Mac/Linux Users:

- [ ] Open Terminal
- [ ] Run: `nano ~/.zshrc` (or `~/.bashrc` for bash)
- [ ] Add line: `export OPENAI_API_KEY="sk-your-key-here"`
- [ ] Save: Ctrl+O, Enter, Ctrl+X
- [ ] Run: `source ~/.zshrc`
- [ ] Verify: `echo $OPENAI_API_KEY`

### Windows Users:

**Method 1: System Environment Variables (Permanent)**
- [ ] Search "Environment Variables" in Start Menu
- [ ] Click "Edit system environment variables"
- [ ] Click "Environment Variables" button
- [ ] Under "User variables", click "New"
- [ ] Variable name: `OPENAI_API_KEY`
- [ ] Variable value: `sk-your-key-here`
- [ ] Click OK, OK, OK
- [ ] Restart Command Prompt
- [ ] Verify: `echo %OPENAI_API_KEY%`

**Method 2: Quick (Temporary)**
- [ ] Open Command Prompt
- [ ] Run: `set OPENAI_API_KEY=sk-your-key-here`
- [ ] This lasts only for current session

---

## ✅ Step 3: Install Dependencies

- [ ] Open Terminal/Command Prompt
- [ ] Navigate to project folder:
  ```bash
  cd ~/Desktop/meeting-transcriber  # Mac/Linux
  cd %USERPROFILE%\Desktop\meeting-transcriber  # Windows
  ```
- [ ] Install packages:
  ```bash
  pip install -r requirements.txt
  ```
  Or if that doesn't work:
  ```bash
  pip3 install -r requirements.txt  # Mac/Linux
  python -m pip install -r requirements.txt  # Windows
  ```

**Expected packages installed:**
- [ ] sounddevice
- [ ] numpy  
- [ ] openai
- [ ] pydub

---

## ✅ Step 4: Verify Setup

- [ ] Run the test script:
  ```bash
  python test_setup.py  # or python3 test_setup.py
  ```

**Test Results:**
- [ ] ✅ Package imports - PASS
- [ ] ✅ API key - PASS
- [ ] ✅ Audio devices - PASS
- [ ] ✅ OpenAI connection - PASS

If any tests fail, review the error messages and fix before continuing.

---

## ✅ Step 5: Test Recording (Optional but Recommended)

- [ ] Run a quick test:
  ```bash
  ./start_transcriber.sh  # Mac/Linux
  start_transcriber.bat   # Windows
  ```
- [ ] Press Enter to start
- [ ] Say: "This is a test recording. One, two, three."
- [ ] Wait 10 seconds
- [ ] Press Ctrl+C to stop
- [ ] Wait for processing (2-3 minutes)
- [ ] Verify transcript created in `~/Desktop/meeting-transcriptions/`
- [ ] Check if your words were transcribed correctly

---

## ✅ Step 6: Grant Permissions (Mac Only)

Mac users need microphone permissions:

- [ ] System Settings → Privacy & Security → Microphone
- [ ] Enable for:
  - [ ] Terminal (if using .sh launcher)
  - [ ] Python (if launching directly)

---

## ✅ Step 7: Create Shortcuts (Optional)

### Mac Users:
- [ ] Make launcher executable:
  ```bash
  chmod +x ~/Desktop/meeting-transcriber/start_transcriber.sh
  ```
- [ ] Drag `start_transcriber.sh` to Dock for quick access

### Windows Users:
- [ ] Right-click `start_transcriber.bat`
- [ ] Send to → Desktop (create shortcut)
- [ ] Rename shortcut to "Meeting Transcriber"

---

## ✅ Step 8: Test NotebookLM Upload

- [ ] Go to https://notebooklm.google.com
- [ ] Sign in with Google account
- [ ] Create new notebook or open existing
- [ ] Click "Add source" or "Upload"
- [ ] Select your test transcript .txt file
- [ ] Verify it uploads successfully
- [ ] Ask a test question about the transcript

---

## 🎯 You're Ready!

If all checkboxes above are complete, you're ready to start transcribing meetings!

### Quick Reference:
- **Launch:** Double-click launcher or run in terminal
- **Start:** Press Enter when ready
- **Stop:** Press Ctrl+C when meeting ends
- **Find Output:** `~/Desktop/meeting-transcriptions/`
- **Upload:** Go to notebooklm.google.com

---

## 🐛 Troubleshooting Quick Fixes

### "Command not found: python"
Try `python3` instead of `python`

### "pip: command not found"
Try `pip3` or `python -m pip`

### "Permission denied"
- Mac: Run `chmod +x start_transcriber.sh`
- Windows: Right-click → Run as Administrator

### "No module named X"
Run: `pip install -r requirements.txt` again

### "API key invalid"
- Check key starts with `sk-`
- Verify it's set: `echo $OPENAI_API_KEY` (Mac) or `echo %OPENAI_API_KEY%` (Windows)
- Try getting a new key from OpenAI

### "No audio devices found"
- Check microphone is connected
- Grant permissions in System Settings (Mac)
- Test with another app first

---

## 📞 Need More Help?

Review these files:
1. **README.md** - Comprehensive setup guide
2. **QUICK_REFERENCE.md** - Common commands
3. **PROJECT_SUMMARY.md** - Feature overview
4. **ARCHITECTURE.md** - Technical details

---

**Installation Date:** _______________

**Notes:**
_______________________________________________________
_______________________________________________________
_______________________________________________________

---

## 🎉 Congratulations!

You now have a professional meeting transcription system ready to use!

Start transcribing your next meeting with confidence.

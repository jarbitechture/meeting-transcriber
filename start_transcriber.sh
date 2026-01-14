#!/bin/bash
# Meeting Transcriber Launcher for macOS/Linux

set -e  # Exit on any error

echo "🎯 Meeting Transcriber Launcher"
echo "================================"
echo ""

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed!"
    echo "Please install Python 3.8+ from https://www.python.org/downloads/"
    exit 1
fi

# Check Python version is 3.8+
PYTHON_VERSION=$(python3 -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')
PYTHON_MAJOR=$(echo "$PYTHON_VERSION" | cut -d. -f1)
PYTHON_MINOR=$(echo "$PYTHON_VERSION" | cut -d. -f2)

if [ "$PYTHON_MAJOR" -lt 3 ] || ([ "$PYTHON_MAJOR" -eq 3 ] && [ "$PYTHON_MINOR" -lt 8 ]); then
    echo "❌ Python $PYTHON_VERSION detected. Requires Python 3.8+"
    exit 1
fi

echo "✅ Python $PYTHON_VERSION"

# Change to script directory
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

# Check if pip3 is available
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 is not installed!"
    echo "Please install pip: python3 -m ensurepip --upgrade"
    exit 1
fi

# Check if requirements are installed
NEEDS_INSTALL=0
python3 -c "import sounddevice" &> /dev/null || NEEDS_INSTALL=1
python3 -c "import numpy" &> /dev/null || NEEDS_INSTALL=1
python3 -c "import openai" &> /dev/null || NEEDS_INSTALL=1

if [ "$NEEDS_INSTALL" -eq 1 ]; then
    echo ""
    echo "📦 Some required packages are missing."
    read -p "Install them now? (y/n) " -n 1 -r
    echo ""
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        pip3 install -r requirements.txt
    else
        echo "Please run: pip3 install -r requirements.txt"
        exit 1
    fi
fi

# Check for API key
if [ -z "$OPENAI_API_KEY" ]; then
    echo ""
    echo "❌ OpenAI API key not found!"
    echo ""
    echo "Please set your API key:"
    echo "  export OPENAI_API_KEY='sk-your-key-here'"
    echo ""
    echo "Or add it to ~/.zshrc for permanent use:"
    echo "  echo 'export OPENAI_API_KEY=\"sk-your-key-here\"' >> ~/.zshrc"
    echo "  source ~/.zshrc"
    exit 1
fi

echo "✅ API key configured"
echo ""

# Run the transcriber
python3 meeting_transcriber.py

#!/usr/bin/env python3
"""
Test script to verify Meeting Transcriber setup
"""

import sys
import os

def test_python_version():
    """Test if Python version is 3.8+"""
    print("Testing Python version...")
    
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print(f"  ❌ Python {version.major}.{version.minor} detected - requires Python 3.8+")
        return False
    
    print(f"  ✅ Python {version.major}.{version.minor}.{version.micro}")
    return True

def test_imports():
    """Test if required packages are installed"""
    print("\nTesting package imports...")
    
    packages = {
        'sounddevice': 'sounddevice',
        'numpy': 'numpy',
        'openai': 'openai',
    }
    
    all_good = True
    for name, import_name in packages.items():
        try:
            __import__(import_name)
            print(f"  ✅ {name}")
        except ImportError:
            print(f"  ❌ {name} - NOT INSTALLED")
            all_good = False
    
    return all_good

def test_api_key():
    """Test if OpenAI API key is set"""
    print("\nTesting API key...")
    
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        print("  ❌ OPENAI_API_KEY environment variable not set")
        return False
    
    if not api_key.startswith('sk-'):
        print("  ⚠️  API key format looks incorrect (should start with 'sk-')")
        return False
    
    # P1.5 FIX: Mask API key properly - only show prefix
    masked = f"{api_key[:3]}****...****"
    print(f"  ✅ API key found ({masked})")
    return True

def test_audio_devices():
    """Test audio device access"""
    print("\nTesting audio devices...")
    
    try:
        import sounddevice as sd
        devices = sd.query_devices()
        
        print("\n  Available audio devices:")
        for i, device in enumerate(devices):
            if device['max_input_channels'] > 0:
                default = " [DEFAULT]" if i == sd.default.device[0] else ""
                print(f"    {i}: {device['name']}{default}")
        
        print("\n  ✅ Audio devices accessible")
        return True
        
    except Exception as e:
        print(f"  ❌ Error accessing audio devices: {e}")
        return False

def test_openai_connection():
    """Test OpenAI API connection"""
    print("\nTesting OpenAI API connection...")
    
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        print("  ⏭️  Skipped (no API key)")
        return False
    
    try:
        from openai import OpenAI
        client = OpenAI(api_key=api_key)
        
        # Test with a simple request
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": "Say 'test'"}],
            max_tokens=5
        )
        
        print("  ✅ OpenAI API connection successful")
        return True
        
    except Exception as e:
        print(f"  ❌ OpenAI API error: {e}")
        return False

def test_config():
    """Test if config file can be loaded"""
    print("\nTesting configuration...")
    
    from pathlib import Path
    config_path = Path(__file__).parent / 'config.py'
    
    if config_path.exists():
        print(f"  ✅ Custom config.py found")
        try:
            config_globals = {}
            with open(config_path, 'r') as f:
                exec(f.read(), config_globals)
            print(f"  ✅ Config file is valid")
            return True
        except Exception as e:
            print(f"  ❌ Config file error: {e}")
            return False
    else:
        print(f"  ℹ️  No custom config.py (using defaults)")
        return True

def main():
    """Run all tests"""
    print("=" * 60)
    print("🧪 Meeting Transcriber Setup Test")
    print("=" * 60)
    print()
    
    results = []
    
    # Run tests
    results.append(("Python version", test_python_version()))
    results.append(("Package imports", test_imports()))
    results.append(("Configuration", test_config()))
    results.append(("API key", test_api_key()))
    results.append(("Audio devices", test_audio_devices()))
    results.append(("OpenAI connection", test_openai_connection()))
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 Test Summary")
    print("=" * 60)
    
    for name, passed in results:
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{status} - {name}")
    
    all_passed = all(passed for _, passed in results)
    
    if all_passed:
        print("\n🎉 All tests passed! You're ready to use the transcriber.")
        print("\nNext steps:")
        print("  1. Run: ./start_transcriber.sh (Mac/Linux)")
        print("  2. Or: start_transcriber.bat (Windows)")
    else:
        print("\n⚠️  Some tests failed. Please fix the issues above.")
        print("\nCommon fixes:")
        print("  - Install packages: pip install -r requirements.txt")
        print("  - Set API key: export OPENAI_API_KEY='your-key'")
        print("  - Check microphone permissions in System Settings")
    
    print()
    sys.exit(0 if all_passed else 1)

if __name__ == "__main__":
    main()

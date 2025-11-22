#!/usr/bin/env python3
"""
HACK FUSION 1.0 - Problem Statement #4 Solution
Fixed One-Command Launch Script for Prompt Review Engine

This script launches the complete Prompt Review Engine with COSTAR framework,
security filtering, rule engine, and LLM broker.
"""

import os
import sys
import subprocess
import time
import webbrowser
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required!")
        print(f"Current version: {sys.version}")
        sys.exit(1)
    print(f"✅ Python version: {sys.version.split()[0]}")

def install_dependencies():
    """Install required dependencies"""
    print("📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully!")
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies!")
        sys.exit(1)
    except FileNotFoundError:
        print("❌ requirements.txt not found!")
        print("Creating requirements.txt...")
        requirements = """Flask==2.3.3
requests==2.31.0
PyYAML==6.0.1"""
        with open("requirements.txt", "w") as f:
            f.write(requirements)
        install_dependencies()

def check_files():
    """Check if all required files exist"""
    required_files = [
        "prompt_review_engine_fixed.py",
        "app.py",
        "templates/index.html",
        "requirements.txt"
    ]
    
    missing_files = []
    for file_path in required_files:
        if not Path(file_path).exists():
            missing_files.append(file_path)
    
    if missing_files:
        print(f"❌ Missing files: {', '.join(missing_files)}")
        print("Please ensure all files are in the correct location.")
        print("\n📁 Required file structure:")
        print("Your folder/")
        print("├── launch.py")
        print("├── app.py")
        print("├── requirements.txt")
        print("├── prompt_review_engine_fixed.py")
        print("└── templates/")
        print("    └── index.html")
        sys.exit(1)
    
    print("✅ All required files found!")

def open_browser_delayed():
    """Open browser after a delay"""
    time.sleep(3)  # Wait 3 seconds for server to start
    try:
        webbrowser.open("http://localhost:5000")
        print("🌐 Browser opened automatically!")
    except Exception as e:
        print(f"⚠️ Could not open browser automatically: {e}")
        print("📱 Please manually open: http://localhost:5000")

def start_server():
    """Start the Flask development server"""
    print("🚀 Starting Prompt Review Engine...")
    print("🌐 Server will be available at: http://localhost:5000")
    print("📱 Web interface will open automatically in 3 seconds...")
    
    # Start browser opening in background thread
    import threading
    threading.Thread(target=open_browser_delayed, daemon=True).start()
    
    # Start the Flask app using subprocess to avoid path issues
    try:
        # Use subprocess.run instead of os.system to handle paths with spaces
        result = subprocess.run([sys.executable, "app.py"], 
                              cwd=os.getcwd(),
                              check=False)
    except KeyboardInterrupt:
        print("\n🛑 Server stopped by user")
        sys.exit(0)
    except Exception as e:
        print(f"❌ Error starting server: {e}")
        print("\n🔧 Manual start instructions:")
        print("1. Open command prompt in this folder")
        print("2. Run: python app.py")
        print("3. Open browser to: http://localhost:5000")
        sys.exit(1)

def print_banner():
    """Print welcome banner"""
    banner = """
    ╔══════════════════════════════════════════════════════════════╗
    ║                    🛡️ PROMPT REVIEW ENGINE 🛡️                 ║
    ║                                                              ║
    ║              HACK FUSION 1.0 - Problem Statement #4        ║
    ║                                                              ║
    ║  ✅ COSTAR Framework Analysis                                ║
    ║  ✅ Security Filtering & Sanitization                       ║
    ║  ✅ Rule Engine (ALLOW/NEEDS_FIX/BLOCK)                    ║
    ║  ✅ LLM Broker (OpenAI, Anthropic, Cohere)                 ║
    ║  ✅ Web Interface with Real-time Analysis                   ║
    ║                                                              ║
    ╚══════════════════════════════════════════════════════════════╝
    """
    print(banner)

def manual_start_instructions():
    """Show manual start instructions"""
    print("\n" + "="*60)
    print("🔧 ALTERNATIVE LAUNCH METHODS:")
    print("="*60)
    print("If automatic launch fails, try these methods:")
    print("\n1. 🐍 Direct Python:")
    print("   python app.py")
    print("\n2. 🌐 Then open browser manually:")
    print("   http://localhost:5000")
    print("\n3. 🔍 Check if server is running:")
    print("   Look for 'Running on http://127.0.0.1:5000' message")
    print("\n4. 🛠️ Troubleshooting:")
    print("   - Ensure all files are in the same folder")
    print("   - Check if port 5000 is available")
    print("   - Try restarting command prompt as administrator")

def main():
    """Main launch function"""
    print_banner()
    
    print("🔍 Performing system checks...")
    check_python_version()
    check_files()
    install_dependencies()
    
    print("\n" + "="*60)
    print("🎯 SYSTEM READY!")
    print("="*60)
    
    try:
        start_server()
    except Exception as e:
        print(f"\n❌ Launch failed: {e}")
        manual_start_instructions()

if __name__ == "__main__":
    main()
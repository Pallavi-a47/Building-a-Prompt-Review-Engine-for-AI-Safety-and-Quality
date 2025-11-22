#!/usr/bin/env python3
"""
HACK FUSION 1.0 - Problem Statement #4 Solution
One-Command Launch Script for Prompt Review Engine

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
        sys.exit(1)

    print("✅ All required files found!")

def start_server():
    """Start the Flask development server"""
    print("🚀 Starting Prompt Review Engine...")
    print("🌐 Server will be available at: http://localhost:5000")
    print("📱 Web interface will open automatically...")

    # Wait a moment then open browser
    def open_browser():
        time.sleep(2)
        webbrowser.open("http://localhost:5000")

    import threading
    threading.Thread(target=open_browser, daemon=True).start()

    # Start the Flask app
    try:
        os.system(f"{sys.executable} app.py")
    except KeyboardInterrupt:
        print("\n🛑 Server stopped by user")
        sys.exit(0)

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

    start_server()

if __name__ == "__main__":
    main()

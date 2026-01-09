#!/usr/bin/env python3
"""
GROQ RAG SYSTEM LAUNCHER
Simple launcher for the Groq-powered RAG system
"""

import os
import sys
import subprocess
import time

def print_header():
    """Print welcome header"""
    print("\n" + "="*60)
    print("⚡ GROQ-POWERED RAG SYSTEM LAUNCHER")
    print("="*60)
    print("Ultra-fast AI responses with Groq API!")
    print("Lightning speed • Top models • Cost effective")
    print("="*60)

def check_groq_setup():
    """Check if Groq is properly set up"""
    print("\n🔍 CHECKING GROQ SETUP...")

    # Check Python packages
    try:
        import streamlit
        print("   ✅ Streamlit - Ready")
    except ImportError:
        print("   ❌ Streamlit - Missing (pip install streamlit)")
        return False

    try:
        import pypdf
        print("   ✅ PyPDF - Ready")
    except ImportError:
        print("   ❌ PyPDF - Missing (pip install pypdf)")
        return False

    try:
        from groq import Groq
        print("   ✅ Groq - Ready")
    except ImportError:
        print("   ❌ Groq - Missing (pip install groq)")
        return False

    # Check API key
    api_key = os.getenv("GROQ_API_KEY")
    if api_key and api_key != "your_groq_api_key_here":
        print(f"   ✅ API Key - Found: {api_key[:10]}...")
        return True
    else:
        # Check .env file
        try:
            with open(".env", "r") as f:
                for line in f:
                    if line.startswith("GROQ_API_KEY="):
                        key = line.split("=", 1)[1].strip().strip('"\'')
                        if key and key != "your_groq_api_key_here":
                            print(f"   ✅ API Key (.env) - Found: {key[:10]}...")
                            return True
        except FileNotFoundError:
            pass

        print("   ❌ API Key - Not found")
        return False

def show_groq_info():
    """Show information about Groq"""
    print("\n" + "⚡"*50)
    print("WHY GROQ FOR RAG?")
    print("⚡"*50)
    print("🚀 Speed: Up to 10x faster than other APIs")
    print("🧠 Models: Llama 3.1, Mixtral, Gemma")
    print("💰 Cost: Highly competitive pricing")
    print("🛡️ Reliable: Enterprise-grade infrastructure")
    print("🆓 Free Tier: Generous limits for development")
    print("⚡"*50)

def get_api_key_instructions():
    """Show API key setup instructions"""
    print("\n🔑 GET YOUR FREE GROQ API KEY:")
    print("-" * 40)
    print("1. 🌐 Go to: https://console.groq.com/keys")
    print("2. 📝 Sign up/log in to your account")
    print("3. 🔑 Click 'Create API Key'")
    print("4. 📋 Copy the generated key")
    print("5. 📄 Edit your .env file:")
    print("   GROQ_API_KEY=your_copied_key_here")
    print("6. 💾 Save the file")
    print("7. 🚀 Run this launcher again")
    print("-" * 40)

def install_packages():
    """Install missing packages"""
    print("\n📦 INSTALLING REQUIRED PACKAGES...")

    packages = ["streamlit", "pypdf", "groq"]

    for package in packages:
        print(f"Installing {package}...")
        try:
            subprocess.run([
                sys.executable, "-m", "pip", "install", package
            ], check=True, capture_output=True)
            print(f"   ✅ {package} installed")
        except subprocess.CalledProcessError:
            print(f"   ❌ Failed to install {package}")
            return False

    return True

def test_groq_connection():
    """Test Groq API connection"""
    print("\n🧪 TESTING GROQ CONNECTION...")

    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        # Try .env file
        try:
            with open(".env", "r") as f:
                for line in f:
                    if line.startswith("GROQ_API_KEY="):
                        api_key = line.split("=", 1)[1].strip().strip('"\'')
                        break
        except FileNotFoundError:
            pass

    if not api_key or api_key == "your_groq_api_key_here":
        print("   ❌ No API key available for testing")
        return False

    try:
        from groq import Groq
        client = Groq(api_key=api_key)

        completion = client.chat.completions.create(
            messages=[{"role": "user", "content": "Say 'Groq RAG ready!'"}],
            model="llama-3.1-8b-instant",
            temperature=0,
            max_tokens=50
        )

        response = completion.choices[0].message.content
        print(f"   ✅ Connection successful: {response}")
        return True

    except Exception as e:
        print(f"   ❌ Connection failed: {str(e)[:100]}")
        return False

def launch_rag_system():
    """Launch the Groq RAG system"""
    print("\n🚀 LAUNCHING GROQ RAG SYSTEM...")
    print("Opening in your web browser...")
    print("URL: http://localhost:8501")
    print("\nPress Ctrl+C to stop the server")
    print("=" * 60)

    try:
        subprocess.run([
            sys.executable, "-m", "streamlit", "run",
            "bulletproof_app.py", "--server.port=8501"
        ])
    except KeyboardInterrupt:
        print("\n\n🛑 RAG system stopped by user")
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Failed to launch: {e}")
        print("\nTry running manually:")
        print("   streamlit run bulletproof_app.py")

def main():
    """Main launcher function"""
    print_header()
    show_groq_info()

    # Check setup
    if not check_groq_setup():
        print("\n❌ SETUP INCOMPLETE")

        # Try to install missing packages
        try:
            import streamlit, pypdf
            from groq import Groq
            packages_ok = True
        except ImportError:
            print("\nTrying to install missing packages...")
            packages_ok = install_packages()
        else:
            packages_ok = True

        if not packages_ok:
            print("\n💡 Install manually:")
            print("   pip install streamlit pypdf groq")
            return

        # Check API key again
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            try:
                with open(".env", "r") as f:
                    for line in f:
                        if line.startswith("GROQ_API_KEY="):
                            key = line.split("=", 1)[1].strip().strip('"\'')
                            if key and key != "your_groq_api_key_here":
                                api_key = key
                                break
            except FileNotFoundError:
                pass

        if not api_key or api_key == "your_groq_api_key_here":
            get_api_key_instructions()
            return

    # Test connection
    if test_groq_connection():
        print("\n🎉 ALL SYSTEMS READY!")
        input("\n⏳ Press Enter to launch your Groq RAG system...")
        launch_rag_system()
    else:
        print("\n❌ CONNECTION FAILED")
        print("\n🔧 TROUBLESHOOTING:")
        print("   • Check your API key at: https://console.groq.com/keys")
        print("   • Verify internet connection")
        print("   • Check .env file format")
        get_api_key_instructions()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Launcher stopped by user")
    except Exception as e:
        print(f"\n💥 Unexpected error: {e}")
        print("Check your setup and try again")

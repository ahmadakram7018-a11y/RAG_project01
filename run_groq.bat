@echo off
REM GROQ RAG SYSTEM LAUNCHER
REM Simple Windows launcher for the Groq-powered RAG system

echo.
echo ==========================================
echo    GROQ-POWERED RAG SYSTEM LAUNCHER
echo ==========================================
echo    Lightning-fast AI responses with Groq!
echo ==========================================
echo.

REM Check if Python is available
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python not found in PATH
    echo Please install Python from python.org
    pause
    exit /b 1
)

echo Python found - checking packages...

REM Install missing packages immediately
python -c "import pypdf" >nul 2>&1
if %errorlevel% neq 0 (
    echo Installing pypdf...
    python -m pip install pypdf
)

python -c "from groq import Groq" >nul 2>&1
if %errorlevel% neq 0 (
    echo Installing groq...
    python -m pip install groq
)

python -c "import streamlit" >nul 2>&1
if %errorlevel% neq 0 (
    echo Installing streamlit...
    python -m pip install streamlit
)

echo.
echo Packages ready! Launching Groq RAG system...
echo.
echo ==========================================
echo    STARTING GROQ RAG SYSTEM
echo ==========================================
echo   Features:
echo   - Ultra-fast Groq API (up to 10x faster)
echo   - Llama 3.1, Mixtral, Gemma models
echo   - Cost-effective pricing
echo   - Enterprise reliability
echo.
echo Open your browser to: http://localhost:8501
echo Press Ctrl+C to stop the server
echo.

REM Launch the Groq RAG system
python -m streamlit run bulletproof_app.py --server.port=8501 --server.headless=false

echo.
echo Groq RAG system stopped.
echo.
echo Need help?
echo - Get API key: https://console.groq.com/keys
echo - Edit .env file with: GROQ_API_KEY=your_key_here
echo.
pause

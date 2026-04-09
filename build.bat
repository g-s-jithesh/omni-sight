@echo off
echo ==============================================
echo Installing Packaging Dependencies...
echo ==============================================
call venv\Scripts\activate
pip install pyinstaller

echo ==============================================
echo Building Omni-Sight Executable via PyInstaller
echo ==============================================

:: --noconfirm: overwrite existing build directories silently
:: --onedir: bundle everything into a single directory for faster startup than --onefile
:: --windowed: run without the terminal console (hide the CMD black box) because we use PyQt6

pyinstaller --noconfirm --onedir --windowed --name "Omni-Sight" main.py

echo ==============================================
echo Build complete! 
echo ==============================================
echo NOTE: Ensure you copy your .env file into the 'dist/Omni-Sight' folder so the executable can read your GEMINI_API_KEY!
pause

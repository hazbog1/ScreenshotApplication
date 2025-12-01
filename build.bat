@echo off
echo Building ScreenshotApplication.exe...

REM Always quote paths that contain spaces
"C:\Program Files\Python313\python.exe" -m PyInstaller --onefile ^
    --noconsole ^
    --hidden-import=pynput ^
    --hidden-import=mss ^
    "C:\Users\hazbo\PycharmProjects\ScreenshotApplication\Harry_SS_App.py"

echo Build complete! Your .exe is in the dist folder.
pause

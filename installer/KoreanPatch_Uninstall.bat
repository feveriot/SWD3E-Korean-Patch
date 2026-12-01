@echo off
setlocal
cd /d "%~dp0"
powershell -NoProfile -ExecutionPolicy Bypass -File "KoreanPatch\uninstall.ps1" "%CD%" || goto fail
echo [OK] Uninstalled.
pause
exit /b 0
:fail
echo [ERROR] Uninstall failed. Close the game, or use Steam "Verify integrity of game files".
pause
exit /b 1

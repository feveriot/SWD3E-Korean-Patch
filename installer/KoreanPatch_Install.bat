@echo off
setlocal
cd /d "%~dp0"
echo ===========================================================================
echo  Xuan-Yuan Sword: The Scar of Sky (Steam 1638220) - Korean Patch v1.0
echo ===========================================================================
if not exist "swd3e.exe" (
  echo [ERROR] swd3e.exe not found. Extract this zip into the game folder
  echo         ^(steamapps\common\SWD3E^) and run again.
  pause & exit /b 1
)
if not exist "KoreanPatch\files\swd3e.exe" (
  echo [ERROR] KoreanPatch\files is missing. Extract the whole zip.
  pause & exit /b 1
)
powershell -NoProfile -ExecutionPolicy Bypass -File "KoreanPatch\install.ps1" "%CD%" || goto fail
echo.
echo [OK] Installed. Start the game. (Both Traditional and Simplified Chinese modes show Korean.)
pause
exit /b 0
:fail
echo [ERROR] Install failed. Close the game, then try again.
pause
exit /b 1

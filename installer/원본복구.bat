@echo off
chcp 65001 >nul
rem SWD3E 원본 복구 (01_원본백업 전체를 게임 폴더로)
cd /d "%~dp0.."
xcopy /e /y /q "SWD3E_Korean_Localization\01_원본백업\*" .
echo 원본 복구 완료
pause

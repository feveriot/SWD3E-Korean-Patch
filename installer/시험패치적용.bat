@echo off
chcp 65001 >nul
rem SWD3E 한글 시험패치 적용 (02_시험패치 전체를 게임 폴더로)
cd /d "%~dp0.."
xcopy /e /y /q "SWD3E_Korean_Localization\02_시험패치\*" .
echo 시험패치 적용 완료
pause

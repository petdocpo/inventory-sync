@echo off
cd /d %~dp0
setlocal
set LOG=%~dp0_verify_out\ocr_agent_worker.log
if not exist "%~dp0_verify_out" mkdir "%~dp0_verify_out"
set PYTHONIOENCODING=utf-8
set PYTHONUNBUFFERED=1
echo [%date% %time%] OCR worker supervisor started>>"%LOG%"
if not exist "%~dp0.venv-ocr\Scripts\pythonw.exe" (
  echo [%date% %time%] missing venv: run run_ocr_agent.bat first>>"%LOG%"
  exit /b 1
)
"%~dp0.venv-ocr\Scripts\pythonw.exe" -m pip install -q -r "%~dp0requirements-ocr.txt">>"%LOG%" 2>&1
:loop
echo [%date% %time%] OCR worker starting>>"%LOG%"
"%~dp0.venv-ocr\Scripts\pythonw.exe" -u "%~dp0ocr_agent.py" --interval 60 --limit 2 --backfill-days 3 >>"%LOG%" 2>&1
echo [%date% %time%] OCR worker exited; restarting in 30 seconds>>"%LOG%"
timeout /t 30 /nobreak >nul
goto loop

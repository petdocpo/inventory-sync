@echo off
cd /d %~dp0
if not exist .venv-ocr\Scripts\python.exe (
  echo OCR 가상환경을 만드는 중입니다...
  py -3 -m venv .venv-ocr
)
.venv-ocr\Scripts\python.exe -m pip install -q -r requirements-ocr.txt
if errorlevel 1 (
  echo OCR 의존성 설치에 실패했습니다.
  pause
  exit /b 1
)
echo 영수증 로컬 OCR 워커를 시작합니다. 이 창을 닫으면 중지됩니다.
echo .env에 INVENTORY_SYNC_URL과 CRON_SECRET이 있어야 합니다.
.venv-ocr\Scripts\python.exe ocr_agent.py --interval 60 --limit 2 --backfill-days 3
pause

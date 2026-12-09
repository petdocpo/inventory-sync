# -*- coding: utf-8 -*-
"""
구매내역 CSV 동기화를 이 PC에서 수동 실행.

서버 크론(/api/cron/sync-purchase-records)과 동일한 로직을 로컬에서 돌린다.
- .env의 DATABASE_URL(Supabase)에 접속해 purchase_records를 갱신한다.
- CSV는 _cron_source_url("sync-purchase-records")가 결정 — 크론 관리 페이지의
  사용자 지정 주소가 있으면 그것, 없으면 기본 S3 주소.
- 크론 on/off(_cron_job_enabled) 검사는 우회한다 (수동 실행이 목적).

사용:
    python local_purchase_sync.py            # 동기화 실행
    python local_purchase_sync.py --check    # CSV 다운로드+파싱만 (DB 쓰기 없음)
"""
import asyncio
import csv
import io
import json
import sys

import main  # noqa: F401  (import 시 init_db() 실행 — 서버 기동과 동일)


def _download_csv() -> str:
    import httpx
    csv_url = (main._cron_source_url("sync-purchase-records") or "").strip()
    if not csv_url:
        raise RuntimeError("구매내역 수신 주소가 설정되지 않았습니다.")
    print(f"[url] {csv_url}")
    resp = httpx.get(csv_url, timeout=30.0)
    resp.raise_for_status()
    raw = resp.content
    try:
        return raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        return raw.decode("cp949")


def _parse_rows(text: str):
    rows = list(csv.reader(io.StringIO(text)))
    header_idx = None
    for i in range(min(5, len(rows))):
        if rows[i] and rows[i][0] and "구매일시" in str(rows[i][0]):
            header_idx = i
            break
    if header_idx is None:
        raise RuntimeError("CSV에서 '구매일시' 헤더를 찾을 수 없습니다.")
    data = [r for r in rows[header_idx + 1:] if r and r[0]]
    return rows[header_idx], data


def check_only():
    """CSV를 받아 헤더와 데이터 행 수만 확인 (DB에 아무것도 쓰지 않음)."""
    text = _download_csv()
    header, data = _parse_rows(text)
    print(f"[header] {header}")
    print(f"[rows] {len(data)}")
    for r in data[:3]:
        print("  " + " | ".join(str(c) for c in r[:10]))
    if len(data) > 3:
        print(f"  ... 외 {len(data) - 3}건")


async def run_sync():
    result = await main._fetch_and_process_purchase_records_csv()
    print(json.dumps(result, ensure_ascii=False, indent=2, default=str))
    return result


if __name__ == "__main__":
    if "--check" in sys.argv:
        check_only()
    else:
        r = asyncio.run(run_sync())
        sys.exit(0 if r.get("success") else 1)

# fallback 수신 투명화 구현 보고서

## 변경 요약
- 외부 수신 provenance 테이블 `external_ingest_receipts` 추가: job/target/source/status/received_at/upstream Last-Modified/ETag/sha256/행수/바이트를 기록한다. 원문 payload와 비밀값은 저장하지 않는다.
- `fallback_payloads`에 sha256/ETag/upstream Last-Modified/서버 수신 시각을 추가하고, fallback-ingest가 `x-upstream-last-modified`/`x-upstream-etag` 헤더를 보존한다.
- raw inventory, purchase records, sales daily/rolling 수신 경로가 direct S3와 fallback을 구분해 receipt를 남긴다. payment는 기존 `payment_sync_log`의 source/S3 Last-Modified/ETag 체계를 유지한다.
- 같은 job+target의 직전 applied sha256과 같으면 `no_new_data`로 기록하고 raw inventory sync_state의 신규 적용 시각을 갱신하지 않는다.
- raw/purchase/sales 신선도 조회는 수신 시각이 아니라 direct S3 receipt의 upstream Last-Modified만 사용한다. fallback/cache는 direct S3 성공 시각에 포함하지 않는다.
- `/api/cron/fallback-status`와 `/master/cron-manage`에 현재 출처, upstream 기준 신선도, sha256/ETag/Last-Modified, direct S3 최근 값, fallback/cache 경고를 표시한다.
- `external_ingest_receipts` 보관기간은 90일로 cleanup/db-admin 카탈로그에 등록했다.

## 변경 파일
- `main.py`
- `db_table_catalog.py`
- `test_fallback_payloads.py`
- `test_raw_inventory_delta.py`
- `docs/devmap/OVERVIEW.md`
- `docs/devmap/functions.md`
- `docs/devmap/index.json`
- `docs/devmap/routes.md`
- `docs/devmap/tables.md`
- `CHECKPOINT.md`
- `_devin_reports/fallback-transparency-impl.md`

## 검증 결과
- `python -m py_compile main.py db_table_catalog.py` — 종료코드 0
- `DATABASE_URL= QR_DB_PATH=<temp> python -m pytest -q test_raw_inventory_delta.py test_fallback_payloads.py` — 8 passed, 종료코드 0
- `DATABASE_URL= QR_DB_PATH=<temp> python -m pytest -q` — 296 passed, 종료코드 0
- `python devmap.py build` — 종료코드 0 (`indexed 908 funcs, 363 routes`)
- `powershell.exe -ExecutionPolicy Bypass -File check_before_commit.ps1` — 종료코드 0 (작업본/스테이징 main.py compile PASS, render scripts 5개 PASS, git diff --check PASS)

## 미검증/주의
- 운영 DB migration과 실제 Vercel/runtime 동작은 배포 전이라 검증하지 않았다.
- 첫 배포 직후 external_ingest_receipts가 비어 있어 direct S3 upstream 값은 각 job의 첫 post-deploy 수신 전까지 비어 있을 수 있다.
- payment 수신은 기존 payment_sync_log provenance를 사용하며 이번 external_ingest_receipts로 이관하지 않았다.

# inventory-sync 코드 맵 (자동생성 — `python devmap.py build`)

- 라우트 360개 / 함수 884개
- 크론 엔드포인트 39개, 인증없음/검토 라우트 24개

## 파일

| 파일 | 역할 |
|---|---|
| main.py | FastAPI 전체 라우트/비즈니스 로직 (3만줄+) |
| db.py | SQLite/Postgres 겸용 접근 레이어. `?` 플레이스홀더 자동 변환 |
| auth/device.py | 신뢰기기 등록/검증. trusted_devices 테이블 |
| auth/login.py | 로그인/세션/IP제한. get_session() |
| order_policy.py | 발주 정책 계산 |
| pii.py | 고객명 HMAC-SHA256 해시 |
| rollup_actuals.py | 월별 장례건수 롤업 |
| db_table_catalog.py | 테이블 주석/보관기한 단일 기준 |

## 크론 엔드포인트

| 경로 | 핸들러 | 라인 |
|---|---|---|
| /api/debug/check-service-key | debug_check_service_key | main.py:676 |
| /api/cron/parse-order-mails | cron_parse_order_mails | main.py:732 |
| /api/cron/cleanup-old-data | cron_cleanup_old_data | main.py:776 |
| /api/cron/backfill-payment-snapshots | cron_backfill_payment_snapshots | main.py:872 |
| /api/popose/po-candidates | api_popose_po_candidates | main.py:10020 |
| /api/popose/eod-candidates | api_popose_eod_candidates | main.py:10032 |
| /api/popose/po-export | api_popose_po_export | main.py:10043 |
| /api/cron/stock-closing-reminder | cron_stock_closing_reminder | main.py:10862 |
| /api/cron/send-scheduled-messages | cron_send_scheduled_messages | main.py:18680 |
| /api/cron/send-unsubmitted-reminder | cron_send_unsubmitted_reminder | main.py:18726 |
| /api/cron/send-survey-unsubmitted-reminder | cron_send_survey_unsubmitted_reminder | main.py:18799 |
| /api/cron/check-qr-raw-mismatch | cron_check_qr_raw_mismatch | main.py:18878 |
| /api/cron/check-new-purchase | cron_check_new_purchase | main.py:18940 |
| /api/cron/send-eod-alert | cron_send_eod_alert | main.py:19360 |
| /api/cron/snapshot-safety-stock | cron_snapshot_safety_stock | main.py:24265 |
| /api/cron/compute-purchase-tracking-snapshot | cron_compute_purchase_tracking_snapshot | main.py:27866 |
| /api/cron/select-stocktake-items | cron_select_stocktake_items | main.py:27918 |
| /api/cron/sync-payment-latest | cron_sync_payment_latest | main.py:30143 |
| /api/cron/sync-payment-records | cron_sync_payment_records | main.py:30268 |
| /api/ocr/receipt/claim | receipt_ocr_claim | main.py:34180 |
| /api/ocr/receipt/image | receipt_ocr_image | main.py:34234 |
| /api/ocr/receipt/result | receipt_ocr_result | main.py:34259 |
| /api/cron/closing-changes-capture | cron_closing_changes_capture | main.py:36135 |
| /api/cron/closing-reminder | cron_closing_reminder | main.py:36182 |
| /api/cron/sync-sales-records | cron_sync_sales_records | main.py:36255 |
| /api/cron/sync-sales-latest | cron_sync_sales_latest | main.py:36276 |
| /api/cron/rollup-monthly-actuals | cron_rollup_monthly_actuals | main.py:36296 |
| /api/cron/sync-raw-inventory | cron_sync_raw_inventory | main.py:36312 |
| /api/cron/sync-purchase-records | cron_sync_purchase_records | main.py:36821 |
| /api/cron/fallback-ingest | cron_fallback_ingest | main.py:36832 |
| /api/cron/pull-request | cron_pull_request | main.py:36938 |
| /api/cron/pull-request/pending | cron_pull_request_pending | main.py:36954 |
| /api/cron/pull-request/complete | cron_pull_request_complete | main.py:36985 |
| /api/cron/upload-purchase-approvals | cron_upload_purchase_approvals | main.py:37012 |
| /api/cron/check-external-data-freshness | cron_check_external_data_freshness | main.py:37121 |
| /api/cron/fallback-status | cron_fallback_status | main.py:37177 |
| /api/cron/sync-product-master | cron_sync_product_master | main.py:37542 |
| /api/cron/upload-product-master | cron_upload_product_master | main.py:37553 |
| /api/cron/upload-vendor-master | cron_upload_vendor_master | main.py:37731 |

## 라우트를 가장 많이 쓰는 테이블

- datetime: 44개 라우트
- fastapi: 35개 라우트
- html: 34개 라우트
- system_settings: 27개 라우트
- urllib: 18개 라우트
- set: 17개 라우트
- survey: 17개 라우트
- data: 14개 라우트
- survey_question: 14개 라우트
- raw_inventory: 13개 라우트
- items: 13개 라우트
- vendor_evaluation_v2: 13개 라우트
- style: 11개 라우트
- inventory: 11개 라우트
- eval_criteria: 11개 라우트
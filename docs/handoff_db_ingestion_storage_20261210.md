# DB 적재원·연결 구조 인계 (inventory-sync + smallbiz-app)

작성일: 2026-12-10  
작성 근거: 운영 Supabase 읽기 전용 조회 + 두 레포 코드 정적 분석  
대상 레포:

- inventory-sync: `C:\Users\PETDOC\inventory-sync`
- smallbiz-app: `C:\Users\PETDOC\smallbiz-app`

관련 사용자용 캔버스 보고서:

- `C:\Users\PETDOC\.cursor\projects\C-Users-PETDOC\canvases\db-ingestion-source-map.canvas.tsx`
- `C:\Users\PETDOC\.cursor\projects\C-Users-PETDOC\canvases\db-storage-growth-report.canvas.tsx`

---

## 0. 반드시 지켜야 할 작업 규칙

### 운영 DB

- 같은 Supabase Postgres 프로젝트를 두 앱이 공유한다.
  - `public`: inventory-sync
  - `sbz`: smallbiz-app
- **기본은 읽기 전용 조회만** 한다. 운영 데이터 UPDATE/DELETE/INSERT는 사용자의 명시적 승인이 있을 때만 한다.
- DSN 값, service role key, CRON secret 등은 출력/커밋하지 않는다.

### inventory-sync 배포 규칙

- `inventory-sync/AGENTS.md` 참조.
- 이 레포는 GitHub 연동이라 **`main`에 push하면 Vercel 자동 배포**가 발생한다.
- 에이전트는 `vercel --prod`를 실행하지 않는다. 배포를 원치 않으면 push도 보류한다.

### smallbiz-app 배포 규칙

- `smallbiz-app/AGENTS.md` 참조.
- git remote가 없다. 배포는 `vercel --prod`뿐이고, 사용자가 명시적으로 요청할 때만 한다.

### DB 접속 방법

smallbiz-app 기준:

```python
import sys
sys.path.insert(0, r"C:\Users\PETDOC\smallbiz-app")
from sync import links
conn = links.remote_conn()
```

- DSN 우선순위: `INVENTORY_SYNC_DSN` → `C:\Users\PETDOC\inventory-sync\.env`의 `DATABASE_URL`
- 위 경로는 코드/명령에는 써도 되지만, 비밀번호가 포함된 실제 DSN 값은 출력하지 않는다.

---

## 1. 현재 상태 요약 (2026-12-10 조회)

### 테이블 수와 용량

- `public` BASE TABLE: 102개
- `sbz` BASE TABLE: 72개
- 사용자 테이블 합계: 약 233MB
  - inventory `public`: 약 207MB
  - smallbiz `sbz`: 약 26MB
- 전체 `pg_database_size`: 약 249MB

용량 상위 테이블:

| 테이블 | 크기 | 행 수(추정) | 의미 |
|---|---:|---:|---|
| `public.stock_daily_snapshot` | 약 78.5MB | 177,999 | QR 재고 vs 유비플러스 재고 일일 스냅샷 |
| `public.scan_view_log` | 약 27.0MB | 16,601 | 스캔 화면 접속 로그, headers_json 포함 |
| `public.sales_records` | 약 21.9MB | 42,900 | 유비플러스 판매 원본 |
| `public.scan_probe_log` | 약 10.7MB | 14,362 | 스캔 브라우저/카메라 진단 로그 |
| `public.scan_log` | 약 8.2MB | 20,762 | 실제 QR 스캔 결과 |
| `public.inventory_orphan_cleanup_log` | 약 7.7MB | 29,845 | 고아 재고 점검 dry-run 로그 |
| `sbz.remote_payments` | 약 6.7MB | 13,052 | public.payment_records 미러, stale |
| `public.payment_records` | 약 6.5MB | 20,964 | 유비플러스 결제 원본 |
| `public.safety_stock_daily_snapshot` | 약 6.0MB | 8,001 | 안전재고 일일 스냅샷 |
| `public.purchase_tracking_snapshot` | 약 4.9MB | 11,896 | 발주 트래킹 계산 결과 |
| `public.fallback_payloads` | 약 4.3MB | 476 | PC fallback CSV 원문 임시 저장 |
| `sbz.sales + sbz.sale_items` | 약 8.2MB 합계 | 57,581 합계 | inventory 판매 미러, stale |

### 현재 실제로 살아 있는 연결

| 연결 | 상태 | 최근 증거 | 해석 |
|---|---|---|---|
| 유비플러스 원천 적재 | 정상 | `raw_inventory` 12/10 00:00, `sales_records` 12/10 07:00, `payment_records` 12/10 09:00, `purchase_records` 12/09 22:50 갱신 | 외부 CSV → inventory-sync 적재선은 동작 중 |
| 지점 QR/스캔 사용 | 정상 | `scan_log`, `scan_view_log` 최신 12/10 00:04 | 실제 사용자 트래픽 있음 |
| smallbiz 동기화 엔진 | 사실상 정지 | `sbz.sync_log` 마지막 11/27, `remote_payments` 11/26, `sbz.sales` 11/25 | 미러 데이터는 최신 아님 |
| fallback 임시 저장 | 주의 | 미소비 11건, 최신 12/10 09:01 | `fallback_payloads`에 미소비 결제 CSV가 남아 있음 |
| 발주 메일 파서 | 미확인/미사용 | `parsed_order_mails` 0행, `purchase_history` 최신 12/08 | 새 파서의 실제 적재 실적 없음 |

참고: DB 컬럼마다 UTC/KST 혼용이 있어 절대 시각보다 “최근 갱신 여부”를 보는 것이 안전하다.

---

## 2. 한눈에 보는 아키텍처

```text
유비플러스/POS
  ├─ 재고 CSV ─┐
  ├─ 판매 CSV ─┤
  ├─ 결제 CSV ─┤  본사 PC export 스크립트
  ├─ 구매 CSV ─┤  (C:/Users/PETDOC/ubiplus/*_export.py)
  ├─ 상품마스터 ┤       ↓
  └─ 거래처마스터┘  S3 정상 경로 또는 PC fallback
                        ↓
                inventory-sync 크론 (/api/cron/*)
                        ↓
                Supabase public 테이블
                 ↙               ↘
       지점/본사 inventory UI      smallbiz-app
       (QR, 재고, 마감, 발주)      (PoPose, 예산, 정산, 유니폼)
                                           ↓
                                      sbz 테이블
```

중요한 점:

1. smallbiz는 읽기만 하는 앱이 아니다.
   - `/popose` 화면은 `public.safety_stock`, `public.product_master`, `public.purchase_order_monthly_exception` 등을 직접 읽고 쓴다.
   - sync engine은 sbz에 미러/발주/판매/재고 원장을 만든다.
2. `sbz.remote_*`와 `sbz.sales`는 미러이며 현재 최신이 아니다. 최신 원본은 public이다.
3. `raw_inventory` 적재는 단순 복사가 아니다. 후처리로 `inventory`, `items`, `adjustment_log`, `hq_bonus_log`, orphan cleanup까지 연쇄 실행된다.

---

## 3. 외부 자동 적재원 상세

### 3.1 유비플러스 재고 현황 → raw/inventory 계열

- 원천: 유비플러스 POS/DB의 현재 재고
- PC 스크립트: `C:\Users\PETDOC\ubiplus\stock_export.py`
- 정상 경로: S3에 CSV 업로드 → inventory-sync 크론이 읽음
- fallback 경로: S3 문제 시 PC가 `/api/cron/fallback-ingest`로 POST
- 크론: `sync-raw-inventory`
- 주요 코드:
  - `inventory-sync/main.py` `cron_sync_raw_inventory` around line 32988
  - `_fetch_and_process_s3_csv` around line 25753
- 저장 테이블:
  - `raw_inventory`: 유비플러스 기준 현재고 최신 스냅샷. 지점 단위 DELETE+INSERT로 자주 교체
  - `raw_inventory_history`: 변화가 있을 때 이력
  - `items`: 품목 존재 목록 보강
  - `inventory`: QR/앱 기준 재고. 소모품이나 HQ 보정 로직에 따라 갱신
  - `adjustment_log`: HQ 보정/자동 조정 감사 로그
  - `hq_bonus_log`: HQ 목표 보정 상태
- 읽는 곳:
  - inventory 재고/RAW 지점 화면
  - 발주 후보 계산
  - smallbiz `/popose`
  - QR-유비플러스 비교/재고 마감

주의: `_cleanup_orphan_inventory`가 raw 적재 후처리로 실행되며 `inventory_orphan_cleanup_log`를 만든다.

### 3.2 유비플러스 판매 내역 → sales_records

- 원천: 유비플러스 판매 내역
- PC 스크립트: `sale_export.py`
- 크론: `sync-sales-records`
- 주요 코드: `_sync_sales_records` around line 27098
- 저장 테이블:
  - `sales_records`: 날짜 단위 DELETE+INSERT로 교체되는 판매 원본
  - `sales_excluded_summary`: 품번이 없어 제외된 판매 행의 날짜/품명별 요약
  - `sales_item_alias`: 품번 없는 판매명을 상품에 연결하는 별칭
- 읽는 곳:
  - 판매 분석
  - 안전재고/발주 계산
  - smallbiz `sbz.sales` 미러
  - smallbiz `/budget` 회전율/실적 계산

### 3.3 유비플러스 결제 내역 → payment_records

- 원천: 카드/현금 결제 승인 내역
- PC 스크립트: `payment_export.py`
- 크론:
  - `sync-payment-records`: 21/22/24시 슬롯
  - `sync-payment-latest`: 최근 7일 최신본 `L` 슬롯
- 주요 코드:
  - `_sync_payment_records` around line 27599
  - `_take_stock_snapshot` around line 27936
- 저장 테이블:
  - `payment_records`: 결제 원본
  - `payment_sync_log`: 슬롯별 적재 실행 결과
- 읽는 곳:
  - `/closing` 마감 검증
  - 결제 상태/결제내역 화면
  - smallbiz `remote_payments` 미러
- 파생 효과:
  - 결제 슬롯 처리 후 `_take_stock_snapshot`이 `stock_daily_snapshot`에 QR/유비플러스 재고를 복사한다.

### 3.4 유비플러스 구매/입고 내역 → purchase_records

- 원천: 유비플러스 구매/입고 내역
- PC 스크립트: `purchase_export.py`
- 크론: `sync-purchase-records`
- 주요 코드: `_fetch_and_process_purchase_records_csv` around line 33320
- 저장 테이블:
  - `purchase_records`: 접수/승인/입고/반려 상태의 구매 실적
  - `purchase_link`: `purchase_history`(우리가 보낸 발주)와 `purchase_records`(유비플러스 실적) 연결
- 읽는 곳:
  - 발주 추적/검증 화면
  - smallbiz 구매 발주 미러(`PR-`)
  - smallbiz `/budget` 매입 집계

### 3.5 상품/거래처 마스터

- 상품:
  - PC 스크립트: `product_master_export.py`
  - 크론/엔드포인트: `sync-product-master`, `upload-product-master`
  - 저장: `product_master`
  - 용도: 발주 계산, PoPose 상품 설정, smallbiz `products` 동기화
- 거래처:
  - PC 스크립트: `vendor_export.py`
  - 엔드포인트: `upload-vendor-master`
  - 저장: `vendor_master`
  - 용도: 거래처 관리, 발주/구매 매칭, smallbiz `vendors` 동기화

### 3.6 발주 메일 파싱

- 크론: `parse-order-mails` (`main.py` around line 856)
- 소스: Gmail 보낸편지함의 발주 메일
- 저장:
  - `parsed_order_mails`: 메일 단위 처리 상태
  - `purchase_history`: 발주 라인
- 현재 `parsed_order_mails`는 0행이다. 실제 운영 사용 여부를 먼저 확인해야 한다.

### 3.7 fallback_payloads

- 목적: S3 정상 경로가 실패할 때 PC가 대신 올린 CSV를 임시 보관
- 입력 엔드포인트: `POST /api/cron/fallback-ingest` around line 33504
- 저장/소비 함수:
  - `_fallback_put` around line 25686
  - `_fallback_take` around line 25701
  - `_fallback_discard` nearby
- 대상 job:
  - `sync-raw-inventory`
  - `sync-purchase-records`
  - `sync-sales-records`
  - `sync-payment-records`
- 현재 문제:
  - 미소비 11건이 남아 있음
  - 소비된 페이로드도 원문이 계속 보관됨
  - 보관기간 없음

미소비 확인 SQL:

```sql
SELECT job, target_key, created_at, octet_length(payload) AS bytes
FROM fallback_payloads
WHERE consumed_at IS NULL
ORDER BY created_at DESC;
```

---

## 4. inventory-sync 사용자 입력/시스템 생성 데이터

### QR/재고

- `/scan`, `/adjust` 사용자 행동:
  - `scan_log`: 실제 스캔 결과
  - `scan_pending_confirm`: 중복 스캔 확인 대기
  - `inventory`: QR 기준 현재고
  - `adjustment_log`: 수량 조정 감사
- 진단 로그:
  - `scan_view_log`: `/scan` 화면 접속 로그, headers_json 포함
  - `scan_probe_log`: 브라우저/카메라 진단 payload
- 초기 등록:
  - `qr_init_log`: QR 초기 업로드 이력

주요 코드:

- `scan_probe` around line 12038
- `_scan_log_view` around line 11510
- `_do_scan_and_log` around line 11812
- `adjust_post` around line 12364

### 재고 마감/스냅샷/실사

- `stock_closing_saves`, `stock_closing_lines`: 지점이 입력한 재고 마감 값
- `stock_daily_snapshot`: 사람이 입력한 값이 아니라 시스템이 QR/유비플러스 재고를 복사한 비교용 스냅샷
- `daily_stocktake_*`: 지점 일일 실사
- `stocktake_*`: 본사 주도 정기 실사/품목 선정/결과

### 영업 마감/영수증

- `/closing` 입력:
  - `closing_saves`, `closing_memos`, `closing_issues`
  - `closing_cash`, `closing_cash_lines`
  - `receipt_entries`, `receipt_entry_lines`, `receipt_images`
- `payment_records`를 읽어 실제 결제와 비교한다.

### 안전재고/발주 설정

- `safety_stock`: 현재 안전재고/발주 기준값
- `safety_stock_change_log`: 비교 적용 시 변경 이력
- `safety_stock_dormant`: 숨김/휴면 처리된 안전재고 후보
- `safety_stock_daily_snapshot`: 안전재고 하루 단위 스냅샷
- `product_lead_time`, `order_cycle_vendor_rule`, `purchase_order_monthly_exception`, `purchase_order_branch_exception`, `product_branch_order_exclusion`, `eod_alert_exclusion`: 발주 계산 예외/설정

주요 코드:

- `_capture_safety_stock_snapshot` around line 22316
- `safety_stock_compare_apply` around line 36234

### 발주 추적

- `purchase_tracking_snapshot`: 판매/구매/재고/안전재고를 읽어 계산한 발주 추천 스냅샷
- 주요 코드: `_compute_purchase_tracking_snapshot` around line 33119

### 명세서

- `statement_uploads`: 업로드 파일 메타
- `statement_rows`: 파일 내부 행
- `statement_item_map`: 품목 별칭 매핑

### 고아 재고 정리

- 주요 코드: `_cleanup_orphan_inventory` around line 25571
- 목적: 마스터/품목과 연결되지 않는 재고 행 정리
- 현재 문제:
  - dry-run인데도 행 단위 로그를 `inventory_orphan_cleanup_log`에 기록
  - 보관기간 없음
  - 최근 하루 2,100~2,400행 수준으로 증가했던 이력 있음

### 커뮤니케이션/인증/운영

- 공지/설문/QnA/평가: `notice*`, `survey*`, `qna_*`, `vendor_evaluation*`, `eval_criteria*`
- Teams/푸시: `teams_*`, `push_*`, `notification_events`, `eod_alert_log`
- 인증/권한/설정: `accounts`, `sessions`, `login_history`, `system_settings`, `menu_permission`, `permission_template*`, `page_presence`
- 크론 실패: `cron_failure_log` (`report_cron_failure` around line 36988)

---

## 5. smallbiz-app 적재원과 public 연결

### smallbiz 자체 업무 데이터

- 상품/거래처:
  - `/products`, `/vendors`
  - `products`, `vendors`, `vendor_products`, `custom_field_defs`, `vendor_price_history`
- 발주/입고/재고:
  - `/orders`, `/receipts`, `/stock`, `/stocktake`
  - `purchase_orders`, `purchase_order_items`, `receipts`, `receipt_items`, `inventory_ledger`, `stocktakes`, `stocktake_items`
- 판매/정산/마감:
  - `/sales`, `/settle`
  - `sales`, `sale_items`, `settlements`, `settlement_payments`, `daily_closes`, `daily_close_events`, `attachments`

### PoPose 화면은 public을 직접 다룬다

`smallbiz-app/views/popose.py`:

- `popose_home` around line 102
- `popose_safety_save` around line 492
- `popose_products_save` around line 1067

특징:

- smallbiz 메뉴지만 실제 데이터 상당수는 `public.product_master`, `public.safety_stock`, `public.raw_inventory`, `public.sales_records`, `public.purchase_records`를 직접 읽는다.
- 저장 시에도 sbz가 아니라 public 테이블을 직접 바꾼다:
  - `safety_stock`
  - `product_master`
  - `purchase_order_monthly_exception`
  - `safety_stock_change_log`
- 메일 발송 기록만 `sbz.mail_log`에 남는 경우가 있다.

### 거래처 포털/명세서/재고

- 거래처 포털/재고:
  - `vendor_portal_links`
  - `vendor_stock_ledger`
  - `vendor_stock_requests`
  - `vendor_weekly_targets`
  - `vendor_report_log`
- 명세서 워크플로:
  - `vendor_biz_profiles`
  - `vendor_statements`
  - `vendor_corrections`
  - `vendor_statement_requests`
  - `vendor_stmt_shares`

`vendor_stock_ledger`는 유비플러스 물리재고가 아니라 smallbiz 내부의 거래처 관리용 재고 원장이다.

### 유니폼

- 수기 관리:
  - `uniform_items`, `uniform_staff`, `uniform_issues`, `uniform_ledger`
- 엑셀 이관:
  - `uniform_catalog`, `uniform_size_options`, `uniform_rules`, `uniform_process_notes`, `uniform_orders`, `uniform_order_lines`, `uniform_imports`
- 적용 코드: `smallbiz-app/uniform_excel.py` `apply_import` around line 468

### 예산/지점 현황

- 저장: `branch_budget`, `branch_target`, `branch_share`
- 읽는 원천:
  - `public.sales_records`
  - `public.purchase_records`
  - `public.accounts`
  - `public.product_master`
- 코드:
  - `smallbiz-app/views/budget.py` `budget_home` around line 332
  - `budget_plan_save` around line 486

즉 예산 실적은 sbz에 복사하지 않고 public 원본을 직접 읽어 계산한다.

---

## 6. inventory ↔ smallbiz 동기화 엔진

설계 문서: `smallbiz-app/docs/SYNC_DESIGN.md`  
구현: `smallbiz-app/sync/engine.py`

주요 함수:

| 함수 | 라인 근처 | 역할 |
|---|---:|---|
| `sync_vendors` | 76 | product_master.supplier/vendor_master → sbz.vendors |
| `sync_products` | 289 | product_master ↔ sbz.products |
| `sync_stock` | 492 | raw_inventory 합산 ↔ sbz.inventory_ledger |
| `sync_purchase_orders` | 590 | purchase_history ↔ sbz.purchase_orders |
| `sync_purchase_exec` | 898 | purchase_records → sbz.purchase_orders(PR-) |
| `sync_sales` | 1086 | sales_records → sbz.sales/sale_items(RS-) |
| `sync_statements` | 1171 | statement_uploads/rows → remote_statement_* |
| `sync_payments` | 1204 | payment_records → remote_payments |
| `run_sync` | 1251 | 전체 실행 엔트리 |

접속/쓰기 게이트:

- `sync/links.py` `remote_conn` around line 80
- `sync/links.py` `remote_write_ok` around line 126

동기화 메타 테이블:

- `sync_state`: 엔티티별 마지막 확인 버전/수량 커서
- `sync_log`: 동기화 실행 로그
- `sync_conflicts`: 양방향 충돌 기록
- `sync_item_map`: item_code ↔ products.id
- `sync_vendor_map`: supplier ↔ vendors.id
- `remote_order_seen`: 원격 purchase_history/purchase_records가 사라졌는지 추적

현재 상태:

- `sync_log` 마지막: 2026-11-27
- `remote_payments` 마지막 synced_at: 2026-11-26
- `sbz.sales` 마지막 sold_at: 2026-11-25
- 따라서 현재 운영 질문에는 sbz 미러보다 public 원본을 우선 사용해야 한다.

---

## 7. 테이블 이름 해석 사전 (요약)

### public 핵심

| 영역 | 테이블 | 쉬운 의미 |
|---|---|---|
| 상품/거래처 | `items`, `product_master`, `vendor_master` | 품목 존재 목록, 발주용 상품 설정, 거래처 마스터 |
| 현재 재고 | `raw_inventory`, `inventory` | raw=유비플러스 현재고, inventory=QR/앱 기준 현재고 |
| 재고 이력 | `raw_inventory_history`, `adjustment_log`, `hq_bonus_log` | 유비플러스 재고 변화, 조정 감사, HQ 보정 상태 |
| 안전재고/발주 설정 | `safety_stock*`, `product_lead_time`, `order_cycle_vendor_rule`, `purchase_order_*exception*`, `eod_alert_exclusion` | 안전재고와 발주 계산 조건 |
| 발주/구매 | `purchase_history`, `purchase_records`, `purchase_link`, `purchase_tracking_snapshot`, `parsed_order_mails` | 보낸 발주, 구매 실적, 연결, 추천 계산, 메일 파싱 |
| 판매/결제 | `sales_records`, `sales_item_alias`, `sales_excluded_summary`, `payment_records`, `payment_sync_log` | POS 판매/결제 원본과 적재 로그 |
| 스냅샷 | `stock_daily_snapshot`, `safety_stock_daily_snapshot` | 매일 시스템이 복사하는 비교용 기록 |
| QR | `scan_log`, `scan_pending_confirm`, `scan_view_log`, `scan_probe_log`, `qr_init_log` | 스캔 결과/중복 확인/화면 접속/브라우저 진단/초기 등록 |
| 마감/실사 | `stock_closing_*`, `daily_stocktake_*`, `stocktake_*` | 지점 마감 입력, 일일 실사, 정기 실사 |
| 영업 마감 | `closing_*`, `receipt_*` | 마감 입력, 시재, 영수증 그룹/사진 메타 |
| 명세서 | `statement_uploads`, `statement_rows`, `statement_item_map` | 업로드 파일/행/품목 별칭 |
| 커뮤니케이션 | `notice*`, `survey*`, `qna_*`, `vendor_evaluation*`, `eval_criteria*` | 공지/설문/QnA/거래처 평가 |
| 알림/운영 | `teams_*`, `push_*`, `notification_events`, `eod_alert_log`, `accounts`, `sessions`, `system_settings`, `menu_permission`, `cron_failure_log` | 알림, 인증, 권한, 설정, 크론 실패 |
| 임시/백업 | `fallback_payloads`, `inventory_orphan_cleanup_log`, `bak_*`, `*_backup_*` | fallback CSV, 고아 재고 로그, 과거 수동 백업 |

### sbz 핵심

| 영역 | 테이블 | 쉬운 의미 |
|---|---|---|
| 계정/설정 | `users`, `roles`, `sessions`, `settings`, `branches`, `audit_log` | smallbiz 로그인/권한/지점/설정 |
| 상품/거래처 | `products`, `vendors`, `vendor_products`, `vendor_price_history` | smallbiz 상품/거래처 마스터 |
| 발주/입고/재고 | `purchase_orders`, `purchase_order_items`, `receipts`, `receipt_items`, `inventory_ledger`, `stocktakes*` | 발주/입고/재고 원장/실사 |
| 판매/정산 | `sales`, `sale_items`, `settlements`, `settlement_payments`, `daily_closes*` | 판매, 정산, 일마감 |
| 원격 미러 | `remote_payments`, `remote_statement_uploads`, `remote_statement_rows` | public 결제/명세서 복사본 |
| 동기화 메타 | `sync_state`, `sync_log`, `sync_conflicts`, `sync_item_map`, `sync_vendor_map`, `remote_order_seen` | 동기화 커서/로그/매핑/삭제 감지 |
| 거래처 포털 | `vendor_portal_links`, `vendor_stock_ledger`, `vendor_stock_requests`, `vendor_weekly_targets`, `vendor_report_log` | 거래처 링크/재고/요청/메일 |
| 명세서 워크플로 | `vendor_biz_profiles`, `vendor_statements`, `vendor_corrections`, `vendor_statement_requests`, `vendor_stmt_shares` | 거래처 제출/승인/정정/공유 |
| 유니폼 | `uniform_*` | 유니폼 품목/직원/지급/재고/엑셀 이관 |
| 예산 | `branch_budget`, `branch_target`, `branch_share` | 지점별 예산/목표/공유 토큰 |
| 데이터 관리 | `import_jobs`, `import_mappings`, `undo_actions`, `mail_log`, `notifications`, `inquiries` | 가져오기/실행취소/메일/알림/문의 |

---

## 8. 비어 있거나 미사용으로 보이는 테이블

| 테이블 | 상태 | 해석 |
|---|---|---|
| `public.scan_requests`, `scan_request_log` | 0행 | 스캔 요청 기능 흔적은 있으나 현재 미사용으로 보임 |
| `public.scan_log_delete_history` | 0행 | 삭제 이력용이나 실제 기록 없음 |
| `public.parsed_order_mails` | 0행 | 메일 파서 적재 실적 없음. 사용 여부 확인 필요 |
| `public.closing_edit_requests` | 0행 | 마감 수정 요청 기능용이나 데이터 없음 |
| `public.purchase_order_branch_exception`, `product_branch_order_exclusion` | 0행 | 발주 예외 설정이 비어 있음 |
| `public.vendor_evaluation` | 0행 | 구형/레거시. 현재는 `vendor_evaluation_v2` 사용 |
| `sbz.product_lots`, `stocktakes`, `stocktake_items`, `settlement_payments`, `import_mappings`, `sync_conflicts` | 0행 또는 거의 없음 | 기능은 있지만 실사용 데이터가 없거나 거의 없음 |

---

## 9. 용량/보관정책 관점에서 우선순위가 높은 문제

이전 보고서(`db-storage-growth-report.canvas.tsx`)에서 정리된 내용과 동일하다.

### P0

1. `inventory_orphan_cleanup_log`
   - 보관기간 없음
   - dry-run인데도 행 단위 로그 적재
   - 최근 증가 속도 기준 월 17~19MB, 연 200MB 이상 가능
   - 권장: mode=off 또는 실행당 요약 1행만 기록 + 30일 보관

2. `fallback_payloads`
   - 보관기간 없음
   - 소비된 CSV 원문도 계속 보관
   - 현재 미소비 11건 존재
   - 권장: consumed 후 즉시 삭제 또는 3~7일 보관

### P1

3. `safety_stock_daily_snapshot`
   - 60일 보관, 현재 6MB지만 상한 약 42MB 예상
   - UI는 최근 14일 중심이라 14~21일 검토

4. `scan_view_log` / `scan_probe_log`
   - 합계 약 38MB
   - headers_json/payload를 통째로 저장
   - 30일 보관이라 상한은 있지만 비쌈
   - 필요한 필드만 저장하거나 7일 보관 검토

5. 인덱스
   - `idx_scan_view_log_rid`: 중복 후보, 약 1MB
   - `idx_stock_snapshot_branch_item`: 약 17MB, 사용량 낮음. 삭제 전 실제 쿼리 확인 필요

### P2

6. `raw_inventory_history` 90일 → 30~45일 검토
7. `payment_records` 슬롯 중복 저장 방식 검토
8. `sbz.remote_payments`, `remote_statement_*` 미러 제거 또는 public 직접 읽기 전환
9. `sbz.sales/sale_items` 장기 보관 정책 결정

PostgreSQL 주의: DELETE는 디스크를 즉시 반환하지 않는다. 공간 재사용만 한다. 실제 회수는 인덱스 삭제, REINDEX, pg_repack, VACUUM FULL이 필요하다.

---

## 10. 유용한 검증 SQL

### 전체 테이블 크기/행 수

```sql
SELECT schemaname, relname, n_live_tup AS rows_est,
       round(pg_total_relation_size(format('%I.%I', schemaname, relname)::regclass)/1048576.0, 2) AS mb
FROM pg_stat_user_tables
WHERE schemaname IN ('public','sbz')
ORDER BY schemaname, pg_total_relation_size(format('%I.%I', schemaname, relname)::regclass) DESC;
```

### 최신 적재 상태

```sql
SELECT MAX(uploaded_at) FROM public.raw_inventory;
SELECT MAX(created_at) FROM public.sales_records;
SELECT MAX(created_at) FROM public.payment_records;
SELECT MAX(created_at) FROM public.purchase_records;
SELECT MAX(run_at) FROM sbz.sync_log;
SELECT MAX(synced_at) FROM sbz.remote_payments;
SELECT MAX(sold_at) FROM sbz.sales;
```

### 크론 on/off 설정

```sql
SELECT key, value
FROM system_settings
WHERE key LIKE 'cron_enabled:%'
   OR key IN ('product_master_synced_at','vendor_master_synced_at','mail_parse_activated_at')
ORDER BY key;
```

2026-12-10 조회 결과:

- `cron_enabled:check-qr-raw-mismatch=off`
- `cron_enabled:sync-raw-inventory=on`
- `product_master_synced_at=2026-12-09T01:10:59.447464`
- `vendor_master_synced_at=2026-12-09T01:30:02.713404`

---

## 11. 다음 에이전트에게 권장하는 시작 순서

사용자가 명확히 무엇을 원하는지 먼저 확인한다. 아래는 기술적으로 안전한 순서일 뿐, 사용자 승인 없이 운영 변경을 하지 않는다.

1. `fallback_payloads` 미소비 11건의 이유를 읽기 전용으로 분석
   - 왜 consume/discard되지 않았는지
   - `job=sync-payment-records`, `target_key=YYYYMMDD:L` 형태가 최신본 크론과 어떻게 매칭되는지 확인
2. `inventory_orphan_cleanup_log`의 현재 모드/실행 경로 확인
   - `_cleanup_orphan_inventory` 상수: mode, grace days, log limit
   - raw 업로드 후 자동 실행 여부 확인
3. 변경을 승인받으면 가장 낮은 위험부터 코드 수정
   - fallback consumed 정리
   - orphan log 요약/상한
   - cleanup 성공 로그 추가
4. 배포는 inventory-sync 규칙상 push 자체가 배포이므로, 사용자에게 배포 의사를 반드시 확인

---

## 12. 사용자에게 설명할 때 주의할 표현

사용자는 테이블 이름만으로 의미를 알기 어렵다고 했다. 설명할 때는 테이블명을 앞세우지 말고 아래처럼 풀어서 말한다.

- `raw_inventory`: “유비플러스가 말하는 현재고”
- `inventory`: “QR/앱이 말하는 현재고”
- `purchase_history`: “우리가 보낸 발주”
- `purchase_records`: “유비플러스에 실제 접수/입고된 구매 실적”
- `sales_records`: “POS 판매 원본”
- `sbz.sales`: “smallbiz 쪽 판매 복사본(현재 오래됨)”
- `stock_daily_snapshot`: “매일 같은 시점에 재고를 복사해 둔 비교용 사진”
- `scan_view_log`: “스캔 결과가 아니라 스캔 화면을 열 때 남는 접속 로그”
- `scan_probe_log`: “카메라/브라우저 문제를 잡기 위한 진단 로그”
- `fallback_payloads`: “S3가 안 될 때 PC가 대신 올린 CSV를 잠시 두는 대기실”

---

## 13. 작업 중 발견한 비정상/확인 필요 사항

1. smallbiz 미러 동기화가 멈춰 있음
   - `sync_log` 11/27 이후 없음
   - 다만 `sync_state` max는 12/01이라 수동/다른 경로 갱신 가능성도 있음
2. fallback 미소비 11건 존재
3. 발주 메일 파서 테이블은 0행
4. `check-qr-raw-mismatch` 크론은 명시적으로 off
5. inventory-sync 작업트리에는 원래 있던 untracked 파일들이 있음 (`NUL`, `_ph_analysis.txt`, `_sample_order_body.txt`, `_verify_out_vlogs.txt`). 이 인계 작업과 무관하니 삭제하지 말 것.

---

끝.


## 2026-12-10 운영 반영 메모 — rolling 판매 수집과 365일/월별 롤업

- 판매 원본은 로컬 PC 유비플러스 직접 추출이 주본이다. PC는 `sale_export.py --rolling --post`로 어제를 종료일로 하는 최근 14일을 `target=rolling14:YYYYMMDD`에 업로드한다.
- 서버 `/api/cron/sync-sales-latest`는 같은 종료일의 신선한 PC 페이로드(30시간 이내)를 우선 소비해 14일 전체를 날짜별로 교체한다. PC가 끊기면 기존 일별 S3 파일을 백업으로 읽되, 파일이 없는 날짜는 기존 DB를 지우지 않는다.
- 로컬 판매 exporter는 외부 S3와 같은 환불 표현을 만들어야 한다: 원판매 양수 + 환불전표 시각 음수 + 재등록 양수. `Tb_SaleDetail.refund`를 단순 제외하면 취소/재등록 분석이 깨진다.
- 원본 `sales_records`/`purchase_records`는 365일 보관으로 제한하고, 월별 실적은 `monthly_sales_actual`, `monthly_purchase_actual`, `monthly_branch_case_actual`에 영구 보관한다. 재계산은 `/api/cron/rollup-monthly-actuals`이 담당하고 `rollup_dirty_month`로 수정 월을 추적한다.
- 구매 롤업은 `status='입고'`만 인정하고, 2026-12-04 재동기화 사고 형태인 동일 분·동일 품목·동일 수량·동일 금액 중복은 1건만 계산한다.
- `purchase_history`와 `purchase_records`는 둘 다 유지한다. 다만 downstream smallbiz 발주는 `purchase_link`에 연결된 record를 다시 PR- 발주로 만들지 않는다. 링크가 없는 과거 건에만 지점/상품/수량/날짜 휴리스틱을 fallback으로 사용한다.

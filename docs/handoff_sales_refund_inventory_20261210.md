# 판매내역·환불/취소 관리 인계 문서 (inventory-sync)

작성일: 2026-12-10  
대상: inventory-sync에서 판매내역, 환불/취소, rolling 수집, 월별 롤업을 이어서 작업할 에이전트

---

## 1. 현재 결론

판매내역과 환불/취소의 **정본 관리 주체는 inventory-sync**로 한다.

- inventory-sync: 유비플러스 판매 원본 수집, 환불/취소 포함 원본 저장, 14일 rolling 재적재, 365일 원본 보관, 월별 영구 롤업 생성
- smallbiz-app: 예산/대시보드 소비자. 월별 롤업을 우선 읽고, 아직 롤업되지 않은 월만 원본 fallback으로 읽음
- ubiplus 로컬 PC: 유비플러스 MSSQL에서 직접 판매내역을 추출해 inventory-sync로 업로드하는 producer

즉 smallbiz에서 판매/환불 의미를 재해석하기보다, inventory-sync가 정리한 원본/롤업을 smallbiz가 소비하는 구조로 가는 것이 맞다.

---

## 2. 현재 코드/커밋 상태

배포와 push는 아직 하지 않았다. 로컬 커밋만 있다.

### inventory-sync

```text
f605a9e Implement rolling sales ingestion and monthly rollups
```

주요 파일:

- `main.py`
- `rollup_actuals.py`
- `docs/handoff_db_ingestion_storage_20261210.md`
- 이 문서

주요 위치(2026-12-10 기준):

- `SALES_ROLLING_DAYS = 14`: `main.py` 27539행 근처
- `_apply_sales_rows`: `main.py` 27732행 근처
- `_cleanup_sales_retention`: `main.py` 27842행 근처
- `_sync_sales_latest`: `main.py` 27902행 근처
- `/api/cron/sync-sales-latest`: `main.py` 33924행 근처
- `/api/cron/rollup-monthly-actuals`: `main.py` 33941행 근처
- `mark_sales_rollup_dirty`: `rollup_actuals.py` 105행 근처
- `recompute_month`: `rollup_actuals.py` 134행 근처
- `rollup_months`: `rollup_actuals.py` 215행 근처

### smallbiz-app

```text
44edb29 Use purchase links and monthly actual rollups
```

주요 파일:

- `sync/engine.py`
- `views/budget_data.py`

### ubiplus 로컬 PC 폴더

git repo가 아니므로 커밋은 없다.

수정 파일:

- `C:\Users\PETDOC\ubiplus\sale_export.py`
- `C:\Users\PETDOC\ubiplus\fallback_watchdog.py`
- `C:\Users\PETDOC\ubiplus\run_sale_export.bat`
- `C:\Users\PETDOC\ubiplus\UPLUS_PULL_GUIDE.md`

주요 위치:

- `sale_export.py`의 `SQL_POSITIVE`: 37행 근처
- `sale_export.py`의 `SQL_REFUND_NEGATIVE`: 54행 근처
- `sale_export.py`의 `export_range`: 72행 근처
- `fallback_watchdog.py`의 `sales_rolling` 처리: 177행 근처

---

## 3. 전체 데이터 흐름

```text
유비플러스 로컬 MSSQL
  ↓ sale_export.py --rolling --post
최근 14일 rolling CSV
  ↓ POST /api/cron/fallback-ingest?job=sync-sales-records&target=rolling14:YYYYMMDD
inventory-sync fallback_payloads
  ↓ /api/cron/sync-sales-latest
sales_records 날짜별 DELETE+INSERT 교체
  ↓ dirty month 표시
/api/cron/rollup-monthly-actuals
  ↓
monthly_sales_actual / monthly_branch_case_actual 영구 롤업
  ↓
smallbiz-app 예산/대시보드
```

백업 경로:

```text
로컬 PC가 끊기거나 rolling 페이로드가 오래됨
  ↓
/api/cron/sync-sales-latest가 기존 일별 S3 판매 CSV를 백업으로 읽음
  ↓
파일이 존재하는 날짜만 교체
```

중요: 백업 모드에서 파일이 없는 날짜는 기존 DB를 지우지 않는다. 파일 누락을 “판매 0건”으로 오인해 데이터를 지우면 안 된다.

---

## 4. 환불/취소 의미론 — 가장 중요

유비플러스 DB에서는 판매 수량이 음수로 저장되지 않는다. 환불도 상세 수량은 양수다.

실제 확인된 구조:

1. 원판매 `Tb_Sale` + `Tb_SaleDetail` 생성
2. 취소/환불 시 원판매 상세에는 `detail_refund=1`, 판매 헤더에는 `sale_refund=1`이 붙을 수 있음
3. 환불전표 헤더는 별도 `Tb_Sale` row로 생성되고 `refund_idx`가 원판매 `idx`를 가리킴
4. 환불전표 자체에는 보통 상세 row가 없음
5. 오등록 수정은 보통 `원판매 → 환불전표 → 재등록 판매` 순서로 발생

따라서 외부 S3 CSV와 동일한 의미를 만들려면 로컬 exporter가 다음 세 가지를 만들어야 한다.

```text
원판매 상세: 양수
환불전표 시각: 원판매 상세를 음수로 합성
재등록 판매: 양수
```

예시:

```text
16:57 원판매 +1
17:01 환불전표 -1
17:02 재등록 +1
```

이 경우 판매 3건이 아니라 최종 1건으로 해석해야 한다. 다만 현재 rollup의 `corrected_case_count`는 아직 구현되지 않았고 `NULL`이다. 현재 `case_count_proxy`는 기존 방식인 `날짜+고객명 distinct count`다.

### 절대 하면 안 되는 것

기존 로컬 exporter처럼 다음 조건으로 환불된 원판매를 단순 제외하면 안 된다.

```sql
ISNULL(d.refund, 0) = 0
```

이렇게 하면 외부 S3와 의미가 달라지고, 오등록/취소/재등록 분석과 순수량 계산이 깨진다.

### 아직 검증이 필요한 부분

완전취소 케이스는 검증됐다. 부분취소가 존재하는지, 부분취소도 같은 방식으로 합성하면 되는지는 추가 조사가 필요하다.

조사 포인트:

- `Tb_Sale.refund_idx`
- `Tb_Sale.origin_idx`
- `Tb_SaleDetail.refund`
- `_dec_Sale.upsql.xml`의 refund 관련 쿼리
- 부분취소 시 환불전표에 상세가 생기는지 여부

---

## 5. 검증된 실제 테스트 케이스

2026-12-09, 지점 `경기 화성1호점`, 고객 `김성주`

실제 흐름:

```text
16:57 원판매 sale_idx=291718
17:01 환불전표 sale_idx=291719, refund_idx=291718
17:02 재등록 sale_idx=291721
```

서버 외부 CSV 표현:

```text
16:57 양수
17:01 음수
17:02 양수
```

수정 후 로컬 exporter 결과:

```text
2026-12-09 export: 944 rows
음수 행: 10 rows
```

inventory `_parse_sales_csv` 검증:

```text
parsed_rows: 944
negative_rows: 10
skipped: 0
```

서버 `sales_records`의 저장 행수는 더 적을 수 있다. 그 이유는 현재 정책상 `item_code`가 없는 행을 저장하지 않기 때문이다.

관련 상수:

```python
SALES_DROP_NO_CODE = True
```

이 정책을 바꿀지는 별도 결정이 필요하다. 바꾸면 원본 행수와 제외 요약 로직이 달라진다.

---

## 6. rolling 수집 상세

### PC exporter

기본 명령:

```powershell
cd C:\Users\PETDOC\ubiplus
python -X utf8 sale_export.py --rolling --post
```

동작:

- 기본 종료일: 어제
- 기본 범위: 최근 14일
- 출력 파일: `sale_rolling_latest.csv`
- 업로드 target: `rolling14:YYYYMMDD`

일별 백필/검증:

```powershell
python -X utf8 sale_export.py --date 20261209
python -X utf8 sale_export.py --date 20261209 --post
```

`run_sale_export.bat`도 rolling 모드로 바뀌어 있다. 기존 Windows 예약작업이 이 bat를 호출하고 있었다면 예약작업 자체는 바꾸지 않아도 된다.

### 서버 수신

새 엔드포인트:

```text
GET /api/cron/sync-sales-latest
```

동작:

1. 기본 종료일은 어제
2. 최근 14일 범위 계산
3. `rolling14:<종료일>` fallback payload 확인
4. payload가 30시간 이내면 PC 로컬 데이터를 주본으로 사용
5. 14일 전체를 날짜별로 교체
6. PC payload가 없거나 오래됐으면 일별 S3 백업 사용
7. 백업 모드에서는 파일이 존재하는 날짜만 교체

상태 기록은 `system_settings`에 저장한다.

- `sales_rolling_last_success`
- `sales_rolling_last_source`
- `sales_rolling_last_window`
- `sales_rolling_last_rows`
- `sales_rolling_last_pc_success`

`/api/cron/fallback-status`는 이 값을 읽어 `sales_rolling` 상태를 반환한다. PC watchdog은 이 값을 보고 exporter를 실행한다.

### 중요한 안전 규칙

- rolling payload는 14일 전체를 대표하므로 부분 파일을 올리면 안 된다.
- exporter는 DB 조회 실패 시 업로드하면 안 된다.
- rolling 결과가 0건이면 현재는 헤더만 있는 authoritative 파일로 업로드할 수 있게 돼 있다. 이것은 정말 14일 무판매인 경우에만 옳다. DB 오류와 구분해야 하므로 향후 개선 여지가 있다.
- live end-to-end overwrite 테스트는 운영 `sales_records`를 바꾸므로 사용자 승인 없이 하지 않는다.

---

## 7. 보관/롤업 정책

현재 정책:

```text
sales_records 원본: 365일
purchase_records 원본: 365일
월별 rollup: 영구
```

롤업 테이블:

- `monthly_sales_actual`
- `monthly_purchase_actual`
- `monthly_branch_case_actual`
- `rollup_dirty_month`

롤업 엔드포인트:

```text
GET /api/cron/rollup-monthly-actuals
GET /api/cron/rollup-monthly-actuals?months=2026-08,2026-09
```

`_save_sales_rows`는 날짜 교체 후 영향 월을 `rollup_dirty_month`에 표시한다. 롤업 작업은 dirty 월과 안전장치로 현재/직전 월을 다시 계산한다.

### 백필 완료 상태

2026-12-10에 아래 범위 백필 완료:

```text
2026-08 ~ 2026-12
```

결과:

```text
2026-08: sales 192 rows / cases 10 rows / purchase 0 rows
2026-09: sales 702 rows / cases 10 rows / purchase 226 rows
2026-10: sales 704 rows / cases 11 rows / purchase 351 rows
2026-11: sales 701 rows / cases 10 rows / purchase 345 rows
2026-12: sales 530 rows / cases 11 rows / purchase 197 rows
```

판매 롤업은 월별 수량과 원본 행수가 원본과 정확히 일치했다. 구매 롤업도 수량/행수는 일치했고 금액은 부동소수점 저장 때문에 몇 원~수십 원 수준의 표시 오차가 있었다.

### 구매 롤업 규칙

- `purchase_records.status='입고'`만 실적 인정
- `접수`, `승인`은 진행 상태이지 실제 매입 실적이 아님
- 2026-12-04 재동기화 사고 형태인 동일 분/동일 품목/동일 수량/동일 금액 중복은 1건만 인정

---

## 8. smallbiz 연결 상태

smallbiz는 이제 월별 롤업을 우선 읽는다.

하지만 초기 백필 누락이나 장애에 대비해 하이브리드 방식이다.

```text
롤업이 있는 월 → rollup 사용
롤업이 없는 월 → raw sales_records / purchase_records fallback
```

검증 결과:

```text
build_year_dataset(2026, actual_year=2026) 성공
elapsed 약 5.5초
actual_months [8,9,10,11,12]
branches 10개
remote_err 없음
```

주의: smallbiz는 소비자다. 판매/환불 의미를 smallbiz에서 새로 정의하지 말고 inventory-sync 원본/롤업 기준을 따른다.

---

## 9. purchase_history / purchase_records 관계

두 테이블은 둘 다 유지한다.

- `purchase_history`: 발주 요청/메일 발송 이력
- `purchase_records`: 유비플러스 실제 구매/입고 원본

문제는 smallbiz가 둘을 각각 발주로 만들어 중복이 생길 수 있다는 점이다. 현재는 smallbiz가 inventory-sync의 `purchase_link`를 최우선 중복 제거 기준으로 사용한다.

```text
purchase_link에 연결된 purchase_records
→ purchase_history 기반 발주로 이미 처리된 것으로 간주
→ PR- 발주를 다시 만들지 않음
```

링크가 없는 과거 건만 기존 지점/상품/수량/날짜 휴리스틱으로 보조 판정한다.

---

## 10. 크론/스케줄러 상태

코드와 크론 관리 목록은 업데이트됐지만, inventory-sync는 아직 배포되지 않았다.

배포 후 외부 스케줄러(cron-job.org)에서 다음 엔드포인트를 호출해야 한다.

권장:

```text
매일 1회:
/api/cron/sync-sales-latest

매일 1회:
/api/cron/rollup-monthly-actuals
```

기존 `/api/cron/sync-sales-records`는 일별 백업/수동 재적재용으로 남긴다.

inventory-sync는 GitHub 연동 시 `main` push가 Vercel 배포를 유발할 수 있다. 사용자가 명시적으로 배포를 승인하지 않으면 push/deploy하지 않는다.

---

## 11. 다음 에이전트가 우선 해야 할 일

### 배포 전 필수 확인

1. `python -m py_compile main.py rollup_actuals.py`
2. 외부 cron-job.org에서 새 엔드포인트 스케줄 등록 계획 확인
3. PC 예약작업이 `run_sale_export.bat`를 호출하는지 확인
4. 사용자 승인 없이 운영 `sales_records` overwrite 테스트를 하지 않기

### 배포 직후 확인

1. PC에서 dry-run 또는 실제 rolling export 실행
2. `/api/cron/fallback-status`에서 `sales_rolling.needed` 확인
3. `/api/cron/sync-sales-latest` 수동 실행 후 `source` 확인
   - `pc-local`이면 정상 주본
   - `s3-backup`이면 로컬 PC 연결/업로드 문제
4. `/api/cron/rollup-monthly-actuals` 실행
5. 크론 관리 화면에서 rolling 수신 상태 확인

### 기능적으로 남은 과제

1. **부분취소 검증**
   - 완전취소는 해결됐지만 부분취소는 추가 조사 필요

2. **오등록→환불→재등록 묶음 건수**
   - `monthly_branch_case_actual.corrected_case_count`는 아직 NULL
   - 같은 지점+고객+시간 근접+품목 겹침으로 묶는 규칙 필요
   - 추천 시작점: 같은 지점/고객 10~30분 내 음수/양수 묶음

3. **`SALES_DROP_NO_CODE=True` 정책 재확인**
   - 품번 없는 서비스/소모품 행은 현재 `sales_records`에 저장되지 않음
   - 장례 건수/매출 해석에 영향이 있으므로 사용자 정책 확인 필요

4. **rolling 0건 처리 개선**
   - DB 오류와 진짜 무판매를 구분할 수 있게 exporter/server에 명시적 상태 추가 가능

5. **외부 스케줄러 자동 등록**
   - 현재 cron-job.org API 키는 확인되지 않음
   - 사용자가 제공하면 자동 등록 가능

---

## 12. 작업 규칙/주의사항

- inventory-sync는 배포하지 말고 커밋까지만 한다. 사용자가 명시적으로 배포를 승인하기 전에는 push도 하지 않는다.
- `.dbcred`와 DPAPI 보호 비밀값은 읽거나 복사하거나 출력하지 않는다.
- 유비플러스 DB는 read-only로만 사용한다.
- SOAP fallback은 유료/벤더 경로일 수 있으므로 불필요하게 반복 호출하지 않는다.
- 운영 DB overwrite 테스트는 승인 없이 하지 않는다.
- Windows cp949 출력 문제를 피하려면 `python -X utf8` 또는 UTF-8 wrapper를 사용한다.
- inventory-sync 루트의 `NUL`, `_ph_analysis.txt`, `_sample_order_body.txt`, `_verify_out_vlogs.txt`는 이 작업과 무관한 기존 untracked 파일이다. 실수로 커밋하지 않는다.

---

## 13. 빠른 검증 명령

### inventory compile

```powershell
cd C:\Users\PETDOC\inventory-sync
python -m py_compile main.py rollup_actuals.py
```

### ubiplus compile

```powershell
cd C:\Users\PETDOC\ubiplus
python -m py_compile sale_export.py fallback_watchdog.py
```

### 특정일 로컬 export 검증

```powershell
cd C:\Users\PETDOC\ubiplus
python -X utf8 sale_export.py --date 20261209
```

예상:

```text
944 rows
음수 10 rows
```

### rolling CSV 생성만 테스트

```powershell
cd C:\Users\PETDOC\ubiplus
python -X utf8 sale_export.py --rolling
```

### rollup 수동 실행(로컬 Python)

```powershell
cd C:\Users\PETDOC\inventory-sync
python -X utf8 -c "from dotenv import load_dotenv; load_dotenv('.env'); from rollup_actuals import rollup_months; print(rollup_months('2026-12', include_safety=False))"
```

주의: 이 명령은 실제 운영 Supabase rollup 테이블을 갱신한다.

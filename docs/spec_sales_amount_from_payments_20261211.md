# 매출 금액 분석 설계 지시 — 결제내역 연동 (실행 에이전트용)

작성: 2026-12-11, 용도: smallbiz/인벤토리 매출 금액 표시 설계 지시서.
구매 마이그레이션과 **무관하게 독립 작업**이며, 같은 에이전트가 후속으로 진행할 수 있다.

## 배경 (왜 이 작업이 필요한가)

- 2026-12-11 smallbiz의 판매 읽기는 `public.sales_records` 직접 조회로 전환 완료.
- `sales_records`는 유비플러스 판매 원본인데 **금액 컬럼이 없다** (sale_date, sale_datetime, branch_name, customer_name, item_name, item_code, quantity뿐).
- 따라서 대시보드/분석의 매출 **금액**은 현재 전부 0으로 표시된다 (미러 시절에도 동일하게 0이었음 — 회귀는 아님).

## 핵심 제약 — 반드시 먼저 이해할 것

**품목별 매출 금액은 결제내역 연동으로도 복구할 수 없다.**

- `payment_records`는 지점·일자·고객 단위 카드/현금 결제 행이다 (approve_amount 있음).
- 품목 정보가 없어 `sales_records`의 품목 행과 1:1로 연결할 수 없다.
- 같은 날 같은 지점의 결제와 판매를 맞추는 것도 거래 단위 매칭이 불가능하다 (시간대 분 정보는 있으나 POS 거래 ID가 공유되지 않음).

따라서 **품목별 금액을 추정 배분하는 방식(수량×현재판매가 등)은 하지 않는다** — 정확하지 않은 숫자를 실제 매출처럼 보여주는 것보다 0이 낫다. 품목 분석은 수량 기반으로 유지.

## 할 수 있는 것 — 지점·일자 단위 매출 금액

`payment_records`는 지점별·일별 실결제 금액의 정본이다 (마감 대조에 이미 사용 중).
이것으로 가능한 것:

1. **대시보드 매출 카드/추이**: 오늘·이번달 매출액 = `payment_records`의 `approve_amount` 합계 (pay_status 정상건만, 취소 제외 — 마감 로직 `_closing_excluded_sql`/그룹핑 로직 참조).
2. **월별 매입 대비 매출 차트** (analytics): 매출 = 월별 payment_records 합계. 매입은 smallbiz receipt 금액 그대로.
3. **정산 화면**: 이미 결제 스냅샷 기반으로 동작 — 변경 없음.

## 구현 지시

1. smallbiz `sales_direct.py`에 금액 조회 함수 추가:
   - `amount_since(date_iso, branch="")` — 기준일 이후 approve_amount 합계 (정상 결제만)
   - `amount_trend_by_day(since)` — 일별 합계
   - `amount_monthly(months)` — 월별 합계
   - 조건은 inventory-sync 마감 로직과 동일하게: 취소/제외 상태 제외. `main.py`의 `_closing_excluded_sql()`, `_closing_group()` 참조해서 같은 필터를 쓸 것. 테스트 브랜치/본사 제외 여부도 마감 로직과 맞출 것.
2. 대시보드 매출 카드·14일 추이·월별 비교 차트의 금액을 이 함수들로 연결. 건수는 지금대로 sales_records 거래 수 (또는 결제 건수로 바꿀지는 화면 라벨 기준으로 결정 — 라벨이 "매출"이면 결제 기준이 자연스러움).
3. analytics 월별 매출 차트 연결. **품목별 sales_amt는 0 유지** — 추정 배분 금지.
4. 라벨 정리: 금액이 결제 기준이라는 걸 화면에서 혼동하지 않도록 "매출(결제 기준)" 정도의 표기를 검토.

## 검증 기준

- 인벤토리 매출 마감 화면의 같은 날·같은 지점 합계와 smallbiz 표시액이 일치할 것 (같은 필터를 쓰므로 일치해야 함).
- 취소 결제가 있는 날짜로 필터 검증할 것.
- 어제/이번달 합계를 DB 직접 집계와 대조할 것.

## 하지 말 것

- 품목별 금액 추정 배분 (수량×단가 등)
- payment_records 스키마 변경
- 유비플러스 측에 없는 데이터를 만들어내려는 시도 — 품목별 금액이 정말 필요하면 유비플러스 판매내역 CSV에 금액 컬럼이 있는지부터 확인하고, 있으면 inventory-sync 수집 파이프라인에 추가하는 것이 유일한 정확한 경로다. 이 여부를 작업 초기에 PC 수집 CSV 원본에서 확인하고 보고할 것.

## 실행 결과 (2026-12-11)

- 유비플러스 PC 수집 CSV(`ubiplus/sale_export.py`)는 `판매일시,지점,고객명,상품명,품번,수량`만 내보내고 금액 컬럼이 없음을 확인했다. 따라서 품목별 매출 금액은 복구하지 않고 0/미제공으로 유지한다.
- smallbiz `sales_direct.py`에 `amount_since`, `payment_count_since`, `amount_trend_by_day`, `amount_monthly`, `amount_monthly_between`을 추가했다.
- 금액 집계는 payment_records 원본이 남아 있는 지점·날짜는 대표 슬롯 원본을 우선 사용하고, 원본 보관기간을 벗어난 지점·날짜는 payment_day_snapshots payload로 채운다. 슬롯 우선순위는 `M > L > 24 > 22 > 21`, 취소는 음수 상계, 남양주점은 제외한다.
- 대시보드 오늘/이번달 매출 카드, 최근 14일 매출 추이, 최근 6개월 매입·매출 차트와 analytics 총매출/월별 추이를 결제 기준으로 연결했다. 건수도 매출 라벨과 맞춰 결제 기준 상계 건수로 표시한다.
- analytics 품목별 `sales_amt`는 지시대로 0을 유지하고, 품목별 금액 미제공 안내를 추가했다.
- 검증: 2026-12-10 경기 일산점 smallbiz 결제 기준 금액/건수와 inventory-sync 마감 로직 `_payment_live_rows` 결과가 각각 15,780,000원/31건으로 일치했다.

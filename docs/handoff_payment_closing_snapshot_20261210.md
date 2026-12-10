# 결제 마감 스냅샷 전환 인계 (2026-12-10)

사용자 승인/정책:
- 마감 시작 시점 스냅샷이 기준이다.
- 시작 후 15분 뒤 원본이 바뀌면 기존처럼 마감 저장 전 변경 알럿을 띄운다.
- 마감을 시작한 날은 24시 final 스냅샷이 필수는 아니다.
- 마감을 시작하지 않은 날만 24시 기준 스냅샷을 만든다.
- 재고 마감/매출 마감 상단에 현재 데이터가 몇 시 결제 데이터인지 표시한다.
- payment_records 원본은 최종적으로 7일 보관.
- 현금시재는 payment_records와 분리된 장기 추적 테이블이 필요하다.
- 별도 물리 DB가 아니라 public 스키마의 별도 테이블로 구현한다.

안전한 구현 순서:
1. `payment_day_snapshots` 테이블 생성: branch_key, branch_name, pay_date, snapshot_kind(start/final), source_slot, payload_json/payment_rows, row_count,total_amount,created_at,version. UNIQUE(branch_key,pay_date,snapshot_kind,version 정책).
2. `cash_daily_movements` 테이블 생성: branch_key,pay_date,cash_sale_cnt,cash_sale_amt,source_slot,updated_at. 장기 보관.
3. 마감 시작 시점 판정: `/closing` 특정 지점/날짜 첫 진입 또는 영수증 입력 시작 시 start snapshot 생성. 가능하면 입력 시작 시점이 더 정확.
4. 미시작 날짜 final: 24시 슬롯 수신 후 또는 다음날 00:10 이후 최초 payment sync 시 final snapshot 생성.
5. 기존 결제 데이터 백필: payment_records에 남아 있는 과거 날짜를 지점/날짜별 대표 슬롯(M>L>24>22>21)으로 final snapshot과 cash_daily_movements에 변환.
6. `/closing`, `/closing/payments`, `/closing/changes`, verify, cash book의 과거 조회를 스냅샷 우선으로 전환.
7. 마감 화면 상단에 스냅샷 생성시각/원본 슬롯 표시.
8. 캐시/현금 장부가 스냅샷만으로 동작하는 것을 검증한 뒤에만 payment_records retention을 7일로 변경.
9. 7일 적용 전 운영 백업/롤백 계획 필요.

현재 배포된 커밋:
- 0df8c0a DB 용량 전망 + 현금 장부 슬롯 중복계산 수정
- 3d66e94 현금시재 연속 누적 + 레거시 스냅샷 retirement
배포: https://inventory-sync-mig4k1427-petdoc.vercel.app (Ready)

주의:
- payment_records는 아직 100일/실질 삭제 미적용 상태다. 스냅샷 전환 전에 7일로 줄이면 안 된다.
- 재무/마감 데이터이므로 부분 배포 금지. 백필과 조회 전환 검증 전 원본 삭제 금지.

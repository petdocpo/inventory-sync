# purchase_history → purchase_records 전환 리스크 분석 검토 의견 (2026-12-11)
원문서 검토 결과: 전체 구조와 단계 설정은 정확. 아래 보완 사항을 원문에 반영한 뒤 진행 권장.
검증 근거: 운영 DB 스키마/데이터 + inventory-sync/main.py + smallbiz-app/sync/engine.py 실제 코드 대조.

## 사실과 다른 점 (반드시 수정)

### A. order_id는 묶음키가 아니라 라인키 — 1단계 설계 직접 영향
- 실제 형태: `{uuid}-{라인접미사}` (A~Z, 26 초과 시 숫자). 생성: order_mail_parse.py `derive_order_id()`.
- order_id 자체는 UNIQUE 제약 — 행마다 고유. 같은 발주의 라인들은 **uuid 접두**를 공유할 뿐이다.
- 실측: 271건 중 39개 접두 그룹, 25개 그룹이 다중 라인.
- 따라서 order_group 컬럼에는 **접미사를 제거한 base uuid**를 넣어야 하고, 라인 개별 식별은 전체 order_id로 한다.
  문서의 "order_id로 라인을 묶는다"는 표현을 이 구조로 정정할 것.

### B. PR- 그룹핑은 datetime이 아니라 '일' 단위 — 현재도 이미 합쳐짐
- 실제(engine.py 887-890, 952-953): `(vendor, branch_name, purchase_datetime[:10])` — 같은 날·같은 거래처 발주는
  지금도 무조건 하나의 PO로 합쳐진다. "빈도가 올라간다"가 아니라 현재진행형.
- 중요: order_group 도입 효과를 보려면 **smallbiz engine.py의 _pr_po_no/그룹핑도 COALESCE(order_group, 해시)로 함께 수정**해야 함.
  1단계는 인벤토리 단독 작업이 아니라 두 레포 동시 변경 + 배포 순서 조율이 필요하다(하위호환은 있으므로 smallbiz 후행 가능).

### C. 링크 없는 건 7건이 아니라 8건, 링크 매칭 264건이 아니라 263건 (경미)

## 문서에 없는 리스크 (추가 필요)

### D. inventory_qty/purchase_unit_qty 환산 — 2단계보다 치명적일 수 있는 공백
- purchase_records INSERT 시 quantity(유비플러스 입력단위)와 별도로 inventory_qty(실재고 환산),
  purchase_unit_qty를 product_master 조회로 계산해 넣는다(main.py 34906-35250, 22609-22685).
- 메일 발주행을 records에 넣을 때 이 환산을 빠뜨리면 발주량 계산·재고 수치가 틀어진다.
- 더 근본적으로 메일 발주 수량은 "발주 단위"(박스/낱개 혼재 가능)라 유비플러스 입력단위와 다를 수 있다.
  2단계 매핑기에 '품명→item_code + 단위 변환'이 모두 포함되어야 하며, 단위 정합성은 별도 검증 항목.

### E. 쓰기 경로 차이 — purchase_records는 로컬 직접 SQL, purchase_history는 REST(anon/service key)
- 같은 Supabase 프로젝트여도 접근 방식이 다르다. 메일 파싱 INSERT를 records로 옮기는 것은
  REST 호출 → 로컬 트랜잭션 참여로의 변경이며, 실패 시나리오(부분 커밋 등)가 달라진다.
  9단계가 아니라 2단계의 전제조건으로 올려야 함.

### F. send_status='완료'의 의미론 — 상태 매핑표가 문서에 없음
- 메일 '완료'는 "발주 메일 발송 완료"이지 입고가 아니다. records status('접수/승인/입고/반려')는 유비플러스 실행 상태.
- 신규 메일 발주행 초기 status는 신규 값('발주') 도입 또는 '접수' 중 택일이 필요하고,
  5단계의 "발주행 흡수(상태전이)" 설계와 일관되어야 한다. 8단계 과거데이터 '입고' 이관과 신규 흐름은 별개로 정의할 것.

### G. purchase_link의 downstream 역할 과소평가 — 5단계에 명시 필요
- smallbiz PR- pull의 **1차** 중복제거 기준이 purchase_link다(engine.py 924-929, 휴리스틱은 보조).
  링크를 폐기하는 병합 설계라면, order_group이 링크의 역할(이미 발주된 구매라는 표식)을 대체하도록
  명시해야 한다. 즉 유비플러스 접수행이 발주행을 흡수할 때 order_group을 보존하고,
  smallbiz는 "같은 order_group의 PO가 있으면 PR- 생성 스킵" 규칙이 필요 — 두 레포 동시 설계 사항.

### H. 매칭 검증 지표 — recall뿐 아니라 precision도
- 병행운영 대조 시 매칭률(263/271)뿐 아니라 **오매칭(없는 관계를 병합)** 도 측정할 것.
  발주행 흡합은 되돌리기 어려운 방향이라 precision이 더 중요. 검증 기간 잘못 병합된 사례 수동 검토 절차 포함 권장.

### I. 전환기 크론 상호작용
- sync-purchase-links, CSV 삭제 동기화, cleanup 등이 같은 테이블을 만진다. dual-write 기간 중
  각 크론이 mail/source 행을 어떻게 취급하는지 크론별 정의표 필요(문서 4단계는 삭제 크론 하나만 다룸).

## 문서대로 맞는 것 (재확인 완료)
- records UNIQUE 자연키, status 분포(1505/584/390/3), csv_seen 면제 840건
- csv_seen_at IS NOT NULL만으로 삭제 판정하는 취약 구조
- PH-/PR-/SBZ- 체계, remote_order_seen, 교차검증 인덱스 구조
- 2단계와 5단계가 최대 리스크라는 우선순위 판단, dual-write 중 history 정본·DROP 전 rename 전략

## 결론
위 A~I를 원문에 반영하면 그대로 실행해도 된다. 특히 A(묶음키 구조)와 D(단위 환산)는 첫 코드 작성 전에
반드시 설계에 박제할 것. 실행은 다른 에이전트에서 진행해도 무방하나, smallbiz 측 변경(B, G)은
inventory-sync와 별도 작업으로 분리해 동시에 진행해야 한다.

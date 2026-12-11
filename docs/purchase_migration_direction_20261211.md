# purchase 통합 — 확정된 방향 (2026-12-11, 사용자 확정)

원문 리스크 분석: smallbiz-app 측 세션에서 작성, 검토 의견은 `review_purchase_migration_20261211.md`(A~I 전부 채택).

## 사용자 확정 사항
1. **유비플러스가 발주 원천** — 지점은 발주 전 유비플러스에 등록(접수)하고 발주 후 승인으로 바뀜. 메일은 통보용일 뿐 시스템상 원천 아님.
2. **메일 파싱 폐기** — purchase_history capturing 중단. 단 Google Apps Script는 사용자가 직접 비활성화(트리거 삭제)해야 함.
3. **인벤토리 /purchase-history 페이지는 purchase_records 기반으로 전환** — status(접수/승인/입고/반려) 칼럼을 그대로 표시.
4. **데이터 흐름은 인벤토리 → smallbiz 단방향** — smallbiz→인벤토리 push(SBZ-) 불필요, 제거.


## 최종 상태 의미 (2026-12-11 사용자 재확정)
- `purchase_history`는 발주 메일을 보낸 당시의 스냅샷일 뿐 최종 정본이 아니다.
- `purchase_records`는 유비플러스에서 이후 정정·삭제까지 반영된 **고정/현재 정본**이다. 따라서 history에는 있고 records에는 없는 행은 누락이 아니라 중간에 삭제·정정된 주문으로 해석한다.
- 상태 의미: `접수`=등록 단계, `승인`=발주 단계, `입고`=도착/최종값, `반려`=취소.
- 수량·금액·매입 실적·발주 주기 같은 **실적성 데이터는 `입고`만** 사용한다. `접수/승인`은 진행 중 신호와 중복 발주 방지에는 사용할 수 있지만 실적 수량·금액으로 계산하지 않는다.
- 같은 논리로 archive rename은 커버리지 통과 조건이 아니다. history 잔여 행은 evidence 보관 목적일 뿐이며, records가 operational truth다.

## 실측 메모 (2026-12-11 운영 DB 확인)
- `purchase_records`: 2,482행, `max(purchase_datetime)=2026-12-11 07:21:00` — 전환 대상 테이블 정상 가동.
- `purchase_history`: 271행, `max(registered_at)=2026-12-08 05:19:01+00` — 신규 적재 정지. order_id는 `{base-uuid}-{라인접미사}` 라인키(271/271 unique), 같은 발주의 라인은 base uuid를 공유. SBZ- 0건.
- `purchase_link`: 264행, `max(updated_at)=2026-12-10T22:50:24.766218` — 운영 `cron_enabled:sync-purchase-links=off` 설정 시각(2026-12-11 02:43:28) 이후 갱신 없음. 즉 현재 작성자는 운영 설정상 멈춘 상태지만, 코드 제거분은 아직 배포 전이다.
- `parsed_order_mails`: `created_at` 컬럼 없음. 실제 컬럼은 `message_id, parsed_at, msg_date, subject, to_addr, vendor, rows_inserted, status, note`. 현재 로컬 운영 테이블은 0행.
- `purchase_history`의 REST 조회 경로는 별도 물리 DB가 아니라 같은 Supabase 프로젝트를 REST로 읽는 경로다. `/purchase-history`는 이제 이 REST 경로를 사용하지 않고 로컬 SQL로 `purchase_records`를 읽는다.

## 진행 상태
- **1단계 코드/운영 중지 설정 완료(2026-12-11, 배포 대기)** — inventory-sync에서 `parse-order-mails`는 영구 중지 스텁으로 바꿨고, `sync-purchase-links`/`cleanup-purchase-history` 크론과 수동 실행 경로를 제거했다. 운영 `system_settings`의 세 크론도 `off`로 설정해 현재 배포본에서도 자동/수동 크론 실행을 중지했다. `sync-purchase-records`가 CSV 삭제 동기화 중 연결된 `purchase_history`를 자동 삭제하지 않도록 막았다. 코드 제거분은 사용자 배포 승인 후 운영에 반영된다.
- **2단계 /purchase-history 전환 완료(2026-12-11, 배포 대기)** — 페이지는 `purchase_records`를 SQL에서 직접 필터링해 조회한다. 지점 사용자는 자기 지점으로 강제되고 마스터는 지점 필터를 선택할 수 있다. 상태는 접수/승인/입고/반려를 변환하지 않고 그대로 표시한다. 페이지는 읽기 전용이며, 유비플러스가 원천이므로 삭제 체크박스와 수량 수정 UI를 제거했다. 레거시 `/purchase-history/delete`, `/purchase-history/update-quantity` API도 410 retired 응답으로 바꿔 purchase_history 변경 경로를 닫았다.
- cron-job.org에는 대상 호출이 없음을 사용자가 확인했다. Google Apps Script 발주 메일 트리거도 사용자가 비활성화했다(2026-12-11 확인).

## 삭제/아카이브 전 안전 게이트 (사용자 지적 반영)
`purchase_link`, `purchase_history`, `parsed_order_mails`는 DROP하지 않는다. 특히 `purchase_link`는 아래 조건을 모두 만족하기 전까지 rename/삭제하면 안 된다.

1. **smallbiz 중복제거 대체 배포** — 현재 smallbiz `sync/engine.py`의 PR- 생성은 `purchase_link`를 1차 중복제거 기준으로 사용한다. 링크된 record는 이미 purchase_history 발주로 downstream PO가 만들어졌다고 보고 PR- 중복 생성을 막는 장치다. `order_group` 또는 동등한 영구 exclusion으로 대체하고 운영 배포까지 확인해야 한다.
2. **기존 링크 264행 백필** — 대체 장치가 기존 `purchase_link` 관계를 모두 흡수했는지 검증한다. order_id 묶음은 접미사를 제거한 base uuid 기준이어야 한다(검토 A).
3. **작성자 중지 확인** — 현재 운영 설정상 갱신은 멈췄지만, 코드 제거 배포 후에도 갱신이 없는지 확인한다.
4. **커버리지 감사는 증거 검토용** — 옛 purchase_history에만 있는 행은 이제 무조건 누락으로 보지 않는다. records가 정정·삭제까지 반영된 정본이므로, history-only 행은 삭제/정정된 주문일 수 있다. 감사는 중복 방지 exclusion이 맞는지 확인하는 용도로만 사용한다.
5. **삭제가 아니라 rename 보관** — 최종적으로도 `purchase_history_archive` 등 rename 보관이 원칙이며 DROP은 하지 않는다.

### parsed_order_mails 해석 보정
`parsed_order_mails`는 메일 원문이나 파싱된 품목 payload를 저장하지 않는다. 저장하는 것은 Message-ID, 제목/수신자/거래처, 처리 시각, 적재 행수, 상태 정도의 **처리 ledger**다. 따라서 “파싱 원본·증거”라는 의미는 제한적이며, 원본 증거는 Gmail/발송 시스템에 있다. 현재 운영 테이블이 0행이고 smallbiz/runtime 코드에서 이 테이블을 읽는 활성 경로도 없으므로 보관 가치와 보관기한은 별도 확인 후 결정한다. 다만 이것도 최종 정리 단계까지 삭제하지 않는다.

## 남은 작업 순서 (다음 세션 시작점)
1. ~~inventory-sync: 메일 파싱 크론 중지 / sync-purchase-links / cleanup-purchase-history 크론 제거~~ — 완료
2. ~~inventory-sync: /purchase-history 페이지를 purchase_records 쿼리로 전환 (status 그대로 표시)~~ — 완료
3. ~~inventory-sync 레거시 reader 정리~~ — 완료(배포 대기). `check-new-purchase`는 purchase_records.created_at watermark 기준으로 전환하고, 거래명세서 대조(`_stmt_fetch_orders`)는 purchase_records의 입고(최종값) 행만 읽는다. 거래명세서 화면의 발주 수량 수정 UI는 제거하고 읽기 전용으로 바꿨다.
4. ~~smallbiz: `sync/engine.py`의 PH- pull/push, purchase_link dedup, `_history_match_index` 제거/대체, PR- pull 단일 소스화~~ — 완료(배포 대기). PH-/SBZ- 동기화는 retired no-op으로 바꾸고, PR- 중복 방지는 smallbiz `purchase_record_exclusions` 정적 테이블로 대체했다. 운영 백필은 purchase_link 264건 + history 휴리스틱 추가 3건 = 267건이다.
5. 커버리지 감사 — 정밀 감사 실시(2026-12-11). 초기에는 미링크를 커버리지 갭으로 해석했으나, 사용자 재확정에 따라 history-only는 삭제/정정 가능성이 있는 스냅샷 잔재로 해석한다. purchase_history 271행 중 263행이 purchase_link에 연결됐고 미링크 8행이 있다. 링크 264건은 branch/item/quantity/date 모두 일치하지만 vendor 문자열은 36건 불일치한다(전부 purchase_history의 `박스몰` ↔ purchase_records의 실제 마켓/공급처 `네이버` 등). 단위 환산은 `inventory_qty = quantity × purchase_unit_qty` 불일치 0건, `purchase_unit_qty` NULL/0 이하 0건이다. 다만 `inventory_qty`는 단위 1 품목 중심으로 707건 NULL이다. 미링크 8행 중 5행은 후보 없음, 3행은 수량 불일치/부분 후보다. 후속 조치로 smallbiz migration 033에서 미링크 8행의 라인 규칙을 `purchase_line_exclusions`에 보존하고, 확인된 부분/수량 불일치 record 27017/27014/34624를 `purchase_record_exclusions`에 추가했다. 따라서 지연 반영되는 purchase_records가 PR- 중복을 만들지 않도록 1차 방어는 배포했다. 다만 수량 불일치의 운영 의미(부분 입고/정정/신규 주문)는 사용자 확인이 남는다. 상세: `C:/Users/PETDOC/Downloads/purchase_migration_audit_20261211.html`.
6. archive rename — **실행하지 않기로 정리**. rename은 과거 커버리지 갭을 막기 위한 보호 절차였지만, records가 정본이고 history-only가 삭제/정정일 수 있다는 최종 해석에서는 필요조건이 아니다. purchase_history/purchase_link는 evidence로만 남기고 DROP하지 않는다.
7. parsed_order_mails 보관기한 결정 — 원본 메일이 아니라 처리 ledger라는 점을 전제로, 보관 필요성과 기간을 정한다.
8. 미결: purchase_records에 발주내역(본사)·지점간이동 포함 여부 — 유비플러스 CSV 내보내기 메뉴 범위 사용자 확인 필요.
9. 보류 작업: smallbiz 거래처 재고메일 항목선택(migration 031 mail_excluded 적용됨, 코드 미착수 — vendor_portal.py/vendor_stock.html 완성 필요).

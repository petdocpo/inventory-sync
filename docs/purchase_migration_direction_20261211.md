# purchase 통합 — 확정된 방향 (2026-12-11, 사용자 확정)

원문 리스크 분석: smallbiz-app 측 세션에서 작성, 검토 의견은 `review_purchase_migration_20261211.md`(A~I 전부 채택).

## 사용자 확정 사항
1. **유비플러스가 발주 원천** — 지점은 발주 전 유비플러스에 등록(접수)하고 발주 후 승인으로 바뀜. 메일은 통보용일 뿐 시스템상 원천 아님.
2. **메일 파싱 폐기** — purchase_history capturing 중단. 단 Google Apps Script는 사용자가 직접 비활성화(트리거 삭제)해야 함.
3. **인벤토리 /purchase-history 페이지는 purchase_records 기반으로 전환** — status(접수/승인/입고/반려) 칼럼을 그대로 표시.
4. **데이터 흐름은 인벤토리 → smallbiz 단방향** — smallbiz→인벤토리 push(SBZ-) 불필요, 제거.

## 실측 메모
- purchase_records 신선함(당일 데이터 유입, 3일 228건) / vendor 25종, branch 10개 지점만(본사·지점간이동 형태 행 없음)
- purchase_history 271건 모두 send_status='완료', order_id는 {base-uuid}-{라인접미사} 라인키(271/271 unique), SBZ- 0건
- purchase_link 263~264건, 메일 발주 매칭률 ~97%

## 진행 상태
- **1단계 코드/운영 중지 설정 완료(2026-12-11, 배포 대기)** — inventory-sync에서 `parse-order-mails`는 영구 중지 스텁으로 바꿨고, `sync-purchase-links`/`cleanup-purchase-history` 크론과 수동 실행 경로를 제거했다. 운영 `system_settings`의 세 크론도 `off`로 설정해 현재 배포본에서도 자동 실행을 중지했다. `sync-purchase-records`가 CSV 삭제 동기화 중 연결된 `purchase_history`를 자동 삭제하지 않도록 막았다. 코드 제거분은 사용자 배포 승인 후 운영에 반영된다.
- 외부 스케줄러(cron-job.org)의 호출 등록과 Google Apps Script 트리거는 코드에서 제거할 수 없으므로 사용자가 직접 삭제/비활성화해야 한다.

## 남은 작업 순서 (다음 세션 시작점)
1. ~~inventory-sync: 메일 파싱 크론 중지 / sync-purchase-links / cleanup-purchase-history 크론 제거~~ — 완료
2. inventory-sync: /purchase-history 페이지를 purchase_records 쿼리로 전환 (status 그대로 표시)
3. smallbiz: sync/engine.py PH- pull·push·purchase_link dedup·_history_match_index 제거, PR- pull 단일 소스화
4. 양쪽: purchase_history → purchase_history_archive rename 보관 (DROP 금지)
5. 미결: purchase_records에 발주내역(본사)·지점간이동 포함 여부 — 유비플러스 CSV 내보내기 메뉴 범위 사용자 확인 필요
6. 보류 작업: smallbiz 거래처 재고메일 항목선택(migration 031 mail_excluded 적용됨, 코드 미착수 — vendor_portal.py/vendor_stock.html 완성 필요)

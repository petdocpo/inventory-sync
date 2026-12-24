# -*- coding: utf-8 -*-
"""db_table_catalog.py — DB 테이블 설명/보관정책 카탈로그.

`_verify_out/_db_annotations.py`의 2026-12-10 정적 분석 결과를 운영 코드에서
사용할 수 있도록 옮긴 것이다. 각 항목은
(쉬운 의미, 적재 방식, 적재 주기, 보관기간, 비고) 순서다.
실제 보관기한은 아래 RETENTION_OVERRIDES가 원본 주석보다 우선한다.
"""

TABLE_ANNOTATIONS = {
    # ──────────────────────── public: 재고/QR ────────────────────────
    'public.raw_inventory': ('유비플러스가 말하는 현재고 (POS 원본 최신 스냅샷)',
        'PC stock_export.py → S3 CSV → 크론 sync-raw-inventory (S3 실패 시 PC fallback POST)',
        '15분마다', '없음 (최신 스냅샷이지만 차분 UPSERT/누락분만 삭제)',
        '2026-12-17부터 파일 수신 성공 시각은 raw_inventory_sync_state에 기록. 후처리로 inventory/items/adjustment_log/hq_bonus_log/고아재고점검 연쇄 실행'),
    'public.raw_inventory_history': ('유비플러스 재고 변화 이력',
        'raw 수신 후처리에서 변화 감지 시 자동 적재', '수신 시(15분마다) 변화 있을 때만', '90일',
        '보관기간 90일 — 30~45일 축소 검토 대상(P2)'),
    'public.raw_inventory_sync_state': ('유비플러스 재고 파일의 지점별 마지막 신규 적용 상태',
        'raw 신규 내용 적용 시 지점별로 갱신 — 전송 출처/파일 지문/upstream 메타 기록', '수신 시(15분마다)', '없음 (현재 상태)',
        'raw_inventory.uploaded_at은 행 변경 시각. fallback은 direct S3 성공으로 간주하지 않음'),
    'public.external_ingest_receipts': ('외부 수신 배치 provenance (전송 출처·해시·ETag·upstream 시각)',
        'raw/판매/구매 수신 성공 시 자동 기록 — 원문 payload는 저장하지 않음', '수신 시', '90일',
        'source는 s3/fallback/cache. 신선도는 received_at이 아니라 upstream_last_modified 기준'),
    'public.inventory': ('QR/앱이 말하는 현재고 (우리 시스템 기준)',
        '지점 스캔/조정 + raw 수신 후처리 자동 보정', '실시간', '없음 (현재값)',
        '유비플러스 재고와 비교 기준'),
    'public.items': ('품목 존재 목록',
        'raw 수신 후처리에서 자동 보강', '수신 시', '없음', ''),
    'public.adjustment_log': ('재고 조정 감사 로그 (누가 언제 얼마나 바꿨는지)',
        '사용자 /adjust 조정 + HQ 자동 보정 시 기록', '실시간', '100일', ''),
    'public.hq_bonus_log': ('HQ 목표 보정 상태',
        'raw 수신 후처리에서 HQ 보정 시 기록', '수신 시', '없음', ''),
    'public.scan_log': ('실제 QR 스캔 결과',
        '지점 사용자가 /scan에서 스캔할 때 기록', '실시간', '40일', ''),
    'public.scan_view_log': ('스캔 화면 접속 기록 (핵심 헤더만 저장)',
        '사용자가 /scan 화면을 열 때 자동 기록', '실시간', '30일',
        '2026-12-10 headers_json 슬림화. 보관은 30일 유지 — 유령 스캔/오스캔 포렌식의 유일한 출처(2026-12-18 결정: 행이 슬림해 비용 미미, 7일 축소는 보류), scan_probe_log만 7일'),
    'public.scan_probe_log': ('스캔 완료 화면의 브라우저 상태 기록',
        '스캔 완료/검토 화면의 JS가 load·pageshow·화면 전환 시 자동 전송',
        '스캔 완료 시 최대 6건', '7일',
        '재고를 바꾸지 않는 관측 로그 — 모바일 화면 닫힘/복귀 문제 진단용'),
    'public.security_csp_reports': ('CSP Report-Only 위반 관측 로그',
        '브라우저가 /api/security/csp-report로 자동 전송', 'CSP 위반 관측 시', '30일',
        '쿼리 문자열·프래그먼트·원문 payload는 저장하지 않고 정규화한 메타만 보관'),
    'public.scan_pending_confirm': ('중복 스캔 확인 대기 중인 행',
        '중복 스캔 시 임시 생성, 사용자 확인 후 삭제', '실시간', '처리 후 삭제', ''),
    'public.qr_init_log': ('QR 초기 등록 이력',
        'QR 초기 일괄 업로드 시 기록', '초기 등록 시에만', '없음', ''),
    'public.scan_requests': ('스캔 요청 기능 (현재 미사용)',
        '-', '-', '-', '0행 — 미사용으로 보임'),
    'public.scan_request_log': ('스캔 요청 로그 (현재 미사용)',
        '-', '-', '-', '0행 — 미사용으로 보임'),
    'public.scan_log_delete_history': ('스캔 삭제 이력',
        '스캔 행 삭제 시 기록하도록 설계', '-', '-', '0행 — 실제 기록 없음'),
    # ──────────────────────── public: 판매/결제/구매 ────────────────────────
    'public.sales_records': ('POS 판매 원본 (유비플러스 판매 내역)',
        'PC sale_export.py → S3 → 크론 sync-sales-records (fallback 경로 있음)',
        '매일 (rolling 최근 14일 보정)', '365일', '날짜 단위 DELETE+INSERT로 교체. 환불은 음수 행으로 보정하고 월별 영구 롤업 생성'),
    'public.payment_records': ('카드/현금 결제 승인 원본',
        'PC payment_export.py → S3 → 크론 sync-payment-records(21/22/24시 슬롯) + sync-payment-latest(최신본)',
        '슬롯별 매일 + 15분마다 최신본', '100일',
        '슬롯 중복 저장 방식 검토 대상(P2). 최신본 L 슬롯은 취소/환불 추적용'),
    'public.payment_sync_log': ('결제 적재 실행 로그 (슬롯별 성공/실패)',
        '결제 크론 실행 시 자동 기록', '슬롯 실행 시', '100일', 'payment_records와 같은 기준으로 정리'),
    'public.payment_slot_state': ('슬롯별 결제 내용 지문(중복 적재 스킵용)',
        '결제 적재 시 자동 갱신 — 내용이 바뀐 슬롯만 재처리하기 위한 상태', '슬롯 적재 시', '100일',
        'payment_records와 같은 기준. 지문만 저장하며 원본 데이터 아님'),
    'public.payment_day_snapshots': ('지점·날짜별 결제 마감 기준 스냅샷',
        '마감 시작 시 start 스냅샷 생성 + 24시 슬롯/백필에서 final 스냅샷 생성',
        '마감 시작 시/24시 슬롯 수신 후', '장기 보관',
        'payload_json에 지점별 대표 슬롯 원시 결제행 저장. start는 불변, final은 버전 관리. payment_records 7일 축소 전 필수 기반'),
    'public.cash_daily_movements': ('지점·날짜별 현금매출 장기 원장',
        '결제 스냅샷 생성/백필 시 현금매출 순건수·순금액을 별도 집계',
        '스냅샷 생성 시', '장기 보관',
        'payment_records 보관기간과 무관하게 현금시재 이월 계산에 사용'),
    'public.purchase_records': ('유비플러스에 실제 접수/입고된 구매 실적 (발주 원천)',
        'PC purchase_export.py → S3 → 크론 sync-purchase-records, /purchase-history 페이지 조회 원본',
        '주기적', '무제한', '2026-12-10 보관기한 무제한. CSV에서 사라진 행은 별도 동기화 규칙으로 삭제될 수 있음'),
    'public.purchase_history': ('우리가 보낸 발주(레거시)',
        '2026-12-11부터 신규 적재 중단 — 레거시 reader 정리 후 아카이브용',
        '중단됨', '무제한(아카이브 예정)',
        '메일 파싱 폐기. /purchase-history는 purchase_records로 전환됨. check-new-purchase/거래명세서 대조/smallbiz sync의 레거시 참조 정리 후 purchase_history_archive rename 예정'),
    'public.purchase_link': ('발주 ↔ 구매실적 연결 고리(레거시)',
        '자동 매칭 중단 — smallbiz 중복제거 대체 전까지 절대 삭제 금지', '중단됨', '무제한(후속 단계에서 정리)',
        'sync-purchase-links는 운영 off + 코드 제거 배포 대기. smallbiz PR- 중복제거가 order_group/동등 장치로 전환되고 기존 링크 백필 검증 전까지 유지 필요'),
    'public.purchase_tracking_snapshot': ('발주 추천 계산 결과 스냅샷',
        '크론 compute-purchase-tracking-snapshot이 판매/구매/재고/안전재고를 읽어 계산',
        '주기적', '2026년 12월까지(이후 테이블/기능 자동 종료)', '스냅샷 기능 폐기 예정'),
    'public.parsed_order_mails': ('발주 메일 파싱 처리 ledger(레거시)',
        'parse-order-mails 폐기 — 신규 기록 없음', '중단됨', '보관기한 미정(아카이브 검토)',
        '메일 원문/품목 payload는 저장하지 않고 Message-ID·제목·처리 상태만 저장. created_at 컬럼 없음(parsed_at/msg_date 사용). 2026-12-11 운영 0행'),
    'public.sales_excluded_summary': ('품번이 없어 제외된 판매 행의 요약',
        '판매 수신 후처리에서 자동 집계', '매일', '없음', ''),
    'public.sales_item_alias': ('품번 없는 판매명 → 상품 연결 별칭',
        '수동 등록/시드', '수동', '없음',
        '키링액자 임시 조치 포함 — 사용자 정리 후 분리 예정(보류 작업)'),
    'public.monthly_sales_actual': ('월별 판매 실적 영구 집계',
        '크론 rollup-monthly-actuals가 sales_records를 월 단위로 재집계',
        '매일', '영구', '원본 365일 정리 후에도 월별 판매수량/매출원가 추정은 유지'),
    'public.monthly_purchase_actual': ('월별 구매 실적 영구 집계',
        '크론 rollup-monthly-actuals가 purchase_records를 월 단위로 재집계',
        '매일', '영구', 'purchase_records는 현재 무제한이지만 영구 참조용 집계'),
    'public.monthly_branch_case_actual': ('월별 지점 장례 건수 집계',
        '크론 rollup-monthly-actuals가 sales_records의 지점/고객 조합을 월 단위로 집계',
        '매일', '영구', 'corrected_case_count는 아직 미구현 — 환불/재등록 묶음 보정 필요'),
    'public.rollup_dirty_month': ('월별 롤업 재계산 대기 목록',
        '판매/구매 원본이 날짜 단위로 교체될 때 해당 월을 자동 표시',
        '원본 적재 시', '처리 후에도 감사용으로 남음', 'rollup 크론이 읽고 처리 완료 표시'),
    # ──────────────────────── public: 안전재고/발주 설정 ────────────────────────
    'public.safety_stock': ('현재 안전재고/발주 기준값',
        '수동 입력 + PoPose 화면 저장 + 비교 적용', '수시', '없음 (현재값)', ''),
    'public.safety_stock_daily_snapshot': ('안전재고 자동계산값과 수동값의 하루 단위 비교 스냅샷',
        '크론 snapshot-safety-stock', '매일 1회', '2026년 12월까지(이후 테이블/기능 자동 종료)',
        '스냅샷 기능 폐기 예정'),
    'public.safety_stock_change_log': ('안전재고 변경 이력',
        '비교 적용/수정 시 기록', '수시', '없음', ''),
    'public.safety_stock_dormant': ('숨김/휴면 처리된 안전재고 후보',
        '사용자가 비교 화면에서 숨김 처리', '수시', '없음', ''),
    'public.product_lead_time': ('품목별 리드타임(발주~입고 소요일)',
        '수동 설정', '수동', '없음', ''),
    'public.order_cycle_vendor_rule': ('거래처별 발주 주기 규칙',
        '수동 설정', '수동', '없음', ''),
    'public.purchase_order_monthly_exception': ('발주 월별 예외 설정',
        'PoPose 화면에서 저장', '수동', '없음', ''),
    'public.purchase_order_branch_exception': ('발주 지점별 예외 설정',
        '수동 설정', '수동', '없음', '0행'),
    'public.product_branch_order_exclusion': ('품목-지점 조합 발주 제외',
        '수동 설정', '수동', '없음', '0행'),
    'public.eod_alert_exclusion': ('긴급발주 알림 제외 품목/지점',
        '수동 설정', '수동', '없음', ''),
    'public.eod_alert_log': ('긴급발주 알림 발송 기록 (중복 방지용)',
        'send-eod-alert 크론 발송 시 기록', '발송 시', '없음', ''),
    # ──────────────────────── public: 스냅샷 ────────────────────────
    'public.stock_daily_snapshot': ('재고 마감 입력 시점의 QR/유비플러스 재고 비교용 임시 스냅샷',
        '마감 화면 열 때 필요한 지점만 생성 + 00:06 fallback 보완',
        '마감 입력 시/매일 00:06', '임시(마감 확정 시 삭제, 미사용분 약 1일)',
        '2026-12-10 정기 전체 스냅샷 폐지 — 저장량 급감'),
    # ──────────────────────── public: 마감/실사/영수증 ────────────────────────
    'public.stock_closing_saves': ('지점이 입력한 재고 마감 저장본',
        '지점 사용자 입력', '매일', '100일', ''),
    'public.stock_closing_lines': ('재고 마감의 품목별 상세 행',
        '지점 사용자 입력', '매일', '없음', ''),
    'public.closing_saves': ('지점 매출 마감 저장본',
        '지점 사용자 입력', '매일', '없음', ''),
    'public.closing_memos': ('마감 메모',
        '지점 사용자 입력', '수시', '없음', ''),
    'public.closing_issues': ('마감 불일치/이슈 기록',
        '지점 입력 또는 시스템 비교', '수시', '없음', ''),
    'public.closing_cash': ('시재(현금 시재) 마감 저장본',
        '지점 사용자 입력', '매일', '없음', ''),
    'public.closing_cash_lines': ('시재 상세 행',
        '지점 사용자 입력', '매일', '없음', ''),
    'public.closing_row_orders': ('매출 마감 비교표 행 순서 지점별 설정(순서만 변경 가능)',
        '지점 사용자 설정', '설정 시에만', '없음', ''),
    'public.receipt_entries': ('영수증 그룹(사진 묶음)',
        '지점 사용자 입력', '수시', '없음', ''),
    'public.receipt_entry_lines': ('영수증 품목 행',
        '지점 사용자 입력', '수시', '없음', ''),
    'public.receipt_images': ('영수증 사진 메타',
        '지점 업로드', '수시', '없음', ''),
    'public.receipt_ocr_jobs': ('영수증 로컬 OCR 처리 큐',
        '영수증 사진 업로드 시 자동 생성, PC/워커의 로컬 모델이 처리', '업로드/백필 시', '30일',
        '외부 OCR API 사용 안 함. 처리 상태와 오류만 저장'),
    'public.receipt_ocr_results': ('영수증 로컬 OCR 인식 결과',
        'PC/워커 로컬 모델이 인식 후 서버에 결과만 전송', 'OCR 처리 시', '30일',
        '자동 저장하지 않고 마감 입력 보조에 사용. OCR 원문 라인은 카드번호/전화번호 마스킹 후 저장'),
    'public.receipt_ocr_corrections': ('영수증 OCR 인식값과 사람 확정값의 차이',
        '사용자가 OCR 미리채움 값을 수정해 영수증 저장할 때만 기록', '마감 입력 시', '1년',
        'OCR 정확도 평가/모델 개선용 학습 지표. 원문 이미지나 카드번호는 저장하지 않음'),
    'public.daily_stocktake_saves': ('일일 재고실사 저장본',
        '지점 사용자 입력(음성 입력 포함)', '매일', '없음', ''),
    'public.daily_stocktake_lines': ('일일 실사 상세 행',
        '지점 사용자 입력', '매일', '없음', ''),
    'public.daily_stocktake_drafts': ('일일 실사 임시저장',
        '지점 사용자 입력', '수시', '없음', ''),
    'public.stocktake_selection': ('정기 실사 대상 품목 선정 결과',
        '크론 select-stocktake-items', '월 1회', '없음', ''),
    'public.stocktake_record': ('정기 실사 결과',
        '본사 주도 입력', '실사 시', '없음', ''),
    'public.stocktake_excluded_items': ('실사 제외 품목',
        '수동 설정', '수동', '없음', ''),
    'public.closing_edit_requests': ('마감 수정 요청',
        '지점 요청용으로 설계', '-', '-', '0행 — 미사용'),
    'public.closing_guide_files': ('마감 안내 파일',
        '본사 업로드', '수동', '없음', ''),
    # ──────────────────────── public: 명세서 ────────────────────────
    'public.statement_uploads': ('명세서 업로드 파일 메타',
        '사용자 업로드', '수시', '없음', ''),
    'public.statement_rows': ('명세서 파일 내부 행 데이터',
        '업로드 시 파싱 적재', '수시', '없음', ''),
    'public.statement_item_map': ('명세서 품목 별칭 매핑',
        '사용자 매핑/학습', '수시', '없음', ''),
    # ──────────────────────── public: 마스터 ────────────────────────
    'public.product_master': ('유비플러스 상품마스터 + 발주용 수동 설정',
        'PC product_master_export.py → POST /api/cron/upload-product-master (수동 설정값은 보존)',
        '매일 10:10', '없음 (현재값)', 'smallbiz products 동기화 원천'),
    'public.vendor_master': ('유비플러스 거래처 마스터',
        'PC vendor_export.py → POST /api/cron/upload-vendor-master',
        '매일 10:30', '없음 (현재값)', ''),
    # ──────────────────────── public: 커뮤니케이션 ────────────────────────
    'public.notice': ('공지사항',
        '본사 작성', '수시', '없음', ''),
    'public.notice_read_log': ('공지 읽음 기록',
        '지점 사용자가 읽을 때', '실시간', '없음', ''),
    'public.notice_popup_dismiss': ('공지 팝업 닫기 기록',
        '사용자 액션', '실시간', '없음', ''),
    'public.survey': ('설문 정의',
        '본사 작성', '수시', '없음', ''),
    'public.survey_section': ('설문 섹션', '본사 작성', '수시', '없음', ''),
    'public.survey_question': ('설문 문항', '본사 작성', '수시', '없음', ''),
    'public.survey_question_option': ('설문 문항 선택지', '본사 작성', '수시', '없음', ''),
    'public.survey_response': ('설문 응답 묶음', '지점 사용자 응답', '수시', '없음', ''),
    'public.survey_answer': ('설문 문항별 답변', '지점 사용자 응답', '수시', '없음', ''),
    'public.survey_target_list': ('설문 대상자 명단', '본사 설정', '수시', '없음', ''),
    'public.survey_score_legend': ('설문 점수 범례', '본사 설정', '수시', '없음', ''),
    'public.qna_post': ('QnA 질문', '지점 사용자 작성', '수시', '없음', ''),
    'public.qna_answer': ('QnA 답변', '본사 답변', '수시', '없음', ''),
    'public.inquiries': ('문의', '사용자 작성', '수시', '없음', ''),
    'public.inquiry_photos': ('문의 첨부 사진', '사용자 업로드', '수시', '없음', ''),
    'public.vendor_evaluation': ('거래처 평가(구형 레거시)',
        '-', '-', '-', '0행 — 현재는 vendor_evaluation_v2 사용'),
    'public.vendor_evaluation_v2': ('거래처 평가(현행)',
        '지점 사용자 평가', '평가 기간', '없음', ''),
    'public.vendor_evaluation_answer': ('거래처 평가 답변',
        '지점 사용자 응답', '평가 기간', '없음', ''),
    'public.eval_criteria': ('평가 기준 문항', '본사 설정', '수시', '없음', ''),
    'public.eval_criteria_option': ('평가 문항 선택지', '본사 설정', '수시', '없음', ''),
    # ──────────────────────── public: 알림/인증/운영 ────────────────────────
    'public.teams_webhook': ('Teams 채널별 웹훅 주소',
        '수동 등록', '수동', '없음', '지점 채널 + 테스트 채널(admin_hs)'),
    'public.teams_send_log': ('Teams 발송 기록',
        'Teams 발송 시 자동 기록', '실시간', '없음', ''),
    'public.teams_scheduled_message': ('Teams 예약 메시지',
        '사용자 예약 등록 → send-scheduled-messages 크론 발송', '수시', '없음', ''),
    'public.teams_draft_message': ('Teams 임시저장 메시지', '사용자 작성', '수시', '없음', ''),
    'public.teams_custom_channel': ('사용자 정의 Teams 채널', '수동 등록', '수동', '없음', ''),
    'public.push_subscriptions': ('웹푸시 구독(기기 등록)',
        '사용자 브라우저가 푸시 허용 시 등록', '실시간', '없음', ''),
    'public.push_notification_settings': ('웹푸시 알림 종류별 on/off',
        '사용자 설정', '수시', '없음', ''),
    'public.notification_events': ('푸시 알림 발송 이벤트',
        '푸시 발송 시 자동 기록', '실시간', '100일', ''),
    'public.accounts': ('사용자 계정',
        '본사 등록', '수시', '없음', ''),
    'public.sessions': ('로그인 세션',
        '로그인 시 생성', '실시간', '없음', ''),
    'public.login_history': ('로그인 이력(계정·기기지점·개인/공용·사용자명·인증방식)',
        '로그인/신뢰기기 자동접속 시 기록', '실시간', '90일', '2단계 기기 인증 도입에 맞춰 접속 로그는 90일 보관 후 폐기'),
    'public.trusted_devices': ('2단계 인증 신뢰 기기(기기 토큰 HMAC+지점/개인·공용/사용자명)',
        '사용자가 6자리 등록코드와 기기 지점·구분·사용자명으로 브라우저 등록', '등록/자동접속 시', '180일+폐기 시까지',
        '평문 기기토큰은 쿠키에만 저장. 등록 후 해당 브라우저는 자동접속. 폐기하면 연결 세션도 종료'),
    'public.device_registration_codes': ('기기 등록용 6자리 1회용 코드 HMAC',
        '마스터가 보안/기기 인증 페이지에서 발급', '발급 시', '사용/만료 후 정리 가능',
        '평문 코드는 발급 화면에만 한 번 표시하고 DB에는 해시만 저장'),
    'public.device_auth_pending': ('비밀번호 통과 후 기기코드 입력 대기 상태',
        '마스터/본사 미등록 기기 로그인 시 생성', '로그인 시', '15분',
        '자동 정리는 없으나 만료 검사로 무효화'),
    'public.auto_login_tokens': ('자동 로그인 토큰',
        '자동 로그인 설정 시', '수시', '없음', ''),
    'public.system_settings': ('시스템 설정값 (크론 on/off, 알림 플래그 등)',
        '시스템/관리자 설정', '수시', '없음', ''),
    'public.menu_permission': ('메뉴별 권한',
        '본사 설정', '수시', '없음', ''),
    'public.permission_template': ('권한 템플릿', '본사 설정', '수시', '없음', ''),
    'public.permission_template_item': ('권한 템플릿 상세', '본사 설정', '수시', '없음', ''),
    'public.page_presence': ('현재 접속 중인 페이지 현황',
        '사용자 브라우저 heartbeat', '실시간', '없음', ''),
    'public.cron_failure_log': ('크론 실행 실패 로그',
        '크론 실패 시 자동 기록', '실시간', '없음', ''),
    # ──────────────────────── public: 임시/백업 ────────────────────────
    'public.fallback_payloads': ('PC fallback이 올린 CSV 원문 임시 보관 (1회성 전송 수단)',
        'PC watchdog → POST /api/cron/fallback-ingest → 크론이 소비 즉시 삭제',
        '결제 상시/나머지 장애 감지 시', '1일',
        '2026-12-11 정책 확정 — 소비 즉시 삭제 + 미소비 1일 경과 시 삭제. 살아있는 대기 페이로드는 15분~매일 주기로 교체 갱신되므로 오래된 미소비는 고아. consumed_at 컬럼은 레거시 호환용으로만 남음'),
    'public.inventory_orphan_cleanup_log': ('고아 재고 자동정리 감사 로그',
        'raw 수신 후처리가 상품마스터 판매중지/삭제 + raw 미등록 + 수량 0인 행만 정리 후보로 계산',
        '재고 수신 시(15분마다), dry-run은 기본 로그 없음', '7일',
        '2026-12-10 축소 — dry-run 행 로그 생략, 실삭제/비상 상황만 기록. 수량 있는 판매중지 재고는 자동 삭제하지 않고 검토 대상으로 남김'),
    'public.bak_safety_stock_20261021': ('안전재고 수동 백업 (2026-10-21)',
        '수동 백업', '1회성', '없음', '삭제 검토 가능'),
    'public.inventory_backup_20261116': ('재고 수동 백업 (2026-11-16)',
        '수동 백업', '1회성', '없음', '삭제 검토 가능'),
    'public.hq_bonus_log_backup_20260724': ('HQ 보정 로그 백업 (2026-07-24)',
        '수동 백업', '1회성', '없음', '삭제 검토 가능'),
    # ──────────────────────── sbz: 동기화/미러 ────────────────────────
    'sbz.remote_statement_uploads': ('public 명세서 업로드 복사본',
        'sync engine sync_statements', '⚠ 동기화 중단됨', '없음', 'P2 미러 정리 대상'),
    'sbz.remote_statement_rows': ('public 명세서 행 복사본',
        'sync engine sync_statements', '⚠ 동기화 중단됨', '없음', 'P2 미러 정리 대상'),
    'sbz.sales': ('smallbiz 판매 (inventory 판매 미러 겸용)',
        'sync engine sync_sales(RS-) + smallbiz 자체 입력', '⚠ 동기화 중단됨 (마지막 11/25)',
        '없음', '⚠ stale — 최신 판매는 public.sales_records 사용. 장기 보관정책 결정 필요(P2)'),
    'sbz.sale_items': ('smallbiz 판매 상세 행',
        'sync engine + smallbiz 입력', '⚠ 동기화 중단됨', '없음', 'sbz.sales와 동일'),
    'sbz.sync_state': ('동기화 커서 (엔티티별 마지막 확인 위치)',
        'sync engine 실행 시 갱신', '동기화 실행 시', '없음', ''),
    'sbz.sync_log': ('동기화 실행 로그',
        'sync engine 실행 시 기록', '동기화 실행 시', '없음', '마지막 실행 11/27'),
    'sbz.sync_conflicts': ('양방향 동기화 충돌 기록',
        'sync engine 충돌 감지 시', '동기화 실행 시', '없음', '0행 또는 거의 없음'),
    'sbz.sync_item_map': ('item_code ↔ products.id 매핑',
        'sync engine이 자동 관리', '동기화 실행 시', '없음', ''),
    'sbz.sync_vendor_map': ('supplier ↔ vendors.id 매핑',
        'sync engine이 자동 관리', '동기화 실행 시', '없음', ''),
    'sbz.remote_order_seen': ('원격 발주/구매 삭제 감지 추적',
        'sync engine이 자동 관리', '동기화 실행 시', '없음', ''),
    # ──────────────────────── sbz: 자체 업무 ────────────────────────
    'sbz.products': ('smallbiz 상품 마스터',
        'sync engine sync_products + smallbiz 화면 입력', '동기화+수시', '없음', ''),
    'sbz.vendors': ('smallbiz 거래처 마스터',
        'sync engine sync_vendors + smallbiz 화면 입력', '동기화+수시', '없음', ''),
    'sbz.vendor_products': ('거래처-상품 연결', 'smallbiz 화면 입력', '수시', '없음', ''),
    'sbz.vendor_price_history': ('거래처 단가 변동 이력', 'smallbiz 화면 입력', '수시', '없음', ''),
    'sbz.custom_field_defs': ('사용자 정의 필드', 'smallbiz 화면 설정', '수시', '없음', ''),
    'sbz.purchase_orders': ('smallbiz 발주 (PR- 실적 포함)',
        'sync engine sync_purchase_orders/purchase_exec + smallbiz 입력', '동기화+수시', '없음', ''),
    'sbz.purchase_order_items': ('smallbiz 발주 상세 행', 'smallbiz 입력/동기화', '수시', '없음', ''),
    'sbz.receipts': ('입고 헤더', 'smallbiz 입력', '수시', '없음', ''),
    'sbz.receipt_items': ('입고 상세 행', 'smallbiz 입력', '수시', '없음', ''),
    'sbz.inventory_ledger': ('smallbiz 재고 원장 (입출고 기록)',
        'sync engine sync_stock + 입출고 입력', '동기화+수시', '없음',
        '유비플러스 물리재고가 아니라 smallbiz 내부 관리용 원장'),
    'sbz.stocktakes': ('smallbiz 실사 헤더', 'smallbiz 입력', '-', '없음', '0행 — 미사용'),
    'sbz.stocktake_items': ('smallbiz 실사 행', 'smallbiz 입력', '-', '없음', '0행 — 미사용'),
    'sbz.product_lots': ('상품 로트 관리', 'smallbiz 입력', '-', '없음', '0행 — 미사용'),
    'sbz.settlements': ('정산 헤더', 'smallbiz /settle 입력', '수시', '없음', ''),
    'sbz.settlement_payments': ('정산 결제 상세', 'smallbiz 입력', '-', '없음', '0행 또는 거의 없음'),
    'sbz.daily_closes': ('일마감', 'smallbiz 입력', '수시', '없음', ''),
    'sbz.daily_close_events': ('일마감 이벤트 로그', 'smallbiz 자동', '수시', '없음', ''),
    'sbz.attachments': ('첨부파일 메타', 'smallbiz 업로드', '수시', '없음', ''),
    # ──────────────────────── sbz: 거래처 포털/명세서 ────────────────────────
    'sbz.vendor_portal_links': ('거래처 포털 접속 링크', 'smallbiz 생성', '수시', '없음', ''),
    'sbz.vendor_stock_ledger': ('거래처 관리용 재고 원장',
        '거래처 포털/smallbiz 입력', '수시', '없음',
        '유비플러스 물리재고 아님 — 거래처 관리용'),
    'sbz.vendor_stock_requests': ('거래처 재고 요청', 'smallbiz/거래처 입력', '수시', '없음', ''),
    'sbz.vendor_weekly_targets': ('거래처 주간 목표', 'smallbiz 입력', '주간', '없음', ''),
    'sbz.vendor_report_log': ('거래처 리포트/메일 발송 기록', 'smallbiz 자동', '수시', '없음', ''),
    'sbz.vendor_biz_profiles': ('거래처 사업자 프로필', 'smallbiz/거래처 입력', '수시', '없음', ''),
    'sbz.vendor_statements': ('거래처 명세서 제출본', '거래처 포털 제출', '수시', '없음', ''),
    'sbz.vendor_corrections': ('명세서 정정 요청/처리', 'smallbiz/거래처', '수시', '없음', ''),
    'sbz.vendor_statement_requests': ('명세서 제출 요청', 'smallbiz 생성', '수시', '없음', ''),
    'sbz.vendor_stmt_shares': ('명세서 공유 링크', 'smallbiz 생성', '수시', '없음', ''),
    # ──────────────────────── sbz: 유니폼 ────────────────────────
    'sbz.uniform_items': ('유니폼 품목', 'smallbiz 수기/엑셀 이관', '수시', '없음', ''),
    'sbz.uniform_staff': ('유니폼 대상 직원', 'smallbiz 입력', '수시', '없음', ''),
    'sbz.uniform_issues': ('유니폼 지급 기록', 'smallbiz 입력', '수시', '없음', ''),
    'sbz.uniform_ledger': ('유니폼 재고 원장', 'smallbiz 입력', '수시', '없음', ''),
    'sbz.uniform_catalog': ('유니폼 카탈로그(엑셀 이관)', 'uniform_excel.py apply_import', '엑셀 이관 시', '없음', ''),
    'sbz.uniform_size_options': ('유니폼 사이즈 옵션', '엑셀 이관', '엑셀 이관 시', '없음', ''),
    'sbz.uniform_rules': ('유니폼 지급 규칙', '엑셀 이관', '엑셀 이관 시', '없음', ''),
    'sbz.uniform_process_notes': ('유니폼 처리 메모', '엑셀 이관', '엑셀 이관 시', '없음', ''),
    'sbz.uniform_orders': ('유니폼 발주(엑셀 이관)', '엑셀 이관', '엑셀 이관 시', '없음', ''),
    'sbz.uniform_order_lines': ('유니폼 발주 상세', '엑셀 이관', '엑셀 이관 시', '없음', ''),
    'sbz.uniform_imports': ('유니폼 엑셀 이관 이력', '엑셀 이관 시 기록', '엑셀 이관 시', '없음', ''),
    # ──────────────────────── sbz: 예산/지점 ────────────────────────
    'sbz.branch_budget': ('지점별 예산',
        'smallbiz /budget 화면 저장 (실적은 public 원본 직접 읽음)', '수시', '없음', ''),
    'sbz.branch_target': ('지점별 목표', 'smallbiz 입력', '수시', '없음', ''),
    'sbz.branch_share': ('지점 현황 공유 토큰', 'smallbiz 생성', '수시', '없음', ''),
    'sbz.branch_share_access': ('지점 공유 링크 접속 기록', '공유 링크 접속 시 smallbiz 자동 기록', '실시간', '없음', ''),
    # ──────────────────────── sbz: 계정/시스템 ────────────────────────
    'sbz.users': ('smallbiz 사용자', 'smallbiz 관리', '수시', '없음', ''),
    'sbz.roles': ('smallbiz 역할', 'smallbiz 관리', '수시', '없음', ''),
    'sbz.sessions': ('smallbiz 세션', '로그인 시', '실시간', '없음', ''),
    'sbz.branches': ('smallbiz 지점 정보', 'smallbiz 관리', '수시', '없음', ''),
    'sbz.settings': ('smallbiz 설정', 'smallbiz 관리', '수시', '없음', ''),
    'sbz.setting_history': ('설정 변경 이력', 'smallbiz 자동', '수시', '없음', ''),
    'sbz.audit_log': ('smallbiz 감사 로그', 'smallbiz 자동 기록', '실시간', '없음', ''),
    'sbz.login_attempts': ('로그인 시도 기록', 'smallbiz 자동', '실시간', '없음', ''),
    'sbz.business_info': ('사업자 정보', 'smallbiz 설정', '수시', '없음', ''),
    'sbz.mail_log': ('메일 발송 기록 (PoPose 발주 메일 등)',
        'smallbiz 메일 발송 시 기록', '수시', '없음', ''),
    'sbz.notifications': ('smallbiz 내부 알림', 'smallbiz 자동', '수시', '없음', ''),
    'sbz.inquiries': ('smallbiz 문의', '사용자 작성', '수시', '없음', ''),
    'sbz.import_jobs': ('데이터 가져오기 작업', 'smallbiz 가져오기 실행', '수시', '없음', ''),
    'sbz.import_mappings': ('가져오기 필드 매핑', 'smallbiz 설정', '-', '없음', '0행 또는 거의 없음'),
    'sbz.undo_actions': ('실행취소 스냅샷', 'smallbiz 작업 시 자동', '수시', '없음', ''),
    'sbz.app_meta': ('앱 메타 정보', 'smallbiz 시스템', '-', '없음', ''),
    'sbz.schema_migrations': ('스키마 마이그레이션 이력', 'smallbiz 마이그레이션', '배포 시', '없음', ''),
    'sbz.saved_views': ('저장된 조회 조건', 'smallbiz 사용자 저장', '수시', '없음', ''),
    'sbz.backup_snapshots': ('백업 스냅샷', 'smallbiz 백업 기능', '수시', '없음', ''),
}


RETENTION_OVERRIDES = {
    'public.scan_log': {'label': '40일', 'days': 40, 'date_column': 'scanned_at'},
    'public.adjustment_log': {'label': '100일', 'days': 100, 'date_column': 'adjusted_at'},
    'public.notification_events': {'label': '100일', 'days': 100, 'date_column': 'created_at'},
    'public.purchase_tracking_snapshot': {'label': '2026년 12월까지', 'days': 180, 'date_column': 'created_at'},
    'public.raw_inventory_history': {'label': '90일', 'days': 90, 'date_column': 'synced_at'},
    'public.external_ingest_receipts': {'label': '90일', 'days': 90, 'date_column': 'received_at'},
    'public.scan_view_log': {'label': '30일', 'days': 30, 'date_column': 'viewed_at'},
    'public.scan_probe_log': {'label': '7일', 'days': 7, 'date_column': 'probed_at'},
    'public.security_csp_reports': {'label': '30일', 'days': 30, 'date_column': 'created_at'},
    'public.login_history': {'label': '90일', 'days': 90, 'date_column': 'logged_in_at'},
    'public.inventory_orphan_cleanup_log': {'label': '7일', 'days': 7, 'date_column': 'run_at'},
    'public.safety_stock_daily_snapshot': {'label': '2026년 12월까지', 'days': 60, 'date_column': 'snapshot_date'},
    'public.purchase_history': {'label': '무제한(아카이브 예정)', 'days': None, 'date_column': 'registered_at'},
    'public.purchase_link': {'label': '무제한(smallbiz 중복제거 대체 전까지 유지)', 'days': None, 'date_column': 'created_at'},
    'public.parsed_order_mails': {'label': '보관기한 미정(아카이브 검토)', 'days': None, 'date_column': 'parsed_at'},
    'public.payment_records': {'label': '100일', 'days': 100, 'date_column': 'pay_date'},
    'public.payment_sync_log': {'label': '100일', 'days': 100, 'date_column': 'target_date'},
    'public.payment_slot_state': {'label': '100일', 'days': 100, 'date_column': 'pay_date'},
    'public.sales_excluded_summary': {'label': '365일', 'days': 365, 'date_column': 'sale_date'},
    'public.stock_closing_saves': {'label': '100일', 'days': 100, 'date_column': 'close_date'},
    'public.closing_change_records': {'label': '1년', 'days': 365, 'date_column': 'captured_at'},
    'public.stock_reflect_records': {'label': '1년', 'days': 365, 'date_column': 'captured_at'},
    'public.login_security': {'label': '90일', 'days': 90, 'date_column': 'updated_at'},
    'public.stock_closing_lines': {'label': '부모 마감 100일에 연동 삭제', 'days': 100, 'date_column': 'close_date'},
    'public.eod_alert_log': {'label': '30일', 'days': 30, 'date_column': 'alerted_at'},
    'public.sales_records': {'label': '365일', 'days': 365, 'date_column': 'sale_date'},
    'public.purchase_records': {'label': '무제한', 'days': None, 'date_column': 'purchase_datetime'},
    'public.stock_daily_snapshot': {'label': '임시 보관 — 마감 확정 시 삭제, 미사용분 약 1일', 'days': 1, 'date_column': 'snap_date'},
    'public.receipt_ocr_jobs': {'label': '30일', 'days': 30, 'date_column': 'created_at'},
    'public.receipt_ocr_results': {'label': '30일', 'days': 30, 'date_column': 'created_at'},
    'public.receipt_ocr_corrections': {'label': '1년', 'days': 365, 'date_column': 'created_at'},
    'public.scan_pending_confirm': {'label': '1일 (토큰 10분 만료, 고아 행 정리)', 'days': 1, 'date_column': 'created_at'},
}

MEASURE_SKIP_REASONS = {
    'public.monthly_sales_actual': '월별 집계를 DELETE+INSERT로 재계산',
    'public.monthly_purchase_actual': '월별 집계를 DELETE+INSERT로 재계산',
    'public.monthly_branch_case_actual': '월별 집계를 DELETE+INSERT로 재계산',
    'public.raw_inventory': '최신 스냅샷을 차분 UPSERT/누락분 삭제로 교체',
    'public.inventory': '현재 재고값을 UPDATE',
    'public.hq_bonus_log': '현재 보정 상태를 UPDATE',
    'public.scan_pending_confirm': '처리 후 삭제되는 임시 행',
    'public.stock_daily_snapshot': '마감 확정 시 삭제되는 임시 스냅샷',
    'public.page_presence': '현재 접속 상태를 덮어씀',
    'public.system_settings': '설정값을 덮어씀',
    'public.sessions': '로그인 상태는 만료/삭제됨',
    'sbz.sessions': '로그인 상태는 만료/삭제됨',
    'sbz.sync_state': '동기화 커서를 덮어씀',
}

EVENT_COLUMN_PRIORITY = [
    'created_at', 'occurred_at', 'run_at', 'logged_in_at', 'initialized_at',
    'scanned_at', 'viewed_at', 'probed_at', 'adjusted_at', 'synced_at',
    'applied_at', 'sent_at', 'answered_at', 'read_at', 'alerted_at',
    'deleted_at', 'logged_at', 'uploaded_at', 'saved_at', 'closed_at',
    'recorded_at', 'selected_at', 'parsed_at', 'registered_at', 'mapped_at',
    'detected_at', 'changed_at', 'issued_at', 'received_at', 'sold_at', 'accessed_at',
    'pay_datetime', 'sale_datetime', 'purchase_datetime', 'order_datetime',
    'snapped_at', 'sale_date', 'pay_date', 'close_date', 'count_date',
    'snap_date', 'snapshot_date', 'stmt_date', 'order_date', 'target_date',
    'eval_date', 'request_date', 'taken_at',
]

METRIC_COLUMN_OVERRIDES = {
    'public.safety_stock_daily_snapshot': 'snapshot_date',
    'public.stock_daily_snapshot': 'snap_date',
    'public.hq_bonus_log': 'hq_date',
    'public.rollup_dirty_month': 'requested_at',
}

METRIC_JOIN_PARENTS = {
    'public.receipt_entry_lines': ('public.receipt_entries', 'entry_id', 'created_at'),
    'public.inquiry_photos': ('public.inquiries', 'inquiry_id', 'created_at'),
    'public.eval_criteria_option': ('public.eval_criteria', 'criteria_id', 'created_at'),
    'public.survey_question_option': ('public.survey_question', 'question_id', 'created_at'),
    'public.vendor_evaluation_answer': ('public.vendor_evaluation_v2', 'evaluation_id', 'created_at'),
    'public.permission_template_item': ('public.permission_template', 'template_id', 'created_at'),
    'sbz.sale_items': ('sbz.sales', 'sale_id', 'created_at'),
    'sbz.purchase_order_items': ('sbz.purchase_orders', 'po_id', 'created_at'),
    'sbz.receipt_items': ('sbz.receipts', 'receipt_id', 'created_at'),
    'sbz.stocktake_items': ('sbz.stocktakes', 'stocktake_id', 'created_at'),
}


DOMAIN_ORDER = [
    '재고/QR',
    '판매/결제',
    '구매/발주',
    '집계/영구 롤업',
    '안전재고/자동발주',
    '마감/실사/영수증',
    '명세서/정산',
    '마스터 데이터',
    '소통/평가/설문',
    '알림/메시지',
    '계정/권한/시스템',
    'smallbiz 동기화/미러',
    'smallbiz 매입/재고',
    'smallbiz 거래처/명세서',
    'smallbiz 유니폼',
    'smallbiz 예산/지점',
    'smallbiz 계정/시스템',
    '운영/백업/로그',
]

_DOMAIN_PUBLIC_EXACT = {
    'raw_inventory': '재고/QR', 'raw_inventory_history': '재고/QR',
    'raw_inventory_sync_state': '재고/QR', 'external_ingest_receipts': '운영/백업/로그',
    'inventory': '재고/QR', 'items': '재고/QR', 'adjustment_log': '재고/QR',
    'hq_bonus_log': '재고/QR',
    'product_lead_time': '안전재고/자동발주', 'order_cycle_vendor_rule': '안전재고/자동발주',
    'purchase_order_monthly_exception': '안전재고/자동발주',
    'purchase_order_branch_exception': '안전재고/자동발주',
    'product_branch_order_exclusion': '안전재고/자동발주',
    'purchase_records': '구매/발주', 'purchase_history': '구매/발주',
    'purchase_link': '구매/발주', 'purchase_tracking_snapshot': '구매/발주',
    'parsed_order_mails': '구매/발주',
    'monthly_sales_actual': '집계/영구 롤업', 'monthly_purchase_actual': '집계/영구 롤업',
    'monthly_branch_case_actual': '집계/영구 롤업', 'rollup_dirty_month': '집계/영구 롤업',
    'product_master': '마스터 데이터', 'vendor_master': '마스터 데이터',
    'accounts': '계정/권한/시스템', 'sessions': '계정/권한/시스템',
    'login_history': '계정/권한/시스템', 'trusted_devices': '계정/권한/시스템',
    'device_registration_codes': '계정/권한/시스템', 'device_auth_pending': '계정/권한/시스템',
    'auto_login_tokens': '계정/권한/시스템',
    'system_settings': '계정/권한/시스템', 'menu_permission': '계정/권한/시스템',
    'page_presence': '계정/권한/시스템', 'cron_failure_log': '계정/권한/시스템',
    'fallback_payloads': '운영/백업/로그', 'inventory_orphan_cleanup_log': '운영/백업/로그',
    'bak_safety_stock_20261021': '운영/백업/로그', 'inventory_backup_20261116': '운영/백업/로그',
    'hq_bonus_log_backup_20260724': '운영/백업/로그',
}

_DOMAIN_SBZ_EXACT = {
    'sales': 'smallbiz 동기화/미러', 'sale_items': 'smallbiz 동기화/미러',
    'products': 'smallbiz 매입/재고', 'vendors': 'smallbiz 매입/재고',
    'vendor_products': 'smallbiz 매입/재고', 'vendor_price_history': 'smallbiz 매입/재고',
    'custom_field_defs': 'smallbiz 매입/재고',
}


def table_domain(key: str) -> str:
    """DB 관리 화면에서 사용할 기능 영역. 새 테이블은 보수적으로 운영/시스템 영역에 둔다."""
    schema, table = split_table_key(key)
    if schema == 'public':
        if table in _DOMAIN_PUBLIC_EXACT:
            return _DOMAIN_PUBLIC_EXACT[table]
        if table.startswith(('scan_', 'qr_')):
            return '재고/QR'
        if table.startswith(('sales_', 'payment_')):
            return '판매/결제'
        if table.startswith(('safety_stock', 'eod_alert')):
            return '안전재고/자동발주'
        if table.startswith(('stock_closing', 'closing_', 'receipt_', 'daily_stocktake', 'stocktake_')) or table == 'stock_daily_snapshot':
            return '마감/실사/영수증'
        if table.startswith('statement_'):
            return '명세서/정산'
        if table.startswith(('notice', 'survey_', 'qna_', 'inquir', 'vendor_evaluation', 'eval_')):
            return '소통/평가/설문'
        if table.startswith(('teams_', 'push_', 'notification_')):
            return '알림/메시지'
        if table.startswith(('permission_', 'login_', 'system_', 'page_', 'cron_')):
            return '계정/권한/시스템'
        return '운영/백업/로그'
    if schema == 'sbz':
        if table in _DOMAIN_SBZ_EXACT:
            return _DOMAIN_SBZ_EXACT[table]
        if table.startswith(('remote_', 'sync_')):
            return 'smallbiz 동기화/미러'
        if table.startswith('uniform_'):
            return 'smallbiz 유니폼'
        if table.startswith('branch_'):
            return 'smallbiz 예산/지점'
        if table.startswith('vendor_'):
            return 'smallbiz 거래처/명세서'
        if table.startswith(('purchase_order', 'receipt', 'inventory_', 'stocktake', 'product_lots', 'settlement', 'daily_close', 'attachment')):
            return 'smallbiz 매입/재고'
        return 'smallbiz 계정/시스템'
    return '운영/백업/로그'


def domain_sort_index(domain: str) -> int:
    try:
        return DOMAIN_ORDER.index(domain)
    except ValueError:
        return len(DOMAIN_ORDER)


DEFAULT_ANNOTATION = ('(분류 필요)', '-', '-', '-', '')


def split_table_key(key: str):
    schema, _, table = str(key or '').partition('.')
    return schema or 'public', table


def get_annotation(key: str) -> dict:
    raw = TABLE_ANNOTATIONS.get(key, DEFAULT_ANNOTATION)
    retention = get_retention_info(key)
    return {
        'meaning': raw[0],
        'usage': raw[1],
        'frequency': raw[2],
        'retention': retention['label'],
        'retention_days': retention.get('days'),
        'retention_date_column': retention.get('date_column') or '',
        'note': raw[4],
        'domain': table_domain(key),
    }


def get_retention_info(key: str) -> dict:
    if key in RETENTION_OVERRIDES:
        return dict(RETENTION_OVERRIDES[key])
    raw = TABLE_ANNOTATIONS.get(key, DEFAULT_ANNOTATION)
    label = str(raw[3] or '없음')
    days = None
    import re
    m = re.match(r'^\s*(\d+)\s*일', label)
    if m:
        days = int(m.group(1))
    return {'label': label, 'days': days, 'date_column': ''}


def measure_skip_reason(key: str) -> str:
    return MEASURE_SKIP_REASONS.get(key, '')


def metric_column_override(key: str) -> str:
    return METRIC_COLUMN_OVERRIDES.get(key, '')


def metric_join_parent(key: str):
    return METRIC_JOIN_PARENTS.get(key)

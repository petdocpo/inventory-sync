# 함수 인덱스 (80줄 이상 또는 라우트 핸들러)

| 함수 | 위치 | 크기 | 설명 |
|---|---|---|---|
| daily_stocktake_page | main.py:7122 | 1431 | 재고 실사 — 날짜/거래처/품류 선택 후 소모품 제외 품목 실사 수량 입력·저장. 마스터는 지점 선택 후 실사 가능. |
| init_db | main.py:2392 | 827 |  |
| render_page | main.py:4118 | 810 | 공통 레이아웃 — 상단 타이틀 + 하단 메뉴 포함 |
| purchase_order_product_settings_page | main.py:24477 | 668 |  |
| master_teams_webhook_page | main.py:19635 | 649 |  |
| master_survey_questions_page | main.py:15973 | 544 |  |
| stock_closing_page | main.py:5848 | 508 | 재고 마감 — 날짜별 QR 입·출고 스캔 목록, QR 재고, 유비플러스 재고, 실사 수량 저장/마감, 오차 |
| survey_write_page | main.py:14454 | 444 |  |
| closing_page | main.py:31547 | 424 |  |
| _compute_purchase_order_candidates | main.py:23331 | 407 | 지점x상품 조합별 발주 대상 여부 판정 + 주간/월간 분류 + 최종 발주수량 계산. |
| master_page | main.py:21502 | 367 |  |
| _stmt_detail_html | main.py:41331 | 337 |  |
| purchase_tracking_status_page | main.py:26433 | 330 |  |
| master_cron_manage_page | main.py:40149 | 322 |  |
| safety_stock_page | main.py:39419 | 319 |  |
| master_survey_list_page | main.py:15361 | 309 |  |
| dashboard | main.py:10836 | 294 | 대시보드 — 불일치 품목만 표시 |
| master_survey_responses_page | main.py:16723 | 293 |  |
| closing_changes_page | main.py:32006 | 281 | 마감 후 결제내역 정정 반영 확인 — 마감 스냅샷은 바꾸지 않고 읽기 전용으로 비교한다. |
| master_branch_manage_page | main.py:17651 | 261 |  |
| adjust_get | main.py:12561 | 248 |  |
| master_custom_channel_page | main.py:18037 | 241 |  |
| master_db_admin_page | main.py:22347 | 234 |  |
| vendor_eval_page | main.py:13086 | 233 |  |
| _closing_cash_html | main.py:30916 | 230 | 현금시재 입력 카드 — 영수증 사진 올리기 아래에 표시. |
| _fetch_and_process_s3_csv | main.py:27267 | 220 | S3의 유비플러스 재고현황 CSV를 다운로드하여 재고수불부 형식과 동일하게 파싱/반영 |
| stock_closing_verify | main.py:6359 | 218 | 마감 후 유비플러스 재고 반영 확인 — 마감 시점 UPS vs 현재 UPS(15분 주기 갱신) vs 실사수량 비교. |
| closing_verify_preview | main.py:34717 | 216 | 엑셀 업로드 -> 일자별 현재 수신본과 비교 미리보기. DB에는 아무것도 쓰지 않는다. |
| survey_edit_page | main.py:15085 | 215 |  |
| qr_page | main.py:11559 | 214 |  |
| master_stocktake_detail_page | main.py:27803 | 213 |  |
| safety_stock_compare_page | main.py:38972 | 193 |  |
| scan_done | main.py:12267 | 192 | 스캔 완료 화면 (읽기 전용). scan_log를 조회만 하며 재고를 절대 변경하지 않는다. |
| master_notice_detail | main.py:1360 | 189 |  |
| master_vendor_eval_page | main.py:13775 | 188 |  |
| master_notification_settings_page | main.py:19449 | 184 |  |
| survey_submit | main.py:14901 | 181 |  |
| _db_admin_collect_overview | main.py:22003 | 179 |  |
| purchase_order_settings_guide | main.py:25258 | 179 | 발주 규칙 설명 페이지 — 품번별로 실제 적용되는 예외 변수(소모품/미발주/리드타임/MOQ/월예외 등)를 시각화. |
| master_daily_stocktake_page | main.py:9510 | 178 | 마스터 > 지점 재고 실사 결과 목록 |
| _process_raw_upload_master | main.py:37021 | 175 | 마스터 전용 — 헤더가 2행에 있고 컬럼명이 다른 '재고수불부' 형식 처리 |
| purchase_tracking_page | main.py:22899 | 173 |  |
| _process_raw_upload | main.py:37198 | 172 |  |
| _fetch_and_process_purchase_records_csv | main.py:35931 | 171 | 구매내역 CSV를 외부 소스(URL)에서 다운로드하여 자동 반영. URL은 PURCHASE_RECORDS_CSV_URL 환경변수로 지정. |
| _process_product_master_csv_text | main.py:36641 | 171 | 상품마스터 CSV 텍스트를 product_master에 upsert (pull/push 공용). |
| master_survey_responses_export | main.py:17249 | 166 |  |
| master_data_page | main.py:22585 | 166 |  |
| scan_log_page | main.py:12913 | 165 |  |
| daily_stocktake_test | main.py:8638 | 164 | 재고 실사 연습 페이지 — 가짜 데이터로 입력→오차계산→저장/마감 흐름을 실제 저장 없이 체험 |
| inventory_page | main.py:11135 | 163 |  |
| statement_check_month_page | main.py:41805 | 162 | 월별 거래명세서 ↔ 발주내역 대조 요약. |
| master_sc_estimate_test | main.py:6646 | 161 | 오차 추정 미리보기 — 텍스트 추정 vs 타임라인 2행 표시 비교용 테스트 페이지 (마스터 전용) |
| eval_criteria_page | main.py:20613 | 157 |  |
| _sync_payment_records | main.py:29436 | 155 | 결제내역 CSV를 받아 payment_records에 슬롯별 스냅샷으로 적재하고, 100일 지난 데이터를 삭제한다. |
| purchase_history_page | main.py:2236 | 154 |  |
| master_stocktake_result_page | main.py:28067 | 152 |  |
| master_notice_create_form | main.py:1183 | 150 |  |
| stock_closing_save | main.py:6810 | 148 | 재고 마감 저장(임시저장)/마감 — 스캔·QR재고·유비플러스 재고는 서버가 다시 계산, 화면에서는 실사 수량만 받음 |
| safety_stock_tracking_page | main.py:24026 | 147 |  |
| _sync_payment_latest | main.py:29614 | 147 | 결제내역 최신본(슬롯 L)을 15분 주기로 적재한다. S3와 PC fallback을 신선도로 중재한다. |
| safety_stock_compare_apply | main.py:39168 | 144 | 선택한 추천값을 실제 안전재고에 반영한다. |
| vendor_eval_edit_page | main.py:13468 | 143 |  |
| _cleanup_orphan_inventory | main.py:27037 | 143 | 이번에 raw_inventory가 갱신된 지점들에 한해, raw에 없는 inventory 행을 정리. |
| statement_check_aliases_page | main.py:41970 | 140 | 명세서 품목 ↔ 상품 별칭 DB 관리 (거래처 필터 + 인라인 수정). |
| _security_page_html | main.py:21284 | 139 |  |
| _stock_closing_live_items | main.py:5519 | 138 | 선택 날짜(KST 00~24시)의 QR 입·출고 스캔 합계 + QR 재고 + 유비플러스 재고. QR DB(inventory) 등록 상품만. |
| _cash_book_collect | main.py:32805 | 134 | month 'YYYY-MM' 의 지점×일자 현금 장부 데이터 수집. |
| _stmt_import_file | main.py:42157 | 133 | 명세서 파일 1개를 파싱·매칭·DB 저장 → (uid, err, n_rows). |
| purchase_order_preview_page | main.py:24217 | 130 |  |
| qr_print_page | main.py:37772 | 130 | 선택된 품목들의 QR을 즉석 생성해 A4 인쇄용 그리드로 렌더링. 파일 저장 없음. |
| _stmt_parse_xlsx | main.py:40849 | 128 | 엑셀 명세서 파싱 → (rows, meta). rows: dict 리스트. |
| _eod_alert_candidates | main.py:18768 | 127 | 긴급발주 알럿 대상 계산 — 화요일 발주→목요일 도착 주기 기준, 수요일 전 소진 예상 지점×품번. |
| master_stocktake_result_export | main.py:28309 | 127 |  |
| _select_stocktake_items | main.py:27552 | 125 |  |
| master_login_history_page | main.py:17525 | 124 |  |
| stock_closing_status_page | main.py:10710 | 121 | 재고 마감 현황 — 마스터가 일자를 선택해 지점별 제출/미제출 확인, 지점을 누르면 세부 내역(/stock-closing)으로 이동 |
| _sc_run_reminder | main.py:10447 | 120 | 미제출 지점 알림 + 오차(불일치) 지점 알림. mode='auto'는 자동 발송 스위치 설정을 따르고, |
| closing_cash_book_page | main.py:32986 | 119 | 월별 현금 장부 — 월마감 '현금입출내역' 양식. 본사(마스터/hq) 전용. |
| _sync_sales_latest | main.py:28809 | 118 | 최근 14일 판매내역 rolling 재적재 — 로컬 PC 추출본을 주본, 일별 S3를 백업으로 사용. |
| cron_send_eod_alert | main.py:19090 | 117 | 긴급발주 알럿 일일 발송 (cron-job.org 매일 10:00 호출). |
| closing_cash_save | main.py:32674 | 114 | 현금시재 저장: 실제 시재 + 수기 행(기타 입금/시재 사용)을 지점×일자 단위로 교체 저장. |
| _process_vendor_master_csv_text | main.py:36887 | 114 | 유비플러스 구매처(Tb_Company) CSV를 vendor_master에 upsert. |
| master_vendor_eval_summary | main.py:14089 | 112 |  |
| survey_list_page | main.py:14341 | 111 |  |
| purchase_tracking_status_export | main.py:26766 | 111 |  |
| cron_fallback_status | main.py:36455 | 110 | PC watchdog용 — job별 마지막 성공 시각 + 대기 중인 fallback 페이로드 목록. |
| closing_save | main.py:33207 | 109 | 마감 저장: 영수증 값 입력 필수, 불일치 행은 메모 필수. 저장하면 그 시점의 값이 고정된다. |
| purchase_order_new_product_guide | main.py:25148 | 107 | 신규 상품 온보딩 — 유비플러스 동기화로 새 상품이 들어왔을 때 확인·설정할 항목 안내 |
| master_webhook_send_log_page | main.py:17417 | 106 |  |
| master_stocktake_page | main.py:27694 | 106 |  |
| _compute_purchase_tracking_snapshot | main.py:35729 | 106 | 지점×상품명별 A(실제간격) vs B(리드타임) 비교, 주간 스냅샷 계산 및 저장 |
| scan_dup | main.py:12094 | 104 | 중복 확인 화면 (읽기 전용). 이 주소를 새로고침해도 재고는 변경되지 않는다. |
| _compute_safety_recommendations | main.py:38715 | 104 | 판매내역 기준 안전재고 추천값 계산(읽기 전용). |
| master_daily_stocktake_export | main.py:9691 | 103 | 재고 실사 결과 엑셀 다운로드 — 저장된 라인 전체 (지점/날짜/선택 save_id 필터 적용). |
| _apply_hq_targets | main.py:74 | 102 |  |
| _compare_po_with_legacy | main.py:38146 | 102 | 기존 양식(legacy)과 시스템 산출을 (지점, 상품명) 기준으로 비교. |
| raw_upload_page | main.py:24352 | 101 |  |
| safety_stock_compare_export | main.py:39315 | 101 | 판매 기반 비교 결과를 엑셀로 내려받는다(화면과 같은 조회·필터 조건, 건수 제한 없음). |
| purchase_order_product_master_save | main.py:25856 | 100 |  |
| purchase_order_product_master_upload | main.py:26228 | 98 |  |
| _cl_run_reminder | main.py:35123 | 97 | 미제출·불일치 알림. mode='auto'는 스위치 설정을 따르고, 'test'는 스위치 무관 테스트 채널+메일만. |
| generate_qr_bytes | main.py:11391 | 96 | QR 코드를 메모리에서 생성 + 하단에 상품명(최대 3줄 자동 줄바꿈)/입출고 라벨 삽입 |
| closing_cash_book_xlsx | main.py:33108 | 96 | 현금 장부 엑셀 다운로드 — '현금입출내역' 양식. |
| closing_payments_page | main.py:34350 | 96 | 결제내역 보기: 해당 지점·일자의 결제 건을 시간순으로 보여 준다(보관 기간 동안 조회 가능). |
| statement_check_save | main.py:42434 | 96 |  |
| _capture_safety_stock_snapshot | main.py:23762 | 95 | 자동/수동 안전재고 계산 결과를 하루 1회 스냅샷으로 저장한다. |
| purchase_tracking_history_page | main.py:26879 | 94 |  |
| _process_lead_time_upload | main.py:35836 | 94 | 상품별 리드타임/MOQ(단위)/소모품여부 엑셀 업로드 처리 — 헤더 2행, 상품명 기준 UPSERT |
| vendor_master_page | main.py:14204 | 93 |  |
| purchase_order_product_master_bulk_save | main.py:25958 | 93 |  |
| _parse_sales_xlsx | main.py:28929 | 93 | 판매내역 엑셀(.xlsx) -> (rows, skipped, header_row) |
| _closing_compare_table_html | main.py:31283 | 92 | 구분별 표: 결제내역(건수/금액) | 영수증 입력 값(건수/금액) | 차이(결제내역−영수증) | (메모) |
| cron_check_new_purchase | main.py:18670 | 91 |  |
| inquiry_submit | main.py:34007 | 91 | 문의 접수 — 텍스트 저장 + 사진은 Supabase 비공개 버킷에 업로드 후 Teams 알림. |
| closing_receipt_save | main.py:32380 | 90 |  |
| _process_purchase_records_upload | main.py:35632 | 90 | 구매내역 엑셀 업로드 처리 — 헤더 2행, dedup UPSERT, 3개월 이전 데이터 자동 삭제 |
| raw_branch_page | main.py:37396 | 90 | 유비플러스 재고 — 지점 계정: 본인 지점만 업로드/조회, 마스터: 전체 접근 가능 (마스터 전용 화면과 별개로 지점 시점 확인용) |
| _scan_get_core | main.py:12002 | 89 |  |
| _build_purchase_order_excel | main.py:37937 | 86 | 발주 대상 -> 기존 양식 [구매정보] 시트와 동일한 컬럼(A~N)의 엑셀(bytes). |
| master_qna_detail | main.py:2003 | 84 |  |
| _closing_cash_carry | main.py:30797 | 84 | 전일 누적 시재 — 마지막 실사 시재 이후의 모든 현금흐름을 날짜별로 누적한다. |
| _stmt_list_html | main.py:41670 | 84 |  |
| master_inquiries_page | main.py:34101 | 82 | 문의 목록 — 마스터 전용. f=new 이면 새 문의만. |
| inquiry_page | main.py:33924 | 80 | 문의 등록 폼 + 본인 지점의 최근 문의 목록. |
| cron_cleanup_old_data | main.py:760 | 79 |  |
| daily_stocktake_guide | main.py:8556 | 79 | 재고 실사 온보딩 — 처음 사용하는 지점 직원/관리자용 사용법 안내 |
| master_survey_duplicate | main.py:15892 | 79 |  |
| cron_upload_purchase_approvals | main.py:36295 | 79 | PC exporter가 보낸 구매 승인 이벤트 CSV를 purchase_approvals에 upsert. |
| cron_failure_log_page | main.py:39957 | 79 |  |
| api_daily_stocktake_draft_post | main.py:9282 | 77 |  |
| cron_send_survey_unsubmitted_reminder | main.py:18529 | 77 |  |
| qna_detail_page | main.py:1756 | 76 |  |
| login_page | main.py:5075 | 76 |  |
| daily_stocktake_close | main.py:9064 | 74 | 재고 실사 마감 — 제출값 저장 후 미입력 품목이 있으면 확인 요청, confirm_zero 시 0 입력 후 마감. |
| master_survey_question_save | main.py:16520 | 74 |  |
| survey_answer_key_page | main.py:15723 | 73 |  |
| master_vendor_eval_status | main.py:13702 | 71 |  |
| cron_send_unsubmitted_reminder | main.py:18456 | 71 |  |
| vendor_eval_submit | main.py:13322 | 69 |  |
| qna_edit_form | main.py:1835 | 68 |  |
| closing_guide_view | main.py:33799 | 65 | 마감 가이드 보기 — 로그인 사용자 누구나 열람 가능. 최신 업로드 파일을 보여 준다. |
| stock_closing_request | main.py:10315 | 64 | 재고 마감 제출 요청 팀즈 발송 — 마스터 전용. 발송 스위치가 모두 꺼져 있으면 아무것도 보내지 않는다. |
| qr_init_page | main.py:37575 | 64 |  |
| stock_closing_verify_sample | main.py:6580 | 63 | 마감 후 반영 확인 샘플 페이지 — 실제 이력이 쌓이기 전 화면 구성/판정 미리보기 (마스터 전용) |
| api_popose_po_export | main.py:9827 | 63 | 발주서 xlsx — kind=weekly|monthly|all|eod. |
| qr_init_upload_ajax | main.py:37642 | 63 |  |
| vendor_eval_edit_submit | main.py:13614 | 62 |  |
| master_test_unsubmitted_reminder | main.py:19210 | 62 |  |
| closing_upload | main.py:33647 | 62 | 영수증 사진 1장 업로드(브라우저에서 줄여서 보낸 파일). 마감 저장 전에만 가능. |
| statement_check_upload_zip | main.py:42317 | 62 | ZIP 업로드 — 내부 폴더 구조로 거래처/월 자동 인식. |
| master_vendor_eval_export | main.py:14025 | 61 |  |
| master_data_upload | main.py:22802 | 61 |  |
| cron_check_qr_raw_mismatch | main.py:18608 | 60 |  |
| purchase_order_product_master_bulk_apply | main.py:26054 | 60 | 체크된 품목들에 리드타임/MOQ/최소 안전재고 값을 일괄 적용 |
| safety_stock_upload | main.py:39778 | 60 | 고정 컬럼 위치 기반 파싱: B=지점(idx1) D=상품명(idx3) E=품번(idx4) J=지점설정재고(idx9) |
| column_defaults_save | main.py:3781 | 59 | 칼럼 표시 기본값 저장 — 마스터 전용. system_settings 'column_defaults'에 페이지별 JSON 병합. |
| qr_init_upload | main.py:37708 | 59 | 구버전 호환용 - 폼 제출 방식 (리다이렉트만) |
| cron_stock_closing_reminder | main.py:10646 | 58 | 매일 10:00(KST) 실행 — 전일 날짜 재고 마감이 미제출인 지점에 자동 발송. 자동 발송 스위치가 모두 꺼져 있으면 아무것도 하지 않는다. |
| master_survey_upload_image | main.py:17097 | 58 |  |
| master_notice_upload_image | main.py:17158 | 58 |  |
| master_teams_webhook_upload_file | main.py:20364 | 57 | 메시지 첨부용 파일을 Supabase Storage 공개 버킷에 업로드하고 공개 URL 반환. |
| master_qr_generate_bulk | main.py:38627 | 57 |  |
| survey_edit_submit | main.py:15303 | 56 |  |
| master_survey_target_list_upload | main.py:17039 | 56 |  |
| qr_generate | main.py:11776 | 55 |  |
| vendor_eval_history | main.py:13393 | 54 |  |
| purchase_order_verify_run | main.py:38540 | 54 |  |
| cron_backfill_payment_snapshots | main.py:845 | 53 | 기존 payment_records 이력을 final 결제 스냅샷/현금 이동 원장으로 반복 실행 가능하게 백필한다. |
| closing_receipt_view | main.py:34247 | 53 | 업로드된 영수증 사진 보기(마감 저장 전에는 삭제 가능) |
| master_test_eod_alert | main.py:18898 | 52 | 긴급발주 알럿 테스트 발송 — 실제 계산 결과를 선택 채널로만 전송. |
| purchase_order_product_master_register_new | main.py:25662 | 52 | 미등록 상품 신규 등록 (필수값 서버 검증, 지점은 '본사' 고정, 이미 있는 품번은 거부) |
| closing_verify_page | main.py:34662 | 52 | 수정 결제내역 엑셀 업로드 화면(마스터 전용). 최근 반영 기록을 보여 준다. |
| qna_list_page | main.py:1595 | 51 |  |
| qna_write_submit | main.py:1702 | 51 |  |
| closing_guide_upload | main.py:33745 | 51 | 마감 가이드 파일 업로드 — 마스터 전용. 매출/재고 마감 페이지별로 최신 파일 1개를 보여 준다. |
| notice_detail_page | main.py:1006 | 50 |  |
| qna_write_form | main.py:1649 | 50 |  |
| master_test_qr_raw_mismatch | main.py:19274 | 50 |  |
| guide_page | main.py:21141 | 50 |  |
| cron_closing_reminder | main.py:35489 | 49 | 매일 10:00(KST) 실행 — 전일 매출 마감 미제출·불일치 지점 자동 발송. |
| statement_check_export | main.py:42382 | 49 | 별칭 DB / 업로드 내역 엑셀 다운로드. |
| push_subscribe | main.py:2131 | 48 |  |
| purchase_tracking_upload_sales | main.py:29025 | 48 |  |
| closing_row_order_save | main.py:32519 | 48 | 지점별 비교표 행 순서 저장(JSON). 지점 계정은 자기 지점만 변경 가능(_closing_resolve_branch가 강제). |
| cron_check_external_data_freshness | main.py:36404 | 48 | 4대 외부수신 데이터의 최신성 검사 — 기준 초과 시 Teams/이메일 실패 알림. |
| login_submit | main.py:5154 | 47 |  |
| daily_stocktake_save | main.py:9015 | 46 | 재고 실사 저장 — 서버에서 품목·재고값 재계산, 실사 수량만 받음. 품목별 upsert라 필터 상태 저장도 안전. 마감된 실사는 거부. |
| daily_stocktake_reopen | main.py:9141 | 46 | 마감 해제 — 마스터 전용. 해제자/시각 기록. |
| purchase_order_vendor_rule_save | main.py:26163 | 46 | 거래처별 발주 방식 규칙 추가/수정 (신 모드 order_cycle_mode='new'에서만 적용). |
| cron_fallback_ingest | main.py:36115 | 46 | PC fallback 수집기가 올린 CSV를 저장 — 다음 sync 크론 실행 때 S3 대신 소비된다. |
| qr_download | main.py:11490 | 45 | QR 이미지를 즉석에서 생성해 반환 (파일 저장 없이 동작, Vercel 호환) |
| master_data_add | main.py:22754 | 45 |  |
| master_stocktake_save | main.py:28019 | 45 |  |
| closing_receipt_page | main.py:32332 | 45 |  |
| notice_list_page | main.py:959 | 44 |  |
| master_survey_question_reorder | main.py:16596 | 44 |  |
| cron_send_scheduled_messages | main.py:18410 | 44 |  |
| pwa_service_worker | main.py:20995 | 44 |  |
| closing_image_delete | main.py:34303 | 44 | 영수증 사진 삭제(마감 저장 전에만 가능) |
| cron_closing_changes_capture | main.py:35442 | 44 | 매일 01:00(KST) 실행 — 최근 8일 이내 마감 건의 '마감 후 변동' 상태를 자동 기록. |
| master_notice_list | main.py:1137 | 43 |  |
| closing_draft_save | main.py:32473 | 43 | 마감 전 영수증 입력 값과 메모 자동 저장(JSON). 결제내역 최신 여부도 함께 돌려준다. |
| api_presence_heartbeat | main.py:9438 | 42 | 페이지 동시편집 하트비트 — {page, scope_key, name?}를 upsert. scope_key는 페이지별 범위(예: 지점|날짜). |
| statement_check_alias_update | main.py:42113 | 42 | 별칭 DB 항목 수정 (id 기준). |
| scan_post | main.py:12515 | 41 |  |
| master_test_purchase_new | main.py:19326 | 40 |  |
| master_teams_webhook_broadcast | main.py:20424 | 40 |  |
| safety_stock_tracking_export | main.py:24176 | 38 |  |
| purchase_order_preview_export | main.py:38026 | 38 |  |
| api_daily_stocktake_draft_get | main.py:9242 | 37 |  |
| daily_stocktake_delete | main.py:9362 | 37 | 실사 기록 삭제 — 마스터 전용. 저장 헤더와 라인을 함께 삭제 (되돌릴 수 없음). |
| master_qna_list | main.py:1964 | 36 |  |
| scan_probe | main.py:12476 | 36 | 관측 전용: 완료 화면의 JS 실행 여부/상태를 기록한다. 재고는 절대 변경하지 않는다. |
| master_cron_manage_run | main.py:40474 | 36 | 외부 데이터 수신 크론 수동 실행 (마스터 전용). 실제 크론과 동일한 함수를 직접 호출한다. |
| stock_closing_notify_toggle_branch_all | main.py:10278 | 35 | 지점별 알림 토글 전체 켜기/끄기 — 마스터 전용 (현황 목록에 보이는 지점 전체) |
| stock_closing_request_test | main.py:10570 | 35 | 제출 요청 테스트 — 발송 스위치와 무관하게 테스트 채널로만 발송 (마스터 전용) |
| stock_closing_reminder_test | main.py:10608 | 35 | 자동 알림 테스트 — 스위치와 무관하게, 미제출 지점 요약 1건을 테스트 채널로만 발송 (마스터 전용) |
| master_stocktake_result_resubmit | main.py:28250 | 35 |  |
| closing_memo_save | main.py:32602 | 35 | 불일치 행의 메모를 임시 저장한다(마감 저장 전). |
| adjust_post | main.py:12812 | 34 |  |
| master_survey_create | main.py:15799 | 34 |  |
| closing_guide_file | main.py:33881 | 34 | 가이드 파일을 로그인 확인 후 내려 준다(비공개 버킷 프록시). |
| safety_stock_save | main.py:39741 | 34 |  |
| master_cron_manage_source_url | main.py:40623 | 34 | 외부 데이터 수신 주소 변경 (마스터 전용). url이 비어 있으면 기본값으로 초기화. |
| api_page_desc | main.py:9402 | 33 | 페이지 설명글 저장 — 마스터 전용. text가 비어있으면 기본 문구로 복원. |
| stock_closing_notify_toggle | main.py:10149 | 33 | 제출 요청 발송 스위치(지점 발송/테스트 발송) 저장 — 마스터 전용 |
| scan_confirm | main.py:12201 | 33 |  |
| master_teams_webhook_save | main.py:20287 | 33 |  |
| stock_closing_notify_toggle_branch | main.py:10216 | 32 | 지점별 알림 토글 저장 — 마스터 전용 (기본 꺼짐) |
| inquiry_photo | main.py:34212 | 32 | 문의 사진 — 마스터 또는 해당 지점 계정만 열람. |
| closing_notify_toggle_branch_all | main.py:35337 | 32 | 지점별 알림 토글 전체 켜기/끄기 — 마스터 전용 |
| device_verify_submit | main.py:5241 | 31 |  |
| master_schedule_add | main.py:18347 | 31 |  |
| purchase_order_monthly_exception_save | main.py:26359 | 31 |  |
| closing_receipt_groups_save | main.py:32640 | 31 | 마감 화면 비교표의 '단말기 영수증 입력 값' 칸만 저장한다(영수증 입력 화면과 같은 데이터를 구분 단위로 갱신). |
| debug_check_service_key | main.py:660 | 30 |  |
| qna_edit_submit | main.py:1906 | 30 |  |
| api_daily_stocktake_status | main.py:9190 | 30 |  |
| master_survey_update_info | main.py:15849 | 30 |  |
| closing_image | main.py:33712 | 30 | 비공개 버킷의 영수증 사진을 로그인·권한 확인 후 내려 준다. |
| stock_closing_notify_desc | main.py:10185 | 29 | 자동 발송 설정 설명 글 저장 — 마스터 전용. 빈 값이면 기본 문구로 복귀. |
| master_survey_section_save | main.py:16642 | 29 |  |
| cron_sync_payment_records | main.py:29889 | 29 |  |
| closing_payment_status | main.py:32570 | 29 | 열어 둔 마감 화면이 보고 있는 결제내역과 서버 최신 결제내역이 다른지 확인하는 폴링 API. |
| closing_reminder_test | main.py:35372 | 28 | 자동 알림 테스트 — 스위치와 무관하게 테스트 채널·테스트 메일로만 발송 (마스터 전용) |
| cron_pull_request_pending | main.py:36237 | 28 | PC 워처 폴링용 — 가장 오래된 pending 1건 반환. 없으면 found=false. |
| master_cron_manage_toggle | main.py:40588 | 28 | 외부 데이터 수신 크론의 자동 실행 on/off (마스터 전용). system_settings에 저장. |
| master_custom_channel_broadcast | main.py:18317 | 27 |  |
| purchase_order_verify_export | main.py:38597 | 27 |  |
| statement_check_alias_save | main.py:42533 | 27 |  |
| push_update_settings | main.py:2208 | 26 |  |
| my_security_enroll | main.py:5325 | 26 |  |
| master_branch_manage_add | main.py:17915 | 26 |  |
| master_toggle_eod_alert_test | main.py:19003 | 26 | 긴급발주 알림 테스트 모드 — ON이면 크론 발송이 지점 채널 대신 테스트 채널로 감. |
| master_toggle_scan_probe | main.py:19032 | 26 | 스캔 화면 진단 로깅(scan_probe_log) on/off — system_settings['scan_probe_enabled']. |
| master_toggle_stocktake_notify | main.py:19061 | 26 | 재고실사 품목 선정 알림 on/off — system_settings['stocktake_notify_enabled']. |
| notice_popup_check | main.py:1080 | 25 |  |
| master_qna_answer | main.py:2103 | 25 |  |
| master_survey_qr | main.py:15695 | 25 | 설문 응답 링크의 QR 코드 PNG 반환. |
| master_branch_manage_update | main.py:17959 | 25 |  |
| master_toggle_eod_alert | main.py:18975 | 25 |  |
| master_toggle_unsubmitted_reminder | main.py:19368 | 25 |  |
| master_toggle_qr_raw_mismatch_teams | main.py:19395 | 25 |  |
| master_toggle_purchase_new_teams | main.py:19422 | 25 |  |
| master_draft_save | main.py:20569 | 25 |  |
| scan_log_delete | main.py:20928 | 25 |  |
| master_stocktake_result_update | main.py:28222 | 25 |  |
| api_presence_list | main.py:9483 | 24 | 현재 편집 중인 사용자 목록 — 90초 내 하트비트만 반환. |
| inventory_delete_selected | main.py:11301 | 24 |  |
| adjust_delete_logs | main.py:12849 | 24 |  |
| master_branch_manage_permissions_save | main.py:18011 | 24 |  |
| eval_criteria_option_add | main.py:20855 | 24 |  |
| ui_mock_preview | main.py:21081 | 24 | P1 디자인 시안 정적 파일 서빙. 작업장 _ui_tools/mock 에만 존재. |
| cron_pull_request_complete | main.py:36268 | 24 | PC 워처 완료 보고. body: {"id": N, "status": "done"|"error", "result": "...", "error": "..."} |
| eval_criteria_option_delete | main.py:20881 | 23 |  |
| purchase_order_eod_exception_save | main.py:26407 | 23 | 긴급발주 제외 지점 저장 — 마스터 전용. item_code 기준 전체 교체. |
| master_inquiries_read | main.py:34186 | 23 | 문의 읽음 처리 — 마스터 전용. |
| master_purchase_approvals_data | main.py:40559 | 23 | 구매 승인 이벤트 조회 — ?date=YYYY-MM-DD(기본 오늘), ?days=N으로 범위 조회도 가능. |
| notice_popup_dismiss | main.py:1108 | 22 |  |
| master_notice_update | main.py:1552 | 22 |  |
| vendor_eval_reeval_next | main.py:13678 | 22 |  |
| master_vendor_eval_delete_all | main.py:14000 | 22 |  |
| master_branch_schedule_add | main.py:20467 | 22 |  |
| master_branch_schedule_edit | main.py:20517 | 22 |  |
| master_view_as | main.py:21459 | 22 | 마스터/본사 → 지점 화면 보기 모드 시작 (읽기 전용). 세션에 view_branch_code를 기록. |
| closing_verify_apply | main.py:34962 | 22 | 미리보기에서 넘어온 숨은 페이로드를 서버에서 다시 파싱·검증하고 선택 일자만 슬롯 M으로 반영한다. |
| closing_notify_toggle | main.py:35290 | 22 | 마감 알림 스위치(미제출/불일치/지점 발송/테스트 발송) 저장 — 마스터 전용 |
| cron_sync_sales_latest | main.py:35560 | 22 |  |
| master_pull_request_status | main.py:40534 | 22 | 요청 상태 폴링용 — ?id=N이면 그 건, 없으면 최근 1건. |
| master_notice_create | main.py:1336 | 21 |  |
| vendor_master_add | main.py:14300 | 21 |  |
| eval_criteria_add | main.py:20773 | 21 |  |
| purchase_order_product_master_unhide_item | main.py:26139 | 21 | 품번 단위 숨김 해제 — 해당 item_code의 모든 product_master 행에 적용 (발주서 생성 전 검토용). |
| statement_check_upload | main.py:42293 | 21 |  |
| master_survey_answer_key_link | main.py:15672 | 20 |  |
| master_survey_question_delete | main.py:16701 | 20 |  |
| eval_criteria_delete | main.py:20818 | 20 |  |
| purchase_order_product_master_hide | main.py:26116 | 20 |  |
| push_get_settings | main.py:2186 | 19 |  |
| master_test_stocktake_announce | main.py:18953 | 19 | 재고실사 진행 안내 테스트 — 선택 채널로 [테스트] 메시지 1건 발송. |
| eval_criteria_option_edit | main.py:20907 | 19 |  |
| master_stocktake_result_delete | main.py:28288 | 19 |  |
| closing_notify_toggle_branch | main.py:35315 | 19 | 지점별 알림 토글 저장 — 마스터 전용 (기본 꺼짐). branch_key는 공백 제거 지점명. |
| notice_mark_read | main.py:1059 | 18 |  |
| qna_delete | main.py:1939 | 18 |  |
| api_qty | main.py:12891 | 18 |  |
| eval_criteria_update_info | main.py:20797 | 18 |  |
| ui_preview | main.py:21118 | 18 | 미리보기 쿠키 on/off + 방향(A/B) + 테마(light/dark) 설정. |
| master_data_delete_selected | main.py:22866 | 18 |  |
| safety_stock_delete | main.py:39841 | 18 |  |
| statement_check_page | main.py:41784 | 18 |  |
| vendor_eval_reeval_start | main.py:13449 | 17 |  |
| master_survey_responses_request_resubmit | main.py:17019 | 17 |  |
| master_survey_responses_delete | main.py:17230 | 17 |  |
| master_custom_channel_add | main.py:18281 | 17 |  |
| purchase_order_monthly_exception_list | main.py:26339 | 17 |  |
| scan_log_delete_all | main.py:20956 | 16 |  |
| master_pull_request_run | main.py:40515 | 16 | "지금 갱신" 버튼용 — 유비플러스 온디맨드 수집 요청 생성 (마스터 세션). |
| master_vendor_eval_request_resubmit | main.py:13965 | 15 |  |
| master_vendor_eval_delete | main.py:13982 | 15 |  |
| vendor_master_delete | main.py:14324 | 15 |  |
| master_view_as_exit | main.py:21484 | 15 | 지점 화면 보기 모드 종료 — 세션의 view_branch_code를 지운다. |
| cron_snapshot_safety_stock | main.py:23962 | 15 |  |
| cron_sync_payment_latest | main.py:29764 | 15 |  |
| cron_upload_product_master | main.py:36826 | 15 | PC 스크립트가 생성한 상품마스터 CSV를 직접 POST로 수신 (pull 방식의 대안). |
| cron_upload_vendor_master | main.py:37004 | 15 | PC 스크립트가 생성한 구매처(거래처) CSV를 직접 POST로 수신. |
| statement_check_alias_delete | main.py:42563 | 15 |  |
| statement_check_delete | main.py:42581 | 15 |  |
| pwa_manifest | main.py:20978 | 14 |  |
| cron_sync_sales_records | main.py:35543 | 14 |  |
| master_branch_manage_delete | main.py:17944 | 13 |  |
| master_custom_channel_delete | main.py:18301 | 13 |  |
| master_draft_delete | main.py:20597 | 13 |  |
| purchase_order_vendor_rule_delete | main.py:26212 | 13 |  |
| cron_rollup_monthly_actuals | main.py:35585 | 13 |  |
| cron_pull_request | main.py:36221 | 13 | 온디맨드 수집 요청 생성 (Bearer CRON_SECRET). body: {"job": "purchase-approvals-today"} |
| adjust_delete_all_logs | main.py:12876 | 12 |  |
| master_schedule_toggle | main.py:18381 | 12 |  |
| ui_fonts | main.py:21216 | 12 |  |
| safety_stock_tracking_backfill_december | main.py:23993 | 12 |  |
| master_stocktake_admin_reselect | main.py:27679 | 12 |  |
| raw_branch_upload | main.py:37489 | 12 | 지점 계정 업로드 — 본인 지점 데이터만 반영 (엑셀에 다른 지점 있어도 무시) |
| master_notice_delete | main.py:1577 | 11 |  |
| master_survey_toggle | main.py:15836 | 11 |  |
| master_survey_question_toggle | main.py:16687 | 11 |  |
| master_schedule_delete | main.py:18396 | 11 |  |
| master_draft_list | main.py:20555 | 11 |  |
| eval_criteria_toggle | main.py:20841 | 11 |  |
| master_security_issue_code | main.py:21436 | 11 |  |
| purchase_order_eod_exception_list | main.py:26393 | 11 | 긴급발주 제외 지점 목록 — 마스터 전용 |
| cron_compute_purchase_tracking_snapshot | main.py:27489 | 11 |  |
| closing_guide_official | main.py:33867 | 11 | 운영기획팀 공식 일마감 프로세스 가이드 PDF (repo 번들, 로그인 필요). |
| raw_upload_clear | main.py:37372 | 11 |  |
| master_qna_delete | main.py:2090 | 10 |  |
| my_security_revoke | main.py:5354 | 10 |  |
| master_survey_section_delete | main.py:16674 | 10 |  |
| master_branch_manage_permissions_get | main.py:17987 | 10 |  |
| master_branch_schedule_list | main.py:20492 | 10 |  |
| master_branch_schedule_toggle | main.py:20505 | 10 |  |
| master_branch_schedule_delete | main.py:20542 | 10 |  |
| safety_stock_tracking_capture | main.py:23980 | 10 |  |
| raw_upload_ajax | main.py:26975 | 10 |  |
| safety_stock_delete_all | main.py:39862 | 10 |  |
| purchase_history_delete | main.py:692 | 9 |  |
| purchase_history_update_quantity | main.py:704 | 9 |  |
| cron_parse_order_mails | main.py:716 | 9 | 폐기된 발주 메일 파싱 크론 — purchase_records 단일 원천 전환으로 더 이상 실행하지 않는다. |
| api_popose_po_candidates | main.py:9804 | 9 | 발주서 후보(주간/월간/미입고발주) JSON — _compute_purchase_order_candidates 재사용. |
| master_survey_delete | main.py:15881 | 9 |  |
| master_survey_target_list_clear | main.py:17219 | 9 |  |
| master_data_delete_all | main.py:22887 | 9 |  |
| cron_select_stocktake_items | main.py:27541 | 9 |  |
| cron_sync_raw_inventory | main.py:35601 | 9 |  |
| auto_login | main.py:5367 | 8 |  |
| api_popose_eod_candidates | main.py:9816 | 8 | 긴급발주 알림 대상 JSON — _eod_alert_candidates 재사용. |
| master_branch_manage_permission_template_get | main.py:18000 | 8 |  |
| guide_start | main.py:21194 | 8 |  |
| purchase_tracking_upload_records | main.py:23075 | 8 |  |
| purchase_tracking_upload_leadtime | main.py:24455 | 8 |  |
| cron_sync_purchase_records | main.py:36104 | 8 |  |
| cron_sync_product_master | main.py:36815 | 8 |  |
| raw_upload_redirect | main.py:37386 | 8 | 구 경로 호환용 - 역할별 분기 |
| guide_exit | main.py:21205 | 7 |  |
| master_security_page | main.py:21426 | 7 |  |
| purchase_order_verify_page | main.py:38530 | 7 |  |
| logout | main.py:5204 | 6 |  |
| scan_get | main.py:11994 | 6 |  |
| ui_v2_css | main.py:21109 | 6 |  |
| master_security_revoke_device | main.py:21450 | 6 |  |
| device_verify_page | main.py:5233 | 5 |  |
| my_security_page | main.py:5317 | 5 |  |
| push_vapid_public_key | main.py:2182 | 2 |  |
| data_page_redirect | main.py:11330 | 2 |  |
| pwa_icon_192 | main.py:21042 | 2 |  |
| pwa_icon_512 | main.py:21047 | 2 |  |
| health_check | main.py:21074 | 2 |  |
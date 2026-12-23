# 함수 인덱스 (80줄 이상 또는 라우트 핸들러)

| 함수 | 위치 | 크기 | 설명 |
|---|---|---|---|
| daily_stocktake_page | main.py:7697 | 1627 | 재고실사 — 날짜/거래처/품류 선택 후 소모품 제외 품목 실사 수량 입력·저장. 마스터는 지점 선택 후 실사 가능. |
| init_db | main.py:2578 | 1020 |  |
| render_page | main.py:4560 | 913 | 공통 레이아웃 — 상단 타이틀 + 하단 메뉴 포함 |
| purchase_order_product_settings_page | main.py:25832 | 670 |  |
| master_teams_webhook_page | main.py:20915 | 649 |  |
| master_survey_questions_page | main.py:17242 | 544 |  |
| stock_closing_page | main.py:6401 | 508 | 재고 마감 — 날짜별 QR 입·출고 스캔 목록, QR 재고, 유비플러스 재고, 실사 수량 저장/마감, 오차 |
| closing_page | main.py:33341 | 451 |  |
| survey_write_page | main.py:15723 | 444 |  |
| _compute_purchase_order_candidates | main.py:24668 | 421 | 지점x상품 조합별 발주 대상 여부 판정 + 주간/월간 분류 + 최종 발주수량 계산. |
| master_page | main.py:22818 | 368 |  |
| master_cron_manage_page | main.py:42306 | 357 |  |
| _fetch_and_process_s3_csv | main.py:28800 | 344 | S3의 유비플러스 재고현황 CSV를 다운로드하여 재고수불부 형식과 동일하게 파싱/반영 |
| _stmt_detail_html | main.py:43523 | 337 |  |
| purchase_tracking_status_page | main.py:27791 | 330 |  |
| safety_stock_page | main.py:41555 | 323 |  |
| dashboard | main.py:11731 | 316 | 대시보드 — 불일치 품목만 표시 |
| master_survey_list_page | main.py:16630 | 309 |  |
| master_survey_responses_page | main.py:17992 | 293 |  |
| closing_changes_page | main.py:33827 | 281 | 마감 후 결제내역 정정 반영 확인 — 마감 스냅샷은 바꾸지 않고 읽기 전용으로 비교한다. |
| _branch_manage_content | main.py:18919 | 256 | 지점_계정 관리 콘텐츠 HTML — /master/branch-manage와 /master/security 아코디언이 공유. |
| adjust_get | main.py:13830 | 248 |  |
| master_custom_channel_page | main.py:19317 | 241 |  |
| master_db_admin_page | main.py:23664 | 234 |  |
| vendor_eval_page | main.py:14355 | 233 |  |
| _closing_cash_html | main.py:32642 | 230 | 현금시재 입력 카드 — 영수증 사진 올리기 아래에 표시. |
| stock_closing_verify | main.py:6912 | 218 | 마감 후 유비플러스 재고 반영 확인 — 마감 시점 UPS vs 현재 UPS(15분 주기 갱신) vs 실사수량 비교. |
| closing_verify_preview | main.py:36757 | 216 | 엑셀 업로드 -> 일자별 현재 수신본과 비교 미리보기. DB에는 아무것도 쓰지 않는다. |
| survey_edit_page | main.py:16354 | 215 |  |
| qr_page | main.py:12519 | 214 |  |
| master_stocktake_detail_page | main.py:29460 | 213 |  |
| _fetch_and_process_purchase_records_csv | main.py:37999 | 200 | 구매내역 CSV를 외부 소스(URL)에서 다운로드하여 자동 반영. URL은 PURCHASE_RECORDS_CSV_URL 환경변수로 지정. |
| scan_dup | main.py:13127 | 195 | 중복/심야/자동진행 확인 화면 (읽기 전용). 이 주소를 새로고침해도 재고는 변경되지 않는다. |
| safety_stock_compare_page | main.py:41108 | 193 |  |
| scan_done | main.py:13536 | 192 | 스캔 완료 화면 (읽기 전용). scan_log를 조회만 하며 재고를 절대 변경하지 않는다. |
| master_notice_detail | main.py:1546 | 189 |  |
| master_vendor_eval_page | main.py:15044 | 188 |  |
| master_notification_settings_page | main.py:20729 | 184 |  |
| master_daily_stocktake_page | main.py:10402 | 181 | 마스터 > 지점 재고실사 결과 목록 |
| survey_submit | main.py:16170 | 181 |  |
| purchase_order_settings_guide | main.py:26615 | 180 | 발주 규칙 설명 페이지 — 품번별로 실제 적용되는 예외 변수(소모품/미발주/리드타임/MOQ/월예외 등)를 시각화. |
| _db_admin_collect_overview | main.py:23320 | 179 |  |
| _process_raw_upload_master | main.py:39145 | 177 | 마스터 전용 — 헤더가 2행에 있고 컬럼명이 다른 '재고수불부' 형식 처리 |
| purchase_tracking_page | main.py:24220 | 175 |  |
| _process_raw_upload | main.py:39324 | 174 |  |
| _process_product_master_csv_text | main.py:38765 | 171 | 상품마스터 CSV 텍스트를 product_master에 upsert (pull/push 공용). |
| master_data_page | main.py:23902 | 168 |  |
| master_survey_responses_export | main.py:18518 | 166 |  |
| scan_log_page | main.py:14182 | 165 |  |
| daily_stocktake_test | main.py:9409 | 164 | 재고실사 연습 페이지 — 가짜 데이터로 입력→오차계산→저장/마감 흐름을 실제 저장 없이 체험 |
| inventory_page | main.py:12052 | 163 |  |
| statement_check_month_page | main.py:43997 | 162 | 월별 거래명세서 ↔ 발주내역 대조 요약. |
| master_sc_estimate_test | main.py:7199 | 161 | 오차 추정 미리보기 — 텍스트 추정 vs 타임라인 2행 표시 비교용 테스트 페이지 (마스터 전용) |
| eval_criteria_page | main.py:21893 | 157 |  |
| _sync_payment_records | main.py:31162 | 155 | 결제내역 CSV를 받아 payment_records에 슬롯별 스냅샷으로 적재하고, 100일 지난 데이터를 삭제한다. |
| purchase_history_page | main.py:2422 | 154 |  |
| master_stocktake_result_page | main.py:29724 | 154 |  |
| _security_page_html | main.py:22588 | 151 |  |
| master_notice_create_form | main.py:1369 | 150 |  |
| stock_closing_save | main.py:7363 | 148 | 재고 마감 저장(임시저장)/마감 — 스캔·QR재고·유비플러스 재고는 서버가 다시 계산, 화면에서는 실사 수량만 받음 |
| safety_stock_tracking_page | main.py:25377 | 147 |  |
| _sync_payment_latest | main.py:31340 | 147 | 결제내역 최신본(슬롯 L)을 15분 주기로 적재한다. S3와 PC fallback을 신선도로 중재한다. |
| safety_stock_compare_apply | main.py:41304 | 144 | 선택한 추천값을 실제 안전재고에 반영한다. |
| vendor_eval_edit_page | main.py:14737 | 143 |  |
| _cleanup_orphan_inventory | main.py:28397 | 143 | 이번에 raw_inventory가 갱신된 지점들에 한해, raw에 없는 inventory 행을 정리. |
| statement_check_aliases_page | main.py:44162 | 140 | 명세서 품목 ↔ 상품 별칭 DB 관리 (거래처 필터 + 인라인 수정). |
| _sync_sales_latest | main.py:30508 | 139 | 최근 14일 판매내역 rolling 재적재 — 로컬 PC 추출본을 주본, 일별 S3를 백업으로 사용. |
| _stock_closing_live_items | main.py:6072 | 138 | 선택 날짜(KST 00~24시)의 QR 입·출고 스캔 합계 + QR 재고 + 유비플러스 재고. QR DB(inventory) 등록 상품만. |
| _cash_book_collect | main.py:34626 | 134 | month 'YYYY-MM' 의 지점×일자 현금 장부 데이터 수집. |
| _stmt_import_file | main.py:44349 | 133 | 명세서 파일 1개를 파싱·매칭·DB 저장 → (uid, err, n_rows). |
| purchase_order_preview_page | main.py:25568 | 132 |  |
| qr_print_page | main.py:39906 | 130 | 선택된 품목들의 QR을 즉석 생성해 A4 인쇄용 그리드로 렌더링. 파일 저장 없음. |
| _stmt_parse_xlsx | main.py:43041 | 128 | 엑셀 명세서 파싱 → (rows, meta). rows: dict 리스트. |
| _eod_alert_candidates | main.py:20048 | 127 | 긴급발주 알럿 대상 계산 — 화요일 발주→목요일 도착 주기 기준, 수요일 전 소진 예상 지점×품번. |
| master_stocktake_result_export | main.py:29968 | 127 |  |
| _select_stocktake_items | main.py:29209 | 125 |  |
| master_login_history_page | main.py:18794 | 124 |  |
| stock_closing_status_page | main.py:11605 | 121 | 재고 마감 현황 — 마스터가 일자를 선택해 지점별 제출/미제출 확인, 지점을 누르면 세부 내역(/stock-closing)으로 이동 |
| _scan_confirm_core | main.py:13324 | 121 | 스캔 반영 확정 — 실제로 재고를 변경하는 유일한 경로. |
| cron_fallback_status | main.py:38568 | 121 | PC watchdog용 — job별 마지막 성공 시각 + 대기 중인 fallback 페이로드 목록. |
| _sc_run_reminder | main.py:11342 | 120 | 미제출 지점 알림 + 오차(불일치) 지점 알림. mode='auto'는 자동 발송 스위치 설정을 따르고, |
| closing_cash_book_page | main.py:34807 | 119 | 월별 현금 장부 — 월마감 '현금입출내역' 양식. 본사(마스터/hq) 전용. |
| cron_send_eod_alert | main.py:20370 | 117 | 긴급발주 알럿 일일 발송 (cron-job.org 매일 10:00 호출). |
| closing_cash_save | main.py:34495 | 114 | 현금시재 저장: 실제 시재 + 수기 행(기타 입금/시재 사용)을 지점×일자 단위로 교체 저장. |
| _process_vendor_master_csv_text | main.py:39011 | 114 | 유비플러스 구매처(Tb_Company) CSV를 vendor_master에 upsert. |
| master_vendor_eval_summary | main.py:15358 | 112 |  |
| survey_list_page | main.py:15610 | 111 |  |
| purchase_tracking_status_export | main.py:28124 | 111 |  |
| closing_save | main.py:35028 | 109 | 마감 저장: 영수증 값 입력 필수, 불일치 행은 메모 필수. 저장하면 그 시점의 값이 고정된다. |
| purchase_order_new_product_guide | main.py:26505 | 107 | 신규 상품 온보딩 — 유비플러스 동기화로 새 상품이 들어왔을 때 확인·설정할 항목 안내 |
| master_webhook_send_log_page | main.py:18686 | 106 |  |
| master_stocktake_page | main.py:29351 | 106 |  |
| _compute_purchase_tracking_snapshot | main.py:37795 | 106 | 지점×상품명별 A(실제간격) vs B(리드타임) 비교, 주간 스냅샷 계산 및 저장 |
| _scan_get_core | main.py:13020 | 104 |  |
| _compute_safety_recommendations | main.py:40851 | 104 | 판매내역 기준 안전재고 추천값 계산(읽기 전용). |
| master_daily_stocktake_export | main.py:10586 | 103 | 재고실사 결과 엑셀 다운로드 — 저장된 라인 전체 (지점/날짜/선택 save_id 필터 적용). |
| raw_upload_page | main.py:25705 | 103 |  |
| _apply_hq_targets | main.py:73 | 102 |  |
| _compare_po_with_legacy | main.py:40280 | 102 | 기존 양식(legacy)과 시스템 산출을 (지점, 상품명) 기준으로 비교. |
| safety_stock_compare_export | main.py:41451 | 101 | 판매 기반 비교 결과를 엑셀로 내려받는다(화면과 같은 조회·필터 조건, 건수 제한 없음). |
| purchase_order_product_master_save | main.py:27214 | 100 |  |
| purchase_order_product_master_upload | main.py:27586 | 98 |  |
| _sync_sales_records | main.py:30343 | 98 | 전날(또는 지정일) 판매내역 CSV를 받아 sales_records에 적재하고, 100일 지난 데이터를 삭제한다. |
| _parse_sales_xlsx | main.py:30649 | 97 | 판매내역 엑셀(.xlsx) -> (rows, skipped, header_row) |
| _cl_run_reminder | main.py:37163 | 97 | 미제출·불일치 알림. mode='auto'는 스위치 설정을 따르고, 'test'는 스위치 무관 테스트 채널+메일만. |
| purchase_tracking_history_page | main.py:28237 | 96 |  |
| closing_cash_book_xlsx | main.py:34929 | 96 | 현금 장부 엑셀 다운로드 — '현금입출내역' 양식. |
| closing_payments_page | main.py:36390 | 96 | 결제내역 보기: 해당 지점·일자의 결제 건을 시간순으로 보여 준다(보관 기간 동안 조회 가능). |
| _process_lead_time_upload | main.py:37902 | 96 | 상품별 리드타임/MOQ(단위)/소모품여부 엑셀 업로드 처리 — 헤더 2행, 상품명 기준 UPSERT |
| statement_check_save | main.py:44640 | 96 |  |
| _capture_safety_stock_snapshot | main.py:25113 | 95 | 자동/수동 안전재고 계산 결과를 하루 1회 스냅샷으로 저장한다. |
| vendor_master_page | main.py:15473 | 93 |  |
| purchase_order_product_master_bulk_save | main.py:27316 | 93 |  |
| init_auth_db | auth/login.py:53 | 93 | 계정/세션/자동로그인 토큰 테이블 생성 + 초기 계정 시딩. |
| cron_cleanup_old_data | main.py:820 | 92 |  |
| _closing_compare_table_html | main.py:33077 | 92 | 구분별 표: 결제내역(건수/금액) | 영수증 입력 값(건수/금액) | 차이(결제내역−영수증) | (메모) |
| _process_purchase_records_upload | main.py:37696 | 92 | 구매내역 엑셀 업로드 처리 — 헤더 2행, dedup UPSERT, 3개월 이전 데이터 자동 삭제 |
| raw_branch_page | main.py:39524 | 92 | 유비플러스 재고 — 지점 계정: 본인 지점만 업로드/조회, 마스터: 전체 접근 가능 (마스터 전용 화면과 별개로 지점 시점 확인용) |
| cron_check_new_purchase | main.py:19950 | 91 |  |
| inquiry_submit | main.py:36047 | 91 | 문의 접수 — 텍스트 저장 + 사진은 Supabase 비공개 버킷에 업로드 후 Teams 알림. |
| generate_qr_bytes | main.py:12357 | 90 | QR 코드를 메모리에서 생성 + 하단에 상품명(최대 3줄 자동 줄바꿈)/입출고 라벨 삽입 |
| closing_receipt_save | main.py:34201 | 90 |  |
| _build_purchase_order_excel | main.py:40071 | 86 | 발주 대상 -> 기존 양식 [구매정보] 시트와 동일한 컬럼(A~N)의 엑셀(bytes). |
| _dst_write_counts | main.py:9655 | 85 | 제출된 실사 수량(수동+위치 합계)을 품목별 upsert (qr/ups 스냅샷 갱신) + item/mismatch 재계산. |
| master_qna_detail | main.py:2189 | 84 |  |
| _closing_cash_carry | main.py:32523 | 84 | 전일 누적 시재 — 마지막 실사 시재 이후의 모든 현금흐름을 날짜별로 누적한다. |
| _stmt_list_html | main.py:43862 | 84 |  |
| master_inquiries_page | main.py:36141 | 82 | 문의 목록 — 마스터 전용. f=new 이면 새 문의만. |
| daily_stocktake_close | main.py:9865 | 80 | 재고실사 마감 — 제출값 저장 후 미입력 품목이 있으면 확인 요청, confirm_zero 시 0 입력 후 마감. |
| closing_upload | main.py:35669 | 80 | 영수증 사진 1장 업로드(브라우저에서 줄여서 보낸 파일). 마감 저장 전에만 가능. |
| inquiry_page | main.py:35964 | 80 | 문의 등록 폼 + 본인 지점의 최근 문의 목록. |
| daily_stocktake_guide | main.py:9327 | 79 | 재고실사 온보딩 — 처음 사용하는 지점 직원/관리자용 사용법 안내 |
| master_survey_duplicate | main.py:17161 | 79 |  |
| cron_upload_purchase_approvals | main.py:38396 | 79 | PC exporter가 보낸 구매 승인 이벤트 CSV를 purchase_approvals에 upsert. |
| cron_failure_log_page | main.py:42114 | 79 |  |
| api_daily_stocktake_draft_post | main.py:10089 | 77 |  |
| cron_send_survey_unsubmitted_reminder | main.py:19809 | 77 |  |
| qna_detail_page | main.py:1942 | 76 |  |
| login_page | main.py:5620 | 76 |  |
| master_survey_question_save | main.py:17789 | 74 |  |
| statement_check_upload_zip | main.py:44511 | 74 | ZIP 업로드 — 내부 폴더 구조로 거래처/월 자동 인식. |
| survey_answer_key_page | main.py:16992 | 73 |  |
| my_safety_stock_page | main.py:1244 | 72 |  |
| master_vendor_eval_status | main.py:14971 | 71 |  |
| cron_send_unsubmitted_reminder | main.py:19736 | 71 |  |
| vendor_eval_submit | main.py:14591 | 69 |  |
| qna_edit_form | main.py:2021 | 68 |  |
| column_defaults_save | main.py:4215 | 67 | 칼럼 표시 기본값 저장 — 마스터 전용. system_settings 'column_defaults'에 페이지별 JSON 병합. |
| closing_guide_view | main.py:35839 | 65 | 마감 가이드 보기 — 로그인 사용자 누구나 열람 가능. 최신 업로드 파일을 보여 준다. |
| qr_init_upload_ajax | main.py:39772 | 65 |  |
| stock_closing_request | main.py:11210 | 64 | 재고 마감 제출 요청 팀즈 발송 — 마스터 전용. 발송 스위치가 모두 꺼져 있으면 아무것도 보내지 않는다. |
| qr_init_page | main.py:39705 | 64 |  |
| stock_closing_verify_sample | main.py:7133 | 63 | 마감 후 반영 확인 샘플 페이지 — 실제 이력이 쌓이기 전 화면 구성/판정 미리보기 (마스터 전용) |
| api_popose_po_export | main.py:10722 | 63 | 발주서 xlsx — kind=weekly|monthly|all|eod. |
| master_data_upload | main.py:24121 | 63 |  |
| vendor_eval_edit_submit | main.py:14883 | 62 |  |
| master_test_unsubmitted_reminder | main.py:20490 | 62 |  |
| master_vendor_eval_export | main.py:15294 | 61 |  |
| qr_init_upload | main.py:39840 | 61 | 구버전 호환용 - 폼 제출 방식 (리다이렉트만) |
| cron_check_qr_raw_mismatch | main.py:19888 | 60 |  |
| purchase_order_product_master_bulk_apply | main.py:27412 | 60 | 체크된 품목들에 리드타임/MOQ/최소 안전재고 값을 일괄 적용 |
| receipt_ocr_result | main.py:35606 | 60 | 로컬 OCR 워커의 인식 결과를 저장한다. 결과는 입력 보조 후보이며 자동 확정하지 않는다. |
| cron_check_external_data_freshness | main.py:38505 | 60 | 4대 외부수신 데이터의 최신성 검사 — 기준 초과 시 Teams/이메일 실패 알림. |
| safety_stock_upload | main.py:41918 | 60 | 고정 컬럼 위치 기반 파싱: B=지점(idx1) D=상품명(idx3) E=품번(idx4) J=지점설정재고(idx9) |
| cron_stock_closing_reminder | main.py:11541 | 58 | 매일 10:00(KST) 실행 — 전일 날짜 재고 마감이 미제출인 지점에 자동 발송. 자동 발송 스위치가 모두 꺼져 있으면 아무것도 하지 않는다. |
| master_survey_upload_image | main.py:18366 | 58 |  |
| master_notice_upload_image | main.py:18427 | 58 |  |
| master_teams_webhook_upload_file | main.py:21644 | 57 | 메시지 첨부용 파일을 Supabase Storage 공개 버킷에 업로드하고 공개 URL 반환. |
| master_qr_generate_bulk | main.py:40763 | 57 |  |
| survey_edit_submit | main.py:16572 | 56 |  |
| master_survey_target_list_upload | main.py:18308 | 56 |  |
| qr_generate | main.py:12736 | 55 |  |
| vendor_eval_history | main.py:14662 | 54 |  |
| purchase_order_verify_run | main.py:40676 | 54 |  |
| cron_backfill_payment_snapshots | main.py:918 | 53 | 기존 payment_records 이력을 final 결제 스냅샷/현금 이동 원장으로 반복 실행 가능하게 백필한다. |
| daily_stocktake_save | main.py:9809 | 53 | 재고실사 저장 — 서버에서 품목·재고값 재계산, 실사 수량만 받음. 품목별 upsert라 필터 상태 저장도 안전. 마감된 실사는 거부. |
| closing_receipt_view | main.py:36287 | 53 | 업로드된 영수증 사진 보기(마감 저장 전에는 삭제 가능) |
| master_test_eod_alert | main.py:20178 | 52 | 긴급발주 알럿 테스트 발송 — 실제 계산 결과를 선택 채널로만 전송. |
| purchase_order_product_master_register_new | main.py:27020 | 52 | 미등록 상품 신규 등록 (필수값 서버 검증, 지점은 '본사' 고정, 이미 있는 품번은 거부) |
| closing_verify_page | main.py:36702 | 52 | 수정 결제내역 엑셀 업로드 화면(마스터 전용). 최근 반영 기록을 보여 준다. |
| qna_list_page | main.py:1781 | 51 |  |
| qna_write_submit | main.py:1888 | 51 |  |
| receipt_ocr_claim | main.py:35527 | 51 | 로컬 OCR 워커가 처리할 영수증 작업을 가져간다. 외부 OCR API는 사용하지 않는다. |
| closing_guide_upload | main.py:35785 | 51 | 마감 가이드 파일 업로드 — 마스터 전용. 매출/재고 마감 페이지별로 최신 파일 1개를 보여 준다. |
| notice_detail_page | main.py:1079 | 50 |  |
| qna_write_form | main.py:1835 | 50 |  |
| master_test_qr_raw_mismatch | main.py:20554 | 50 |  |
| guide_page | main.py:22431 | 50 |  |
| purchase_tracking_upload_sales | main.py:30749 | 50 |  |
| cron_fallback_ingest | main.py:38212 | 50 | PC fallback 수집기가 올린 CSV를 저장 — 다음 sync 크론 실행 때 S3 대신 소비된다. |
| pwa_service_worker | main.py:22275 | 49 |  |
| cron_closing_reminder | main.py:37529 | 49 | 매일 10:00(KST) 실행 — 전일 매출 마감 미제출·불일치 지점 자동 발송. |
| statement_check_export | main.py:44588 | 49 | 별칭 DB / 업로드 내역 엑셀 다운로드. |
| push_subscribe | main.py:2317 | 48 |  |
| closing_row_order_save | main.py:34340 | 48 | 지점별 비교표 행 순서 저장(JSON). 지점 계정은 자기 지점만 변경 가능(_closing_resolve_branch가 강제). |
| daily_stocktake_reopen | main.py:9948 | 46 | 마감 해제 — 마스터 전용. 해제자/시각 기록. |
| purchase_order_vendor_rule_save | main.py:27521 | 46 | 거래처별 발주 방식 규칙 추가/수정 (신 모드 order_cycle_mode='new'에서만 적용). |
| qr_download | main.py:12450 | 45 | QR 이미지를 즉석에서 생성해 반환 (파일 저장 없이 동작, Vercel 호환) |
| master_data_add | main.py:24073 | 45 |  |
| master_stocktake_save | main.py:29676 | 45 |  |
| closing_receipt_page | main.py:34153 | 45 |  |
| notice_list_page | main.py:1032 | 44 |  |
| master_survey_question_reorder | main.py:17865 | 44 |  |
| cron_send_scheduled_messages | main.py:19690 | 44 |  |
| closing_image_delete | main.py:36343 | 44 | 영수증 사진 삭제(마감 저장 전에만 가능) |
| cron_closing_changes_capture | main.py:37482 | 44 | 매일 01:00(KST) 실행 — 최근 8일 이내 마감 건의 '마감 후 변동' 상태를 자동 기록. |
| master_notice_list | main.py:1323 | 43 |  |
| closing_draft_save | main.py:34294 | 43 | 마감 전 영수증 입력 값과 메모 자동 저장(JSON). 결제내역 최신 여부도 함께 돌려준다. |
| voice_aliases_page | main.py:10169 | 42 | 음성 인식 약어 관리 — 마스터 전용. 품목별 쉼표 구분 약어를 등록하면 실사 음성 매칭에 사용. |
| api_presence_heartbeat | main.py:10330 | 42 | 페이지 동시편집 하트비트 — {page, scope_key, name?}를 upsert. scope_key는 페이지별 범위(예: 지점|날짜). |
| statement_check_alias_update | main.py:44305 | 42 | 별칭 DB 항목 수정 (id 기준). |
| scan_post | main.py:13784 | 41 |  |
| master_test_purchase_new | main.py:20606 | 40 |  |
| master_teams_webhook_broadcast | main.py:21704 | 40 |  |
| safety_stock_tracking_export | main.py:25527 | 38 |  |
| purchase_order_preview_export | main.py:40160 | 38 |  |
| login_submit | main.py:5699 | 37 |  |
| api_daily_stocktake_draft_get | main.py:10049 | 37 |  |
| voice_aliases_save | main.py:10214 | 37 |  |
| daily_stocktake_delete | main.py:10254 | 37 | 실사 기록 삭제 — 마스터 전용. 저장 헤더와 라인을 함께 삭제 (되돌릴 수 없음). |
| master_qna_list | main.py:2150 | 36 |  |
| scan_probe | main.py:13745 | 36 | 관측 전용: 완료 화면의 JS 실행 여부/상태를 기록한다. 재고는 절대 변경하지 않는다. |
| master_cron_manage_run | main.py:42666 | 36 | 외부 데이터 수신 크론 수동 실행 (마스터 전용). 실제 크론과 동일한 함수를 직접 호출한다. |
| stock_closing_notify_toggle_branch_all | main.py:11173 | 35 | 지점별 알림 토글 전체 켜기/끄기 — 마스터 전용 (현황 목록에 보이는 지점 전체) |
| stock_closing_request_test | main.py:11465 | 35 | 제출 요청 테스트 — 발송 스위치와 무관하게 테스트 채널로만 발송 (마스터 전용) |
| stock_closing_reminder_test | main.py:11503 | 35 | 자동 알림 테스트 — 스위치와 무관하게, 미제출 지점 요약 1건을 테스트 채널로만 발송 (마스터 전용) |
| master_stocktake_result_resubmit | main.py:29909 | 35 |  |
| closing_memo_save | main.py:34423 | 35 | 불일치 행의 메모를 임시 저장한다(마감 저장 전). |
| adjust_post | main.py:14081 | 34 |  |
| master_survey_create | main.py:17068 | 34 |  |
| closing_guide_file | main.py:35921 | 34 | 가이드 파일을 로그인 확인 후 내려 준다(비공개 버킷 프록시). |
| safety_stock_save | main.py:41881 | 34 |  |
| master_cron_manage_source_url | main.py:42815 | 34 | 외부 데이터 수신 주소 변경 (마스터 전용). url이 비어 있으면 기본값으로 초기화. |
| api_page_desc | main.py:10294 | 33 | 페이지 설명글 저장 — 마스터 전용. text가 비어있으면 기본 문구로 복원. |
| stock_closing_notify_toggle | main.py:11044 | 33 | 제출 요청 발송 스위치(지점 발송/테스트 발송) 저장 — 마스터 전용 |
| master_teams_webhook_save | main.py:21567 | 33 |  |
| stock_closing_notify_toggle_branch | main.py:11111 | 32 | 지점별 알림 토글 저장 — 마스터 전용 (기본 꺼짐) |
| inquiry_photo | main.py:36252 | 32 | 문의 사진 — 마스터 또는 해당 지점 계정만 열람. |
| closing_notify_toggle_branch_all | main.py:37377 | 32 | 지점별 알림 토글 전체 켜기/끄기 — 마스터 전용 |
| device_verify_submit | main.py:5776 | 31 |  |
| master_schedule_add | main.py:19627 | 31 |  |
| purchase_order_monthly_exception_save | main.py:27717 | 31 |  |
| closing_receipt_groups_save | main.py:34461 | 31 | 마감 화면 비교표의 '단말기 영수증 입력 값' 칸만 저장한다(영수증 입력 화면과 같은 데이터를 구분 단위로 갱신). |
| debug_check_service_key | main.py:720 | 30 |  |
| qna_edit_submit | main.py:2092 | 30 |  |
| api_daily_stocktake_status | main.py:9997 | 30 |  |
| master_survey_update_info | main.py:17118 | 30 |  |
| closing_image | main.py:35752 | 30 | 비공개 버킷의 영수증 사진을 로그인·권한 확인 후 내려 준다. |
| stock_closing_notify_desc | main.py:11080 | 29 | 자동 발송 설정 설명 글 저장 — 마스터 전용. 빈 값이면 기본 문구로 복귀. |
| master_survey_section_save | main.py:17911 | 29 |  |
| ui_mock_preview | main.py:22366 | 29 | P1 디자인 시안 정적 파일 서빙. 작업장 _ui_tools/mock 에만 존재. |
| cron_sync_payment_records | main.py:31615 | 29 |  |
| closing_payment_status | main.py:34391 | 29 | 열어 둔 마감 화면이 보고 있는 결제내역과 서버 최신 결제내역이 다른지 확인하는 폴링 API. |
| closing_reminder_test | main.py:37412 | 28 | 자동 알림 테스트 — 스위치와 무관하게 테스트 채널·테스트 메일로만 발송 (마스터 전용) |
| cron_pull_request_pending | main.py:38338 | 28 | PC 워처 폴링용 — 가장 오래된 pending 1건 반환. 없으면 found=false. |
| master_cron_manage_toggle | main.py:42780 | 28 | 외부 데이터 수신 크론의 자동 실행 on/off (마스터 전용). system_settings에 저장. |
| master_custom_channel_broadcast | main.py:19597 | 27 |  |
| purchase_order_verify_export | main.py:40733 | 27 |  |
| statement_check_alias_save | main.py:44739 | 27 |  |
| push_update_settings | main.py:2394 | 26 |  |
| my_security_enroll | main.py:5866 | 26 |  |
| master_branch_manage_add | main.py:19189 | 26 |  |
| master_toggle_eod_alert_test | main.py:20283 | 26 | 긴급발주 알림 테스트 모드 — ON이면 크론 발송이 지점 채널 대신 테스트 채널로 감. |
| master_toggle_scan_probe | main.py:20312 | 26 | 스캔 화면 진단 로깅(scan_probe_log) on/off — system_settings['scan_probe_enabled']. |
| master_toggle_stocktake_notify | main.py:20341 | 26 | 재고실사 품목 선정 알림 on/off — system_settings['stocktake_notify_enabled']. |
| notice_popup_check | main.py:1153 | 25 |  |
| master_qna_answer | main.py:2289 | 25 |  |
| master_survey_qr | main.py:16964 | 25 | 설문 응답 링크의 QR 코드 PNG 반환. |
| master_branch_manage_update | main.py:19233 | 25 |  |
| master_toggle_eod_alert | main.py:20255 | 25 |  |
| master_toggle_unsubmitted_reminder | main.py:20648 | 25 |  |
| master_toggle_qr_raw_mismatch_teams | main.py:20675 | 25 |  |
| master_toggle_purchase_new_teams | main.py:20702 | 25 |  |
| master_draft_save | main.py:21849 | 25 |  |
| scan_log_delete | main.py:22208 | 25 |  |
| master_stocktake_result_update | main.py:29881 | 25 |  |
| api_presence_list | main.py:10375 | 24 | 현재 편집 중인 사용자 목록 — 90초 내 하트비트만 반환. |
| inventory_delete_selected | main.py:12218 | 24 |  |
| adjust_delete_logs | main.py:14118 | 24 |  |
| master_branch_manage_permissions_save | main.py:19291 | 24 |  |
| eval_criteria_option_add | main.py:22135 | 24 |  |
| cron_pull_request_complete | main.py:38369 | 24 | PC 워처 완료 보고. body: {"id": N, "status": "done"|"error", "result": "...", "error": "..."} |
| eval_criteria_option_delete | main.py:22161 | 23 |  |
| purchase_order_eod_exception_save | main.py:27765 | 23 | 긴급발주 제외 지점 저장 — 마스터 전용. item_code 기준 전체 교체. |
| master_inquiries_read | main.py:36226 | 23 | 문의 읽음 처리 — 마스터 전용. |
| master_purchase_approvals_data | main.py:42751 | 23 | 구매 승인 이벤트 조회 — ?date=YYYY-MM-DD(기본 오늘), ?days=N으로 범위 조회도 가능. |
| statement_check_upload | main.py:44485 | 23 |  |
| notice_popup_dismiss | main.py:1181 | 22 |  |
| master_notice_update | main.py:1738 | 22 |  |
| vendor_eval_reeval_next | main.py:14947 | 22 |  |
| master_vendor_eval_delete_all | main.py:15269 | 22 |  |
| master_branch_schedule_add | main.py:21747 | 22 |  |
| master_branch_schedule_edit | main.py:21797 | 22 |  |
| master_view_as | main.py:22775 | 22 | 마스터/본사 → 지점 화면 보기 모드 시작 (읽기 전용). 세션에 view_branch_code를 기록. |
| receipt_ocr_image | main.py:35581 | 22 | 로컬 OCR 워커용 비공개 영수증 이미지 프록시. |
| closing_verify_apply | main.py:37002 | 22 | 미리보기에서 넘어온 숨은 페이로드를 서버에서 다시 파싱·검증하고 선택 일자만 슬롯 M으로 반영한다. |
| closing_notify_toggle | main.py:37330 | 22 | 마감 알림 스위치(미제출/불일치/지점 발송/테스트 발송) 저장 — 마스터 전용 |
| master_pull_request_status | main.py:42726 | 22 | 요청 상태 폴링용 — ?id=N이면 그 건, 없으면 최근 1건. |
| master_notice_create | main.py:1522 | 21 |  |
| vendor_master_add | main.py:15569 | 21 |  |
| eval_criteria_add | main.py:22053 | 21 |  |
| purchase_order_product_master_unhide_item | main.py:27497 | 21 | 품번 단위 숨김 해제 — 해당 item_code의 모든 product_master 행에 적용 (발주서 생성 전 검토용). |
| auto_login | main.py:5908 | 20 |  |
| master_survey_answer_key_link | main.py:16941 | 20 |  |
| master_survey_question_delete | main.py:17970 | 20 |  |
| eval_criteria_delete | main.py:22098 | 20 |  |
| purchase_order_product_master_hide | main.py:27474 | 20 |  |
| push_get_settings | main.py:2372 | 19 |  |
| master_test_stocktake_announce | main.py:20233 | 19 | 재고실사 진행 안내 테스트 — 선택 채널로 [테스트] 메시지 1건 발송. |
| eval_criteria_option_edit | main.py:22187 | 19 |  |
| master_stocktake_result_delete | main.py:29947 | 19 |  |
| closing_notify_toggle_branch | main.py:37355 | 19 | 지점별 알림 토글 저장 — 마스터 전용 (기본 꺼짐). branch_key는 공백 제거 지점명. |
| notice_mark_read | main.py:1132 | 18 |  |
| qna_delete | main.py:2125 | 18 |  |
| api_qty | main.py:14160 | 18 |  |
| eval_criteria_update_info | main.py:22077 | 18 |  |
| ui_preview | main.py:22408 | 18 | 미리보기 쿠키 on/off + 방향(A/B) + 테마(light/dark) 설정. |
| master_data_delete_selected | main.py:24187 | 18 |  |
| cron_sync_sales_records | main.py:37602 | 18 |  |
| safety_stock_delete | main.py:41981 | 18 |  |
| statement_check_page | main.py:43976 | 18 |  |
| vendor_eval_reeval_start | main.py:14718 | 17 |  |
| master_survey_responses_request_resubmit | main.py:18288 | 17 |  |
| master_survey_responses_delete | main.py:18499 | 17 |  |
| master_custom_channel_add | main.py:19561 | 17 |  |
| ui_fonts | main.py:22506 | 17 |  |
| purchase_order_monthly_exception_list | main.py:27697 | 17 |  |
| cron_sync_sales_latest | main.py:37623 | 17 |  |
| scan_log_delete_all | main.py:22236 | 16 |  |
| master_pull_request_run | main.py:42707 | 16 | "지금 갱신" 버튼용 — 유비플러스 온디맨드 수집 요청 생성 (마스터 세션). |
| master_vendor_eval_request_resubmit | main.py:15234 | 15 |  |
| master_vendor_eval_delete | main.py:15251 | 15 |  |
| vendor_master_delete | main.py:15593 | 15 |  |
| master_view_as_exit | main.py:22800 | 15 | 지점 화면 보기 모드 종료 — 세션의 view_branch_code를 지운다. |
| cron_snapshot_safety_stock | main.py:25313 | 15 |  |
| cron_sync_payment_latest | main.py:31490 | 15 |  |
| cron_sync_raw_inventory | main.py:37659 | 15 |  |
| cron_upload_product_master | main.py:38950 | 15 | PC 스크립트가 생성한 상품마스터 CSV를 직접 POST로 수신 (pull 방식의 대안). |
| cron_upload_vendor_master | main.py:39128 | 15 | PC 스크립트가 생성한 구매처(거래처) CSV를 직접 POST로 수신. |
| statement_check_alias_delete | main.py:44769 | 15 |  |
| statement_check_delete | main.py:44787 | 15 |  |
| pwa_manifest | main.py:22258 | 14 |  |
| master_branch_manage_delete | main.py:19218 | 13 |  |
| master_branch_manage_permissions_get | main.py:19261 | 13 |  |
| master_custom_channel_delete | main.py:19581 | 13 |  |
| master_draft_delete | main.py:21877 | 13 |  |
| purchase_order_vendor_rule_delete | main.py:27570 | 13 |  |
| cron_rollup_monthly_actuals | main.py:37643 | 13 |  |
| cron_pull_request | main.py:38322 | 13 | 온디맨드 수집 요청 생성 (Bearer CRON_SECRET). body: {"job": "purchase-approvals-today"} |
| adjust_delete_all_logs | main.py:14145 | 12 |  |
| master_schedule_toggle | main.py:19661 | 12 |  |
| safety_stock_tracking_backfill_december | main.py:25344 | 12 |  |
| master_stocktake_admin_reselect | main.py:29336 | 12 |  |
| raw_branch_upload | main.py:39619 | 12 | 지점 계정 업로드 — 본인 지점 데이터만 반영 (엑셀에 다른 지점 있어도 무시) |
| master_notice_delete | main.py:1763 | 11 |  |
| master_survey_toggle | main.py:17105 | 11 |  |
| master_survey_question_toggle | main.py:17956 | 11 |  |
| master_branch_manage_permission_template_get | main.py:19277 | 11 |  |
| master_schedule_delete | main.py:19676 | 11 |  |
| master_draft_list | main.py:21835 | 11 |  |
| eval_criteria_toggle | main.py:22121 | 11 |  |
| master_security_issue_code | main.py:22752 | 11 |  |
| purchase_order_eod_exception_list | main.py:27751 | 11 | 긴급발주 제외 지점 목록 — 마스터 전용 |
| cron_compute_purchase_tracking_snapshot | main.py:29146 | 11 |  |
| closing_guide_official | main.py:35907 | 11 | 운영기획팀 공식 일마감 프로세스 가이드 PDF (repo 번들, 로그인 필요). |
| raw_upload_clear | main.py:39500 | 11 |  |
| master_qna_delete | main.py:2276 | 10 |  |
| my_security_revoke | main.py:5895 | 10 |  |
| master_survey_section_delete | main.py:17943 | 10 |  |
| master_branch_schedule_list | main.py:21772 | 10 |  |
| master_branch_schedule_toggle | main.py:21785 | 10 |  |
| master_branch_schedule_delete | main.py:21822 | 10 |  |
| safety_stock_tracking_capture | main.py:25331 | 10 |  |
| raw_upload_ajax | main.py:28335 | 10 |  |
| safety_stock_delete_all | main.py:42002 | 10 |  |
| purchase_history_delete | main.py:752 | 9 |  |
| purchase_history_update_quantity | main.py:764 | 9 |  |
| cron_parse_order_mails | main.py:776 | 9 | 폐기된 발주 메일 파싱 크론 — purchase_records 단일 원천 전환으로 더 이상 실행하지 않는다. |
| api_popose_po_candidates | main.py:10699 | 9 | 발주서 후보(주간/월간/미입고발주) JSON — _compute_purchase_order_candidates 재사용. |
| master_survey_delete | main.py:17150 | 9 |  |
| master_survey_target_list_clear | main.py:18488 | 9 |  |
| master_data_delete_all | main.py:24208 | 9 |  |
| cron_select_stocktake_items | main.py:29198 | 9 |  |
| api_popose_eod_candidates | main.py:10711 | 8 | 긴급발주 알림 대상 JSON — _eod_alert_candidates 재사용. |
| master_branch_manage_page | main.py:19178 | 8 |  |
| guide_start | main.py:22484 | 8 |  |
| purchase_tracking_upload_records | main.py:24398 | 8 |  |
| purchase_tracking_upload_leadtime | main.py:25810 | 8 |  |
| cron_sync_purchase_records | main.py:38201 | 8 |  |
| cron_sync_product_master | main.py:38939 | 8 |  |
| raw_upload_redirect | main.py:39514 | 8 | 구 경로 호환용 - 역할별 분기 |
| guide_exit | main.py:22495 | 7 |  |
| master_security_page | main.py:22742 | 7 |  |
| purchase_order_verify_page | main.py:40666 | 7 |  |
| logout | main.py:5739 | 6 |  |
| scan_get | main.py:13012 | 6 |  |
| scan_confirm_get_legacy | main.py:13456 | 6 | 구형 확인 링크(배포 전 열려 있던 확인 화면) 호환 — 사람이 누른 것으로 간주. |
| ui_v2_css | main.py:22399 | 6 |  |
| master_security_revoke_device | main.py:22766 | 6 |  |
| device_verify_page | main.py:5768 | 5 |  |
| my_security_page | main.py:5858 | 5 |  |
| scan_confirm_post | main.py:13448 | 5 |  |
| push_vapid_public_key | main.py:2368 | 2 |  |
| data_page_redirect | main.py:12247 | 2 |  |
| pwa_icon_192 | main.py:22327 | 2 |  |
| pwa_icon_512 | main.py:22332 | 2 |  |
| health_check | main.py:22359 | 2 |  |
# 테이블별 사용 함수


## accounts (18개 함수)

- _create_device_auto_session (main.py:5173)
- _device_branch_choices (main.py:5064)
- _security_page_html (main.py:21459)
- add_branch (auth/login.py:170)
- authenticate (auth/login.py:282)
- delete_branch (auth/login.py:241)
- get_branches (auth/login.py:148)
- get_session (auth/login.py:359)
- init_auth_db (auth/login.py:53)
- master_notice_list (main.py:1155)
- master_security_issue_code (main.py:21611)
- master_stocktake_detail_page (main.py:28054)
- master_stocktake_page (main.py:27945)
- master_stocktake_result_page (main.py:28318)
- master_stocktake_result_resubmit (main.py:28503)
- master_stocktake_save (main.py:28270)
- master_view_as (main.py:21634)
- update_branch_account (auth/login.py:197)

## adjustment_log (5개 함수)

- _apply_hq_targets (main.py:75)
- adjust_delete_all_logs (main.py:13046)
- adjust_delete_logs (main.py:13019)
- adjust_get (main.py:12731)
- adjust_post (main.py:12982)

## auto_login_tokens (2개 함수)

- create_auto_login_token (auth/login.py:422)
- get_auto_login_info (auth/login.py:434)

## calendar (3개 함수)

- _cash_book_collect (main.py:33153)
- closing_cash_book_page (main.py:33334)
- closing_cash_book_xlsx (main.py:33456)

## cand (1개 함수)

- _po_get_unregistered_products (main.py:25778)

## cash_daily_movements (2개 함수)

- _closing_cash_carry (main.py:31050)
- _payment_upsert_cash_movement (main.py:30329)

## class (10개 함수)

- _closing_cash_html (main.py:31169)
- _po_verify_render_section (main.py:38946)
- closing_cash_book_page (main.py:33334)
- master_notice_detail (main.py:1378)
- master_notice_list (main.py:1155)
- notice_list_page (main.py:977)
- purchase_order_product_settings_page (main.py:24658)
- safety_stock_compare_page (main.py:39551)
- safety_stock_page (main.py:39998)
- safety_stock_tracking_page (main.py:24203)

## closing_cash (5개 함수)

- _cash_book_collect (main.py:33153)
- _closing_cash_carry (main.py:31050)
- _closing_cash_load (main.py:31029)
- closing_cash_save (main.py:33022)
- closing_page (main.py:31868)

## closing_cash_lines (5개 함수)

- _cash_book_collect (main.py:33153)
- _closing_cash_carry (main.py:31050)
- _closing_cash_load (main.py:31029)
- closing_cash_save (main.py:33022)
- closing_page (main.py:31868)

## closing_change_records (1개 함수)

- _capture_closing_change_record (main.py:32331)

## closing_guide_files (4개 함수)

- _closing_guide_bar (main.py:31421)
- closing_guide_file (main.py:34448)
- closing_guide_upload (main.py:34312)
- closing_guide_view (main.py:34366)

## closing_issues (1개 함수)

- closing_save (main.py:33555)

## closing_memos (2개 함수)

- _closing_get_memos (main.py:30995)
- _closing_save_memo (main.py:31002)

## closing_row_orders (2개 함수)

- _closing_row_order (main.py:30719)
- closing_row_order_save (main.py:32867)

## closing_saves (8개 함수)

- _cl_notify_targets (main.py:35655)
- _closing_get_save (main.py:30986)
- _closing_verify_current (main.py:35120)
- _security_page_html (main.py:21459)
- closing_changes_page (main.py:32354)
- closing_page (main.py:31868)
- closing_save (main.py:33555)
- cron_closing_changes_capture (main.py:36009)

## collections (2개 함수)

- _capture_safety_stock_snapshot (main.py:23939)
- _closing_verify_day_diff (main.py:35154)

## cron_failure_log (3개 함수)

- _cron_last_failure (main.py:40727)
- cron_failure_log_page (main.py:40555)
- report_cron_failure (main.py:40517)

## daily_stocktake_drafts (2개 함수)

- api_daily_stocktake_draft_get (main.py:9365)
- api_daily_stocktake_draft_post (main.py:9405)

## daily_stocktake_lines (6개 함수)

- _dst_missing_items (main.py:9087)
- _dst_write_counts (main.py:9007)
- daily_stocktake_delete (main.py:9485)
- daily_stocktake_page (main.py:7245)
- init_db (main.py:2410)
- master_daily_stocktake_export (main.py:9814)

## daily_stocktake_saves (10개 함수)

- _dst_get_or_create_save (main.py:8982)
- _dst_write_counts (main.py:9007)
- api_daily_stocktake_status (main.py:9313)
- daily_stocktake_close (main.py:9187)
- daily_stocktake_delete (main.py:9485)
- daily_stocktake_page (main.py:7245)
- daily_stocktake_reopen (main.py:9264)
- init_db (main.py:2410)
- master_daily_stocktake_export (main.py:9814)
- master_daily_stocktake_page (main.py:9633)

## data (17개 함수)

- _closing_branch_compare_html (main.py:31799)
- _closing_receipt_form_html (main.py:32637)
- _closing_verify_compare_html (main.py:31720)
- closing_changes_page (main.py:32354)
- closing_page (main.py:31868)
- closing_payments_page (main.py:34917)
- closing_verify_page (main.py:35229)
- closing_verify_preview (main.py:35284)
- daily_stocktake_page (main.py:7245)
- daily_stocktake_test (main.py:8761)
- master_daily_stocktake_page (main.py:9633)
- purchase_order_preview_page (main.py:24394)
- purchase_order_settings_guide (main.py:25441)
- stock_closing_page (main.py:5971)
- stock_closing_status_page (main.py:10833)
- stock_closing_verify (main.py:6482)
- stock_closing_verify_sample (main.py:6703)

## datetime (90개 함수)

- _auto_safety_daily_stats (main.py:23465)
- _backfill_safety_stock_snapshots (main.py:24078)
- _capture_closing_change_record (main.py:32331)
- _capture_stock_reflect_record (main.py:35970)
- _capture_stock_snapshot_on_input (main.py:30034)
- _cash_book_collect (main.py:33153)
- _cleanup_orphan_inventory (main.py:27222)
- _cleanup_sales_retention (main.py:28997)
- _closing_cash_carry (main.py:31050)
- _closing_cash_html (main.py:31169)
- _compute_purchase_tracking_snapshot (main.py:36296)
- _compute_safety_recommendations (main.py:39294)
- _db_admin_collect_overview (main.py:22178)
- _demo_purchase_rows (main.py:492)
- _dst_validate_common (main.py:9108)
- _eod_alert_candidates (main.py:18938)
- _fallback_sweep_stale (main.py:27437)
- _fetch_and_process_purchase_records_csv (main.py:36498)
- _hours_ago (main.py:40738)
- _hq_today (main.py:70)
- _kst_now (main.py:38486)
- _kst_today (main.py:13249)
- _now (auth/device.py:25)
- _payment_backfill_snapshots (main.py:30542)
- _payment_cleanup_old_records (main.py:29663)
- _payment_freshness (main.py:29546)
- _payment_parse_kst_ts (main.py:29846)
- _payment_parse_s3_lm (main.py:29857)
- _payment_refresh_start_snapshot (main.py:30383)
- _receipt_ocr_backfill (main.py:34005)
- _safety_compare_load (main.py:39400)
- _safety_stock_dormant_sweep (main.py:23407)
- _sales_rolling_dates (main.py:29027)
- _sc_day_flows (main.py:5781)
- _sc_match_flows (main.py:5848)
- _security_page_html (main.py:21459)
- _select_stocktake_items (main.py:27803)
- _stock_closing_editable_dates (main.py:5635)
- _stock_closing_live_items (main.py:5642)
- _sync_payment_latest (main.py:29867)

## device_auth_pending (4개 함수)

- consume_pending_login (auth/device.py:320)
- create_pending_login (auth/device.py:292)
- get_pending_login (auth/device.py:308)
- increment_pending_attempt (auth/device.py:327)

## device_registration_codes (2개 함수)

- create_registration_code (auth/device.py:133)
- verify_registration_code (auth/device.py:152)

## email (3개 함수)

- _payment_freshness (main.py:29546)
- _payment_parse_s3_lm (main.py:29857)
- send_email (main.py:40461)

## eod_alert_exclusion (4개 함수)

- _eod_alert_candidates (main.py:18938)
- purchase_order_eod_exception_list (main.py:26576)
- purchase_order_eod_exception_save (main.py:26590)
- purchase_order_product_settings_page (main.py:24658)

## eod_alert_log (2개 함수)

- _eod_alert_candidates (main.py:18938)
- cron_send_eod_alert (main.py:19260)

## eval_criteria (11개 함수)

- eval_criteria_add (main.py:20943)
- eval_criteria_delete (main.py:20988)
- eval_criteria_option_add (main.py:21025)
- eval_criteria_page (main.py:20783)
- eval_criteria_toggle (main.py:21011)
- eval_criteria_update_info (main.py:20967)
- master_vendor_eval_export (main.py:14195)
- master_vendor_eval_page (main.py:13945)
- vendor_eval_edit_page (main.py:13638)
- vendor_eval_history (main.py:13563)
- vendor_eval_page (main.py:13256)

## eval_criteria_option (8개 함수)

- eval_criteria_option_add (main.py:21025)
- eval_criteria_option_delete (main.py:21051)
- eval_criteria_option_edit (main.py:21077)
- eval_criteria_page (main.py:20783)
- vendor_eval_edit_page (main.py:13638)
- vendor_eval_edit_submit (main.py:13784)
- vendor_eval_page (main.py:13256)
- vendor_eval_submit (main.py:13492)

## fallback_payloads (8개 함수)

- _fallback_discard (main.py:27422)
- _fallback_peek (main.py:27405)
- _fallback_put (main.py:27371)
- _fallback_sweep_stale (main.py:27437)
- _fallback_take (main.py:27386)
- _payment_live_local_health (main.py:29611)
- cron_fallback_status (main.py:37027)
- master_cron_manage_page (main.py:40747)

## fastapi (39개 함수)

- _dst_draft_scope (main.py:9345)
- _dst_parse_counts (main.py:8927)
- _dst_parse_locs (main.py:8955)
- _dst_validate_common (main.py:9108)
- _generate_app_icon (main.py:21226)
- api_daily_stocktake_draft_get (main.py:9365)
- api_daily_stocktake_draft_post (main.py:9405)
- api_daily_stocktake_status (main.py:9313)
- api_page_desc (main.py:9525)
- api_presence_heartbeat (main.py:9561)
- api_presence_list (main.py:9606)
- closing_guide_file (main.py:34448)
- closing_guide_official (main.py:34434)
- closing_image (main.py:34279)
- closing_notify_toggle (main.py:35857)
- closing_notify_toggle_branch (main.py:35882)
- closing_notify_toggle_branch_all (main.py:35904)
- closing_reminder_test (main.py:35939)
- daily_stocktake_close (main.py:9187)
- daily_stocktake_delete (main.py:9485)
- daily_stocktake_reopen (main.py:9264)
- daily_stocktake_save (main.py:9138)
- inquiry_photo (main.py:34779)
- pwa_manifest (main.py:21148)
- pwa_service_worker (main.py:21165)
- qr_download (main.py:11624)
- scan_probe (main.py:12646)
- stock_closing_notify_desc (main.py:10308)
- stock_closing_notify_toggle (main.py:10272)
- stock_closing_notify_toggle_branch (main.py:10339)
- stock_closing_notify_toggle_branch_all (main.py:10401)
- stock_closing_reminder_test (main.py:10731)
- stock_closing_request (main.py:10438)
- stock_closing_request_test (main.py:10693)
- stock_closing_save (main.py:6933)
- ui_fonts (main.py:21391)
- ui_mock_preview (main.py:21256)
- ui_preview (main.py:21293)
- ui_v2_css (main.py:21284)

## hq_bonus_log (2개 함수)

- _apply_hq_targets (main.py:75)
- init_db (main.py:2410)

## html (54개 함수)

- _cash_book_rows_html (main.py:33289)
- _cl_notify_panel (main.py:35789)
- _closing_box (main.py:31852)
- _closing_branch_compare_html (main.py:31799)
- _closing_cash_html (main.py:31169)
- _closing_compare_table_html (main.py:31604)
- _closing_guide_bar (main.py:31421)
- _closing_receipt_form_html (main.py:32637)
- _closing_stat_chip (main.py:30615)
- _closing_status_card (main.py:30605)
- _closing_verify_compare_html (main.py:31720)
- _closing_verify_example_html (main.py:35207)
- _device_profile_form_fields (main.py:5132)
- _device_verify_html (main.py:5335)
- _my_security_page (main.py:5397)
- _po_verify_export_form_html (main.py:39018)
- _po_verify_page_html (main.py:38980)
- _po_verify_render_section (main.py:38946)
- _purchase_record_status_badge (main.py:656)
- _security_page_html (main.py:21459)
- adjust_get (main.py:12731)
- closing_cash_book_page (main.py:33334)
- closing_changes_page (main.py:32354)
- closing_guide_view (main.py:34366)
- closing_page (main.py:31868)
- closing_payments_page (main.py:34917)
- closing_receipt_view (main.py:34814)
- closing_verify_page (main.py:35229)
- closing_verify_preview (main.py:35284)
- dashboard (main.py:10959)
- inquiry_page (main.py:34491)
- inventory_page (main.py:11269)
- master_cron_manage_page (main.py:40747)
- master_data_page (main.py:22760)
- master_inquiries_page (main.py:34668)
- master_login_history_page (main.py:17695)
- master_stocktake_result_page (main.py:28318)
- master_survey_responses_page (main.py:16893)
- master_vendor_eval_page (main.py:13945)
- master_webhook_send_log_page (main.py:17587)

## id (3개 함수)

- _stmt_detail_html (main.py:41932)
- master_db_admin_page (main.py:22522)
- purchase_tracking_status_page (main.py:26616)

## if (7개 함수)

- _capture_stock_reflect_record (main.py:35970)
- _ensure_closing_change_records (main.py:32322)
- cron_cleanup_old_data (main.py:775)
- ensure_rollup_tables (rollup_actuals.py:18)
- init_auth_db (auth/login.py:53)
- init_db (main.py:2410)
- init_device_auth_db (auth/device.py:54)

## in (3개 함수)

- _db_admin_build_metric_jobs (main.py:22100)
- _db_admin_collect_overview (main.py:22178)
- cron_cleanup_old_data (main.py:775)

## information_schema (1개 함수)

- _db_admin_collect_overview (main.py:22178)

## input (2개 함수)

- _closing_cash_html (main.py:31169)
- purchase_order_product_settings_page (main.py:24658)

## inquiries (5개 함수)

- inquiry_page (main.py:34491)
- inquiry_photo (main.py:34779)
- inquiry_submit (main.py:34574)
- master_inquiries_page (main.py:34668)
- master_inquiries_read (main.py:34753)

## inquiry_photos (3개 함수)

- inquiry_photo (main.py:34779)
- inquiry_submit (main.py:34574)
- master_inquiries_page (main.py:34668)

## inventory (21개 함수)

- _capture_stock_snapshot_on_input (main.py:30034)
- _cleanup_orphan_inventory (main.py:27222)
- _daily_stocktake_items (main.py:7164)
- _fetch_and_process_s3_csv (main.py:27452)
- _process_raw_upload (main.py:37775)
- _process_raw_upload_master (main.py:37598)
- _safety_stock_dormant_sweep (main.py:23407)
- _stock_closing_live_items (main.py:5642)
- _take_stock_snapshot (main.py:30078)
- adjust_quantity (main.py:11969)
- api_qty (main.py:13061)
- cron_check_qr_raw_mismatch (main.py:18778)
- dashboard (main.py:10959)
- inventory_delete_selected (main.py:11435)
- inventory_page (main.py:11269)
- master_data_add (main.py:22931)
- master_data_upload (main.py:22979)
- master_stocktake_detail_page (main.py:28054)
- master_test_qr_raw_mismatch (main.py:19444)
- qr_init_upload (main.py:38287)
- qr_init_upload_ajax (main.py:38221)

## inventory_orphan_cleanup_log (2개 함수)

- _cleanup_orphan_inventory (main.py:27222)
- _log_row (main.py:27306)

## io (5개 함수)

- master_stocktake_result_export (main.py:28562)
- master_survey_target_list_upload (main.py:17209)
- purchase_order_product_master_upload (main.py:26411)
- safety_stock_compare_export (main.py:39894)
- safety_stock_upload (main.py:40359)

## items (22개 함수)

- _demo_purchase_rows (main.py:492)
- _do_scan_and_log (main.py:12406)
- _fetch_and_process_s3_csv (main.py:27452)
- _process_raw_upload (main.py:37775)
- _process_raw_upload_master (main.py:37598)
- _scan_get_core (main.py:12172)
- adjust_get (main.py:12731)
- adjust_post (main.py:12982)
- adjust_quantity (main.py:11969)
- generate_qr_image (main.py:11670)
- is_item_consumable (main.py:183)
- master_data_add (main.py:22931)
- master_data_delete_all (main.py:23064)
- master_data_delete_selected (main.py:23043)
- master_data_page (main.py:22760)
- master_data_upload (main.py:22979)
- master_page (main.py:21677)
- master_qr_generate_bulk (main.py:39206)
- qr_download (main.py:11624)
- qr_page (main.py:11693)
- scan_dup (main.py:12264)
- scan_post (main.py:12685)

## l (1개 함수)

- _sync_item_names_by_code (main.py:27171)

## login_history (2개 함수)

- create_session (auth/login.py:342)
- master_login_history_page (main.py:17695)

## login_security (1개 함수)

- authenticate (auth/login.py:282)

## menu_permission (3개 함수)

- get_menu_permissions (auth/login.py:453)
- has_menu_permission (auth/login.py:440)
- set_menu_permission (auth/login.py:464)

## monthly_branch_case_actual (2개 함수)

- _delete_month (rollup_actuals.py:128)
- recompute_month (rollup_actuals.py:134)

## monthly_purchase_actual (2개 함수)

- _delete_month (rollup_actuals.py:128)
- recompute_month (rollup_actuals.py:134)

## monthly_sales_actual (2개 함수)

- _delete_month (rollup_actuals.py:128)
- recompute_month (rollup_actuals.py:134)

## notice (8개 함수)

- master_notice_create (main.py:1354)
- master_notice_delete (main.py:1595)
- master_notice_detail (main.py:1378)
- master_notice_list (main.py:1155)
- master_notice_update (main.py:1570)
- notice_detail_page (main.py:1024)
- notice_list_page (main.py:977)
- notice_popup_check (main.py:1098)

## notice_popup_dismiss (3개 함수)

- master_notice_delete (main.py:1595)
- notice_popup_check (main.py:1098)
- notice_popup_dismiss (main.py:1126)

## notice_read_log (6개 함수)

- master_notice_delete (main.py:1595)
- master_notice_detail (main.py:1378)
- master_notice_list (main.py:1155)
- notice_detail_page (main.py:1024)
- notice_list_page (main.py:977)
- notice_mark_read (main.py:1077)

## notification_events (1개 함수)

- send_push_notification (main.py:918)

## on (1개 함수)

- init_db (main.py:2410)

## openpyxl (10개 함수)

- _build_po_verify_excel (main.py:39036)
- _build_purchase_order_excel (main.py:38516)
- _parse_sales_xlsx (main.py:29182)
- master_daily_stocktake_export (main.py:9814)
- master_stocktake_result_export (main.py:28562)
- master_survey_responses_export (main.py:17419)
- master_vendor_eval_export (main.py:14195)
- purchase_tracking_status_export (main.py:26949)
- safety_stock_compare_export (main.py:39894)
- statement_check_export (main.py:42983)

## order_cycle_vendor_rule (4개 함수)

- _compute_purchase_order_candidates (main.py:23508)
- purchase_order_product_settings_page (main.py:24658)
- purchase_order_vendor_rule_delete (main.py:26395)
- purchase_order_vendor_rule_save (main.py:26346)

## order_policy (1개 함수)

- _parse_order_cycle (main.py:25939)

## page_presence (2개 함수)

- api_presence_heartbeat (main.py:9561)
- api_presence_list (main.py:9606)

## payment_day_snapshots (9개 함수)

- _closing_load_all (main.py:30648)
- _payment_available_branch_names (main.py:30535)
- _payment_available_dates (main.py:30528)
- _payment_insert_snapshot (main.py:30343)
- _payment_refresh_start_snapshot (main.py:30383)
- _payment_rows_for_date (main.py:30489)
- _payment_snapshot_row (main.py:30360)
- _security_page_html (main.py:21459)
- cron_backfill_payment_snapshots (main.py:863)

## payment_records (23개 함수)

- _cash_book_collect (main.py:33153)
- _cl_notify_panel (main.py:35789)
- _cl_notify_targets (main.py:35655)
- _closing_cash_carry (main.py:31050)
- _closing_guess_guardians (main.py:30933)
- _closing_load_all (main.py:30648)
- _closing_mslot_groups (main.py:31698)
- _closing_payment_fingerprint (main.py:30756)
- _closing_resolve_branch (main.py:30628)
- _closing_verify_current (main.py:35120)
- _payment_available_branch_names (main.py:30535)
- _payment_available_dates (main.py:30528)
- _payment_backfill_snapshots (main.py:30542)
- _payment_capture_start_snapshot (main.py:30435)
- _payment_cleanup_old_records (main.py:29663)
- _payment_create_final_snapshots (main.py:30450)
- _payment_live_rows (main.py:30301)
- _payment_rows_for_date (main.py:30489)
- _save_payment_rows (main.py:29461)
- closing_changes_page (main.py:32354)
- closing_page (main.py:31868)
- cron_backfill_payment_snapshots (main.py:863)
- master_cron_manage_page (main.py:40747)

## payment_slot_state (1개 함수)

- _save_payment_rows (main.py:29461)

## payment_sync_log (9개 함수)

- _payment_cleanup_old_records (main.py:29663)
- _payment_live_local_health (main.py:29611)
- _payment_log_insert (main.py:29591)
- _payment_prev_success (main.py:29527)
- closing_page (main.py:31868)
- closing_verify_page (main.py:35229)
- cron_check_external_data_freshness (main.py:36971)
- cron_fallback_status (main.py:37027)
- master_cron_manage_page (main.py:40747)

## permission_template (2개 함수)

- get_permission_templates (auth/login.py:475)
- save_permission_template (auth/login.py:496)

## permission_template_item (2개 함수)

- get_template_items (auth/login.py:485)
- save_permission_template (auth/login.py:496)

## pg_stat_user_tables (1개 함수)

- _db_admin_collect_overview (main.py:22178)

## pil (4개 함수)

- _compress_image_for_teams_upload (main.py:20492)
- _generate_app_icon (main.py:21226)
- closing_upload (main.py:34196)
- generate_qr_bytes (main.py:11525)

## product_lead_time (1개 함수)

- _process_lead_time_upload (main.py:36403)

## product_master (31개 함수)

- _cleanup_orphan_inventory (main.py:27222)
- _compute_purchase_order_candidates (main.py:23508)
- _compute_purchase_tracking_snapshot (main.py:36296)
- _compute_safety_recommendations (main.py:39294)
- _daily_stocktake_pm_map (main.py:7111)
- _demo_purchase_rows (main.py:492)
- _eod_alert_candidates (main.py:18938)
- _fetch_and_process_purchase_records_csv (main.py:36498)
- _item_cost_map (rollup_actuals.py:109)
- _po_get_unregistered_products (main.py:25778)
- _po_load_product_info (main.py:38497)
- _po_resolve_item_code (main.py:26511)
- _po_verify_build_context (main.py:38829)
- _process_product_master_csv_text (main.py:37218)
- _process_purchase_records_upload (main.py:36199)
- _set_manual_safety_override (main.py:25955)
- _set_min_safety_qty (main.py:25912)
- _set_order_cycle (main.py:25978)
- _stmt_products (main.py:41658)
- init_db (main.py:2410)
- is_item_consumable (main.py:183)
- purchase_order_product_master_bulk_apply (main.py:26237)
- purchase_order_product_master_bulk_save (main.py:26141)
- purchase_order_product_master_hide (main.py:26299)
- purchase_order_product_master_register_new (main.py:25845)
- purchase_order_product_master_save (main.py:26039)
- purchase_order_product_master_unhide_item (main.py:26322)
- purchase_order_product_master_upload (main.py:26411)
- purchase_order_product_settings_page (main.py:24658)
- purchase_order_settings_guide (main.py:25441)
- purchase_tracking_page (main.py:23076)

## psycopg2 (1개 함수)

- _capture_safety_stock_snapshot (main.py:23939)

## pull_requests (4개 함수)

- _create_pull_request (main.py:36751)
- cron_pull_request_complete (main.py:36835)
- cron_pull_request_pending (main.py:36804)
- master_pull_request_status (main.py:41135)

## purchase_approvals (2개 함수)

- cron_upload_purchase_approvals (main.py:36862)
- master_purchase_approvals_data (main.py:41160)

## purchase_order_monthly_exception (5개 함수)

- _compute_purchase_order_candidates (main.py:23508)
- purchase_order_monthly_exception_list (main.py:26522)
- purchase_order_monthly_exception_save (main.py:26542)
- purchase_order_product_settings_page (main.py:24658)
- purchase_order_settings_guide (main.py:25441)

## purchase_records (19개 함수)

- _compute_purchase_order_candidates (main.py:23508)
- _compute_purchase_tracking_snapshot (main.py:36296)
- _daily_stocktake_pm_map (main.py:7111)
- _eod_alert_candidates (main.py:18938)
- _fetch_and_process_purchase_records_csv (main.py:36498)
- _po_get_unregistered_products (main.py:25778)
- _process_purchase_records_upload (main.py:36199)
- _safety_stock_dormant_sweep (main.py:23407)
- _stmt_fetch_orders (main.py:41747)
- cron_check_external_data_freshness (main.py:36971)
- cron_fallback_status (main.py:37027)
- fetch_new_purchase_records_since (main.py:631)
- fetch_purchase_records (main.py:576)
- init_db (main.py:2410)
- master_cron_manage_page (main.py:40747)
- purchase_tracking_page (main.py:23076)
- purchase_tracking_status_export (main.py:26949)
- purchase_tracking_status_page (main.py:26616)
- recompute_month (rollup_actuals.py:134)

## purchase_tracking_snapshot (4개 함수)

- _compute_purchase_tracking_snapshot (main.py:36296)
- purchase_tracking_history_page (main.py:27062)
- purchase_tracking_status_export (main.py:26949)
- purchase_tracking_status_page (main.py:26616)

## push_notification_settings (4개 함수)

- push_get_settings (main.py:2204)
- push_subscribe (main.py:2149)
- push_update_settings (main.py:2226)
- send_push_notification (main.py:918)

## push_subscriptions (4개 함수)

- push_get_settings (main.py:2204)
- push_subscribe (main.py:2149)
- push_update_settings (main.py:2226)
- send_push_notification (main.py:918)

## pypdf (1개 함수)

- _stmt_parse_pdf (main.py:41580)

## pywebpush (1개 함수)

- send_push_notification (main.py:918)

## qna_answer (7개 함수)

- master_qna_answer (main.py:2121)
- master_qna_delete (main.py:2108)
- master_qna_detail (main.py:2021)
- qna_delete (main.py:1957)
- qna_detail_page (main.py:1774)
- qna_edit_form (main.py:1853)
- qna_edit_submit (main.py:1924)

## qna_post (10개 함수)

- master_qna_answer (main.py:2121)
- master_qna_delete (main.py:2108)
- master_qna_detail (main.py:2021)
- master_qna_list (main.py:1982)
- qna_delete (main.py:1957)
- qna_detail_page (main.py:1774)
- qna_edit_form (main.py:1853)
- qna_edit_submit (main.py:1924)
- qna_list_page (main.py:1613)
- qna_write_submit (main.py:1720)

## qr_init_log (2개 함수)

- qr_init_upload (main.py:38287)
- qr_init_upload_ajax (main.py:38221)

## raw_inventory (25개 함수)

- _capture_stock_snapshot_on_input (main.py:30034)
- _cleanup_orphan_inventory (main.py:27222)
- _eod_alert_candidates (main.py:18938)
- _fetch_and_process_s3_csv (main.py:27452)
- _po_get_unregistered_products (main.py:25778)
- _process_raw_upload (main.py:37775)
- _process_raw_upload_master (main.py:37598)
- _raw_inventory_map_asof (main.py:24036)
- _select_stocktake_items (main.py:27803)
- _sync_item_names_by_code (main.py:27171)
- _take_stock_snapshot (main.py:30078)
- cron_check_external_data_freshness (main.py:36971)
- cron_fallback_status (main.py:37027)
- dashboard (main.py:10959)
- fetch_raw_inventory (main.py:5616)
- master_cron_manage_page (main.py:40747)
- master_data_add (main.py:22931)
- master_data_upload (main.py:22979)
- master_page (main.py:21677)
- master_stocktake_detail_page (main.py:28054)
- purchase_tracking_status_export (main.py:26949)
- purchase_tracking_status_page (main.py:26616)
- raw_branch_page (main.py:37973)
- raw_upload_clear (main.py:37949)
- raw_upload_page (main.py:24531)

## raw_inventory_history (3개 함수)

- _fetch_and_process_s3_csv (main.py:27452)
- _raw_inventory_map_asof (main.py:24036)
- stock_closing_verify (main.py:6482)

## raw_inventory_sync_state (5개 함수)

- _fetch_and_process_s3_csv (main.py:27452)
- cron_check_external_data_freshness (main.py:36971)
- cron_fallback_status (main.py:37027)
- dashboard (main.py:10959)
- master_cron_manage_page (main.py:40747)

## receipt_entries (4개 함수)

- _closing_load_all (main.py:30648)
- _closing_save_receipt_groups (main.py:31473)
- closing_receipt_page (main.py:32680)
- closing_receipt_save (main.py:32728)

## receipt_entry_lines (4개 함수)

- _closing_load_all (main.py:30648)
- _closing_save_receipt_groups (main.py:31473)
- closing_receipt_page (main.py:32680)
- closing_receipt_save (main.py:32728)

## receipt_images (8개 함수)

- _receipt_ocr_backfill (main.py:34005)
- closing_image (main.py:34279)
- closing_image_delete (main.py:34870)
- closing_page (main.py:31868)
- closing_receipt_view (main.py:34814)
- closing_upload (main.py:34196)
- init_db (main.py:2410)
- receipt_ocr_image (main.py:34108)

## receipt_ocr_corrections (1개 함수)

- _closing_save_receipt_groups (main.py:31473)

## receipt_ocr_jobs (7개 함수)

- _receipt_ocr_backfill (main.py:34005)
- _receipt_ocr_enqueue (main.py:33994)
- closing_page (main.py:31868)
- closing_upload (main.py:34196)
- receipt_ocr_claim (main.py:34054)
- receipt_ocr_image (main.py:34108)
- receipt_ocr_result (main.py:34133)

## receipt_ocr_parser (1개 함수)

- _receipt_ocr_clean_payload (main.py:34024)

## receipt_ocr_results (2개 함수)

- _closing_receipt_ocr_prefill (main.py:31551)
- receipt_ocr_result (main.py:34133)

## rollup_actuals (3개 함수)

- _save_sales_rows (main.py:28854)
- cron_rollup_monthly_actuals (main.py:36152)
- cron_sync_sales_latest (main.py:36127)

## rollup_dirty_month (2개 함수)

- mark_rollup_dirty (rollup_actuals.py:79)
- rollup_months (rollup_actuals.py:215)

## safety_stock (12개 함수)

- _compute_purchase_order_candidates (main.py:23508)
- _compute_safety_recommendations (main.py:39294)
- _eod_alert_candidates (main.py:18938)
- _po_get_unregistered_products (main.py:25778)
- _po_verify_build_context (main.py:38829)
- _safety_stock_dormant_sweep (main.py:23407)
- safety_stock_compare_apply (main.py:39747)
- safety_stock_delete (main.py:40422)
- safety_stock_delete_all (main.py:40443)
- safety_stock_page (main.py:39998)
- safety_stock_save (main.py:40322)
- safety_stock_upload (main.py:40359)

## safety_stock_change_log (1개 함수)

- safety_stock_compare_apply (main.py:39747)

## safety_stock_daily_snapshot (5개 함수)

- _capture_safety_stock_snapshot (main.py:23939)
- _safety_tracking_fetch (main.py:24109)
- _safety_tracking_summary (main.py:24184)
- init_db (main.py:2410)
- safety_stock_tracking_page (main.py:24203)

## safety_stock_dormant (1개 함수)

- _safety_stock_dormant_sweep (main.py:23407)

## sales_excluded_summary (4개 함수)

- _cleanup_sales_retention (main.py:28997)
- _known_excluded_names (main.py:28821)
- _save_sales_excluded (main.py:28831)
- _sync_sales_records (main.py:28925)

## sales_item_alias (2개 함수)

- _sales_alias_map (main.py:28765)
- init_db (main.py:2410)

## sales_records (13개 함수)

- _auto_safety_daily_stats (main.py:23465)
- _cleanup_sales_retention (main.py:28997)
- _compute_safety_recommendations (main.py:39294)
- _eod_alert_candidates (main.py:18938)
- _safety_compare_load (main.py:39400)
- _safety_stock_dormant_sweep (main.py:23407)
- _save_sales_rows (main.py:28854)
- _sc_day_flows (main.py:5781)
- _sync_sales_records (main.py:28925)
- cron_check_external_data_freshness (main.py:36971)
- cron_fallback_status (main.py:37027)
- master_cron_manage_page (main.py:40747)
- recompute_month (rollup_actuals.py:134)

## scan_log (12개 함수)

- _do_scan_and_log (main.py:12406)
- _sc_day_flows (main.py:5781)
- _scan_get_core (main.py:12172)
- _stock_closing_live_items (main.py:5642)
- _today_scan_out_map (main.py:53)
- dashboard (main.py:10959)
- master_sc_estimate_test (main.py:6769)
- scan_done (main.py:12437)
- scan_log_delete (main.py:21098)
- scan_log_delete_all (main.py:21126)
- scan_log_page (main.py:13083)
- scan_post (main.py:12685)

## scan_pending_confirm (3개 함수)

- _scan_get_core (main.py:12172)
- scan_confirm (main.py:12371)
- scan_dup (main.py:12264)

## scan_probe_log (1개 함수)

- scan_probe (main.py:12646)

## scan_view_log (2개 함수)

- _scan_log_view (main.py:12051)
- scan_done (main.py:12437)

## sessions (9개 함수)

- _view_as_readonly_guard (main.py:229)
- create_session (auth/login.py:342)
- delete_session (auth/login.py:415)
- get_session (auth/login.py:359)
- init_auth_db (auth/login.py:53)
- master_view_as (main.py:21634)
- master_view_as_exit (main.py:21659)
- my_security_enroll (main.py:5448)
- revoke_device (auth/device.py:279)

## set (34개 함수)

- _apply_hq_targets (main.py:75)
- _capture_safety_stock_snapshot (main.py:23939)
- _compute_purchase_tracking_snapshot (main.py:36296)
- _dst_write_counts (main.py:9007)
- _fetch_and_process_purchase_records_csv (main.py:36498)
- _fetch_and_process_s3_csv (main.py:27452)
- _freshness_should_alert (main.py:36953)
- _payment_upsert_cash_movement (main.py:30329)
- _process_lead_time_upload (main.py:36403)
- _process_product_master_csv_text (main.py:37218)
- _process_purchase_records_upload (main.py:36199)
- _process_raw_upload (main.py:37775)
- _process_raw_upload_master (main.py:37598)
- _process_vendor_master_csv_text (main.py:37464)
- _sales_rolling_set_status (main.py:29038)
- api_daily_stocktake_draft_post (main.py:9405)
- api_presence_heartbeat (main.py:9561)
- closing_cash_save (main.py:33022)
- cron_upload_purchase_approvals (main.py:36862)
- mark_rollup_dirty (rollup_actuals.py:79)
- master_data_add (main.py:22931)
- master_data_upload (main.py:22979)
- master_survey_target_list_upload (main.py:17209)
- notice_popup_dismiss (main.py:1126)
- purchase_order_product_master_save (main.py:26039)
- purchase_order_product_master_upload (main.py:26411)
- qr_init_upload (main.py:38287)
- qr_init_upload_ajax (main.py:38221)
- receipt_ocr_result (main.py:34133)
- safety_stock_compare_apply (main.py:39747)
- safety_stock_save (main.py:40322)
- safety_stock_upload (main.py:40359)
- statement_check_alias_save (main.py:43134)
- upsert_suffix (db.py:81)

## sqlite_master (1개 함수)

- init_db (main.py:2410)

## starlette (1개 함수)

- _ui_v2_html_inject (main.py:294)

## statement_item_map (8개 함수)

- _stmt_alias_rows (main.py:41685)
- _stmt_import_file (main.py:42758)
- statement_check_alias_delete (main.py:43164)
- statement_check_alias_save (main.py:43134)
- statement_check_alias_update (main.py:42714)
- statement_check_aliases_page (main.py:42571)
- statement_check_export (main.py:42983)
- statement_check_save (main.py:43035)

## statement_rows (7개 함수)

- _stmt_compare (main.py:41804)
- _stmt_import_file (main.py:42758)
- statement_check_delete (main.py:43182)
- statement_check_export (main.py:42983)
- statement_check_month_page (main.py:42406)
- statement_check_page (main.py:42385)
- statement_check_save (main.py:43035)

## statement_uploads (8개 함수)

- _stmt_compare (main.py:41804)
- _stmt_detail_html (main.py:41932)
- _stmt_import_file (main.py:42758)
- statement_check_delete (main.py:43182)
- statement_check_export (main.py:42983)
- statement_check_month_page (main.py:42406)
- statement_check_page (main.py:42385)
- statement_check_save (main.py:43035)

## stock_closing_lines (6개 함수)

- _capture_stock_reflect_record (main.py:35970)
- init_db (main.py:2410)
- master_sc_estimate_test (main.py:6769)
- stock_closing_page (main.py:5971)
- stock_closing_save (main.py:6933)
- stock_closing_verify (main.py:6482)

## stock_closing_saves (11개 함수)

- _sc_mismatch_branches (main.py:10550)
- _sc_missing_branches (main.py:10510)
- _take_stock_snapshot (main.py:30078)
- cron_closing_changes_capture (main.py:36009)
- init_db (main.py:2410)
- master_sc_estimate_test (main.py:6769)
- stock_closing_page (main.py:5971)
- stock_closing_request (main.py:10438)
- stock_closing_save (main.py:6933)
- stock_closing_status_page (main.py:10833)
- stock_closing_verify (main.py:6482)

## stock_daily_snapshot (4개 함수)

- _capture_stock_snapshot_on_input (main.py:30034)
- _stock_closing_live_items (main.py:5642)
- _take_stock_snapshot (main.py:30078)
- stock_closing_save (main.py:6933)

## stock_reflect_records (1개 함수)

- _capture_stock_reflect_record (main.py:35970)

## stocktake_excluded_items (1개 함수)

- _select_stocktake_items (main.py:27803)

## stocktake_record (8개 함수)

- master_stocktake_detail_page (main.py:28054)
- master_stocktake_page (main.py:27945)
- master_stocktake_result_delete (main.py:28541)
- master_stocktake_result_export (main.py:28562)
- master_stocktake_result_page (main.py:28318)
- master_stocktake_result_resubmit (main.py:28503)
- master_stocktake_result_update (main.py:28475)
- master_stocktake_save (main.py:28270)

## stocktake_selection (4개 함수)

- _select_stocktake_items (main.py:27803)
- master_stocktake_detail_page (main.py:28054)
- master_stocktake_page (main.py:27945)
- master_stocktake_result_page (main.py:28318)

## style (15개 함수)

- _my_security_page (main.py:5397)
- _security_page_html (main.py:21459)
- _stmt_detail_html (main.py:41932)
- _stmt_list_html (main.py:42271)
- daily_stocktake_guide (main.py:8679)
- daily_stocktake_page (main.py:7245)
- master_cron_manage_page (main.py:40747)
- master_custom_channel_page (main.py:18207)
- master_qna_list (main.py:1982)
- master_stocktake_result_page (main.py:28318)
- purchase_order_new_product_guide (main.py:25331)
- purchase_order_product_settings_page (main.py:24658)
- qna_list_page (main.py:1613)
- statement_check_aliases_page (main.py:42571)
- statement_check_month_page (main.py:42406)

## survey (17개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:18699)
- master_survey_answer_key_link (main.py:15842)
- master_survey_create (main.py:15969)
- master_survey_delete (main.py:16051)
- master_survey_duplicate (main.py:16062)
- master_survey_list_page (main.py:15531)
- master_survey_qr (main.py:15865)
- master_survey_questions_page (main.py:16143)
- master_survey_responses_export (main.py:17419)
- master_survey_responses_page (main.py:16893)
- master_survey_toggle (main.py:16006)
- master_survey_update_info (main.py:16019)
- survey_answer_key_page (main.py:15893)
- survey_edit_page (main.py:15255)
- survey_list_page (main.py:14511)
- survey_submit (main.py:15071)
- survey_write_page (main.py:14624)

## survey_answer (7개 함수)

- master_survey_question_delete (main.py:16871)
- master_survey_questions_page (main.py:16143)
- master_survey_responses_export (main.py:17419)
- master_survey_responses_page (main.py:16893)
- survey_edit_page (main.py:15255)
- survey_edit_submit (main.py:15473)
- survey_submit (main.py:15071)

## survey_question (14개 함수)

- master_survey_duplicate (main.py:16062)
- master_survey_list_page (main.py:15531)
- master_survey_question_delete (main.py:16871)
- master_survey_question_reorder (main.py:16766)
- master_survey_question_save (main.py:16690)
- master_survey_question_toggle (main.py:16857)
- master_survey_questions_page (main.py:16143)
- master_survey_responses_export (main.py:17419)
- master_survey_responses_page (main.py:16893)
- survey_answer_key_page (main.py:15893)
- survey_edit_page (main.py:15255)
- survey_edit_submit (main.py:15473)
- survey_submit (main.py:15071)
- survey_write_page (main.py:14624)

## survey_question_option (9개 함수)

- master_survey_duplicate (main.py:16062)
- master_survey_question_save (main.py:16690)
- master_survey_questions_page (main.py:16143)
- master_survey_responses_export (main.py:17419)
- master_survey_responses_page (main.py:16893)
- survey_answer_key_page (main.py:15893)
- survey_edit_page (main.py:15255)
- survey_submit (main.py:15071)
- survey_write_page (main.py:14624)

## survey_response (10개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:18699)
- master_survey_list_page (main.py:15531)
- master_survey_responses_delete (main.py:17400)
- master_survey_responses_export (main.py:17419)
- master_survey_responses_page (main.py:16893)
- master_survey_responses_request_resubmit (main.py:17189)
- survey_edit_page (main.py:15255)
- survey_edit_submit (main.py:15473)
- survey_list_page (main.py:14511)
- survey_submit (main.py:15071)

## survey_score_legend (4개 함수)

- master_survey_create (main.py:15969)
- master_survey_duplicate (main.py:16062)
- survey_edit_page (main.py:15255)
- survey_write_page (main.py:14624)

## survey_section (8개 함수)

- master_survey_duplicate (main.py:16062)
- master_survey_question_reorder (main.py:16766)
- master_survey_questions_page (main.py:16143)
- master_survey_section_delete (main.py:16844)
- master_survey_section_save (main.py:16812)
- survey_answer_key_page (main.py:15893)
- survey_edit_page (main.py:15255)
- survey_write_page (main.py:14624)

## survey_target_list (5개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:18699)
- master_survey_responses_export (main.py:17419)
- master_survey_responses_page (main.py:16893)
- master_survey_target_list_clear (main.py:17389)
- master_survey_target_list_upload (main.py:17209)

## system_settings (48개 함수)

- _apply_hq_targets (main.py:75)
- _cl_branch_on_set (main.py:35638)
- _cl_setting_on (main.py:35617)
- _cl_setting_set (main.py:35624)
- _compute_purchase_order_candidates (main.py:23508)
- _cron_failure_notifications_enabled (main.py:40503)
- _cron_job_enabled (main.py:40643)
- _cron_source_custom (main.py:40671)
- _freshness_should_alert (main.py:36953)
- _ns_teams_enabled (main.py:19690)
- _pagedesc_fetch (main.py:3986)
- _process_product_master_csv_text (main.py:37218)
- _process_vendor_master_csv_text (main.py:37464)
- _sales_rolling_set_status (main.py:29038)
- _sc_branch_on_set (main.py:10196)
- _sc_setting_on (main.py:10107)
- _sc_setting_text (main.py:10124)
- _scan_probe_enabled (main.py:12631)
- _select_stocktake_items (main.py:27803)
- _stocktake_send_announce (main.py:27752)
- api_page_desc (main.py:9525)
- closing_notify_toggle_branch_all (main.py:35904)
- column_defaults_save (main.py:3899)
- cron_check_new_purchase (main.py:18840)
- cron_check_qr_raw_mismatch (main.py:18778)
- cron_closing_reminder (main.py:36056)
- cron_fallback_status (main.py:37027)
- cron_send_eod_alert (main.py:19260)
- cron_send_unsubmitted_reminder (main.py:18626)
- cron_stock_closing_reminder (main.py:10769)
- master_cron_manage_page (main.py:40747)
- master_cron_manage_source_url (main.py:41224)
- master_cron_manage_toggle (main.py:41189)
- master_notification_settings_page (main.py:19619)
- master_teams_webhook_page (main.py:19805)
- master_test_eod_alert (main.py:19068)
- master_toggle_eod_alert (main.py:19145)
- master_toggle_eod_alert_test (main.py:19173)
- master_toggle_purchase_new_teams (main.py:19592)
- master_toggle_qr_raw_mismatch_teams (main.py:19565)

## tbody (1개 함수)

- _stmt_detail_html (main.py:41932)

## td (2개 함수)

- _closing_cash_html (main.py:31169)
- notice_list_page (main.py:977)

## teams_custom_channel (5개 함수)

- cron_send_scheduled_messages (main.py:18580)
- master_custom_channel_add (main.py:18451)
- master_custom_channel_broadcast (main.py:18487)
- master_custom_channel_delete (main.py:18471)
- master_custom_channel_page (main.py:18207)

## teams_draft_message (4개 함수)

- master_draft_delete (main.py:20767)
- master_draft_list (main.py:20725)
- master_draft_save (main.py:20739)
- master_teams_webhook_page (main.py:19805)

## teams_scheduled_message (11개 함수)

- cron_send_scheduled_messages (main.py:18580)
- master_branch_schedule_add (main.py:20637)
- master_branch_schedule_delete (main.py:20712)
- master_branch_schedule_edit (main.py:20687)
- master_branch_schedule_list (main.py:20662)
- master_branch_schedule_toggle (main.py:20675)
- master_custom_channel_page (main.py:18207)
- master_schedule_add (main.py:18517)
- master_schedule_delete (main.py:18566)
- master_schedule_toggle (main.py:18551)
- master_teams_webhook_page (main.py:19805)

## teams_send_log (3개 함수)

- master_webhook_send_log_page (main.py:17587)
- send_teams_notification (main.py:5544)
- send_teams_notification_to_url (main.py:5499)

## teams_webhook (3개 함수)

- master_teams_webhook_page (main.py:19805)
- master_teams_webhook_save (main.py:20457)
- send_teams_notification (main.py:5544)

## trusted_devices (11개 함수)

- _my_security_page (main.py:5397)
- _retire_same_named_active_devices (main.py:5158)
- active_device_count (auth/device.py:239)
- create_trusted_device (auth/device.py:186)
- device_counts_by_login (auth/device.py:249)
- get_device_by_token (auth/device.py:210)
- get_session (auth/login.py:359)
- list_devices (auth/device.py:270)
- my_security_revoke (main.py:5477)
- revoke_device (auth/device.py:279)
- touch_device (auth/device.py:227)

## urllib (21개 함수)

- _closing_back_url (main.py:30595)
- _closing_branch_compare_html (main.py:31799)
- _sc_adjust_cell (main.py:5941)
- api_popose_po_export (main.py:9950)
- closing_cash_book_xlsx (main.py:33456)
- closing_changes_page (main.py:32354)
- closing_guide_file (main.py:34448)
- closing_image_delete (main.py:34870)
- closing_page (main.py:31868)
- master_daily_stocktake_export (main.py:9814)
- master_qr_generate_bulk (main.py:39206)
- master_survey_responses_export (main.py:17419)
- master_vendor_eval_export (main.py:14195)
- purchase_order_preview_export (main.py:38605)
- purchase_order_verify_export (main.py:39176)
- purchase_tracking_status_export (main.py:26949)
- safety_stock_compare_export (main.py:39894)
- safety_stock_compare_page (main.py:39551)
- safety_stock_tracking_export (main.py:24353)
- statement_check_export (main.py:42983)
- stock_closing_status_page (main.py:10833)

## vendor_evaluation_answer (8개 함수)

- eval_criteria_delete (main.py:20988)
- eval_criteria_option_delete (main.py:21051)
- master_vendor_eval_export (main.py:14195)
- master_vendor_eval_page (main.py:13945)
- vendor_eval_edit_page (main.py:13638)
- vendor_eval_edit_submit (main.py:13784)
- vendor_eval_history (main.py:13563)
- vendor_eval_submit (main.py:13492)

## vendor_evaluation_v2 (14개 함수)

- _vendor_eval_completed_target_count (main.py:373)
- master_vendor_eval_delete (main.py:14152)
- master_vendor_eval_delete_all (main.py:14170)
- master_vendor_eval_export (main.py:14195)
- master_vendor_eval_page (main.py:13945)
- master_vendor_eval_request_resubmit (main.py:14135)
- master_vendor_eval_summary (main.py:14259)
- vendor_eval_edit_page (main.py:13638)
- vendor_eval_edit_submit (main.py:13784)
- vendor_eval_history (main.py:13563)
- vendor_eval_page (main.py:13256)
- vendor_eval_reeval_next (main.py:13848)
- vendor_eval_reeval_start (main.py:13619)
- vendor_eval_submit (main.py:13492)

## vendor_master (8개 함수)

- _demo_purchase_rows (main.py:492)
- _process_vendor_master_csv_text (main.py:37464)
- _vendor_eval_target_vendor_count (main.py:366)
- init_db (main.py:2410)
- master_page (main.py:21677)
- vendor_master_add (main.py:14470)
- vendor_master_delete (main.py:14494)
- vendor_master_page (main.py:14374)
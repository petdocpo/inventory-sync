# 테이블별 사용 함수


## accounts (18개 함수)

- _create_device_auto_session (main.py:5181)
- _device_branch_choices (main.py:5072)
- _security_page_html (main.py:21503)
- add_branch (auth/login.py:170)
- authenticate (auth/login.py:282)
- delete_branch (auth/login.py:241)
- get_branches (auth/login.py:148)
- get_session (auth/login.py:359)
- init_auth_db (auth/login.py:53)
- master_notice_list (main.py:1163)
- master_security_issue_code (main.py:21655)
- master_stocktake_detail_page (main.py:28098)
- master_stocktake_page (main.py:27989)
- master_stocktake_result_page (main.py:28362)
- master_stocktake_result_resubmit (main.py:28547)
- master_stocktake_save (main.py:28314)
- master_view_as (main.py:21678)
- update_branch_account (auth/login.py:197)

## adjustment_log (5개 함수)

- _apply_hq_targets (main.py:75)
- adjust_delete_all_logs (main.py:13090)
- adjust_delete_logs (main.py:13063)
- adjust_get (main.py:12775)
- adjust_post (main.py:13026)

## auto_login_tokens (2개 함수)

- create_auto_login_token (auth/login.py:422)
- get_auto_login_info (auth/login.py:434)

## calendar (3개 함수)

- _cash_book_collect (main.py:33197)
- closing_cash_book_page (main.py:33378)
- closing_cash_book_xlsx (main.py:33500)

## cand (1개 함수)

- _po_get_unregistered_products (main.py:25822)

## cash_daily_movements (2개 함수)

- _closing_cash_carry (main.py:31094)
- _payment_upsert_cash_movement (main.py:30373)

## class (10개 함수)

- _closing_cash_html (main.py:31213)
- _po_verify_render_section (main.py:39014)
- closing_cash_book_page (main.py:33378)
- master_notice_detail (main.py:1386)
- master_notice_list (main.py:1163)
- notice_list_page (main.py:985)
- purchase_order_product_settings_page (main.py:24702)
- safety_stock_compare_page (main.py:39619)
- safety_stock_page (main.py:40066)
- safety_stock_tracking_page (main.py:24247)

## closing_cash (5개 함수)

- _cash_book_collect (main.py:33197)
- _closing_cash_carry (main.py:31094)
- _closing_cash_load (main.py:31073)
- closing_cash_save (main.py:33066)
- closing_page (main.py:31912)

## closing_cash_lines (5개 함수)

- _cash_book_collect (main.py:33197)
- _closing_cash_carry (main.py:31094)
- _closing_cash_load (main.py:31073)
- closing_cash_save (main.py:33066)
- closing_page (main.py:31912)

## closing_change_records (1개 함수)

- _capture_closing_change_record (main.py:32375)

## closing_guide_files (4개 함수)

- _closing_guide_bar (main.py:31465)
- closing_guide_file (main.py:34492)
- closing_guide_upload (main.py:34356)
- closing_guide_view (main.py:34410)

## closing_issues (1개 함수)

- closing_save (main.py:33599)

## closing_memos (2개 함수)

- _closing_get_memos (main.py:31039)
- _closing_save_memo (main.py:31046)

## closing_row_orders (2개 함수)

- _closing_row_order (main.py:30763)
- closing_row_order_save (main.py:32911)

## closing_saves (8개 함수)

- _cl_notify_targets (main.py:35699)
- _closing_get_save (main.py:31030)
- _closing_verify_current (main.py:35164)
- _security_page_html (main.py:21503)
- closing_changes_page (main.py:32398)
- closing_page (main.py:31912)
- closing_save (main.py:33599)
- cron_closing_changes_capture (main.py:36053)

## collections (2개 함수)

- _capture_safety_stock_snapshot (main.py:23983)
- _closing_verify_day_diff (main.py:35198)

## cron_failure_log (3개 함수)

- _cron_last_failure (main.py:40795)
- cron_failure_log_page (main.py:40623)
- report_cron_failure (main.py:40585)

## daily_stocktake_drafts (2개 함수)

- api_daily_stocktake_draft_get (main.py:9409)
- api_daily_stocktake_draft_post (main.py:9449)

## daily_stocktake_lines (6개 함수)

- _dst_missing_items (main.py:9131)
- _dst_write_counts (main.py:9051)
- daily_stocktake_delete (main.py:9529)
- daily_stocktake_page (main.py:7275)
- init_db (main.py:2418)
- master_daily_stocktake_export (main.py:9858)

## daily_stocktake_saves (10개 함수)

- _dst_get_or_create_save (main.py:9026)
- _dst_write_counts (main.py:9051)
- api_daily_stocktake_status (main.py:9357)
- daily_stocktake_close (main.py:9231)
- daily_stocktake_delete (main.py:9529)
- daily_stocktake_page (main.py:7275)
- daily_stocktake_reopen (main.py:9308)
- init_db (main.py:2418)
- master_daily_stocktake_export (main.py:9858)
- master_daily_stocktake_page (main.py:9677)

## data (17개 함수)

- _closing_branch_compare_html (main.py:31843)
- _closing_receipt_form_html (main.py:32681)
- _closing_verify_compare_html (main.py:31764)
- closing_changes_page (main.py:32398)
- closing_page (main.py:31912)
- closing_payments_page (main.py:34961)
- closing_verify_page (main.py:35273)
- closing_verify_preview (main.py:35328)
- daily_stocktake_page (main.py:7275)
- daily_stocktake_test (main.py:8805)
- master_daily_stocktake_page (main.py:9677)
- purchase_order_preview_page (main.py:24438)
- purchase_order_settings_guide (main.py:25485)
- stock_closing_page (main.py:5979)
- stock_closing_status_page (main.py:10877)
- stock_closing_verify (main.py:6490)
- stock_closing_verify_sample (main.py:6711)

## datetime (90개 함수)

- _auto_safety_daily_stats (main.py:23509)
- _backfill_safety_stock_snapshots (main.py:24122)
- _capture_closing_change_record (main.py:32375)
- _capture_stock_reflect_record (main.py:36014)
- _capture_stock_snapshot_on_input (main.py:30078)
- _cash_book_collect (main.py:33197)
- _cleanup_orphan_inventory (main.py:27266)
- _cleanup_sales_retention (main.py:29041)
- _closing_cash_carry (main.py:31094)
- _closing_cash_html (main.py:31213)
- _compute_purchase_tracking_snapshot (main.py:36364)
- _compute_safety_recommendations (main.py:39362)
- _db_admin_collect_overview (main.py:22222)
- _demo_purchase_rows (main.py:492)
- _dst_validate_common (main.py:9152)
- _eod_alert_candidates (main.py:18982)
- _fallback_sweep_stale (main.py:27481)
- _fetch_and_process_purchase_records_csv (main.py:36566)
- _hours_ago (main.py:40806)
- _hq_today (main.py:70)
- _kst_now (main.py:38554)
- _kst_today (main.py:13293)
- _now (auth/device.py:25)
- _payment_backfill_snapshots (main.py:30586)
- _payment_cleanup_old_records (main.py:29707)
- _payment_freshness (main.py:29590)
- _payment_parse_kst_ts (main.py:29890)
- _payment_parse_s3_lm (main.py:29901)
- _payment_refresh_start_snapshot (main.py:30427)
- _receipt_ocr_backfill (main.py:34049)
- _safety_compare_load (main.py:39468)
- _safety_stock_dormant_sweep (main.py:23451)
- _sales_rolling_dates (main.py:29071)
- _sc_day_flows (main.py:5789)
- _sc_match_flows (main.py:5856)
- _security_page_html (main.py:21503)
- _select_stocktake_items (main.py:27847)
- _stock_closing_editable_dates (main.py:5643)
- _stock_closing_live_items (main.py:5650)
- _sync_payment_latest (main.py:29911)

## device_auth_pending (4개 함수)

- consume_pending_login (auth/device.py:320)
- create_pending_login (auth/device.py:292)
- get_pending_login (auth/device.py:308)
- increment_pending_attempt (auth/device.py:327)

## device_registration_codes (2개 함수)

- create_registration_code (auth/device.py:133)
- verify_registration_code (auth/device.py:152)

## email (3개 함수)

- _payment_freshness (main.py:29590)
- _payment_parse_s3_lm (main.py:29901)
- send_email (main.py:40529)

## eod_alert_exclusion (4개 함수)

- _eod_alert_candidates (main.py:18982)
- purchase_order_eod_exception_list (main.py:26620)
- purchase_order_eod_exception_save (main.py:26634)
- purchase_order_product_settings_page (main.py:24702)

## eod_alert_log (2개 함수)

- _eod_alert_candidates (main.py:18982)
- cron_send_eod_alert (main.py:19304)

## eval_criteria (11개 함수)

- eval_criteria_add (main.py:20987)
- eval_criteria_delete (main.py:21032)
- eval_criteria_option_add (main.py:21069)
- eval_criteria_page (main.py:20827)
- eval_criteria_toggle (main.py:21055)
- eval_criteria_update_info (main.py:21011)
- master_vendor_eval_export (main.py:14239)
- master_vendor_eval_page (main.py:13989)
- vendor_eval_edit_page (main.py:13682)
- vendor_eval_history (main.py:13607)
- vendor_eval_page (main.py:13300)

## eval_criteria_option (8개 함수)

- eval_criteria_option_add (main.py:21069)
- eval_criteria_option_delete (main.py:21095)
- eval_criteria_option_edit (main.py:21121)
- eval_criteria_page (main.py:20827)
- vendor_eval_edit_page (main.py:13682)
- vendor_eval_edit_submit (main.py:13828)
- vendor_eval_page (main.py:13300)
- vendor_eval_submit (main.py:13536)

## fallback_payloads (8개 함수)

- _fallback_discard (main.py:27466)
- _fallback_peek (main.py:27449)
- _fallback_put (main.py:27415)
- _fallback_sweep_stale (main.py:27481)
- _fallback_take (main.py:27430)
- _payment_live_local_health (main.py:29655)
- cron_fallback_status (main.py:37095)
- master_cron_manage_page (main.py:40815)

## fastapi (39개 함수)

- _dst_draft_scope (main.py:9389)
- _dst_parse_counts (main.py:8971)
- _dst_parse_locs (main.py:8999)
- _dst_validate_common (main.py:9152)
- _generate_app_icon (main.py:21270)
- api_daily_stocktake_draft_get (main.py:9409)
- api_daily_stocktake_draft_post (main.py:9449)
- api_daily_stocktake_status (main.py:9357)
- api_page_desc (main.py:9569)
- api_presence_heartbeat (main.py:9605)
- api_presence_list (main.py:9650)
- closing_guide_file (main.py:34492)
- closing_guide_official (main.py:34478)
- closing_image (main.py:34323)
- closing_notify_toggle (main.py:35901)
- closing_notify_toggle_branch (main.py:35926)
- closing_notify_toggle_branch_all (main.py:35948)
- closing_reminder_test (main.py:35983)
- daily_stocktake_close (main.py:9231)
- daily_stocktake_delete (main.py:9529)
- daily_stocktake_reopen (main.py:9308)
- daily_stocktake_save (main.py:9182)
- inquiry_photo (main.py:34823)
- pwa_manifest (main.py:21192)
- pwa_service_worker (main.py:21209)
- qr_download (main.py:11668)
- scan_probe (main.py:12690)
- stock_closing_notify_desc (main.py:10352)
- stock_closing_notify_toggle (main.py:10316)
- stock_closing_notify_toggle_branch (main.py:10383)
- stock_closing_notify_toggle_branch_all (main.py:10445)
- stock_closing_reminder_test (main.py:10775)
- stock_closing_request (main.py:10482)
- stock_closing_request_test (main.py:10737)
- stock_closing_save (main.py:6941)
- ui_fonts (main.py:21435)
- ui_mock_preview (main.py:21300)
- ui_preview (main.py:21337)
- ui_v2_css (main.py:21328)

## hq_bonus_log (2개 함수)

- _apply_hq_targets (main.py:75)
- init_db (main.py:2418)

## html (54개 함수)

- _cash_book_rows_html (main.py:33333)
- _cl_notify_panel (main.py:35833)
- _closing_box (main.py:31896)
- _closing_branch_compare_html (main.py:31843)
- _closing_cash_html (main.py:31213)
- _closing_compare_table_html (main.py:31648)
- _closing_guide_bar (main.py:31465)
- _closing_receipt_form_html (main.py:32681)
- _closing_stat_chip (main.py:30659)
- _closing_status_card (main.py:30649)
- _closing_verify_compare_html (main.py:31764)
- _closing_verify_example_html (main.py:35251)
- _device_profile_form_fields (main.py:5140)
- _device_verify_html (main.py:5343)
- _my_security_page (main.py:5405)
- _po_verify_export_form_html (main.py:39086)
- _po_verify_page_html (main.py:39048)
- _po_verify_render_section (main.py:39014)
- _purchase_record_status_badge (main.py:656)
- _security_page_html (main.py:21503)
- adjust_get (main.py:12775)
- closing_cash_book_page (main.py:33378)
- closing_changes_page (main.py:32398)
- closing_guide_view (main.py:34410)
- closing_page (main.py:31912)
- closing_payments_page (main.py:34961)
- closing_receipt_view (main.py:34858)
- closing_verify_page (main.py:35273)
- closing_verify_preview (main.py:35328)
- dashboard (main.py:11003)
- inquiry_page (main.py:34535)
- inventory_page (main.py:11313)
- master_cron_manage_page (main.py:40815)
- master_data_page (main.py:22804)
- master_inquiries_page (main.py:34712)
- master_login_history_page (main.py:17739)
- master_stocktake_result_page (main.py:28362)
- master_survey_responses_page (main.py:16937)
- master_vendor_eval_page (main.py:13989)
- master_webhook_send_log_page (main.py:17631)

## id (3개 함수)

- _stmt_detail_html (main.py:42000)
- master_db_admin_page (main.py:22566)
- purchase_tracking_status_page (main.py:26660)

## if (7개 함수)

- _capture_stock_reflect_record (main.py:36014)
- _ensure_closing_change_records (main.py:32366)
- cron_cleanup_old_data (main.py:775)
- ensure_rollup_tables (rollup_actuals.py:18)
- init_auth_db (auth/login.py:53)
- init_db (main.py:2418)
- init_device_auth_db (auth/device.py:54)

## in (3개 함수)

- _db_admin_build_metric_jobs (main.py:22144)
- _db_admin_collect_overview (main.py:22222)
- cron_cleanup_old_data (main.py:775)

## information_schema (1개 함수)

- _db_admin_collect_overview (main.py:22222)

## input (2개 함수)

- _closing_cash_html (main.py:31213)
- purchase_order_product_settings_page (main.py:24702)

## inquiries (5개 함수)

- inquiry_page (main.py:34535)
- inquiry_photo (main.py:34823)
- inquiry_submit (main.py:34618)
- master_inquiries_page (main.py:34712)
- master_inquiries_read (main.py:34797)

## inquiry_photos (3개 함수)

- inquiry_photo (main.py:34823)
- inquiry_submit (main.py:34618)
- master_inquiries_page (main.py:34712)

## inventory (22개 함수)

- _capture_stock_snapshot_on_input (main.py:30078)
- _cleanup_orphan_inventory (main.py:27266)
- _daily_stocktake_items (main.py:7194)
- _dst_base_version (main.py:7172)
- _fetch_and_process_s3_csv (main.py:27496)
- _process_raw_upload (main.py:37843)
- _process_raw_upload_master (main.py:37666)
- _safety_stock_dormant_sweep (main.py:23451)
- _stock_closing_live_items (main.py:5650)
- _take_stock_snapshot (main.py:30122)
- adjust_quantity (main.py:12013)
- api_qty (main.py:13105)
- cron_check_qr_raw_mismatch (main.py:18822)
- dashboard (main.py:11003)
- inventory_delete_selected (main.py:11479)
- inventory_page (main.py:11313)
- master_data_add (main.py:22975)
- master_data_upload (main.py:23023)
- master_stocktake_detail_page (main.py:28098)
- master_test_qr_raw_mismatch (main.py:19488)
- qr_init_upload (main.py:38355)
- qr_init_upload_ajax (main.py:38289)

## inventory_orphan_cleanup_log (2개 함수)

- _cleanup_orphan_inventory (main.py:27266)
- _log_row (main.py:27350)

## io (5개 함수)

- master_stocktake_result_export (main.py:28606)
- master_survey_target_list_upload (main.py:17253)
- purchase_order_product_master_upload (main.py:26455)
- safety_stock_compare_export (main.py:39962)
- safety_stock_upload (main.py:40427)

## items (22개 함수)

- _demo_purchase_rows (main.py:492)
- _do_scan_and_log (main.py:12450)
- _fetch_and_process_s3_csv (main.py:27496)
- _process_raw_upload (main.py:37843)
- _process_raw_upload_master (main.py:37666)
- _scan_get_core (main.py:12216)
- adjust_get (main.py:12775)
- adjust_post (main.py:13026)
- adjust_quantity (main.py:12013)
- generate_qr_image (main.py:11714)
- is_item_consumable (main.py:183)
- master_data_add (main.py:22975)
- master_data_delete_all (main.py:23108)
- master_data_delete_selected (main.py:23087)
- master_data_page (main.py:22804)
- master_data_upload (main.py:23023)
- master_page (main.py:21721)
- master_qr_generate_bulk (main.py:39274)
- qr_download (main.py:11668)
- qr_page (main.py:11737)
- scan_dup (main.py:12308)
- scan_post (main.py:12729)

## l (1개 함수)

- _sync_item_names_by_code (main.py:27215)

## login_history (2개 함수)

- create_session (auth/login.py:342)
- master_login_history_page (main.py:17739)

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

- master_notice_create (main.py:1362)
- master_notice_delete (main.py:1603)
- master_notice_detail (main.py:1386)
- master_notice_list (main.py:1163)
- master_notice_update (main.py:1578)
- notice_detail_page (main.py:1032)
- notice_list_page (main.py:985)
- notice_popup_check (main.py:1106)

## notice_popup_dismiss (3개 함수)

- master_notice_delete (main.py:1603)
- notice_popup_check (main.py:1106)
- notice_popup_dismiss (main.py:1134)

## notice_read_log (6개 함수)

- master_notice_delete (main.py:1603)
- master_notice_detail (main.py:1386)
- master_notice_list (main.py:1163)
- notice_detail_page (main.py:1032)
- notice_list_page (main.py:985)
- notice_mark_read (main.py:1085)

## notification_events (1개 함수)

- send_push_notification (main.py:926)

## on (1개 함수)

- init_db (main.py:2418)

## openpyxl (10개 함수)

- _build_po_verify_excel (main.py:39104)
- _build_purchase_order_excel (main.py:38584)
- _parse_sales_xlsx (main.py:29226)
- master_daily_stocktake_export (main.py:9858)
- master_stocktake_result_export (main.py:28606)
- master_survey_responses_export (main.py:17463)
- master_vendor_eval_export (main.py:14239)
- purchase_tracking_status_export (main.py:26993)
- safety_stock_compare_export (main.py:39962)
- statement_check_export (main.py:43051)

## order_cycle_vendor_rule (4개 함수)

- _compute_purchase_order_candidates (main.py:23552)
- purchase_order_product_settings_page (main.py:24702)
- purchase_order_vendor_rule_delete (main.py:26439)
- purchase_order_vendor_rule_save (main.py:26390)

## order_policy (1개 함수)

- _parse_order_cycle (main.py:25983)

## page_presence (2개 함수)

- api_presence_heartbeat (main.py:9605)
- api_presence_list (main.py:9650)

## payment_day_snapshots (9개 함수)

- _closing_load_all (main.py:30692)
- _payment_available_branch_names (main.py:30579)
- _payment_available_dates (main.py:30572)
- _payment_insert_snapshot (main.py:30387)
- _payment_refresh_start_snapshot (main.py:30427)
- _payment_rows_for_date (main.py:30533)
- _payment_snapshot_row (main.py:30404)
- _security_page_html (main.py:21503)
- cron_backfill_payment_snapshots (main.py:871)

## payment_records (23개 함수)

- _cash_book_collect (main.py:33197)
- _cl_notify_panel (main.py:35833)
- _cl_notify_targets (main.py:35699)
- _closing_cash_carry (main.py:31094)
- _closing_guess_guardians (main.py:30977)
- _closing_load_all (main.py:30692)
- _closing_mslot_groups (main.py:31742)
- _closing_payment_fingerprint (main.py:30800)
- _closing_resolve_branch (main.py:30672)
- _closing_verify_current (main.py:35164)
- _payment_available_branch_names (main.py:30579)
- _payment_available_dates (main.py:30572)
- _payment_backfill_snapshots (main.py:30586)
- _payment_capture_start_snapshot (main.py:30479)
- _payment_cleanup_old_records (main.py:29707)
- _payment_create_final_snapshots (main.py:30494)
- _payment_live_rows (main.py:30345)
- _payment_rows_for_date (main.py:30533)
- _save_payment_rows (main.py:29505)
- closing_changes_page (main.py:32398)
- closing_page (main.py:31912)
- cron_backfill_payment_snapshots (main.py:871)
- master_cron_manage_page (main.py:40815)

## payment_slot_state (1개 함수)

- _save_payment_rows (main.py:29505)

## payment_sync_log (9개 함수)

- _payment_cleanup_old_records (main.py:29707)
- _payment_live_local_health (main.py:29655)
- _payment_log_insert (main.py:29635)
- _payment_prev_success (main.py:29571)
- closing_page (main.py:31912)
- closing_verify_page (main.py:35273)
- cron_check_external_data_freshness (main.py:37039)
- cron_fallback_status (main.py:37095)
- master_cron_manage_page (main.py:40815)

## permission_template (2개 함수)

- get_permission_templates (auth/login.py:475)
- save_permission_template (auth/login.py:496)

## permission_template_item (2개 함수)

- get_template_items (auth/login.py:485)
- save_permission_template (auth/login.py:496)

## pg_stat_user_tables (1개 함수)

- _db_admin_collect_overview (main.py:22222)

## pil (4개 함수)

- _compress_image_for_teams_upload (main.py:20536)
- _generate_app_icon (main.py:21270)
- closing_upload (main.py:34240)
- generate_qr_bytes (main.py:11569)

## product_lead_time (1개 함수)

- _process_lead_time_upload (main.py:36471)

## product_master (31개 함수)

- _cleanup_orphan_inventory (main.py:27266)
- _compute_purchase_order_candidates (main.py:23552)
- _compute_purchase_tracking_snapshot (main.py:36364)
- _compute_safety_recommendations (main.py:39362)
- _daily_stocktake_pm_map (main.py:7119)
- _demo_purchase_rows (main.py:492)
- _eod_alert_candidates (main.py:18982)
- _fetch_and_process_purchase_records_csv (main.py:36566)
- _item_cost_map (rollup_actuals.py:109)
- _po_get_unregistered_products (main.py:25822)
- _po_load_product_info (main.py:38565)
- _po_resolve_item_code (main.py:26555)
- _po_verify_build_context (main.py:38897)
- _process_product_master_csv_text (main.py:37286)
- _process_purchase_records_upload (main.py:36267)
- _set_manual_safety_override (main.py:25999)
- _set_min_safety_qty (main.py:25956)
- _set_order_cycle (main.py:26022)
- _stmt_products (main.py:41726)
- init_db (main.py:2418)
- is_item_consumable (main.py:183)
- purchase_order_product_master_bulk_apply (main.py:26281)
- purchase_order_product_master_bulk_save (main.py:26185)
- purchase_order_product_master_hide (main.py:26343)
- purchase_order_product_master_register_new (main.py:25889)
- purchase_order_product_master_save (main.py:26083)
- purchase_order_product_master_unhide_item (main.py:26366)
- purchase_order_product_master_upload (main.py:26455)
- purchase_order_product_settings_page (main.py:24702)
- purchase_order_settings_guide (main.py:25485)
- purchase_tracking_page (main.py:23120)

## psycopg2 (1개 함수)

- _capture_safety_stock_snapshot (main.py:23983)

## pull_requests (4개 함수)

- _create_pull_request (main.py:36819)
- cron_pull_request_complete (main.py:36903)
- cron_pull_request_pending (main.py:36872)
- master_pull_request_status (main.py:41203)

## purchase_approvals (2개 함수)

- cron_upload_purchase_approvals (main.py:36930)
- master_purchase_approvals_data (main.py:41228)

## purchase_order_monthly_exception (5개 함수)

- _compute_purchase_order_candidates (main.py:23552)
- purchase_order_monthly_exception_list (main.py:26566)
- purchase_order_monthly_exception_save (main.py:26586)
- purchase_order_product_settings_page (main.py:24702)
- purchase_order_settings_guide (main.py:25485)

## purchase_records (19개 함수)

- _compute_purchase_order_candidates (main.py:23552)
- _compute_purchase_tracking_snapshot (main.py:36364)
- _daily_stocktake_pm_map (main.py:7119)
- _eod_alert_candidates (main.py:18982)
- _fetch_and_process_purchase_records_csv (main.py:36566)
- _po_get_unregistered_products (main.py:25822)
- _process_purchase_records_upload (main.py:36267)
- _safety_stock_dormant_sweep (main.py:23451)
- _stmt_fetch_orders (main.py:41815)
- cron_check_external_data_freshness (main.py:37039)
- cron_fallback_status (main.py:37095)
- fetch_new_purchase_records_since (main.py:631)
- fetch_purchase_records (main.py:576)
- init_db (main.py:2418)
- master_cron_manage_page (main.py:40815)
- purchase_tracking_page (main.py:23120)
- purchase_tracking_status_export (main.py:26993)
- purchase_tracking_status_page (main.py:26660)
- recompute_month (rollup_actuals.py:134)

## purchase_tracking_snapshot (4개 함수)

- _compute_purchase_tracking_snapshot (main.py:36364)
- purchase_tracking_history_page (main.py:27106)
- purchase_tracking_status_export (main.py:26993)
- purchase_tracking_status_page (main.py:26660)

## push_notification_settings (4개 함수)

- push_get_settings (main.py:2212)
- push_subscribe (main.py:2157)
- push_update_settings (main.py:2234)
- send_push_notification (main.py:926)

## push_subscriptions (4개 함수)

- push_get_settings (main.py:2212)
- push_subscribe (main.py:2157)
- push_update_settings (main.py:2234)
- send_push_notification (main.py:926)

## pypdf (1개 함수)

- _stmt_parse_pdf (main.py:41648)

## pywebpush (1개 함수)

- send_push_notification (main.py:926)

## qna_answer (7개 함수)

- master_qna_answer (main.py:2129)
- master_qna_delete (main.py:2116)
- master_qna_detail (main.py:2029)
- qna_delete (main.py:1965)
- qna_detail_page (main.py:1782)
- qna_edit_form (main.py:1861)
- qna_edit_submit (main.py:1932)

## qna_post (10개 함수)

- master_qna_answer (main.py:2129)
- master_qna_delete (main.py:2116)
- master_qna_detail (main.py:2029)
- master_qna_list (main.py:1990)
- qna_delete (main.py:1965)
- qna_detail_page (main.py:1782)
- qna_edit_form (main.py:1861)
- qna_edit_submit (main.py:1932)
- qna_list_page (main.py:1621)
- qna_write_submit (main.py:1728)

## qr_init_log (2개 함수)

- qr_init_upload (main.py:38355)
- qr_init_upload_ajax (main.py:38289)

## raw_inventory (25개 함수)

- _capture_stock_snapshot_on_input (main.py:30078)
- _cleanup_orphan_inventory (main.py:27266)
- _eod_alert_candidates (main.py:18982)
- _fetch_and_process_s3_csv (main.py:27496)
- _po_get_unregistered_products (main.py:25822)
- _process_raw_upload (main.py:37843)
- _process_raw_upload_master (main.py:37666)
- _raw_inventory_map_asof (main.py:24080)
- _select_stocktake_items (main.py:27847)
- _sync_item_names_by_code (main.py:27215)
- _take_stock_snapshot (main.py:30122)
- cron_check_external_data_freshness (main.py:37039)
- cron_fallback_status (main.py:37095)
- dashboard (main.py:11003)
- fetch_raw_inventory (main.py:5624)
- master_cron_manage_page (main.py:40815)
- master_data_add (main.py:22975)
- master_data_upload (main.py:23023)
- master_page (main.py:21721)
- master_stocktake_detail_page (main.py:28098)
- purchase_tracking_status_export (main.py:26993)
- purchase_tracking_status_page (main.py:26660)
- raw_branch_page (main.py:38041)
- raw_upload_clear (main.py:38017)
- raw_upload_page (main.py:24575)

## raw_inventory_history (3개 함수)

- _fetch_and_process_s3_csv (main.py:27496)
- _raw_inventory_map_asof (main.py:24080)
- stock_closing_verify (main.py:6490)

## raw_inventory_sync_state (5개 함수)

- _fetch_and_process_s3_csv (main.py:27496)
- cron_check_external_data_freshness (main.py:37039)
- cron_fallback_status (main.py:37095)
- dashboard (main.py:11003)
- master_cron_manage_page (main.py:40815)

## receipt_entries (4개 함수)

- _closing_load_all (main.py:30692)
- _closing_save_receipt_groups (main.py:31517)
- closing_receipt_page (main.py:32724)
- closing_receipt_save (main.py:32772)

## receipt_entry_lines (4개 함수)

- _closing_load_all (main.py:30692)
- _closing_save_receipt_groups (main.py:31517)
- closing_receipt_page (main.py:32724)
- closing_receipt_save (main.py:32772)

## receipt_images (8개 함수)

- _receipt_ocr_backfill (main.py:34049)
- closing_image (main.py:34323)
- closing_image_delete (main.py:34914)
- closing_page (main.py:31912)
- closing_receipt_view (main.py:34858)
- closing_upload (main.py:34240)
- init_db (main.py:2418)
- receipt_ocr_image (main.py:34152)

## receipt_ocr_corrections (1개 함수)

- _closing_save_receipt_groups (main.py:31517)

## receipt_ocr_jobs (7개 함수)

- _receipt_ocr_backfill (main.py:34049)
- _receipt_ocr_enqueue (main.py:34038)
- closing_page (main.py:31912)
- closing_upload (main.py:34240)
- receipt_ocr_claim (main.py:34098)
- receipt_ocr_image (main.py:34152)
- receipt_ocr_result (main.py:34177)

## receipt_ocr_parser (1개 함수)

- _receipt_ocr_clean_payload (main.py:34068)

## receipt_ocr_results (2개 함수)

- _closing_receipt_ocr_prefill (main.py:31595)
- receipt_ocr_result (main.py:34177)

## rollup_actuals (3개 함수)

- _rollup_dirty_quietly (main.py:36153)
- _save_sales_rows (main.py:28898)
- cron_rollup_monthly_actuals (main.py:36214)

## rollup_dirty_month (2개 함수)

- mark_rollup_dirty (rollup_actuals.py:79)
- rollup_months (rollup_actuals.py:215)

## safety_stock (12개 함수)

- _compute_purchase_order_candidates (main.py:23552)
- _compute_safety_recommendations (main.py:39362)
- _eod_alert_candidates (main.py:18982)
- _po_get_unregistered_products (main.py:25822)
- _po_verify_build_context (main.py:38897)
- _safety_stock_dormant_sweep (main.py:23451)
- safety_stock_compare_apply (main.py:39815)
- safety_stock_delete (main.py:40490)
- safety_stock_delete_all (main.py:40511)
- safety_stock_page (main.py:40066)
- safety_stock_save (main.py:40390)
- safety_stock_upload (main.py:40427)

## safety_stock_change_log (1개 함수)

- safety_stock_compare_apply (main.py:39815)

## safety_stock_daily_snapshot (5개 함수)

- _capture_safety_stock_snapshot (main.py:23983)
- _safety_tracking_fetch (main.py:24153)
- _safety_tracking_summary (main.py:24228)
- init_db (main.py:2418)
- safety_stock_tracking_page (main.py:24247)

## safety_stock_dormant (1개 함수)

- _safety_stock_dormant_sweep (main.py:23451)

## sales_excluded_summary (4개 함수)

- _cleanup_sales_retention (main.py:29041)
- _known_excluded_names (main.py:28865)
- _save_sales_excluded (main.py:28875)
- _sync_sales_records (main.py:28969)

## sales_item_alias (2개 함수)

- _sales_alias_map (main.py:28809)
- init_db (main.py:2418)

## sales_records (13개 함수)

- _auto_safety_daily_stats (main.py:23509)
- _cleanup_sales_retention (main.py:29041)
- _compute_safety_recommendations (main.py:39362)
- _eod_alert_candidates (main.py:18982)
- _safety_compare_load (main.py:39468)
- _safety_stock_dormant_sweep (main.py:23451)
- _save_sales_rows (main.py:28898)
- _sc_day_flows (main.py:5789)
- _sync_sales_records (main.py:28969)
- cron_check_external_data_freshness (main.py:37039)
- cron_fallback_status (main.py:37095)
- master_cron_manage_page (main.py:40815)
- recompute_month (rollup_actuals.py:134)

## scan_log (12개 함수)

- _do_scan_and_log (main.py:12450)
- _sc_day_flows (main.py:5789)
- _scan_get_core (main.py:12216)
- _stock_closing_live_items (main.py:5650)
- _today_scan_out_map (main.py:53)
- dashboard (main.py:11003)
- master_sc_estimate_test (main.py:6777)
- scan_done (main.py:12481)
- scan_log_delete (main.py:21142)
- scan_log_delete_all (main.py:21170)
- scan_log_page (main.py:13127)
- scan_post (main.py:12729)

## scan_pending_confirm (3개 함수)

- _scan_get_core (main.py:12216)
- scan_confirm (main.py:12415)
- scan_dup (main.py:12308)

## scan_probe_log (1개 함수)

- scan_probe (main.py:12690)

## scan_view_log (2개 함수)

- _scan_log_view (main.py:12095)
- scan_done (main.py:12481)

## sessions (9개 함수)

- _view_as_readonly_guard (main.py:229)
- create_session (auth/login.py:342)
- delete_session (auth/login.py:415)
- get_session (auth/login.py:359)
- init_auth_db (auth/login.py:53)
- master_view_as (main.py:21678)
- master_view_as_exit (main.py:21703)
- my_security_enroll (main.py:5456)
- revoke_device (auth/device.py:279)

## set (34개 함수)

- _apply_hq_targets (main.py:75)
- _capture_safety_stock_snapshot (main.py:23983)
- _compute_purchase_tracking_snapshot (main.py:36364)
- _dst_write_counts (main.py:9051)
- _fetch_and_process_purchase_records_csv (main.py:36566)
- _fetch_and_process_s3_csv (main.py:27496)
- _freshness_should_alert (main.py:37021)
- _payment_upsert_cash_movement (main.py:30373)
- _process_lead_time_upload (main.py:36471)
- _process_product_master_csv_text (main.py:37286)
- _process_purchase_records_upload (main.py:36267)
- _process_raw_upload (main.py:37843)
- _process_raw_upload_master (main.py:37666)
- _process_vendor_master_csv_text (main.py:37532)
- _sales_rolling_set_status (main.py:29082)
- api_daily_stocktake_draft_post (main.py:9449)
- api_presence_heartbeat (main.py:9605)
- closing_cash_save (main.py:33066)
- cron_upload_purchase_approvals (main.py:36930)
- mark_rollup_dirty (rollup_actuals.py:79)
- master_data_add (main.py:22975)
- master_data_upload (main.py:23023)
- master_survey_target_list_upload (main.py:17253)
- notice_popup_dismiss (main.py:1134)
- purchase_order_product_master_save (main.py:26083)
- purchase_order_product_master_upload (main.py:26455)
- qr_init_upload (main.py:38355)
- qr_init_upload_ajax (main.py:38289)
- receipt_ocr_result (main.py:34177)
- safety_stock_compare_apply (main.py:39815)
- safety_stock_save (main.py:40390)
- safety_stock_upload (main.py:40427)
- statement_check_alias_save (main.py:43202)
- upsert_suffix (db.py:81)

## sqlite_master (1개 함수)

- init_db (main.py:2418)

## starlette (1개 함수)

- _ui_v2_html_inject (main.py:294)

## statement_item_map (8개 함수)

- _stmt_alias_rows (main.py:41753)
- _stmt_import_file (main.py:42826)
- statement_check_alias_delete (main.py:43232)
- statement_check_alias_save (main.py:43202)
- statement_check_alias_update (main.py:42782)
- statement_check_aliases_page (main.py:42639)
- statement_check_export (main.py:43051)
- statement_check_save (main.py:43103)

## statement_rows (7개 함수)

- _stmt_compare (main.py:41872)
- _stmt_import_file (main.py:42826)
- statement_check_delete (main.py:43250)
- statement_check_export (main.py:43051)
- statement_check_month_page (main.py:42474)
- statement_check_page (main.py:42453)
- statement_check_save (main.py:43103)

## statement_uploads (8개 함수)

- _stmt_compare (main.py:41872)
- _stmt_detail_html (main.py:42000)
- _stmt_import_file (main.py:42826)
- statement_check_delete (main.py:43250)
- statement_check_export (main.py:43051)
- statement_check_month_page (main.py:42474)
- statement_check_page (main.py:42453)
- statement_check_save (main.py:43103)

## stock_closing_lines (6개 함수)

- _capture_stock_reflect_record (main.py:36014)
- init_db (main.py:2418)
- master_sc_estimate_test (main.py:6777)
- stock_closing_page (main.py:5979)
- stock_closing_save (main.py:6941)
- stock_closing_verify (main.py:6490)

## stock_closing_saves (11개 함수)

- _sc_mismatch_branches (main.py:10594)
- _sc_missing_branches (main.py:10554)
- _take_stock_snapshot (main.py:30122)
- cron_closing_changes_capture (main.py:36053)
- init_db (main.py:2418)
- master_sc_estimate_test (main.py:6777)
- stock_closing_page (main.py:5979)
- stock_closing_request (main.py:10482)
- stock_closing_save (main.py:6941)
- stock_closing_status_page (main.py:10877)
- stock_closing_verify (main.py:6490)

## stock_daily_snapshot (4개 함수)

- _capture_stock_snapshot_on_input (main.py:30078)
- _stock_closing_live_items (main.py:5650)
- _take_stock_snapshot (main.py:30122)
- stock_closing_save (main.py:6941)

## stock_reflect_records (1개 함수)

- _capture_stock_reflect_record (main.py:36014)

## stocktake_excluded_items (1개 함수)

- _select_stocktake_items (main.py:27847)

## stocktake_record (8개 함수)

- master_stocktake_detail_page (main.py:28098)
- master_stocktake_page (main.py:27989)
- master_stocktake_result_delete (main.py:28585)
- master_stocktake_result_export (main.py:28606)
- master_stocktake_result_page (main.py:28362)
- master_stocktake_result_resubmit (main.py:28547)
- master_stocktake_result_update (main.py:28519)
- master_stocktake_save (main.py:28314)

## stocktake_selection (4개 함수)

- _select_stocktake_items (main.py:27847)
- master_stocktake_detail_page (main.py:28098)
- master_stocktake_page (main.py:27989)
- master_stocktake_result_page (main.py:28362)

## style (15개 함수)

- _my_security_page (main.py:5405)
- _security_page_html (main.py:21503)
- _stmt_detail_html (main.py:42000)
- _stmt_list_html (main.py:42339)
- daily_stocktake_guide (main.py:8723)
- daily_stocktake_page (main.py:7275)
- master_cron_manage_page (main.py:40815)
- master_custom_channel_page (main.py:18251)
- master_qna_list (main.py:1990)
- master_stocktake_result_page (main.py:28362)
- purchase_order_new_product_guide (main.py:25375)
- purchase_order_product_settings_page (main.py:24702)
- qna_list_page (main.py:1621)
- statement_check_aliases_page (main.py:42639)
- statement_check_month_page (main.py:42474)

## survey (17개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:18743)
- master_survey_answer_key_link (main.py:15886)
- master_survey_create (main.py:16013)
- master_survey_delete (main.py:16095)
- master_survey_duplicate (main.py:16106)
- master_survey_list_page (main.py:15575)
- master_survey_qr (main.py:15909)
- master_survey_questions_page (main.py:16187)
- master_survey_responses_export (main.py:17463)
- master_survey_responses_page (main.py:16937)
- master_survey_toggle (main.py:16050)
- master_survey_update_info (main.py:16063)
- survey_answer_key_page (main.py:15937)
- survey_edit_page (main.py:15299)
- survey_list_page (main.py:14555)
- survey_submit (main.py:15115)
- survey_write_page (main.py:14668)

## survey_answer (7개 함수)

- master_survey_question_delete (main.py:16915)
- master_survey_questions_page (main.py:16187)
- master_survey_responses_export (main.py:17463)
- master_survey_responses_page (main.py:16937)
- survey_edit_page (main.py:15299)
- survey_edit_submit (main.py:15517)
- survey_submit (main.py:15115)

## survey_question (14개 함수)

- master_survey_duplicate (main.py:16106)
- master_survey_list_page (main.py:15575)
- master_survey_question_delete (main.py:16915)
- master_survey_question_reorder (main.py:16810)
- master_survey_question_save (main.py:16734)
- master_survey_question_toggle (main.py:16901)
- master_survey_questions_page (main.py:16187)
- master_survey_responses_export (main.py:17463)
- master_survey_responses_page (main.py:16937)
- survey_answer_key_page (main.py:15937)
- survey_edit_page (main.py:15299)
- survey_edit_submit (main.py:15517)
- survey_submit (main.py:15115)
- survey_write_page (main.py:14668)

## survey_question_option (9개 함수)

- master_survey_duplicate (main.py:16106)
- master_survey_question_save (main.py:16734)
- master_survey_questions_page (main.py:16187)
- master_survey_responses_export (main.py:17463)
- master_survey_responses_page (main.py:16937)
- survey_answer_key_page (main.py:15937)
- survey_edit_page (main.py:15299)
- survey_submit (main.py:15115)
- survey_write_page (main.py:14668)

## survey_response (10개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:18743)
- master_survey_list_page (main.py:15575)
- master_survey_responses_delete (main.py:17444)
- master_survey_responses_export (main.py:17463)
- master_survey_responses_page (main.py:16937)
- master_survey_responses_request_resubmit (main.py:17233)
- survey_edit_page (main.py:15299)
- survey_edit_submit (main.py:15517)
- survey_list_page (main.py:14555)
- survey_submit (main.py:15115)

## survey_score_legend (4개 함수)

- master_survey_create (main.py:16013)
- master_survey_duplicate (main.py:16106)
- survey_edit_page (main.py:15299)
- survey_write_page (main.py:14668)

## survey_section (8개 함수)

- master_survey_duplicate (main.py:16106)
- master_survey_question_reorder (main.py:16810)
- master_survey_questions_page (main.py:16187)
- master_survey_section_delete (main.py:16888)
- master_survey_section_save (main.py:16856)
- survey_answer_key_page (main.py:15937)
- survey_edit_page (main.py:15299)
- survey_write_page (main.py:14668)

## survey_target_list (5개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:18743)
- master_survey_responses_export (main.py:17463)
- master_survey_responses_page (main.py:16937)
- master_survey_target_list_clear (main.py:17433)
- master_survey_target_list_upload (main.py:17253)

## system_settings (48개 함수)

- _apply_hq_targets (main.py:75)
- _cl_branch_on_set (main.py:35682)
- _cl_setting_on (main.py:35661)
- _cl_setting_set (main.py:35668)
- _compute_purchase_order_candidates (main.py:23552)
- _cron_failure_notifications_enabled (main.py:40571)
- _cron_job_enabled (main.py:40711)
- _cron_source_custom (main.py:40739)
- _freshness_should_alert (main.py:37021)
- _ns_teams_enabled (main.py:19734)
- _pagedesc_fetch (main.py:3994)
- _process_product_master_csv_text (main.py:37286)
- _process_vendor_master_csv_text (main.py:37532)
- _sales_rolling_set_status (main.py:29082)
- _sc_branch_on_set (main.py:10240)
- _sc_setting_on (main.py:10151)
- _sc_setting_text (main.py:10168)
- _scan_probe_enabled (main.py:12675)
- _select_stocktake_items (main.py:27847)
- _stocktake_send_announce (main.py:27796)
- api_page_desc (main.py:9569)
- closing_notify_toggle_branch_all (main.py:35948)
- column_defaults_save (main.py:3907)
- cron_check_new_purchase (main.py:18884)
- cron_check_qr_raw_mismatch (main.py:18822)
- cron_closing_reminder (main.py:36100)
- cron_fallback_status (main.py:37095)
- cron_send_eod_alert (main.py:19304)
- cron_send_unsubmitted_reminder (main.py:18670)
- cron_stock_closing_reminder (main.py:10813)
- master_cron_manage_page (main.py:40815)
- master_cron_manage_source_url (main.py:41292)
- master_cron_manage_toggle (main.py:41257)
- master_notification_settings_page (main.py:19663)
- master_teams_webhook_page (main.py:19849)
- master_test_eod_alert (main.py:19112)
- master_toggle_eod_alert (main.py:19189)
- master_toggle_eod_alert_test (main.py:19217)
- master_toggle_purchase_new_teams (main.py:19636)
- master_toggle_qr_raw_mismatch_teams (main.py:19609)

## tbody (1개 함수)

- _stmt_detail_html (main.py:42000)

## td (2개 함수)

- _closing_cash_html (main.py:31213)
- notice_list_page (main.py:985)

## teams_custom_channel (5개 함수)

- cron_send_scheduled_messages (main.py:18624)
- master_custom_channel_add (main.py:18495)
- master_custom_channel_broadcast (main.py:18531)
- master_custom_channel_delete (main.py:18515)
- master_custom_channel_page (main.py:18251)

## teams_draft_message (4개 함수)

- master_draft_delete (main.py:20811)
- master_draft_list (main.py:20769)
- master_draft_save (main.py:20783)
- master_teams_webhook_page (main.py:19849)

## teams_scheduled_message (11개 함수)

- cron_send_scheduled_messages (main.py:18624)
- master_branch_schedule_add (main.py:20681)
- master_branch_schedule_delete (main.py:20756)
- master_branch_schedule_edit (main.py:20731)
- master_branch_schedule_list (main.py:20706)
- master_branch_schedule_toggle (main.py:20719)
- master_custom_channel_page (main.py:18251)
- master_schedule_add (main.py:18561)
- master_schedule_delete (main.py:18610)
- master_schedule_toggle (main.py:18595)
- master_teams_webhook_page (main.py:19849)

## teams_send_log (3개 함수)

- master_webhook_send_log_page (main.py:17631)
- send_teams_notification (main.py:5552)
- send_teams_notification_to_url (main.py:5507)

## teams_webhook (3개 함수)

- master_teams_webhook_page (main.py:19849)
- master_teams_webhook_save (main.py:20501)
- send_teams_notification (main.py:5552)

## trusted_devices (11개 함수)

- _my_security_page (main.py:5405)
- _retire_same_named_active_devices (main.py:5166)
- active_device_count (auth/device.py:239)
- create_trusted_device (auth/device.py:186)
- device_counts_by_login (auth/device.py:249)
- get_device_by_token (auth/device.py:210)
- get_session (auth/login.py:359)
- list_devices (auth/device.py:270)
- my_security_revoke (main.py:5485)
- revoke_device (auth/device.py:279)
- touch_device (auth/device.py:227)

## urllib (21개 함수)

- _closing_back_url (main.py:30639)
- _closing_branch_compare_html (main.py:31843)
- _sc_adjust_cell (main.py:5949)
- api_popose_po_export (main.py:9994)
- closing_cash_book_xlsx (main.py:33500)
- closing_changes_page (main.py:32398)
- closing_guide_file (main.py:34492)
- closing_image_delete (main.py:34914)
- closing_page (main.py:31912)
- master_daily_stocktake_export (main.py:9858)
- master_qr_generate_bulk (main.py:39274)
- master_survey_responses_export (main.py:17463)
- master_vendor_eval_export (main.py:14239)
- purchase_order_preview_export (main.py:38673)
- purchase_order_verify_export (main.py:39244)
- purchase_tracking_status_export (main.py:26993)
- safety_stock_compare_export (main.py:39962)
- safety_stock_compare_page (main.py:39619)
- safety_stock_tracking_export (main.py:24397)
- statement_check_export (main.py:43051)
- stock_closing_status_page (main.py:10877)

## vendor_evaluation_answer (8개 함수)

- eval_criteria_delete (main.py:21032)
- eval_criteria_option_delete (main.py:21095)
- master_vendor_eval_export (main.py:14239)
- master_vendor_eval_page (main.py:13989)
- vendor_eval_edit_page (main.py:13682)
- vendor_eval_edit_submit (main.py:13828)
- vendor_eval_history (main.py:13607)
- vendor_eval_submit (main.py:13536)

## vendor_evaluation_v2 (14개 함수)

- _vendor_eval_completed_target_count (main.py:373)
- master_vendor_eval_delete (main.py:14196)
- master_vendor_eval_delete_all (main.py:14214)
- master_vendor_eval_export (main.py:14239)
- master_vendor_eval_page (main.py:13989)
- master_vendor_eval_request_resubmit (main.py:14179)
- master_vendor_eval_summary (main.py:14303)
- vendor_eval_edit_page (main.py:13682)
- vendor_eval_edit_submit (main.py:13828)
- vendor_eval_history (main.py:13607)
- vendor_eval_page (main.py:13300)
- vendor_eval_reeval_next (main.py:13892)
- vendor_eval_reeval_start (main.py:13663)
- vendor_eval_submit (main.py:13536)

## vendor_master (8개 함수)

- _demo_purchase_rows (main.py:492)
- _process_vendor_master_csv_text (main.py:37532)
- _vendor_eval_target_vendor_count (main.py:366)
- init_db (main.py:2418)
- master_page (main.py:21721)
- vendor_master_add (main.py:14514)
- vendor_master_delete (main.py:14538)
- vendor_master_page (main.py:14418)
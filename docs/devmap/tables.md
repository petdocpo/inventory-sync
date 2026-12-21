# 테이블별 사용 함수


## accounts (19개 함수)

- _create_device_auto_session (main.py:5420)
- _device_branch_choices (main.py:5311)
- _security_page_html (main.py:22145)
- add_branch (auth/login.py:170)
- authenticate (auth/login.py:282)
- auto_login (main.py:5743)
- delete_branch (auth/login.py:241)
- get_branches (auth/login.py:148)
- get_session (auth/login.py:359)
- init_auth_db (auth/login.py:53)
- master_notice_list (main.py:1209)
- master_security_issue_code (main.py:22309)
- master_stocktake_detail_page (main.py:28755)
- master_stocktake_page (main.py:28646)
- master_stocktake_result_page (main.py:29019)
- master_stocktake_result_resubmit (main.py:29204)
- master_stocktake_save (main.py:28971)
- master_view_as (main.py:22332)
- update_branch_account (auth/login.py:197)

## adjustment_log (5개 함수)

- _apply_hq_targets (main.py:73)
- adjust_delete_all_logs (main.py:13702)
- adjust_delete_logs (main.py:13675)
- adjust_get (main.py:13387)
- adjust_post (main.py:13638)

## auto_login_tokens (2개 함수)

- create_auto_login_token (auth/login.py:422)
- get_auto_login_info (auth/login.py:438)

## calendar (3개 함수)

- _cash_book_collect (main.py:33856)
- closing_cash_book_page (main.py:34037)
- closing_cash_book_xlsx (main.py:34159)

## cand (1개 함수)

- _po_get_unregistered_products (main.py:26479)

## cash_daily_movements (2개 함수)

- _closing_cash_carry (main.py:31753)
- _payment_upsert_cash_movement (main.py:31032)

## class (10개 함수)

- _closing_cash_html (main.py:31872)
- _po_verify_render_section (main.py:39685)
- closing_cash_book_page (main.py:34037)
- master_notice_detail (main.py:1432)
- master_notice_list (main.py:1209)
- notice_list_page (main.py:1031)
- purchase_order_product_settings_page (main.py:25359)
- safety_stock_compare_page (main.py:40292)
- safety_stock_page (main.py:40739)
- safety_stock_tracking_page (main.py:24904)

## closing_cash (5개 함수)

- _cash_book_collect (main.py:33856)
- _closing_cash_carry (main.py:31753)
- _closing_cash_load (main.py:31732)
- closing_cash_save (main.py:33725)
- closing_page (main.py:32571)

## closing_cash_lines (5개 함수)

- _cash_book_collect (main.py:33856)
- _closing_cash_carry (main.py:31753)
- _closing_cash_load (main.py:31732)
- closing_cash_save (main.py:33725)
- closing_page (main.py:32571)

## closing_change_records (1개 함수)

- _capture_closing_change_record (main.py:33034)

## closing_guide_files (4개 함수)

- _closing_guide_bar (main.py:32124)
- closing_guide_file (main.py:35151)
- closing_guide_upload (main.py:35015)
- closing_guide_view (main.py:35069)

## closing_issues (1개 함수)

- closing_save (main.py:34258)

## closing_memos (2개 함수)

- _closing_get_memos (main.py:31698)
- _closing_save_memo (main.py:31705)

## closing_row_orders (2개 함수)

- _closing_row_order (main.py:31422)
- closing_row_order_save (main.py:33570)

## closing_saves (8개 함수)

- _cl_notify_targets (main.py:36358)
- _closing_get_save (main.py:31689)
- _closing_verify_current (main.py:35823)
- _security_page_html (main.py:22145)
- closing_changes_page (main.py:33057)
- closing_page (main.py:32571)
- closing_save (main.py:34258)
- cron_closing_changes_capture (main.py:36712)

## collections (2개 함수)

- _capture_safety_stock_snapshot (main.py:24640)
- _closing_verify_day_diff (main.py:35857)

## cron_failure_log (3개 함수)

- _cron_last_failure (main.py:41468)
- cron_failure_log_page (main.py:41296)
- report_cron_failure (main.py:41258)

## daily_stocktake_drafts (4개 함수)

- api_daily_stocktake_draft_get (main.py:9705)
- api_daily_stocktake_draft_post (main.py:9745)
- daily_stocktake_close (main.py:9521)
- daily_stocktake_save (main.py:9465)

## daily_stocktake_lines (6개 함수)

- _dst_missing_items (main.py:9414)
- _dst_write_counts (main.py:9327)
- daily_stocktake_delete (main.py:9825)
- daily_stocktake_page (main.py:7532)
- init_db (main.py:2464)
- master_daily_stocktake_export (main.py:10154)

## daily_stocktake_saves (10개 함수)

- _dst_get_or_create_save (main.py:9302)
- _dst_write_counts (main.py:9327)
- api_daily_stocktake_status (main.py:9653)
- daily_stocktake_close (main.py:9521)
- daily_stocktake_delete (main.py:9825)
- daily_stocktake_page (main.py:7532)
- daily_stocktake_reopen (main.py:9604)
- init_db (main.py:2464)
- master_daily_stocktake_export (main.py:10154)
- master_daily_stocktake_page (main.py:9973)

## data (17개 함수)

- _closing_branch_compare_html (main.py:32502)
- _closing_receipt_form_html (main.py:33340)
- _closing_verify_compare_html (main.py:32423)
- closing_changes_page (main.py:33057)
- closing_page (main.py:32571)
- closing_payments_page (main.py:35620)
- closing_verify_page (main.py:35932)
- closing_verify_preview (main.py:35987)
- daily_stocktake_page (main.py:7532)
- daily_stocktake_test (main.py:9081)
- master_daily_stocktake_page (main.py:9973)
- purchase_order_preview_page (main.py:25095)
- purchase_order_settings_guide (main.py:26142)
- stock_closing_page (main.py:6236)
- stock_closing_status_page (main.py:11173)
- stock_closing_verify (main.py:6747)
- stock_closing_verify_sample (main.py:6968)

## datetime (94개 함수)

- _auto_safety_daily_stats (main.py:24166)
- _backfill_safety_stock_snapshots (main.py:24779)
- _capture_closing_change_record (main.py:33034)
- _capture_stock_reflect_record (main.py:36673)
- _capture_stock_snapshot_on_input (main.py:30737)
- _cash_book_collect (main.py:33856)
- _cleanup_orphan_inventory (main.py:27923)
- _cleanup_sales_retention (main.py:29698)
- _closing_cash_carry (main.py:31753)
- _closing_cash_html (main.py:31872)
- _compute_purchase_tracking_snapshot (main.py:37025)
- _compute_safety_recommendations (main.py:40035)
- _db_admin_collect_overview (main.py:22877)
- _demo_purchase_rows (main.py:537)
- _dst_validate_common (main.py:9435)
- _eod_alert_candidates (main.py:19605)
- _fallback_sweep_stale (main.py:28138)
- _fetch_and_process_purchase_records_csv (main.py:37229)
- _hours_ago (main.py:41479)
- _hq_today (main.py:68)
- _kst_now (main.py:39225)
- _kst_today (main.py:13905)
- _now (auth/device.py:25)
- _payment_backfill_snapshots (main.py:31245)
- _payment_cleanup_old_records (main.py:30366)
- _payment_freshness (main.py:30249)
- _payment_parse_kst_ts (main.py:30549)
- _payment_parse_s3_lm (main.py:30560)
- _payment_refresh_start_snapshot (main.py:31086)
- _receipt_ocr_backfill (main.py:34708)
- _safety_compare_load (main.py:40141)
- _safety_stock_dormant_sweep (main.py:24108)
- _sales_rolling_dates (main.py:29728)
- _sc_day_flows (main.py:6046)
- _sc_match_flows (main.py:6113)
- _scan_confirm_core (main.py:12881)
- _scan_get_core (main.py:12577)
- _scan_speed_hit (main.py:13070)
- _security_page_html (main.py:22145)
- _select_stocktake_items (main.py:28504)

## device_auth_pending (4개 함수)

- consume_pending_login (auth/device.py:320)
- create_pending_login (auth/device.py:292)
- get_pending_login (auth/device.py:308)
- increment_pending_attempt (auth/device.py:327)

## device_registration_codes (2개 함수)

- create_registration_code (auth/device.py:133)
- verify_registration_code (auth/device.py:152)

## email (3개 함수)

- _payment_freshness (main.py:30249)
- _payment_parse_s3_lm (main.py:30560)
- send_email (main.py:41202)

## eod_alert_exclusion (4개 함수)

- _eod_alert_candidates (main.py:19605)
- purchase_order_eod_exception_list (main.py:27277)
- purchase_order_eod_exception_save (main.py:27291)
- purchase_order_product_settings_page (main.py:25359)

## eod_alert_log (2개 함수)

- _eod_alert_candidates (main.py:19605)
- cron_send_eod_alert (main.py:19927)

## eval_criteria (11개 함수)

- eval_criteria_add (main.py:21610)
- eval_criteria_delete (main.py:21655)
- eval_criteria_option_add (main.py:21692)
- eval_criteria_page (main.py:21450)
- eval_criteria_toggle (main.py:21678)
- eval_criteria_update_info (main.py:21634)
- master_vendor_eval_export (main.py:14851)
- master_vendor_eval_page (main.py:14601)
- vendor_eval_edit_page (main.py:14294)
- vendor_eval_history (main.py:14219)
- vendor_eval_page (main.py:13912)

## eval_criteria_option (8개 함수)

- eval_criteria_option_add (main.py:21692)
- eval_criteria_option_delete (main.py:21718)
- eval_criteria_option_edit (main.py:21744)
- eval_criteria_page (main.py:21450)
- vendor_eval_edit_page (main.py:14294)
- vendor_eval_edit_submit (main.py:14440)
- vendor_eval_page (main.py:13912)
- vendor_eval_submit (main.py:14148)

## fallback_payloads (8개 함수)

- _fallback_discard (main.py:28123)
- _fallback_peek (main.py:28106)
- _fallback_put (main.py:28072)
- _fallback_sweep_stale (main.py:28138)
- _fallback_take (main.py:28087)
- _payment_live_local_health (main.py:30314)
- cron_fallback_status (main.py:37758)
- master_cron_manage_page (main.py:41488)

## fastapi (39개 함수)

- _dst_draft_scope (main.py:9685)
- _dst_parse_counts (main.py:9247)
- _dst_parse_locs (main.py:9275)
- _dst_validate_common (main.py:9435)
- _generate_app_icon (main.py:21893)
- api_daily_stocktake_draft_get (main.py:9705)
- api_daily_stocktake_draft_post (main.py:9745)
- api_daily_stocktake_status (main.py:9653)
- api_page_desc (main.py:9865)
- api_presence_heartbeat (main.py:9901)
- api_presence_list (main.py:9946)
- closing_guide_file (main.py:35151)
- closing_guide_official (main.py:35137)
- closing_image (main.py:34982)
- closing_notify_toggle (main.py:36560)
- closing_notify_toggle_branch (main.py:36585)
- closing_notify_toggle_branch_all (main.py:36607)
- closing_reminder_test (main.py:36642)
- daily_stocktake_close (main.py:9521)
- daily_stocktake_delete (main.py:9825)
- daily_stocktake_reopen (main.py:9604)
- daily_stocktake_save (main.py:9465)
- inquiry_photo (main.py:35482)
- pwa_manifest (main.py:21815)
- pwa_service_worker (main.py:21832)
- qr_download (main.py:12007)
- scan_probe (main.py:13302)
- stock_closing_notify_desc (main.py:10648)
- stock_closing_notify_toggle (main.py:10612)
- stock_closing_notify_toggle_branch (main.py:10679)
- stock_closing_notify_toggle_branch_all (main.py:10741)
- stock_closing_reminder_test (main.py:11071)
- stock_closing_request (main.py:10778)
- stock_closing_request_test (main.py:11033)
- stock_closing_save (main.py:7198)
- ui_fonts (main.py:22063)
- ui_mock_preview (main.py:21923)
- ui_preview (main.py:21965)
- ui_v2_css (main.py:21956)

## hq_bonus_log (2개 함수)

- _apply_hq_targets (main.py:73)
- init_db (main.py:2464)

## html (54개 함수)

- _cash_book_rows_html (main.py:33992)
- _cl_notify_panel (main.py:36492)
- _closing_box (main.py:32555)
- _closing_branch_compare_html (main.py:32502)
- _closing_cash_html (main.py:31872)
- _closing_compare_table_html (main.py:32307)
- _closing_guide_bar (main.py:32124)
- _closing_receipt_form_html (main.py:33340)
- _closing_stat_chip (main.py:31318)
- _closing_status_card (main.py:31308)
- _closing_verify_compare_html (main.py:32423)
- _closing_verify_example_html (main.py:35910)
- _device_profile_form_fields (main.py:5379)
- _device_verify_html (main.py:5582)
- _my_security_page (main.py:5644)
- _po_verify_export_form_html (main.py:39757)
- _po_verify_page_html (main.py:39719)
- _po_verify_render_section (main.py:39685)
- _purchase_record_status_badge (main.py:701)
- _security_page_html (main.py:22145)
- adjust_get (main.py:13387)
- closing_cash_book_page (main.py:34037)
- closing_changes_page (main.py:33057)
- closing_guide_view (main.py:35069)
- closing_page (main.py:32571)
- closing_payments_page (main.py:35620)
- closing_receipt_view (main.py:35517)
- closing_verify_page (main.py:35932)
- closing_verify_preview (main.py:35987)
- dashboard (main.py:11299)
- inquiry_page (main.py:35194)
- inventory_page (main.py:11609)
- master_cron_manage_page (main.py:41488)
- master_data_page (main.py:23459)
- master_inquiries_page (main.py:35371)
- master_login_history_page (main.py:18351)
- master_stocktake_result_page (main.py:29019)
- master_survey_responses_page (main.py:17549)
- master_vendor_eval_page (main.py:14601)
- master_webhook_send_log_page (main.py:18243)

## id (3개 함수)

- _stmt_detail_html (main.py:42673)
- master_db_admin_page (main.py:23221)
- purchase_tracking_status_page (main.py:27317)

## if (7개 함수)

- _capture_stock_reflect_record (main.py:36673)
- _ensure_closing_change_records (main.py:33025)
- cron_cleanup_old_data (main.py:820)
- ensure_rollup_tables (rollup_actuals.py:18)
- init_auth_db (auth/login.py:53)
- init_db (main.py:2464)
- init_device_auth_db (auth/device.py:54)

## in (3개 함수)

- _db_admin_build_metric_jobs (main.py:22799)
- _db_admin_collect_overview (main.py:22877)
- cron_cleanup_old_data (main.py:820)

## information_schema (1개 함수)

- _db_admin_collect_overview (main.py:22877)

## input (2개 함수)

- _closing_cash_html (main.py:31872)
- purchase_order_product_settings_page (main.py:25359)

## inquiries (5개 함수)

- inquiry_page (main.py:35194)
- inquiry_photo (main.py:35482)
- inquiry_submit (main.py:35277)
- master_inquiries_page (main.py:35371)
- master_inquiries_read (main.py:35456)

## inquiry_photos (3개 함수)

- inquiry_photo (main.py:35482)
- inquiry_submit (main.py:35277)
- master_inquiries_page (main.py:35371)

## inventory (22개 함수)

- _adjust_quantity_with_conn (main.py:12352)
- _capture_stock_snapshot_on_input (main.py:30737)
- _cleanup_orphan_inventory (main.py:27923)
- _daily_stocktake_items (main.py:7451)
- _dst_base_version (main.py:7429)
- _fetch_and_process_s3_csv (main.py:28153)
- _process_raw_upload (main.py:38508)
- _process_raw_upload_master (main.py:38329)
- _safety_stock_dormant_sweep (main.py:24108)
- _stock_closing_live_items (main.py:5907)
- _take_stock_snapshot (main.py:30781)
- api_qty (main.py:13717)
- cron_check_qr_raw_mismatch (main.py:19445)
- dashboard (main.py:11299)
- inventory_delete_selected (main.py:11775)
- inventory_page (main.py:11609)
- master_data_add (main.py:23630)
- master_data_upload (main.py:23678)
- master_stocktake_detail_page (main.py:28755)
- master_test_qr_raw_mismatch (main.py:20111)
- qr_init_upload (main.py:39024)
- qr_init_upload_ajax (main.py:38956)

## inventory_orphan_cleanup_log (2개 함수)

- _cleanup_orphan_inventory (main.py:27923)
- _log_row (main.py:28007)

## io (5개 함수)

- master_stocktake_result_export (main.py:29263)
- master_survey_target_list_upload (main.py:17865)
- purchase_order_product_master_upload (main.py:27112)
- safety_stock_compare_export (main.py:40635)
- safety_stock_upload (main.py:41100)

## items (22개 함수)

- _adjust_quantity_with_conn (main.py:12352)
- _demo_purchase_rows (main.py:537)
- _do_scan_and_log (main.py:13021)
- _fetch_and_process_s3_csv (main.py:28153)
- _process_raw_upload (main.py:38508)
- _process_raw_upload_master (main.py:38329)
- _scan_get_core (main.py:12577)
- adjust_get (main.py:13387)
- adjust_post (main.py:13638)
- generate_qr_image (main.py:12053)
- is_item_consumable (main.py:181)
- master_data_add (main.py:23630)
- master_data_delete_all (main.py:23765)
- master_data_delete_selected (main.py:23744)
- master_data_page (main.py:23459)
- master_data_upload (main.py:23678)
- master_page (main.py:22375)
- master_qr_generate_bulk (main.py:39947)
- qr_download (main.py:12007)
- qr_page (main.py:12076)
- scan_dup (main.py:12684)
- scan_post (main.py:13341)

## l (1개 함수)

- _sync_item_names_by_code (main.py:27872)

## login_history (2개 함수)

- create_session (auth/login.py:342)
- master_login_history_page (main.py:18351)

## login_security (1개 함수)

- authenticate (auth/login.py:282)

## menu_permission (3개 함수)

- get_menu_permissions (auth/login.py:457)
- has_menu_permission (auth/login.py:444)
- set_menu_permission (auth/login.py:468)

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

- master_notice_create (main.py:1408)
- master_notice_delete (main.py:1649)
- master_notice_detail (main.py:1432)
- master_notice_list (main.py:1209)
- master_notice_update (main.py:1624)
- notice_detail_page (main.py:1078)
- notice_list_page (main.py:1031)
- notice_popup_check (main.py:1152)

## notice_popup_dismiss (3개 함수)

- master_notice_delete (main.py:1649)
- notice_popup_check (main.py:1152)
- notice_popup_dismiss (main.py:1180)

## notice_read_log (6개 함수)

- master_notice_delete (main.py:1649)
- master_notice_detail (main.py:1432)
- master_notice_list (main.py:1209)
- notice_detail_page (main.py:1078)
- notice_list_page (main.py:1031)
- notice_mark_read (main.py:1131)

## notification_events (1개 함수)

- send_push_notification (main.py:972)

## on (1개 함수)

- init_db (main.py:2464)

## openpyxl (10개 함수)

- _build_po_verify_excel (main.py:39775)
- _build_purchase_order_excel (main.py:39255)
- _parse_sales_xlsx (main.py:29883)
- master_daily_stocktake_export (main.py:10154)
- master_stocktake_result_export (main.py:29263)
- master_survey_responses_export (main.py:18075)
- master_vendor_eval_export (main.py:14851)
- purchase_tracking_status_export (main.py:27650)
- safety_stock_compare_export (main.py:40635)
- statement_check_export (main.py:43738)

## order_cycle_vendor_rule (4개 함수)

- _compute_purchase_order_candidates (main.py:24209)
- purchase_order_product_settings_page (main.py:25359)
- purchase_order_vendor_rule_delete (main.py:27096)
- purchase_order_vendor_rule_save (main.py:27047)

## order_policy (1개 함수)

- _parse_order_cycle (main.py:26640)

## page_presence (2개 함수)

- api_presence_heartbeat (main.py:9901)
- api_presence_list (main.py:9946)

## payment_day_snapshots (9개 함수)

- _closing_load_all (main.py:31351)
- _payment_available_branch_names (main.py:31238)
- _payment_available_dates (main.py:31231)
- _payment_insert_snapshot (main.py:31046)
- _payment_refresh_start_snapshot (main.py:31086)
- _payment_rows_for_date (main.py:31192)
- _payment_snapshot_row (main.py:31063)
- _security_page_html (main.py:22145)
- cron_backfill_payment_snapshots (main.py:917)

## payment_records (23개 함수)

- _cash_book_collect (main.py:33856)
- _cl_notify_panel (main.py:36492)
- _cl_notify_targets (main.py:36358)
- _closing_cash_carry (main.py:31753)
- _closing_guess_guardians (main.py:31636)
- _closing_load_all (main.py:31351)
- _closing_mslot_groups (main.py:32401)
- _closing_payment_fingerprint (main.py:31459)
- _closing_resolve_branch (main.py:31331)
- _closing_verify_current (main.py:35823)
- _payment_available_branch_names (main.py:31238)
- _payment_available_dates (main.py:31231)
- _payment_backfill_snapshots (main.py:31245)
- _payment_capture_start_snapshot (main.py:31138)
- _payment_cleanup_old_records (main.py:30366)
- _payment_create_final_snapshots (main.py:31153)
- _payment_live_rows (main.py:31004)
- _payment_rows_for_date (main.py:31192)
- _save_payment_rows (main.py:30164)
- closing_changes_page (main.py:33057)
- closing_page (main.py:32571)
- cron_backfill_payment_snapshots (main.py:917)
- master_cron_manage_page (main.py:41488)

## payment_slot_state (1개 함수)

- _save_payment_rows (main.py:30164)

## payment_sync_log (9개 함수)

- _payment_cleanup_old_records (main.py:30366)
- _payment_live_local_health (main.py:30314)
- _payment_log_insert (main.py:30294)
- _payment_prev_success (main.py:30230)
- closing_page (main.py:32571)
- closing_verify_page (main.py:35932)
- cron_check_external_data_freshness (main.py:37702)
- cron_fallback_status (main.py:37758)
- master_cron_manage_page (main.py:41488)

## permission_template (2개 함수)

- get_permission_templates (auth/login.py:479)
- save_permission_template (auth/login.py:500)

## permission_template_item (2개 함수)

- get_template_items (auth/login.py:489)
- save_permission_template (auth/login.py:500)

## pg_stat_user_tables (1개 함수)

- _db_admin_collect_overview (main.py:22877)

## pil (4개 함수)

- _compress_image_for_teams_upload (main.py:21159)
- _generate_app_icon (main.py:21893)
- closing_upload (main.py:34899)
- generate_qr_bytes (main.py:11914)

## product_lead_time (1개 함수)

- _process_lead_time_upload (main.py:37132)

## product_master (31개 함수)

- _cleanup_orphan_inventory (main.py:27923)
- _compute_purchase_order_candidates (main.py:24209)
- _compute_purchase_tracking_snapshot (main.py:37025)
- _compute_safety_recommendations (main.py:40035)
- _daily_stocktake_pm_map (main.py:7376)
- _demo_purchase_rows (main.py:537)
- _eod_alert_candidates (main.py:19605)
- _fetch_and_process_purchase_records_csv (main.py:37229)
- _item_cost_map (rollup_actuals.py:109)
- _po_get_unregistered_products (main.py:26479)
- _po_load_product_info (main.py:39236)
- _po_resolve_item_code (main.py:27212)
- _po_verify_build_context (main.py:39568)
- _process_product_master_csv_text (main.py:37949)
- _process_purchase_records_upload (main.py:36926)
- _set_manual_safety_override (main.py:26656)
- _set_min_safety_qty (main.py:26613)
- _set_order_cycle (main.py:26679)
- _stmt_products (main.py:42399)
- init_db (main.py:2464)
- is_item_consumable (main.py:181)
- purchase_order_product_master_bulk_apply (main.py:26938)
- purchase_order_product_master_bulk_save (main.py:26842)
- purchase_order_product_master_hide (main.py:27000)
- purchase_order_product_master_register_new (main.py:26546)
- purchase_order_product_master_save (main.py:26740)
- purchase_order_product_master_unhide_item (main.py:27023)
- purchase_order_product_master_upload (main.py:27112)
- purchase_order_product_settings_page (main.py:25359)
- purchase_order_settings_guide (main.py:26142)
- purchase_tracking_page (main.py:23777)

## psycopg2 (1개 함수)

- _capture_safety_stock_snapshot (main.py:24640)

## pull_requests (4개 함수)

- _create_pull_request (main.py:37482)
- cron_pull_request_complete (main.py:37566)
- cron_pull_request_pending (main.py:37535)
- master_pull_request_status (main.py:41876)

## purchase_approvals (2개 함수)

- cron_upload_purchase_approvals (main.py:37593)
- master_purchase_approvals_data (main.py:41901)

## purchase_order_monthly_exception (5개 함수)

- _compute_purchase_order_candidates (main.py:24209)
- purchase_order_monthly_exception_list (main.py:27223)
- purchase_order_monthly_exception_save (main.py:27243)
- purchase_order_product_settings_page (main.py:25359)
- purchase_order_settings_guide (main.py:26142)

## purchase_records (19개 함수)

- _compute_purchase_order_candidates (main.py:24209)
- _compute_purchase_tracking_snapshot (main.py:37025)
- _daily_stocktake_pm_map (main.py:7376)
- _eod_alert_candidates (main.py:19605)
- _fetch_and_process_purchase_records_csv (main.py:37229)
- _po_get_unregistered_products (main.py:26479)
- _process_purchase_records_upload (main.py:36926)
- _safety_stock_dormant_sweep (main.py:24108)
- _stmt_fetch_orders (main.py:42488)
- cron_check_external_data_freshness (main.py:37702)
- cron_fallback_status (main.py:37758)
- fetch_new_purchase_records_since (main.py:676)
- fetch_purchase_records (main.py:621)
- init_db (main.py:2464)
- master_cron_manage_page (main.py:41488)
- purchase_tracking_page (main.py:23777)
- purchase_tracking_status_export (main.py:27650)
- purchase_tracking_status_page (main.py:27317)
- recompute_month (rollup_actuals.py:134)

## purchase_tracking_snapshot (4개 함수)

- _compute_purchase_tracking_snapshot (main.py:37025)
- purchase_tracking_history_page (main.py:27763)
- purchase_tracking_status_export (main.py:27650)
- purchase_tracking_status_page (main.py:27317)

## push_notification_settings (4개 함수)

- push_get_settings (main.py:2258)
- push_subscribe (main.py:2203)
- push_update_settings (main.py:2280)
- send_push_notification (main.py:972)

## push_subscriptions (4개 함수)

- push_get_settings (main.py:2258)
- push_subscribe (main.py:2203)
- push_update_settings (main.py:2280)
- send_push_notification (main.py:972)

## pypdf (1개 함수)

- _stmt_parse_pdf (main.py:42321)

## pywebpush (1개 함수)

- send_push_notification (main.py:972)

## qna_answer (7개 함수)

- master_qna_answer (main.py:2175)
- master_qna_delete (main.py:2162)
- master_qna_detail (main.py:2075)
- qna_delete (main.py:2011)
- qna_detail_page (main.py:1828)
- qna_edit_form (main.py:1907)
- qna_edit_submit (main.py:1978)

## qna_post (10개 함수)

- master_qna_answer (main.py:2175)
- master_qna_delete (main.py:2162)
- master_qna_detail (main.py:2075)
- master_qna_list (main.py:2036)
- qna_delete (main.py:2011)
- qna_detail_page (main.py:1828)
- qna_edit_form (main.py:1907)
- qna_edit_submit (main.py:1978)
- qna_list_page (main.py:1667)
- qna_write_submit (main.py:1774)

## qr_init_log (2개 함수)

- qr_init_upload (main.py:39024)
- qr_init_upload_ajax (main.py:38956)

## raw_inventory (25개 함수)

- _capture_stock_snapshot_on_input (main.py:30737)
- _cleanup_orphan_inventory (main.py:27923)
- _eod_alert_candidates (main.py:19605)
- _fetch_and_process_s3_csv (main.py:28153)
- _po_get_unregistered_products (main.py:26479)
- _process_raw_upload (main.py:38508)
- _process_raw_upload_master (main.py:38329)
- _raw_inventory_map_asof (main.py:24737)
- _select_stocktake_items (main.py:28504)
- _sync_item_names_by_code (main.py:27872)
- _take_stock_snapshot (main.py:30781)
- cron_check_external_data_freshness (main.py:37702)
- cron_fallback_status (main.py:37758)
- dashboard (main.py:11299)
- fetch_raw_inventory (main.py:5881)
- master_cron_manage_page (main.py:41488)
- master_data_add (main.py:23630)
- master_data_upload (main.py:23678)
- master_page (main.py:22375)
- master_stocktake_detail_page (main.py:28755)
- purchase_tracking_status_export (main.py:27650)
- purchase_tracking_status_page (main.py:27317)
- raw_branch_page (main.py:38708)
- raw_upload_clear (main.py:38684)
- raw_upload_page (main.py:25232)

## raw_inventory_history (3개 함수)

- _fetch_and_process_s3_csv (main.py:28153)
- _raw_inventory_map_asof (main.py:24737)
- stock_closing_verify (main.py:6747)

## raw_inventory_sync_state (5개 함수)

- _fetch_and_process_s3_csv (main.py:28153)
- cron_check_external_data_freshness (main.py:37702)
- cron_fallback_status (main.py:37758)
- dashboard (main.py:11299)
- master_cron_manage_page (main.py:41488)

## receipt_entries (4개 함수)

- _closing_load_all (main.py:31351)
- _closing_save_receipt_groups (main.py:32176)
- closing_receipt_page (main.py:33383)
- closing_receipt_save (main.py:33431)

## receipt_entry_lines (4개 함수)

- _closing_load_all (main.py:31351)
- _closing_save_receipt_groups (main.py:32176)
- closing_receipt_page (main.py:33383)
- closing_receipt_save (main.py:33431)

## receipt_images (8개 함수)

- _receipt_ocr_backfill (main.py:34708)
- closing_image (main.py:34982)
- closing_image_delete (main.py:35573)
- closing_page (main.py:32571)
- closing_receipt_view (main.py:35517)
- closing_upload (main.py:34899)
- init_db (main.py:2464)
- receipt_ocr_image (main.py:34811)

## receipt_ocr_corrections (1개 함수)

- _closing_save_receipt_groups (main.py:32176)

## receipt_ocr_jobs (7개 함수)

- _receipt_ocr_backfill (main.py:34708)
- _receipt_ocr_enqueue (main.py:34697)
- closing_page (main.py:32571)
- closing_upload (main.py:34899)
- receipt_ocr_claim (main.py:34757)
- receipt_ocr_image (main.py:34811)
- receipt_ocr_result (main.py:34836)

## receipt_ocr_parser (1개 함수)

- _receipt_ocr_clean_payload (main.py:34727)

## receipt_ocr_results (2개 함수)

- _closing_receipt_ocr_prefill (main.py:32254)
- receipt_ocr_result (main.py:34836)

## rollup_actuals (3개 함수)

- _rollup_dirty_quietly (main.py:36812)
- _save_sales_rows (main.py:29555)
- cron_rollup_monthly_actuals (main.py:36873)

## rollup_dirty_month (2개 함수)

- mark_rollup_dirty (rollup_actuals.py:79)
- rollup_months (rollup_actuals.py:215)

## safety_stock (12개 함수)

- _compute_purchase_order_candidates (main.py:24209)
- _compute_safety_recommendations (main.py:40035)
- _eod_alert_candidates (main.py:19605)
- _po_get_unregistered_products (main.py:26479)
- _po_verify_build_context (main.py:39568)
- _safety_stock_dormant_sweep (main.py:24108)
- safety_stock_compare_apply (main.py:40488)
- safety_stock_delete (main.py:41163)
- safety_stock_delete_all (main.py:41184)
- safety_stock_page (main.py:40739)
- safety_stock_save (main.py:41063)
- safety_stock_upload (main.py:41100)

## safety_stock_change_log (1개 함수)

- safety_stock_compare_apply (main.py:40488)

## safety_stock_daily_snapshot (5개 함수)

- _capture_safety_stock_snapshot (main.py:24640)
- _safety_tracking_fetch (main.py:24810)
- _safety_tracking_summary (main.py:24885)
- init_db (main.py:2464)
- safety_stock_tracking_page (main.py:24904)

## safety_stock_dormant (1개 함수)

- _safety_stock_dormant_sweep (main.py:24108)

## sales_excluded_summary (4개 함수)

- _cleanup_sales_retention (main.py:29698)
- _known_excluded_names (main.py:29522)
- _save_sales_excluded (main.py:29532)
- _sync_sales_records (main.py:29626)

## sales_item_alias (2개 함수)

- _sales_alias_map (main.py:29466)
- init_db (main.py:2464)

## sales_records (13개 함수)

- _auto_safety_daily_stats (main.py:24166)
- _cleanup_sales_retention (main.py:29698)
- _compute_safety_recommendations (main.py:40035)
- _eod_alert_candidates (main.py:19605)
- _safety_compare_load (main.py:40141)
- _safety_stock_dormant_sweep (main.py:24108)
- _save_sales_rows (main.py:29555)
- _sc_day_flows (main.py:6046)
- _sync_sales_records (main.py:29626)
- cron_check_external_data_freshness (main.py:37702)
- cron_fallback_status (main.py:37758)
- master_cron_manage_page (main.py:41488)
- recompute_month (rollup_actuals.py:134)

## scan_log (14개 함수)

- _do_scan_and_log (main.py:13021)
- _sc_day_flows (main.py:6046)
- _scan_confirm_core (main.py:12881)
- _scan_get_core (main.py:12577)
- _scan_speed_hit (main.py:13070)
- _stock_closing_live_items (main.py:5907)
- _today_scan_out_map (main.py:51)
- dashboard (main.py:11299)
- master_sc_estimate_test (main.py:7034)
- scan_done (main.py:13093)
- scan_log_delete (main.py:21765)
- scan_log_delete_all (main.py:21793)
- scan_log_page (main.py:13739)
- scan_post (main.py:13341)

## scan_pending_confirm (4개 함수)

- _scan_confirm_core (main.py:12881)
- _scan_get_core (main.py:12577)
- init_db (main.py:2464)
- scan_dup (main.py:12684)

## scan_probe_log (1개 함수)

- scan_probe (main.py:13302)

## scan_view_log (2개 함수)

- _scan_log_view (main.py:12456)
- scan_done (main.py:13093)

## sessions (9개 함수)

- _view_as_readonly_guard (main.py:237)
- create_session (auth/login.py:342)
- delete_session (auth/login.py:415)
- get_session (auth/login.py:359)
- init_auth_db (auth/login.py:53)
- master_view_as (main.py:22332)
- master_view_as_exit (main.py:22357)
- my_security_enroll (main.py:5701)
- revoke_device (auth/device.py:279)

## set (34개 함수)

- _apply_hq_targets (main.py:73)
- _capture_safety_stock_snapshot (main.py:24640)
- _compute_purchase_tracking_snapshot (main.py:37025)
- _dst_write_counts (main.py:9327)
- _fetch_and_process_purchase_records_csv (main.py:37229)
- _fetch_and_process_s3_csv (main.py:28153)
- _freshness_should_alert (main.py:37684)
- _payment_upsert_cash_movement (main.py:31032)
- _process_lead_time_upload (main.py:37132)
- _process_product_master_csv_text (main.py:37949)
- _process_purchase_records_upload (main.py:36926)
- _process_raw_upload (main.py:38508)
- _process_raw_upload_master (main.py:38329)
- _process_vendor_master_csv_text (main.py:38195)
- _sales_rolling_set_status (main.py:29739)
- api_daily_stocktake_draft_post (main.py:9745)
- api_presence_heartbeat (main.py:9901)
- closing_cash_save (main.py:33725)
- cron_upload_purchase_approvals (main.py:37593)
- mark_rollup_dirty (rollup_actuals.py:79)
- master_data_add (main.py:23630)
- master_data_upload (main.py:23678)
- master_survey_target_list_upload (main.py:17865)
- notice_popup_dismiss (main.py:1180)
- purchase_order_product_master_save (main.py:26740)
- purchase_order_product_master_upload (main.py:27112)
- qr_init_upload (main.py:39024)
- qr_init_upload_ajax (main.py:38956)
- receipt_ocr_result (main.py:34836)
- safety_stock_compare_apply (main.py:40488)
- safety_stock_save (main.py:41063)
- safety_stock_upload (main.py:41100)
- statement_check_alias_save (main.py:43889)
- upsert_suffix (db.py:81)

## sqlite_master (1개 함수)

- init_db (main.py:2464)

## starlette (1개 함수)

- _ui_v2_html_inject (main.py:338)

## statement_item_map (8개 함수)

- _stmt_alias_rows (main.py:42426)
- _stmt_import_file (main.py:43499)
- statement_check_alias_delete (main.py:43919)
- statement_check_alias_save (main.py:43889)
- statement_check_alias_update (main.py:43455)
- statement_check_aliases_page (main.py:43312)
- statement_check_export (main.py:43738)
- statement_check_save (main.py:43790)

## statement_rows (7개 함수)

- _stmt_compare (main.py:42545)
- _stmt_import_file (main.py:43499)
- statement_check_delete (main.py:43937)
- statement_check_export (main.py:43738)
- statement_check_month_page (main.py:43147)
- statement_check_page (main.py:43126)
- statement_check_save (main.py:43790)

## statement_uploads (8개 함수)

- _stmt_compare (main.py:42545)
- _stmt_detail_html (main.py:42673)
- _stmt_import_file (main.py:43499)
- statement_check_delete (main.py:43937)
- statement_check_export (main.py:43738)
- statement_check_month_page (main.py:43147)
- statement_check_page (main.py:43126)
- statement_check_save (main.py:43790)

## stock_closing_lines (6개 함수)

- _capture_stock_reflect_record (main.py:36673)
- init_db (main.py:2464)
- master_sc_estimate_test (main.py:7034)
- stock_closing_page (main.py:6236)
- stock_closing_save (main.py:7198)
- stock_closing_verify (main.py:6747)

## stock_closing_saves (11개 함수)

- _sc_mismatch_branches (main.py:10890)
- _sc_missing_branches (main.py:10850)
- _take_stock_snapshot (main.py:30781)
- cron_closing_changes_capture (main.py:36712)
- init_db (main.py:2464)
- master_sc_estimate_test (main.py:7034)
- stock_closing_page (main.py:6236)
- stock_closing_request (main.py:10778)
- stock_closing_save (main.py:7198)
- stock_closing_status_page (main.py:11173)
- stock_closing_verify (main.py:6747)

## stock_daily_snapshot (4개 함수)

- _capture_stock_snapshot_on_input (main.py:30737)
- _stock_closing_live_items (main.py:5907)
- _take_stock_snapshot (main.py:30781)
- stock_closing_save (main.py:7198)

## stock_reflect_records (1개 함수)

- _capture_stock_reflect_record (main.py:36673)

## stocktake_excluded_items (1개 함수)

- _select_stocktake_items (main.py:28504)

## stocktake_record (8개 함수)

- master_stocktake_detail_page (main.py:28755)
- master_stocktake_page (main.py:28646)
- master_stocktake_result_delete (main.py:29242)
- master_stocktake_result_export (main.py:29263)
- master_stocktake_result_page (main.py:29019)
- master_stocktake_result_resubmit (main.py:29204)
- master_stocktake_result_update (main.py:29176)
- master_stocktake_save (main.py:28971)

## stocktake_selection (4개 함수)

- _select_stocktake_items (main.py:28504)
- master_stocktake_detail_page (main.py:28755)
- master_stocktake_page (main.py:28646)
- master_stocktake_result_page (main.py:29019)

## style (15개 함수)

- _my_security_page (main.py:5644)
- _security_page_html (main.py:22145)
- _stmt_detail_html (main.py:42673)
- _stmt_list_html (main.py:43012)
- daily_stocktake_guide (main.py:8999)
- daily_stocktake_page (main.py:7532)
- master_cron_manage_page (main.py:41488)
- master_custom_channel_page (main.py:18874)
- master_qna_list (main.py:2036)
- master_stocktake_result_page (main.py:29019)
- purchase_order_new_product_guide (main.py:26032)
- purchase_order_product_settings_page (main.py:25359)
- qna_list_page (main.py:1667)
- statement_check_aliases_page (main.py:43312)
- statement_check_month_page (main.py:43147)

## survey (17개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19366)
- master_survey_answer_key_link (main.py:16498)
- master_survey_create (main.py:16625)
- master_survey_delete (main.py:16707)
- master_survey_duplicate (main.py:16718)
- master_survey_list_page (main.py:16187)
- master_survey_qr (main.py:16521)
- master_survey_questions_page (main.py:16799)
- master_survey_responses_export (main.py:18075)
- master_survey_responses_page (main.py:17549)
- master_survey_toggle (main.py:16662)
- master_survey_update_info (main.py:16675)
- survey_answer_key_page (main.py:16549)
- survey_edit_page (main.py:15911)
- survey_list_page (main.py:15167)
- survey_submit (main.py:15727)
- survey_write_page (main.py:15280)

## survey_answer (7개 함수)

- master_survey_question_delete (main.py:17527)
- master_survey_questions_page (main.py:16799)
- master_survey_responses_export (main.py:18075)
- master_survey_responses_page (main.py:17549)
- survey_edit_page (main.py:15911)
- survey_edit_submit (main.py:16129)
- survey_submit (main.py:15727)

## survey_question (14개 함수)

- master_survey_duplicate (main.py:16718)
- master_survey_list_page (main.py:16187)
- master_survey_question_delete (main.py:17527)
- master_survey_question_reorder (main.py:17422)
- master_survey_question_save (main.py:17346)
- master_survey_question_toggle (main.py:17513)
- master_survey_questions_page (main.py:16799)
- master_survey_responses_export (main.py:18075)
- master_survey_responses_page (main.py:17549)
- survey_answer_key_page (main.py:16549)
- survey_edit_page (main.py:15911)
- survey_edit_submit (main.py:16129)
- survey_submit (main.py:15727)
- survey_write_page (main.py:15280)

## survey_question_option (9개 함수)

- master_survey_duplicate (main.py:16718)
- master_survey_question_save (main.py:17346)
- master_survey_questions_page (main.py:16799)
- master_survey_responses_export (main.py:18075)
- master_survey_responses_page (main.py:17549)
- survey_answer_key_page (main.py:16549)
- survey_edit_page (main.py:15911)
- survey_submit (main.py:15727)
- survey_write_page (main.py:15280)

## survey_response (10개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19366)
- master_survey_list_page (main.py:16187)
- master_survey_responses_delete (main.py:18056)
- master_survey_responses_export (main.py:18075)
- master_survey_responses_page (main.py:17549)
- master_survey_responses_request_resubmit (main.py:17845)
- survey_edit_page (main.py:15911)
- survey_edit_submit (main.py:16129)
- survey_list_page (main.py:15167)
- survey_submit (main.py:15727)

## survey_score_legend (4개 함수)

- master_survey_create (main.py:16625)
- master_survey_duplicate (main.py:16718)
- survey_edit_page (main.py:15911)
- survey_write_page (main.py:15280)

## survey_section (8개 함수)

- master_survey_duplicate (main.py:16718)
- master_survey_question_reorder (main.py:17422)
- master_survey_questions_page (main.py:16799)
- master_survey_section_delete (main.py:17500)
- master_survey_section_save (main.py:17468)
- survey_answer_key_page (main.py:16549)
- survey_edit_page (main.py:15911)
- survey_write_page (main.py:15280)

## survey_target_list (5개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19366)
- master_survey_responses_export (main.py:18075)
- master_survey_responses_page (main.py:17549)
- master_survey_target_list_clear (main.py:18045)
- master_survey_target_list_upload (main.py:17865)

## system_settings (48개 함수)

- _apply_hq_targets (main.py:73)
- _cl_branch_on_set (main.py:36341)
- _cl_setting_on (main.py:36320)
- _cl_setting_set (main.py:36327)
- _compute_purchase_order_candidates (main.py:24209)
- _cron_failure_notifications_enabled (main.py:41244)
- _cron_job_enabled (main.py:41384)
- _cron_source_custom (main.py:41412)
- _freshness_should_alert (main.py:37684)
- _ns_teams_enabled (main.py:20357)
- _pagedesc_fetch (main.py:4135)
- _process_product_master_csv_text (main.py:37949)
- _process_vendor_master_csv_text (main.py:38195)
- _sales_rolling_set_status (main.py:29739)
- _sc_branch_on_set (main.py:10536)
- _sc_setting_on (main.py:10447)
- _sc_setting_text (main.py:10464)
- _scan_probe_enabled (main.py:13287)
- _select_stocktake_items (main.py:28504)
- _stocktake_send_announce (main.py:28453)
- api_page_desc (main.py:9865)
- closing_notify_toggle_branch_all (main.py:36607)
- column_defaults_save (main.py:4040)
- cron_check_new_purchase (main.py:19507)
- cron_check_qr_raw_mismatch (main.py:19445)
- cron_closing_reminder (main.py:36759)
- cron_fallback_status (main.py:37758)
- cron_send_eod_alert (main.py:19927)
- cron_send_unsubmitted_reminder (main.py:19293)
- cron_stock_closing_reminder (main.py:11109)
- master_cron_manage_page (main.py:41488)
- master_cron_manage_source_url (main.py:41965)
- master_cron_manage_toggle (main.py:41930)
- master_notification_settings_page (main.py:20286)
- master_teams_webhook_page (main.py:20472)
- master_test_eod_alert (main.py:19735)
- master_toggle_eod_alert (main.py:19812)
- master_toggle_eod_alert_test (main.py:19840)
- master_toggle_purchase_new_teams (main.py:20259)
- master_toggle_qr_raw_mismatch_teams (main.py:20232)

## tbody (1개 함수)

- _stmt_detail_html (main.py:42673)

## td (2개 함수)

- _closing_cash_html (main.py:31872)
- notice_list_page (main.py:1031)

## teams_custom_channel (5개 함수)

- cron_send_scheduled_messages (main.py:19247)
- master_custom_channel_add (main.py:19118)
- master_custom_channel_broadcast (main.py:19154)
- master_custom_channel_delete (main.py:19138)
- master_custom_channel_page (main.py:18874)

## teams_draft_message (4개 함수)

- master_draft_delete (main.py:21434)
- master_draft_list (main.py:21392)
- master_draft_save (main.py:21406)
- master_teams_webhook_page (main.py:20472)

## teams_scheduled_message (11개 함수)

- cron_send_scheduled_messages (main.py:19247)
- master_branch_schedule_add (main.py:21304)
- master_branch_schedule_delete (main.py:21379)
- master_branch_schedule_edit (main.py:21354)
- master_branch_schedule_list (main.py:21329)
- master_branch_schedule_toggle (main.py:21342)
- master_custom_channel_page (main.py:18874)
- master_schedule_add (main.py:19184)
- master_schedule_delete (main.py:19233)
- master_schedule_toggle (main.py:19218)
- master_teams_webhook_page (main.py:20472)

## teams_send_log (3개 함수)

- master_webhook_send_log_page (main.py:18243)
- send_teams_notification (main.py:5809)
- send_teams_notification_to_url (main.py:5764)

## teams_webhook (3개 함수)

- master_teams_webhook_page (main.py:20472)
- master_teams_webhook_save (main.py:21124)
- send_teams_notification (main.py:5809)

## trusted_devices (11개 함수)

- _my_security_page (main.py:5644)
- _retire_same_named_active_devices (main.py:5405)
- active_device_count (auth/device.py:239)
- create_trusted_device (auth/device.py:186)
- device_counts_by_login (auth/device.py:249)
- get_device_by_token (auth/device.py:210)
- get_session (auth/login.py:359)
- list_devices (auth/device.py:270)
- my_security_revoke (main.py:5730)
- revoke_device (auth/device.py:279)
- touch_device (auth/device.py:227)

## urllib (23개 함수)

- _build_scan_url (main.py:11901)
- _closing_back_url (main.py:31298)
- _closing_branch_compare_html (main.py:32502)
- _origin_host (main.py:288)
- _sc_adjust_cell (main.py:6206)
- api_popose_po_export (main.py:10290)
- closing_cash_book_xlsx (main.py:34159)
- closing_changes_page (main.py:33057)
- closing_guide_file (main.py:35151)
- closing_image_delete (main.py:35573)
- closing_page (main.py:32571)
- master_daily_stocktake_export (main.py:10154)
- master_qr_generate_bulk (main.py:39947)
- master_survey_responses_export (main.py:18075)
- master_vendor_eval_export (main.py:14851)
- purchase_order_preview_export (main.py:39344)
- purchase_order_verify_export (main.py:39917)
- purchase_tracking_status_export (main.py:27650)
- safety_stock_compare_export (main.py:40635)
- safety_stock_compare_page (main.py:40292)
- safety_stock_tracking_export (main.py:25054)
- statement_check_export (main.py:43738)
- stock_closing_status_page (main.py:11173)

## vendor_evaluation_answer (8개 함수)

- eval_criteria_delete (main.py:21655)
- eval_criteria_option_delete (main.py:21718)
- master_vendor_eval_export (main.py:14851)
- master_vendor_eval_page (main.py:14601)
- vendor_eval_edit_page (main.py:14294)
- vendor_eval_edit_submit (main.py:14440)
- vendor_eval_history (main.py:14219)
- vendor_eval_submit (main.py:14148)

## vendor_evaluation_v2 (14개 함수)

- _vendor_eval_completed_target_count (main.py:417)
- master_vendor_eval_delete (main.py:14808)
- master_vendor_eval_delete_all (main.py:14826)
- master_vendor_eval_export (main.py:14851)
- master_vendor_eval_page (main.py:14601)
- master_vendor_eval_request_resubmit (main.py:14791)
- master_vendor_eval_summary (main.py:14915)
- vendor_eval_edit_page (main.py:14294)
- vendor_eval_edit_submit (main.py:14440)
- vendor_eval_history (main.py:14219)
- vendor_eval_page (main.py:13912)
- vendor_eval_reeval_next (main.py:14504)
- vendor_eval_reeval_start (main.py:14275)
- vendor_eval_submit (main.py:14148)

## vendor_master (8개 함수)

- _demo_purchase_rows (main.py:537)
- _process_vendor_master_csv_text (main.py:38195)
- _vendor_eval_target_vendor_count (main.py:410)
- init_db (main.py:2464)
- master_page (main.py:22375)
- vendor_master_add (main.py:15126)
- vendor_master_delete (main.py:15150)
- vendor_master_page (main.py:15030)
# 테이블별 사용 함수


## accounts (19개 함수)

- _create_device_auto_session (main.py:5482)
- _device_branch_choices (main.py:5373)
- _security_page_html (main.py:22471)
- add_branch (auth/login.py:170)
- authenticate (auth/login.py:282)
- auto_login (main.py:5805)
- delete_branch (auth/login.py:241)
- get_branches (auth/login.py:148)
- get_session (auth/login.py:359)
- init_auth_db (auth/login.py:53)
- master_notice_list (main.py:1210)
- master_security_issue_code (main.py:22635)
- master_stocktake_detail_page (main.py:29332)
- master_stocktake_page (main.py:29223)
- master_stocktake_result_page (main.py:29596)
- master_stocktake_result_resubmit (main.py:29781)
- master_stocktake_save (main.py:29548)
- master_view_as (main.py:22658)
- update_branch_account (auth/login.py:197)

## adjustment_log (5개 함수)

- _apply_hq_targets (main.py:73)
- adjust_delete_all_logs (main.py:14028)
- adjust_delete_logs (main.py:14001)
- adjust_get (main.py:13713)
- adjust_post (main.py:13964)

## auto_login_tokens (2개 함수)

- create_auto_login_token (auth/login.py:432)
- get_auto_login_info (auth/login.py:448)

## calendar (3개 함수)

- _cash_book_collect (main.py:34498)
- closing_cash_book_page (main.py:34679)
- closing_cash_book_xlsx (main.py:34801)

## cand (1개 함수)

- _po_get_unregistered_products (main.py:26825)

## cash_daily_movements (2개 함수)

- _closing_cash_carry (main.py:32395)
- _payment_upsert_cash_movement (main.py:31674)

## class (10개 함수)

- _closing_cash_html (main.py:32514)
- _po_verify_render_section (main.py:40373)
- closing_cash_book_page (main.py:34679)
- master_notice_detail (main.py:1433)
- master_notice_list (main.py:1210)
- notice_list_page (main.py:1032)
- purchase_order_product_settings_page (main.py:25703)
- safety_stock_compare_page (main.py:40980)
- safety_stock_page (main.py:41427)
- safety_stock_tracking_page (main.py:25248)

## closing_cash (5개 함수)

- _cash_book_collect (main.py:34498)
- _closing_cash_carry (main.py:32395)
- _closing_cash_load (main.py:32374)
- closing_cash_save (main.py:34367)
- closing_page (main.py:33213)

## closing_cash_lines (5개 함수)

- _cash_book_collect (main.py:34498)
- _closing_cash_carry (main.py:32395)
- _closing_cash_load (main.py:32374)
- closing_cash_save (main.py:34367)
- closing_page (main.py:33213)

## closing_change_records (1개 함수)

- _capture_closing_change_record (main.py:33676)

## closing_guide_files (4개 함수)

- _closing_guide_bar (main.py:32766)
- closing_guide_file (main.py:35793)
- closing_guide_upload (main.py:35657)
- closing_guide_view (main.py:35711)

## closing_issues (1개 함수)

- closing_save (main.py:34900)

## closing_memos (2개 함수)

- _closing_get_memos (main.py:32340)
- _closing_save_memo (main.py:32347)

## closing_row_orders (2개 함수)

- _closing_row_order (main.py:32064)
- closing_row_order_save (main.py:34212)

## closing_saves (8개 함수)

- _cl_notify_targets (main.py:37000)
- _closing_get_save (main.py:32331)
- _closing_verify_current (main.py:36465)
- _security_page_html (main.py:22471)
- closing_changes_page (main.py:33699)
- closing_page (main.py:33213)
- closing_save (main.py:34900)
- cron_closing_changes_capture (main.py:37354)

## collections (2개 함수)

- _capture_safety_stock_snapshot (main.py:24984)
- _closing_verify_day_diff (main.py:36499)

## cron_failure_log (3개 함수)

- _cron_last_failure (main.py:42158)
- cron_failure_log_page (main.py:41986)
- report_cron_failure (main.py:41948)

## daily_stocktake_drafts (4개 함수)

- api_daily_stocktake_draft_get (main.py:9946)
- api_daily_stocktake_draft_post (main.py:9986)
- daily_stocktake_close (main.py:9762)
- daily_stocktake_save (main.py:9706)

## daily_stocktake_lines (6개 함수)

- _dst_missing_items (main.py:9655)
- _dst_write_counts (main.py:9552)
- daily_stocktake_delete (main.py:10151)
- daily_stocktake_page (main.py:7594)
- init_db (main.py:2465)
- master_daily_stocktake_export (main.py:10480)

## daily_stocktake_saves (10개 함수)

- _dst_get_or_create_save (main.py:9527)
- _dst_write_counts (main.py:9552)
- api_daily_stocktake_status (main.py:9894)
- daily_stocktake_close (main.py:9762)
- daily_stocktake_delete (main.py:10151)
- daily_stocktake_page (main.py:7594)
- daily_stocktake_reopen (main.py:9845)
- init_db (main.py:2465)
- master_daily_stocktake_export (main.py:10480)
- master_daily_stocktake_page (main.py:10299)

## data (17개 함수)

- _closing_branch_compare_html (main.py:33144)
- _closing_receipt_form_html (main.py:33982)
- _closing_verify_compare_html (main.py:33065)
- closing_changes_page (main.py:33699)
- closing_page (main.py:33213)
- closing_payments_page (main.py:36262)
- closing_verify_page (main.py:36574)
- closing_verify_preview (main.py:36629)
- daily_stocktake_page (main.py:7594)
- daily_stocktake_test (main.py:9306)
- master_daily_stocktake_page (main.py:10299)
- purchase_order_preview_page (main.py:25439)
- purchase_order_settings_guide (main.py:26486)
- stock_closing_page (main.py:6298)
- stock_closing_status_page (main.py:11499)
- stock_closing_verify (main.py:6809)
- stock_closing_verify_sample (main.py:7030)

## datetime (96개 함수)

- _auto_safety_daily_stats (main.py:24495)
- _backfill_safety_stock_snapshots (main.py:25123)
- _capture_closing_change_record (main.py:33676)
- _capture_stock_reflect_record (main.py:37315)
- _capture_stock_snapshot_on_input (main.py:31379)
- _cash_book_collect (main.py:34498)
- _cleanup_orphan_inventory (main.py:28269)
- _cleanup_sales_retention (main.py:30315)
- _closing_cash_carry (main.py:32395)
- _closing_cash_html (main.py:32514)
- _compute_purchase_tracking_snapshot (main.py:37667)
- _compute_safety_recommendations (main.py:40723)
- _db_admin_collect_overview (main.py:23203)
- _demo_purchase_rows (main.py:537)
- _dst_validate_common (main.py:9676)
- _eod_alert_candidates (main.py:19931)
- _fallback_sweep_stale (main.py:28657)
- _fetch_and_process_purchase_records_csv (main.py:37871)
- _hours_ago (main.py:42169)
- _hq_today (main.py:68)
- _ingest_http_last_modified_iso (main.py:28422)
- _kst_now (main.py:39913)
- _kst_today (main.py:14231)
- _now (auth/device.py:25)
- _payment_backfill_snapshots (main.py:31887)
- _payment_cleanup_old_records (main.py:31008)
- _payment_freshness (main.py:30891)
- _payment_parse_kst_ts (main.py:31191)
- _payment_parse_s3_lm (main.py:31202)
- _payment_refresh_start_snapshot (main.py:31728)
- _receipt_ocr_backfill (main.py:35350)
- _safety_compare_load (main.py:40829)
- _safety_stock_dormant_sweep (main.py:24437)
- _sales_rolling_dates (main.py:30345)
- _sc_day_flows (main.py:6108)
- _sc_match_flows (main.py:6175)
- _scan_confirm_core (main.py:13207)
- _scan_get_core (main.py:12903)
- _scan_speed_hit (main.py:13396)
- _security_page_html (main.py:22471)

## device_auth_pending (4개 함수)

- consume_pending_login (auth/device.py:320)
- create_pending_login (auth/device.py:292)
- get_pending_login (auth/device.py:308)
- increment_pending_attempt (auth/device.py:327)

## device_registration_codes (2개 함수)

- create_registration_code (auth/device.py:133)
- verify_registration_code (auth/device.py:152)

## email (4개 함수)

- _ingest_http_last_modified_iso (main.py:28422)
- _payment_freshness (main.py:30891)
- _payment_parse_s3_lm (main.py:31202)
- send_email (main.py:41892)

## eod_alert_exclusion (4개 함수)

- _eod_alert_candidates (main.py:19931)
- purchase_order_eod_exception_list (main.py:27623)
- purchase_order_eod_exception_save (main.py:27637)
- purchase_order_product_settings_page (main.py:25703)

## eod_alert_log (2개 함수)

- _eod_alert_candidates (main.py:19931)
- cron_send_eod_alert (main.py:20253)

## eval_criteria (11개 함수)

- eval_criteria_add (main.py:21936)
- eval_criteria_delete (main.py:21981)
- eval_criteria_option_add (main.py:22018)
- eval_criteria_page (main.py:21776)
- eval_criteria_toggle (main.py:22004)
- eval_criteria_update_info (main.py:21960)
- master_vendor_eval_export (main.py:15177)
- master_vendor_eval_page (main.py:14927)
- vendor_eval_edit_page (main.py:14620)
- vendor_eval_history (main.py:14545)
- vendor_eval_page (main.py:14238)

## eval_criteria_option (8개 함수)

- eval_criteria_option_add (main.py:22018)
- eval_criteria_option_delete (main.py:22044)
- eval_criteria_option_edit (main.py:22070)
- eval_criteria_page (main.py:21776)
- vendor_eval_edit_page (main.py:14620)
- vendor_eval_edit_submit (main.py:14766)
- vendor_eval_page (main.py:14238)
- vendor_eval_submit (main.py:14474)

## external_ingest_receipts (5개 함수)

- _external_ingest_status (main.py:28560)
- _record_external_ingest_receipt (main.py:28498)
- cron_check_external_data_freshness (main.py:38377)
- cron_fallback_status (main.py:38440)
- master_cron_manage_page (main.py:42178)

## fallback_payloads (10개 함수)

- _fallback_discard (main.py:28642)
- _fallback_peek (main.py:28625)
- _fallback_peek_with_meta (main.py:28611)
- _fallback_put (main.py:28452)
- _fallback_sweep_stale (main.py:28657)
- _fallback_take_with_meta (main.py:28472)
- _payment_live_local_health (main.py:30956)
- cron_fallback_status (main.py:38440)
- init_db (main.py:2465)
- master_cron_manage_page (main.py:42178)

## fastapi (39개 함수)

- _dst_draft_scope (main.py:9926)
- _dst_parse_counts (main.py:9472)
- _dst_parse_locs (main.py:9500)
- _dst_validate_common (main.py:9676)
- _generate_app_icon (main.py:22219)
- api_daily_stocktake_draft_get (main.py:9946)
- api_daily_stocktake_draft_post (main.py:9986)
- api_daily_stocktake_status (main.py:9894)
- api_page_desc (main.py:10191)
- api_presence_heartbeat (main.py:10227)
- api_presence_list (main.py:10272)
- closing_guide_file (main.py:35793)
- closing_guide_official (main.py:35779)
- closing_image (main.py:35624)
- closing_notify_toggle (main.py:37202)
- closing_notify_toggle_branch (main.py:37227)
- closing_notify_toggle_branch_all (main.py:37249)
- closing_reminder_test (main.py:37284)
- daily_stocktake_close (main.py:9762)
- daily_stocktake_delete (main.py:10151)
- daily_stocktake_reopen (main.py:9845)
- daily_stocktake_save (main.py:9706)
- inquiry_photo (main.py:36124)
- pwa_manifest (main.py:22141)
- pwa_service_worker (main.py:22158)
- qr_download (main.py:12333)
- scan_probe (main.py:13628)
- stock_closing_notify_desc (main.py:10974)
- stock_closing_notify_toggle (main.py:10938)
- stock_closing_notify_toggle_branch (main.py:11005)
- stock_closing_notify_toggle_branch_all (main.py:11067)
- stock_closing_reminder_test (main.py:11397)
- stock_closing_request (main.py:11104)
- stock_closing_request_test (main.py:11359)
- stock_closing_save (main.py:7260)
- ui_fonts (main.py:22389)
- ui_mock_preview (main.py:22249)
- ui_preview (main.py:22291)
- ui_v2_css (main.py:22282)

## hq_bonus_log (2개 함수)

- _apply_hq_targets (main.py:73)
- init_db (main.py:2465)

## html (54개 함수)

- _cash_book_rows_html (main.py:34634)
- _cl_notify_panel (main.py:37134)
- _closing_box (main.py:33197)
- _closing_branch_compare_html (main.py:33144)
- _closing_cash_html (main.py:32514)
- _closing_compare_table_html (main.py:32949)
- _closing_guide_bar (main.py:32766)
- _closing_receipt_form_html (main.py:33982)
- _closing_stat_chip (main.py:31960)
- _closing_status_card (main.py:31950)
- _closing_verify_compare_html (main.py:33065)
- _closing_verify_example_html (main.py:36552)
- _device_profile_form_fields (main.py:5441)
- _device_verify_html (main.py:5644)
- _my_security_page (main.py:5706)
- _po_verify_export_form_html (main.py:40445)
- _po_verify_page_html (main.py:40407)
- _po_verify_render_section (main.py:40373)
- _purchase_record_status_badge (main.py:701)
- _security_page_html (main.py:22471)
- adjust_get (main.py:13713)
- closing_cash_book_page (main.py:34679)
- closing_changes_page (main.py:33699)
- closing_guide_view (main.py:35711)
- closing_page (main.py:33213)
- closing_payments_page (main.py:36262)
- closing_receipt_view (main.py:36159)
- closing_verify_page (main.py:36574)
- closing_verify_preview (main.py:36629)
- dashboard (main.py:11625)
- inquiry_page (main.py:35836)
- inventory_page (main.py:11935)
- master_cron_manage_page (main.py:42178)
- master_data_page (main.py:23785)
- master_inquiries_page (main.py:36013)
- master_login_history_page (main.py:18677)
- master_stocktake_result_page (main.py:29596)
- master_survey_responses_page (main.py:17875)
- master_vendor_eval_page (main.py:14927)
- master_webhook_send_log_page (main.py:18569)

## id (3개 함수)

- _stmt_detail_html (main.py:43395)
- master_db_admin_page (main.py:23547)
- purchase_tracking_status_page (main.py:27663)

## if (7개 함수)

- _capture_stock_reflect_record (main.py:37315)
- _ensure_closing_change_records (main.py:33667)
- cron_cleanup_old_data (main.py:820)
- ensure_rollup_tables (rollup_actuals.py:18)
- init_auth_db (auth/login.py:53)
- init_db (main.py:2465)
- init_device_auth_db (auth/device.py:54)

## in (3개 함수)

- _db_admin_build_metric_jobs (main.py:23125)
- _db_admin_collect_overview (main.py:23203)
- cron_cleanup_old_data (main.py:820)

## information_schema (1개 함수)

- _db_admin_collect_overview (main.py:23203)

## input (2개 함수)

- _closing_cash_html (main.py:32514)
- purchase_order_product_settings_page (main.py:25703)

## inquiries (5개 함수)

- inquiry_page (main.py:35836)
- inquiry_photo (main.py:36124)
- inquiry_submit (main.py:35919)
- master_inquiries_page (main.py:36013)
- master_inquiries_read (main.py:36098)

## inquiry_photos (3개 함수)

- inquiry_photo (main.py:36124)
- inquiry_submit (main.py:35919)
- master_inquiries_page (main.py:36013)

## inventory (23개 함수)

- _adjust_quantity_with_conn (main.py:12678)
- _capture_stock_snapshot_on_input (main.py:31379)
- _cleanup_orphan_inventory (main.py:28269)
- _daily_stocktake_items (main.py:7513)
- _dst_base_version (main.py:7491)
- _fetch_and_process_s3_csv (main.py:28672)
- _process_raw_upload (main.py:39196)
- _process_raw_upload_master (main.py:39017)
- _safety_stock_dormant_sweep (main.py:24437)
- _stock_closing_live_items (main.py:5969)
- _take_stock_snapshot (main.py:31423)
- api_qty (main.py:14043)
- cron_check_qr_raw_mismatch (main.py:19771)
- dashboard (main.py:11625)
- inventory_delete_selected (main.py:12101)
- inventory_page (main.py:11935)
- master_data_add (main.py:23956)
- master_data_upload (main.py:24004)
- master_stocktake_detail_page (main.py:29332)
- master_test_qr_raw_mismatch (main.py:20437)
- qr_init_upload (main.py:39712)
- qr_init_upload_ajax (main.py:39644)
- voice_aliases_page (main.py:10066)

## inventory_orphan_cleanup_log (2개 함수)

- _cleanup_orphan_inventory (main.py:28269)
- _log_row (main.py:28353)

## io (5개 함수)

- master_stocktake_result_export (main.py:29840)
- master_survey_target_list_upload (main.py:18191)
- purchase_order_product_master_upload (main.py:27458)
- safety_stock_compare_export (main.py:41323)
- safety_stock_upload (main.py:41790)

## items (22개 함수)

- _adjust_quantity_with_conn (main.py:12678)
- _demo_purchase_rows (main.py:537)
- _do_scan_and_log (main.py:13347)
- _fetch_and_process_s3_csv (main.py:28672)
- _process_raw_upload (main.py:39196)
- _process_raw_upload_master (main.py:39017)
- _scan_get_core (main.py:12903)
- adjust_get (main.py:13713)
- adjust_post (main.py:13964)
- generate_qr_image (main.py:12379)
- is_item_consumable (main.py:181)
- master_data_add (main.py:23956)
- master_data_delete_all (main.py:24091)
- master_data_delete_selected (main.py:24070)
- master_data_page (main.py:23785)
- master_data_upload (main.py:24004)
- master_page (main.py:22701)
- master_qr_generate_bulk (main.py:40635)
- qr_download (main.py:12333)
- qr_page (main.py:12402)
- scan_dup (main.py:13010)
- scan_post (main.py:13667)

## l (1개 함수)

- _sync_item_names_by_code (main.py:28218)

## login_history (2개 함수)

- create_session (auth/login.py:342)
- master_login_history_page (main.py:18677)

## login_security (1개 함수)

- authenticate (auth/login.py:282)

## menu_permission (3개 함수)

- get_menu_permissions (auth/login.py:467)
- has_menu_permission (auth/login.py:454)
- set_menu_permission (auth/login.py:478)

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

- master_notice_create (main.py:1409)
- master_notice_delete (main.py:1650)
- master_notice_detail (main.py:1433)
- master_notice_list (main.py:1210)
- master_notice_update (main.py:1625)
- notice_detail_page (main.py:1079)
- notice_list_page (main.py:1032)
- notice_popup_check (main.py:1153)

## notice_popup_dismiss (3개 함수)

- master_notice_delete (main.py:1650)
- notice_popup_check (main.py:1153)
- notice_popup_dismiss (main.py:1181)

## notice_read_log (6개 함수)

- master_notice_delete (main.py:1650)
- master_notice_detail (main.py:1433)
- master_notice_list (main.py:1210)
- notice_detail_page (main.py:1079)
- notice_list_page (main.py:1032)
- notice_mark_read (main.py:1132)

## notification_events (1개 함수)

- send_push_notification (main.py:973)

## on (1개 함수)

- init_db (main.py:2465)

## openpyxl (10개 함수)

- _build_po_verify_excel (main.py:40463)
- _build_purchase_order_excel (main.py:39943)
- _parse_sales_xlsx (main.py:30521)
- master_daily_stocktake_export (main.py:10480)
- master_stocktake_result_export (main.py:29840)
- master_survey_responses_export (main.py:18401)
- master_vendor_eval_export (main.py:15177)
- purchase_tracking_status_export (main.py:27996)
- safety_stock_compare_export (main.py:41323)
- statement_check_export (main.py:44460)

## order_cycle_vendor_rule (4개 함수)

- _compute_purchase_order_candidates (main.py:24538)
- purchase_order_product_settings_page (main.py:25703)
- purchase_order_vendor_rule_delete (main.py:27442)
- purchase_order_vendor_rule_save (main.py:27393)

## order_policy (1개 함수)

- _parse_order_cycle (main.py:26986)

## page_presence (2개 함수)

- api_presence_heartbeat (main.py:10227)
- api_presence_list (main.py:10272)

## payment_day_snapshots (9개 함수)

- _closing_load_all (main.py:31993)
- _payment_available_branch_names (main.py:31880)
- _payment_available_dates (main.py:31873)
- _payment_insert_snapshot (main.py:31688)
- _payment_refresh_start_snapshot (main.py:31728)
- _payment_rows_for_date (main.py:31834)
- _payment_snapshot_row (main.py:31705)
- _security_page_html (main.py:22471)
- cron_backfill_payment_snapshots (main.py:918)

## payment_records (23개 함수)

- _cash_book_collect (main.py:34498)
- _cl_notify_panel (main.py:37134)
- _cl_notify_targets (main.py:37000)
- _closing_cash_carry (main.py:32395)
- _closing_guess_guardians (main.py:32278)
- _closing_load_all (main.py:31993)
- _closing_mslot_groups (main.py:33043)
- _closing_payment_fingerprint (main.py:32101)
- _closing_resolve_branch (main.py:31973)
- _closing_verify_current (main.py:36465)
- _payment_available_branch_names (main.py:31880)
- _payment_available_dates (main.py:31873)
- _payment_backfill_snapshots (main.py:31887)
- _payment_capture_start_snapshot (main.py:31780)
- _payment_cleanup_old_records (main.py:31008)
- _payment_create_final_snapshots (main.py:31795)
- _payment_live_rows (main.py:31646)
- _payment_rows_for_date (main.py:31834)
- _save_payment_rows (main.py:30806)
- closing_changes_page (main.py:33699)
- closing_page (main.py:33213)
- cron_backfill_payment_snapshots (main.py:918)
- master_cron_manage_page (main.py:42178)

## payment_slot_state (1개 함수)

- _save_payment_rows (main.py:30806)

## payment_sync_log (9개 함수)

- _payment_cleanup_old_records (main.py:31008)
- _payment_live_local_health (main.py:30956)
- _payment_log_insert (main.py:30936)
- _payment_prev_success (main.py:30872)
- closing_page (main.py:33213)
- closing_verify_page (main.py:36574)
- cron_check_external_data_freshness (main.py:38377)
- cron_fallback_status (main.py:38440)
- master_cron_manage_page (main.py:42178)

## permission_template (2개 함수)

- get_permission_templates (auth/login.py:489)
- save_permission_template (auth/login.py:510)

## permission_template_item (2개 함수)

- get_template_items (auth/login.py:499)
- save_permission_template (auth/login.py:510)

## pg_stat_user_tables (1개 함수)

- _db_admin_collect_overview (main.py:23203)

## pil (4개 함수)

- _compress_image_for_teams_upload (main.py:21485)
- _generate_app_icon (main.py:22219)
- closing_upload (main.py:35541)
- generate_qr_bytes (main.py:12240)

## product_lead_time (1개 함수)

- _process_lead_time_upload (main.py:37774)

## product_master (31개 함수)

- _cleanup_orphan_inventory (main.py:28269)
- _compute_purchase_order_candidates (main.py:24538)
- _compute_purchase_tracking_snapshot (main.py:37667)
- _compute_safety_recommendations (main.py:40723)
- _daily_stocktake_pm_map (main.py:7438)
- _demo_purchase_rows (main.py:537)
- _eod_alert_candidates (main.py:19931)
- _fetch_and_process_purchase_records_csv (main.py:37871)
- _item_cost_map (rollup_actuals.py:109)
- _po_get_unregistered_products (main.py:26825)
- _po_load_product_info (main.py:39924)
- _po_resolve_item_code (main.py:27558)
- _po_verify_build_context (main.py:40256)
- _process_product_master_csv_text (main.py:38637)
- _process_purchase_records_upload (main.py:37568)
- _set_manual_safety_override (main.py:27002)
- _set_min_safety_qty (main.py:26959)
- _set_order_cycle (main.py:27025)
- _stmt_products (main.py:43121)
- init_db (main.py:2465)
- is_item_consumable (main.py:181)
- purchase_order_product_master_bulk_apply (main.py:27284)
- purchase_order_product_master_bulk_save (main.py:27188)
- purchase_order_product_master_hide (main.py:27346)
- purchase_order_product_master_register_new (main.py:26892)
- purchase_order_product_master_save (main.py:27086)
- purchase_order_product_master_unhide_item (main.py:27369)
- purchase_order_product_master_upload (main.py:27458)
- purchase_order_product_settings_page (main.py:25703)
- purchase_order_settings_guide (main.py:26486)
- purchase_tracking_page (main.py:24103)

## product_voice_alias (2개 함수)

- _voice_alias_map (main.py:9639)
- voice_aliases_save (main.py:10111)

## psycopg2 (1개 함수)

- _capture_safety_stock_snapshot (main.py:24984)

## pull_requests (4개 함수)

- _create_pull_request (main.py:38157)
- cron_pull_request_complete (main.py:38241)
- cron_pull_request_pending (main.py:38210)
- master_pull_request_status (main.py:42598)

## purchase_approvals (2개 함수)

- cron_upload_purchase_approvals (main.py:38268)
- master_purchase_approvals_data (main.py:42623)

## purchase_order_monthly_exception (5개 함수)

- _compute_purchase_order_candidates (main.py:24538)
- purchase_order_monthly_exception_list (main.py:27569)
- purchase_order_monthly_exception_save (main.py:27589)
- purchase_order_product_settings_page (main.py:25703)
- purchase_order_settings_guide (main.py:26486)

## purchase_records (17개 함수)

- _compute_purchase_order_candidates (main.py:24538)
- _compute_purchase_tracking_snapshot (main.py:37667)
- _daily_stocktake_pm_map (main.py:7438)
- _eod_alert_candidates (main.py:19931)
- _fetch_and_process_purchase_records_csv (main.py:37871)
- _po_get_unregistered_products (main.py:26825)
- _process_purchase_records_upload (main.py:37568)
- _safety_stock_dormant_sweep (main.py:24437)
- _stmt_fetch_orders (main.py:43210)
- fetch_new_purchase_records_since (main.py:676)
- fetch_purchase_records (main.py:621)
- init_db (main.py:2465)
- master_cron_manage_page (main.py:42178)
- purchase_tracking_page (main.py:24103)
- purchase_tracking_status_export (main.py:27996)
- purchase_tracking_status_page (main.py:27663)
- recompute_month (rollup_actuals.py:134)

## purchase_tracking_snapshot (4개 함수)

- _compute_purchase_tracking_snapshot (main.py:37667)
- purchase_tracking_history_page (main.py:28109)
- purchase_tracking_status_export (main.py:27996)
- purchase_tracking_status_page (main.py:27663)

## push_notification_settings (4개 함수)

- push_get_settings (main.py:2259)
- push_subscribe (main.py:2204)
- push_update_settings (main.py:2281)
- send_push_notification (main.py:973)

## push_subscriptions (4개 함수)

- push_get_settings (main.py:2259)
- push_subscribe (main.py:2204)
- push_update_settings (main.py:2281)
- send_push_notification (main.py:973)

## pypdf (1개 함수)

- _stmt_parse_pdf (main.py:43043)

## pywebpush (1개 함수)

- send_push_notification (main.py:973)

## qna_answer (7개 함수)

- master_qna_answer (main.py:2176)
- master_qna_delete (main.py:2163)
- master_qna_detail (main.py:2076)
- qna_delete (main.py:2012)
- qna_detail_page (main.py:1829)
- qna_edit_form (main.py:1908)
- qna_edit_submit (main.py:1979)

## qna_post (10개 함수)

- master_qna_answer (main.py:2176)
- master_qna_delete (main.py:2163)
- master_qna_detail (main.py:2076)
- master_qna_list (main.py:2037)
- qna_delete (main.py:2012)
- qna_detail_page (main.py:1829)
- qna_edit_form (main.py:1908)
- qna_edit_submit (main.py:1979)
- qna_list_page (main.py:1668)
- qna_write_submit (main.py:1775)

## qr_init_log (2개 함수)

- qr_init_upload (main.py:39712)
- qr_init_upload_ajax (main.py:39644)

## raw_inventory (22개 함수)

- _capture_stock_snapshot_on_input (main.py:31379)
- _cleanup_orphan_inventory (main.py:28269)
- _eod_alert_candidates (main.py:19931)
- _fetch_and_process_s3_csv (main.py:28672)
- _po_get_unregistered_products (main.py:26825)
- _process_raw_upload (main.py:39196)
- _process_raw_upload_master (main.py:39017)
- _raw_inventory_map_asof (main.py:25081)
- _select_stocktake_items (main.py:29081)
- _sync_item_names_by_code (main.py:28218)
- _take_stock_snapshot (main.py:31423)
- dashboard (main.py:11625)
- fetch_raw_inventory (main.py:5943)
- master_data_add (main.py:23956)
- master_data_upload (main.py:24004)
- master_page (main.py:22701)
- master_stocktake_detail_page (main.py:29332)
- purchase_tracking_status_export (main.py:27996)
- purchase_tracking_status_page (main.py:27663)
- raw_branch_page (main.py:39396)
- raw_upload_clear (main.py:39372)
- raw_upload_page (main.py:25576)

## raw_inventory_history (3개 함수)

- _fetch_and_process_s3_csv (main.py:28672)
- _raw_inventory_map_asof (main.py:25081)
- stock_closing_verify (main.py:6809)

## raw_inventory_sync_state (3개 함수)

- _fetch_and_process_s3_csv (main.py:28672)
- dashboard (main.py:11625)
- init_db (main.py:2465)

## receipt_entries (4개 함수)

- _closing_load_all (main.py:31993)
- _closing_save_receipt_groups (main.py:32818)
- closing_receipt_page (main.py:34025)
- closing_receipt_save (main.py:34073)

## receipt_entry_lines (4개 함수)

- _closing_load_all (main.py:31993)
- _closing_save_receipt_groups (main.py:32818)
- closing_receipt_page (main.py:34025)
- closing_receipt_save (main.py:34073)

## receipt_images (8개 함수)

- _receipt_ocr_backfill (main.py:35350)
- closing_image (main.py:35624)
- closing_image_delete (main.py:36215)
- closing_page (main.py:33213)
- closing_receipt_view (main.py:36159)
- closing_upload (main.py:35541)
- init_db (main.py:2465)
- receipt_ocr_image (main.py:35453)

## receipt_ocr_corrections (1개 함수)

- _closing_save_receipt_groups (main.py:32818)

## receipt_ocr_jobs (7개 함수)

- _receipt_ocr_backfill (main.py:35350)
- _receipt_ocr_enqueue (main.py:35339)
- closing_page (main.py:33213)
- closing_upload (main.py:35541)
- receipt_ocr_claim (main.py:35399)
- receipt_ocr_image (main.py:35453)
- receipt_ocr_result (main.py:35478)

## receipt_ocr_parser (1개 함수)

- _receipt_ocr_clean_payload (main.py:35369)

## receipt_ocr_results (2개 함수)

- _closing_receipt_ocr_prefill (main.py:32896)
- receipt_ocr_result (main.py:35478)

## rollup_actuals (3개 함수)

- _rollup_dirty_quietly (main.py:37454)
- _save_sales_rows (main.py:30144)
- cron_rollup_monthly_actuals (main.py:37515)

## rollup_dirty_month (2개 함수)

- mark_rollup_dirty (rollup_actuals.py:79)
- rollup_months (rollup_actuals.py:215)

## safety_stock (12개 함수)

- _compute_purchase_order_candidates (main.py:24538)
- _compute_safety_recommendations (main.py:40723)
- _eod_alert_candidates (main.py:19931)
- _po_get_unregistered_products (main.py:26825)
- _po_verify_build_context (main.py:40256)
- _safety_stock_dormant_sweep (main.py:24437)
- safety_stock_compare_apply (main.py:41176)
- safety_stock_delete (main.py:41853)
- safety_stock_delete_all (main.py:41874)
- safety_stock_page (main.py:41427)
- safety_stock_save (main.py:41753)
- safety_stock_upload (main.py:41790)

## safety_stock_change_log (1개 함수)

- safety_stock_compare_apply (main.py:41176)

## safety_stock_daily_snapshot (5개 함수)

- _capture_safety_stock_snapshot (main.py:24984)
- _safety_tracking_fetch (main.py:25154)
- _safety_tracking_summary (main.py:25229)
- init_db (main.py:2465)
- safety_stock_tracking_page (main.py:25248)

## safety_stock_dormant (1개 함수)

- _safety_stock_dormant_sweep (main.py:24437)

## sales_excluded_summary (4개 함수)

- _cleanup_sales_retention (main.py:30315)
- _known_excluded_names (main.py:30111)
- _save_sales_excluded (main.py:30121)
- _sync_sales_records (main.py:30215)

## sales_item_alias (2개 함수)

- _sales_alias_map (main.py:30055)
- init_db (main.py:2465)

## sales_records (11개 함수)

- _auto_safety_daily_stats (main.py:24495)
- _cleanup_sales_retention (main.py:30315)
- _compute_safety_recommendations (main.py:40723)
- _eod_alert_candidates (main.py:19931)
- _safety_compare_load (main.py:40829)
- _safety_stock_dormant_sweep (main.py:24437)
- _save_sales_rows (main.py:30144)
- _sc_day_flows (main.py:6108)
- _sync_sales_records (main.py:30215)
- master_cron_manage_page (main.py:42178)
- recompute_month (rollup_actuals.py:134)

## scan_log (14개 함수)

- _do_scan_and_log (main.py:13347)
- _sc_day_flows (main.py:6108)
- _scan_confirm_core (main.py:13207)
- _scan_get_core (main.py:12903)
- _scan_speed_hit (main.py:13396)
- _stock_closing_live_items (main.py:5969)
- _today_scan_out_map (main.py:51)
- dashboard (main.py:11625)
- master_sc_estimate_test (main.py:7096)
- scan_done (main.py:13419)
- scan_log_delete (main.py:22091)
- scan_log_delete_all (main.py:22119)
- scan_log_page (main.py:14065)
- scan_post (main.py:13667)

## scan_pending_confirm (4개 함수)

- _scan_confirm_core (main.py:13207)
- _scan_get_core (main.py:12903)
- init_db (main.py:2465)
- scan_dup (main.py:13010)

## scan_probe_log (1개 함수)

- scan_probe (main.py:13628)

## scan_view_log (2개 함수)

- _scan_log_view (main.py:12782)
- scan_done (main.py:13419)

## sessions (9개 함수)

- _view_as_readonly_guard (main.py:237)
- create_session (auth/login.py:342)
- delete_session (auth/login.py:425)
- get_session (auth/login.py:359)
- init_auth_db (auth/login.py:53)
- master_view_as (main.py:22658)
- master_view_as_exit (main.py:22683)
- my_security_enroll (main.py:5763)
- revoke_device (auth/device.py:279)

## set (34개 함수)

- _apply_hq_targets (main.py:73)
- _capture_safety_stock_snapshot (main.py:24984)
- _compute_purchase_tracking_snapshot (main.py:37667)
- _dst_write_counts (main.py:9552)
- _fetch_and_process_purchase_records_csv (main.py:37871)
- _fetch_and_process_s3_csv (main.py:28672)
- _freshness_should_alert (main.py:38359)
- _payment_upsert_cash_movement (main.py:31674)
- _process_lead_time_upload (main.py:37774)
- _process_product_master_csv_text (main.py:38637)
- _process_purchase_records_upload (main.py:37568)
- _process_raw_upload (main.py:39196)
- _process_raw_upload_master (main.py:39017)
- _process_vendor_master_csv_text (main.py:38883)
- _sales_rolling_set_status (main.py:30356)
- api_daily_stocktake_draft_post (main.py:9986)
- api_presence_heartbeat (main.py:10227)
- closing_cash_save (main.py:34367)
- cron_upload_purchase_approvals (main.py:38268)
- mark_rollup_dirty (rollup_actuals.py:79)
- master_data_add (main.py:23956)
- master_data_upload (main.py:24004)
- master_survey_target_list_upload (main.py:18191)
- notice_popup_dismiss (main.py:1181)
- purchase_order_product_master_save (main.py:27086)
- purchase_order_product_master_upload (main.py:27458)
- qr_init_upload (main.py:39712)
- qr_init_upload_ajax (main.py:39644)
- receipt_ocr_result (main.py:35478)
- safety_stock_compare_apply (main.py:41176)
- safety_stock_save (main.py:41753)
- safety_stock_upload (main.py:41790)
- statement_check_alias_save (main.py:44611)
- upsert_suffix (db.py:81)

## sqlite_master (1개 함수)

- init_db (main.py:2465)

## starlette (1개 함수)

- _ui_v2_html_inject (main.py:338)

## statement_item_map (8개 함수)

- _stmt_alias_rows (main.py:43148)
- _stmt_import_file (main.py:44221)
- statement_check_alias_delete (main.py:44641)
- statement_check_alias_save (main.py:44611)
- statement_check_alias_update (main.py:44177)
- statement_check_aliases_page (main.py:44034)
- statement_check_export (main.py:44460)
- statement_check_save (main.py:44512)

## statement_rows (7개 함수)

- _stmt_compare (main.py:43267)
- _stmt_import_file (main.py:44221)
- statement_check_delete (main.py:44659)
- statement_check_export (main.py:44460)
- statement_check_month_page (main.py:43869)
- statement_check_page (main.py:43848)
- statement_check_save (main.py:44512)

## statement_uploads (8개 함수)

- _stmt_compare (main.py:43267)
- _stmt_detail_html (main.py:43395)
- _stmt_import_file (main.py:44221)
- statement_check_delete (main.py:44659)
- statement_check_export (main.py:44460)
- statement_check_month_page (main.py:43869)
- statement_check_page (main.py:43848)
- statement_check_save (main.py:44512)

## stock_closing_lines (6개 함수)

- _capture_stock_reflect_record (main.py:37315)
- init_db (main.py:2465)
- master_sc_estimate_test (main.py:7096)
- stock_closing_page (main.py:6298)
- stock_closing_save (main.py:7260)
- stock_closing_verify (main.py:6809)

## stock_closing_saves (11개 함수)

- _sc_mismatch_branches (main.py:11216)
- _sc_missing_branches (main.py:11176)
- _take_stock_snapshot (main.py:31423)
- cron_closing_changes_capture (main.py:37354)
- init_db (main.py:2465)
- master_sc_estimate_test (main.py:7096)
- stock_closing_page (main.py:6298)
- stock_closing_request (main.py:11104)
- stock_closing_save (main.py:7260)
- stock_closing_status_page (main.py:11499)
- stock_closing_verify (main.py:6809)

## stock_daily_snapshot (4개 함수)

- _capture_stock_snapshot_on_input (main.py:31379)
- _stock_closing_live_items (main.py:5969)
- _take_stock_snapshot (main.py:31423)
- stock_closing_save (main.py:7260)

## stock_reflect_records (1개 함수)

- _capture_stock_reflect_record (main.py:37315)

## stocktake_excluded_items (1개 함수)

- _select_stocktake_items (main.py:29081)

## stocktake_record (8개 함수)

- master_stocktake_detail_page (main.py:29332)
- master_stocktake_page (main.py:29223)
- master_stocktake_result_delete (main.py:29819)
- master_stocktake_result_export (main.py:29840)
- master_stocktake_result_page (main.py:29596)
- master_stocktake_result_resubmit (main.py:29781)
- master_stocktake_result_update (main.py:29753)
- master_stocktake_save (main.py:29548)

## stocktake_selection (4개 함수)

- _select_stocktake_items (main.py:29081)
- master_stocktake_detail_page (main.py:29332)
- master_stocktake_page (main.py:29223)
- master_stocktake_result_page (main.py:29596)

## style (15개 함수)

- _my_security_page (main.py:5706)
- _security_page_html (main.py:22471)
- _stmt_detail_html (main.py:43395)
- _stmt_list_html (main.py:43734)
- daily_stocktake_guide (main.py:9224)
- daily_stocktake_page (main.py:7594)
- master_cron_manage_page (main.py:42178)
- master_custom_channel_page (main.py:19200)
- master_qna_list (main.py:2037)
- master_stocktake_result_page (main.py:29596)
- purchase_order_new_product_guide (main.py:26376)
- purchase_order_product_settings_page (main.py:25703)
- qna_list_page (main.py:1668)
- statement_check_aliases_page (main.py:44034)
- statement_check_month_page (main.py:43869)

## survey (17개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19692)
- master_survey_answer_key_link (main.py:16824)
- master_survey_create (main.py:16951)
- master_survey_delete (main.py:17033)
- master_survey_duplicate (main.py:17044)
- master_survey_list_page (main.py:16513)
- master_survey_qr (main.py:16847)
- master_survey_questions_page (main.py:17125)
- master_survey_responses_export (main.py:18401)
- master_survey_responses_page (main.py:17875)
- master_survey_toggle (main.py:16988)
- master_survey_update_info (main.py:17001)
- survey_answer_key_page (main.py:16875)
- survey_edit_page (main.py:16237)
- survey_list_page (main.py:15493)
- survey_submit (main.py:16053)
- survey_write_page (main.py:15606)

## survey_answer (7개 함수)

- master_survey_question_delete (main.py:17853)
- master_survey_questions_page (main.py:17125)
- master_survey_responses_export (main.py:18401)
- master_survey_responses_page (main.py:17875)
- survey_edit_page (main.py:16237)
- survey_edit_submit (main.py:16455)
- survey_submit (main.py:16053)

## survey_question (14개 함수)

- master_survey_duplicate (main.py:17044)
- master_survey_list_page (main.py:16513)
- master_survey_question_delete (main.py:17853)
- master_survey_question_reorder (main.py:17748)
- master_survey_question_save (main.py:17672)
- master_survey_question_toggle (main.py:17839)
- master_survey_questions_page (main.py:17125)
- master_survey_responses_export (main.py:18401)
- master_survey_responses_page (main.py:17875)
- survey_answer_key_page (main.py:16875)
- survey_edit_page (main.py:16237)
- survey_edit_submit (main.py:16455)
- survey_submit (main.py:16053)
- survey_write_page (main.py:15606)

## survey_question_option (9개 함수)

- master_survey_duplicate (main.py:17044)
- master_survey_question_save (main.py:17672)
- master_survey_questions_page (main.py:17125)
- master_survey_responses_export (main.py:18401)
- master_survey_responses_page (main.py:17875)
- survey_answer_key_page (main.py:16875)
- survey_edit_page (main.py:16237)
- survey_submit (main.py:16053)
- survey_write_page (main.py:15606)

## survey_response (10개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19692)
- master_survey_list_page (main.py:16513)
- master_survey_responses_delete (main.py:18382)
- master_survey_responses_export (main.py:18401)
- master_survey_responses_page (main.py:17875)
- master_survey_responses_request_resubmit (main.py:18171)
- survey_edit_page (main.py:16237)
- survey_edit_submit (main.py:16455)
- survey_list_page (main.py:15493)
- survey_submit (main.py:16053)

## survey_score_legend (4개 함수)

- master_survey_create (main.py:16951)
- master_survey_duplicate (main.py:17044)
- survey_edit_page (main.py:16237)
- survey_write_page (main.py:15606)

## survey_section (8개 함수)

- master_survey_duplicate (main.py:17044)
- master_survey_question_reorder (main.py:17748)
- master_survey_questions_page (main.py:17125)
- master_survey_section_delete (main.py:17826)
- master_survey_section_save (main.py:17794)
- survey_answer_key_page (main.py:16875)
- survey_edit_page (main.py:16237)
- survey_write_page (main.py:15606)

## survey_target_list (5개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19692)
- master_survey_responses_export (main.py:18401)
- master_survey_responses_page (main.py:17875)
- master_survey_target_list_clear (main.py:18371)
- master_survey_target_list_upload (main.py:18191)

## system_settings (48개 함수)

- _apply_hq_targets (main.py:73)
- _cl_branch_on_set (main.py:36983)
- _cl_setting_on (main.py:36962)
- _cl_setting_set (main.py:36969)
- _compute_purchase_order_candidates (main.py:24538)
- _cron_failure_notifications_enabled (main.py:41934)
- _cron_job_enabled (main.py:42074)
- _cron_source_custom (main.py:42102)
- _freshness_should_alert (main.py:38359)
- _ns_teams_enabled (main.py:20683)
- _pagedesc_fetch (main.py:4197)
- _process_product_master_csv_text (main.py:38637)
- _process_vendor_master_csv_text (main.py:38883)
- _sales_rolling_set_status (main.py:30356)
- _sc_branch_on_set (main.py:10862)
- _sc_setting_on (main.py:10773)
- _sc_setting_text (main.py:10790)
- _scan_probe_enabled (main.py:13613)
- _select_stocktake_items (main.py:29081)
- _stocktake_send_announce (main.py:29030)
- api_page_desc (main.py:10191)
- closing_notify_toggle_branch_all (main.py:37249)
- column_defaults_save (main.py:4102)
- cron_check_new_purchase (main.py:19833)
- cron_check_qr_raw_mismatch (main.py:19771)
- cron_closing_reminder (main.py:37401)
- cron_fallback_status (main.py:38440)
- cron_send_eod_alert (main.py:20253)
- cron_send_unsubmitted_reminder (main.py:19619)
- cron_stock_closing_reminder (main.py:11435)
- master_cron_manage_page (main.py:42178)
- master_cron_manage_source_url (main.py:42687)
- master_cron_manage_toggle (main.py:42652)
- master_notification_settings_page (main.py:20612)
- master_teams_webhook_page (main.py:20798)
- master_test_eod_alert (main.py:20061)
- master_toggle_eod_alert (main.py:20138)
- master_toggle_eod_alert_test (main.py:20166)
- master_toggle_purchase_new_teams (main.py:20585)
- master_toggle_qr_raw_mismatch_teams (main.py:20558)

## tbody (1개 함수)

- _stmt_detail_html (main.py:43395)

## td (2개 함수)

- _closing_cash_html (main.py:32514)
- notice_list_page (main.py:1032)

## teams_custom_channel (5개 함수)

- cron_send_scheduled_messages (main.py:19573)
- master_custom_channel_add (main.py:19444)
- master_custom_channel_broadcast (main.py:19480)
- master_custom_channel_delete (main.py:19464)
- master_custom_channel_page (main.py:19200)

## teams_draft_message (4개 함수)

- master_draft_delete (main.py:21760)
- master_draft_list (main.py:21718)
- master_draft_save (main.py:21732)
- master_teams_webhook_page (main.py:20798)

## teams_scheduled_message (11개 함수)

- cron_send_scheduled_messages (main.py:19573)
- master_branch_schedule_add (main.py:21630)
- master_branch_schedule_delete (main.py:21705)
- master_branch_schedule_edit (main.py:21680)
- master_branch_schedule_list (main.py:21655)
- master_branch_schedule_toggle (main.py:21668)
- master_custom_channel_page (main.py:19200)
- master_schedule_add (main.py:19510)
- master_schedule_delete (main.py:19559)
- master_schedule_toggle (main.py:19544)
- master_teams_webhook_page (main.py:20798)

## teams_send_log (3개 함수)

- master_webhook_send_log_page (main.py:18569)
- send_teams_notification (main.py:5871)
- send_teams_notification_to_url (main.py:5826)

## teams_webhook (3개 함수)

- master_teams_webhook_page (main.py:20798)
- master_teams_webhook_save (main.py:21450)
- send_teams_notification (main.py:5871)

## trusted_devices (11개 함수)

- _my_security_page (main.py:5706)
- _retire_same_named_active_devices (main.py:5467)
- active_device_count (auth/device.py:239)
- create_trusted_device (auth/device.py:186)
- device_counts_by_login (auth/device.py:249)
- get_device_by_token (auth/device.py:210)
- get_session (auth/login.py:359)
- list_devices (auth/device.py:270)
- my_security_revoke (main.py:5792)
- revoke_device (auth/device.py:279)
- touch_device (auth/device.py:227)

## urllib (23개 함수)

- _build_scan_url (main.py:12227)
- _closing_back_url (main.py:31940)
- _closing_branch_compare_html (main.py:33144)
- _origin_host (main.py:288)
- _sc_adjust_cell (main.py:6268)
- api_popose_po_export (main.py:10616)
- closing_cash_book_xlsx (main.py:34801)
- closing_changes_page (main.py:33699)
- closing_guide_file (main.py:35793)
- closing_image_delete (main.py:36215)
- closing_page (main.py:33213)
- master_daily_stocktake_export (main.py:10480)
- master_qr_generate_bulk (main.py:40635)
- master_survey_responses_export (main.py:18401)
- master_vendor_eval_export (main.py:15177)
- purchase_order_preview_export (main.py:40032)
- purchase_order_verify_export (main.py:40605)
- purchase_tracking_status_export (main.py:27996)
- safety_stock_compare_export (main.py:41323)
- safety_stock_compare_page (main.py:40980)
- safety_stock_tracking_export (main.py:25398)
- statement_check_export (main.py:44460)
- stock_closing_status_page (main.py:11499)

## vendor_evaluation_answer (8개 함수)

- eval_criteria_delete (main.py:21981)
- eval_criteria_option_delete (main.py:22044)
- master_vendor_eval_export (main.py:15177)
- master_vendor_eval_page (main.py:14927)
- vendor_eval_edit_page (main.py:14620)
- vendor_eval_edit_submit (main.py:14766)
- vendor_eval_history (main.py:14545)
- vendor_eval_submit (main.py:14474)

## vendor_evaluation_v2 (14개 함수)

- _vendor_eval_completed_target_count (main.py:417)
- master_vendor_eval_delete (main.py:15134)
- master_vendor_eval_delete_all (main.py:15152)
- master_vendor_eval_export (main.py:15177)
- master_vendor_eval_page (main.py:14927)
- master_vendor_eval_request_resubmit (main.py:15117)
- master_vendor_eval_summary (main.py:15241)
- vendor_eval_edit_page (main.py:14620)
- vendor_eval_edit_submit (main.py:14766)
- vendor_eval_history (main.py:14545)
- vendor_eval_page (main.py:14238)
- vendor_eval_reeval_next (main.py:14830)
- vendor_eval_reeval_start (main.py:14601)
- vendor_eval_submit (main.py:14474)

## vendor_master (8개 함수)

- _demo_purchase_rows (main.py:537)
- _process_vendor_master_csv_text (main.py:38883)
- _vendor_eval_target_vendor_count (main.py:410)
- init_db (main.py:2465)
- master_page (main.py:22701)
- vendor_master_add (main.py:15452)
- vendor_master_delete (main.py:15476)
- vendor_master_page (main.py:15356)
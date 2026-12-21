# 테이블별 사용 함수


## accounts (19개 함수)

- _create_device_auto_session (main.py:5346)
- _device_branch_choices (main.py:5237)
- _security_page_html (main.py:22035)
- add_branch (auth/login.py:170)
- authenticate (auth/login.py:282)
- auto_login (main.py:5669)
- delete_branch (auth/login.py:241)
- get_branches (auth/login.py:148)
- get_session (auth/login.py:359)
- init_auth_db (auth/login.py:53)
- master_notice_list (main.py:1209)
- master_security_issue_code (main.py:22199)
- master_stocktake_detail_page (main.py:28645)
- master_stocktake_page (main.py:28536)
- master_stocktake_result_page (main.py:28909)
- master_stocktake_result_resubmit (main.py:29094)
- master_stocktake_save (main.py:28861)
- master_view_as (main.py:22222)
- update_branch_account (auth/login.py:197)

## adjustment_log (5개 함수)

- _apply_hq_targets (main.py:73)
- adjust_delete_all_logs (main.py:13592)
- adjust_delete_logs (main.py:13565)
- adjust_get (main.py:13277)
- adjust_post (main.py:13528)

## auto_login_tokens (2개 함수)

- create_auto_login_token (auth/login.py:422)
- get_auto_login_info (auth/login.py:438)

## calendar (3개 함수)

- _cash_book_collect (main.py:33746)
- closing_cash_book_page (main.py:33927)
- closing_cash_book_xlsx (main.py:34049)

## cand (1개 함수)

- _po_get_unregistered_products (main.py:26369)

## cash_daily_movements (2개 함수)

- _closing_cash_carry (main.py:31643)
- _payment_upsert_cash_movement (main.py:30922)

## class (10개 함수)

- _closing_cash_html (main.py:31762)
- _po_verify_render_section (main.py:39575)
- closing_cash_book_page (main.py:33927)
- master_notice_detail (main.py:1432)
- master_notice_list (main.py:1209)
- notice_list_page (main.py:1031)
- purchase_order_product_settings_page (main.py:25249)
- safety_stock_compare_page (main.py:40182)
- safety_stock_page (main.py:40629)
- safety_stock_tracking_page (main.py:24794)

## closing_cash (5개 함수)

- _cash_book_collect (main.py:33746)
- _closing_cash_carry (main.py:31643)
- _closing_cash_load (main.py:31622)
- closing_cash_save (main.py:33615)
- closing_page (main.py:32461)

## closing_cash_lines (5개 함수)

- _cash_book_collect (main.py:33746)
- _closing_cash_carry (main.py:31643)
- _closing_cash_load (main.py:31622)
- closing_cash_save (main.py:33615)
- closing_page (main.py:32461)

## closing_change_records (1개 함수)

- _capture_closing_change_record (main.py:32924)

## closing_guide_files (4개 함수)

- _closing_guide_bar (main.py:32014)
- closing_guide_file (main.py:35041)
- closing_guide_upload (main.py:34905)
- closing_guide_view (main.py:34959)

## closing_issues (1개 함수)

- closing_save (main.py:34148)

## closing_memos (2개 함수)

- _closing_get_memos (main.py:31588)
- _closing_save_memo (main.py:31595)

## closing_row_orders (2개 함수)

- _closing_row_order (main.py:31312)
- closing_row_order_save (main.py:33460)

## closing_saves (8개 함수)

- _cl_notify_targets (main.py:36248)
- _closing_get_save (main.py:31579)
- _closing_verify_current (main.py:35713)
- _security_page_html (main.py:22035)
- closing_changes_page (main.py:32947)
- closing_page (main.py:32461)
- closing_save (main.py:34148)
- cron_closing_changes_capture (main.py:36602)

## collections (2개 함수)

- _capture_safety_stock_snapshot (main.py:24530)
- _closing_verify_day_diff (main.py:35747)

## cron_failure_log (3개 함수)

- _cron_last_failure (main.py:41358)
- cron_failure_log_page (main.py:41186)
- report_cron_failure (main.py:41148)

## daily_stocktake_drafts (2개 함수)

- api_daily_stocktake_draft_get (main.py:9595)
- api_daily_stocktake_draft_post (main.py:9635)

## daily_stocktake_lines (6개 함수)

- _dst_missing_items (main.py:9317)
- _dst_write_counts (main.py:9237)
- daily_stocktake_delete (main.py:9715)
- daily_stocktake_page (main.py:7458)
- init_db (main.py:2464)
- master_daily_stocktake_export (main.py:10044)

## daily_stocktake_saves (10개 함수)

- _dst_get_or_create_save (main.py:9212)
- _dst_write_counts (main.py:9237)
- api_daily_stocktake_status (main.py:9543)
- daily_stocktake_close (main.py:9417)
- daily_stocktake_delete (main.py:9715)
- daily_stocktake_page (main.py:7458)
- daily_stocktake_reopen (main.py:9494)
- init_db (main.py:2464)
- master_daily_stocktake_export (main.py:10044)
- master_daily_stocktake_page (main.py:9863)

## data (17개 함수)

- _closing_branch_compare_html (main.py:32392)
- _closing_receipt_form_html (main.py:33230)
- _closing_verify_compare_html (main.py:32313)
- closing_changes_page (main.py:32947)
- closing_page (main.py:32461)
- closing_payments_page (main.py:35510)
- closing_verify_page (main.py:35822)
- closing_verify_preview (main.py:35877)
- daily_stocktake_page (main.py:7458)
- daily_stocktake_test (main.py:8991)
- master_daily_stocktake_page (main.py:9863)
- purchase_order_preview_page (main.py:24985)
- purchase_order_settings_guide (main.py:26032)
- stock_closing_page (main.py:6162)
- stock_closing_status_page (main.py:11063)
- stock_closing_verify (main.py:6673)
- stock_closing_verify_sample (main.py:6894)

## datetime (94개 함수)

- _auto_safety_daily_stats (main.py:24056)
- _backfill_safety_stock_snapshots (main.py:24669)
- _capture_closing_change_record (main.py:32924)
- _capture_stock_reflect_record (main.py:36563)
- _capture_stock_snapshot_on_input (main.py:30627)
- _cash_book_collect (main.py:33746)
- _cleanup_orphan_inventory (main.py:27813)
- _cleanup_sales_retention (main.py:29588)
- _closing_cash_carry (main.py:31643)
- _closing_cash_html (main.py:31762)
- _compute_purchase_tracking_snapshot (main.py:36915)
- _compute_safety_recommendations (main.py:39925)
- _db_admin_collect_overview (main.py:22767)
- _demo_purchase_rows (main.py:537)
- _dst_validate_common (main.py:9338)
- _eod_alert_candidates (main.py:19495)
- _fallback_sweep_stale (main.py:28028)
- _fetch_and_process_purchase_records_csv (main.py:37119)
- _hours_ago (main.py:41369)
- _hq_today (main.py:68)
- _kst_now (main.py:39115)
- _kst_today (main.py:13795)
- _now (auth/device.py:25)
- _payment_backfill_snapshots (main.py:31135)
- _payment_cleanup_old_records (main.py:30256)
- _payment_freshness (main.py:30139)
- _payment_parse_kst_ts (main.py:30439)
- _payment_parse_s3_lm (main.py:30450)
- _payment_refresh_start_snapshot (main.py:30976)
- _receipt_ocr_backfill (main.py:34598)
- _safety_compare_load (main.py:40031)
- _safety_stock_dormant_sweep (main.py:23998)
- _sales_rolling_dates (main.py:29618)
- _sc_day_flows (main.py:5972)
- _sc_match_flows (main.py:6039)
- _scan_confirm_core (main.py:12771)
- _scan_get_core (main.py:12467)
- _scan_speed_hit (main.py:12960)
- _security_page_html (main.py:22035)
- _select_stocktake_items (main.py:28394)

## device_auth_pending (4개 함수)

- consume_pending_login (auth/device.py:320)
- create_pending_login (auth/device.py:292)
- get_pending_login (auth/device.py:308)
- increment_pending_attempt (auth/device.py:327)

## device_registration_codes (2개 함수)

- create_registration_code (auth/device.py:133)
- verify_registration_code (auth/device.py:152)

## email (3개 함수)

- _payment_freshness (main.py:30139)
- _payment_parse_s3_lm (main.py:30450)
- send_email (main.py:41092)

## eod_alert_exclusion (4개 함수)

- _eod_alert_candidates (main.py:19495)
- purchase_order_eod_exception_list (main.py:27167)
- purchase_order_eod_exception_save (main.py:27181)
- purchase_order_product_settings_page (main.py:25249)

## eod_alert_log (2개 함수)

- _eod_alert_candidates (main.py:19495)
- cron_send_eod_alert (main.py:19817)

## eval_criteria (11개 함수)

- eval_criteria_add (main.py:21500)
- eval_criteria_delete (main.py:21545)
- eval_criteria_option_add (main.py:21582)
- eval_criteria_page (main.py:21340)
- eval_criteria_toggle (main.py:21568)
- eval_criteria_update_info (main.py:21524)
- master_vendor_eval_export (main.py:14741)
- master_vendor_eval_page (main.py:14491)
- vendor_eval_edit_page (main.py:14184)
- vendor_eval_history (main.py:14109)
- vendor_eval_page (main.py:13802)

## eval_criteria_option (8개 함수)

- eval_criteria_option_add (main.py:21582)
- eval_criteria_option_delete (main.py:21608)
- eval_criteria_option_edit (main.py:21634)
- eval_criteria_page (main.py:21340)
- vendor_eval_edit_page (main.py:14184)
- vendor_eval_edit_submit (main.py:14330)
- vendor_eval_page (main.py:13802)
- vendor_eval_submit (main.py:14038)

## fallback_payloads (8개 함수)

- _fallback_discard (main.py:28013)
- _fallback_peek (main.py:27996)
- _fallback_put (main.py:27962)
- _fallback_sweep_stale (main.py:28028)
- _fallback_take (main.py:27977)
- _payment_live_local_health (main.py:30204)
- cron_fallback_status (main.py:37648)
- master_cron_manage_page (main.py:41378)

## fastapi (39개 함수)

- _dst_draft_scope (main.py:9575)
- _dst_parse_counts (main.py:9157)
- _dst_parse_locs (main.py:9185)
- _dst_validate_common (main.py:9338)
- _generate_app_icon (main.py:21783)
- api_daily_stocktake_draft_get (main.py:9595)
- api_daily_stocktake_draft_post (main.py:9635)
- api_daily_stocktake_status (main.py:9543)
- api_page_desc (main.py:9755)
- api_presence_heartbeat (main.py:9791)
- api_presence_list (main.py:9836)
- closing_guide_file (main.py:35041)
- closing_guide_official (main.py:35027)
- closing_image (main.py:34872)
- closing_notify_toggle (main.py:36450)
- closing_notify_toggle_branch (main.py:36475)
- closing_notify_toggle_branch_all (main.py:36497)
- closing_reminder_test (main.py:36532)
- daily_stocktake_close (main.py:9417)
- daily_stocktake_delete (main.py:9715)
- daily_stocktake_reopen (main.py:9494)
- daily_stocktake_save (main.py:9368)
- inquiry_photo (main.py:35372)
- pwa_manifest (main.py:21705)
- pwa_service_worker (main.py:21722)
- qr_download (main.py:11897)
- scan_probe (main.py:13192)
- stock_closing_notify_desc (main.py:10538)
- stock_closing_notify_toggle (main.py:10502)
- stock_closing_notify_toggle_branch (main.py:10569)
- stock_closing_notify_toggle_branch_all (main.py:10631)
- stock_closing_reminder_test (main.py:10961)
- stock_closing_request (main.py:10668)
- stock_closing_request_test (main.py:10923)
- stock_closing_save (main.py:7124)
- ui_fonts (main.py:21953)
- ui_mock_preview (main.py:21813)
- ui_preview (main.py:21855)
- ui_v2_css (main.py:21846)

## hq_bonus_log (2개 함수)

- _apply_hq_targets (main.py:73)
- init_db (main.py:2464)

## html (54개 함수)

- _cash_book_rows_html (main.py:33882)
- _cl_notify_panel (main.py:36382)
- _closing_box (main.py:32445)
- _closing_branch_compare_html (main.py:32392)
- _closing_cash_html (main.py:31762)
- _closing_compare_table_html (main.py:32197)
- _closing_guide_bar (main.py:32014)
- _closing_receipt_form_html (main.py:33230)
- _closing_stat_chip (main.py:31208)
- _closing_status_card (main.py:31198)
- _closing_verify_compare_html (main.py:32313)
- _closing_verify_example_html (main.py:35800)
- _device_profile_form_fields (main.py:5305)
- _device_verify_html (main.py:5508)
- _my_security_page (main.py:5570)
- _po_verify_export_form_html (main.py:39647)
- _po_verify_page_html (main.py:39609)
- _po_verify_render_section (main.py:39575)
- _purchase_record_status_badge (main.py:701)
- _security_page_html (main.py:22035)
- adjust_get (main.py:13277)
- closing_cash_book_page (main.py:33927)
- closing_changes_page (main.py:32947)
- closing_guide_view (main.py:34959)
- closing_page (main.py:32461)
- closing_payments_page (main.py:35510)
- closing_receipt_view (main.py:35407)
- closing_verify_page (main.py:35822)
- closing_verify_preview (main.py:35877)
- dashboard (main.py:11189)
- inquiry_page (main.py:35084)
- inventory_page (main.py:11499)
- master_cron_manage_page (main.py:41378)
- master_data_page (main.py:23349)
- master_inquiries_page (main.py:35261)
- master_login_history_page (main.py:18241)
- master_stocktake_result_page (main.py:28909)
- master_survey_responses_page (main.py:17439)
- master_vendor_eval_page (main.py:14491)
- master_webhook_send_log_page (main.py:18133)

## id (3개 함수)

- _stmt_detail_html (main.py:42563)
- master_db_admin_page (main.py:23111)
- purchase_tracking_status_page (main.py:27207)

## if (7개 함수)

- _capture_stock_reflect_record (main.py:36563)
- _ensure_closing_change_records (main.py:32915)
- cron_cleanup_old_data (main.py:820)
- ensure_rollup_tables (rollup_actuals.py:18)
- init_auth_db (auth/login.py:53)
- init_db (main.py:2464)
- init_device_auth_db (auth/device.py:54)

## in (3개 함수)

- _db_admin_build_metric_jobs (main.py:22689)
- _db_admin_collect_overview (main.py:22767)
- cron_cleanup_old_data (main.py:820)

## information_schema (1개 함수)

- _db_admin_collect_overview (main.py:22767)

## input (2개 함수)

- _closing_cash_html (main.py:31762)
- purchase_order_product_settings_page (main.py:25249)

## inquiries (5개 함수)

- inquiry_page (main.py:35084)
- inquiry_photo (main.py:35372)
- inquiry_submit (main.py:35167)
- master_inquiries_page (main.py:35261)
- master_inquiries_read (main.py:35346)

## inquiry_photos (3개 함수)

- inquiry_photo (main.py:35372)
- inquiry_submit (main.py:35167)
- master_inquiries_page (main.py:35261)

## inventory (22개 함수)

- _adjust_quantity_with_conn (main.py:12242)
- _capture_stock_snapshot_on_input (main.py:30627)
- _cleanup_orphan_inventory (main.py:27813)
- _daily_stocktake_items (main.py:7377)
- _dst_base_version (main.py:7355)
- _fetch_and_process_s3_csv (main.py:28043)
- _process_raw_upload (main.py:38398)
- _process_raw_upload_master (main.py:38219)
- _safety_stock_dormant_sweep (main.py:23998)
- _stock_closing_live_items (main.py:5833)
- _take_stock_snapshot (main.py:30671)
- api_qty (main.py:13607)
- cron_check_qr_raw_mismatch (main.py:19335)
- dashboard (main.py:11189)
- inventory_delete_selected (main.py:11665)
- inventory_page (main.py:11499)
- master_data_add (main.py:23520)
- master_data_upload (main.py:23568)
- master_stocktake_detail_page (main.py:28645)
- master_test_qr_raw_mismatch (main.py:20001)
- qr_init_upload (main.py:38914)
- qr_init_upload_ajax (main.py:38846)

## inventory_orphan_cleanup_log (2개 함수)

- _cleanup_orphan_inventory (main.py:27813)
- _log_row (main.py:27897)

## io (5개 함수)

- master_stocktake_result_export (main.py:29153)
- master_survey_target_list_upload (main.py:17755)
- purchase_order_product_master_upload (main.py:27002)
- safety_stock_compare_export (main.py:40525)
- safety_stock_upload (main.py:40990)

## items (22개 함수)

- _adjust_quantity_with_conn (main.py:12242)
- _demo_purchase_rows (main.py:537)
- _do_scan_and_log (main.py:12911)
- _fetch_and_process_s3_csv (main.py:28043)
- _process_raw_upload (main.py:38398)
- _process_raw_upload_master (main.py:38219)
- _scan_get_core (main.py:12467)
- adjust_get (main.py:13277)
- adjust_post (main.py:13528)
- generate_qr_image (main.py:11943)
- is_item_consumable (main.py:181)
- master_data_add (main.py:23520)
- master_data_delete_all (main.py:23655)
- master_data_delete_selected (main.py:23634)
- master_data_page (main.py:23349)
- master_data_upload (main.py:23568)
- master_page (main.py:22265)
- master_qr_generate_bulk (main.py:39837)
- qr_download (main.py:11897)
- qr_page (main.py:11966)
- scan_dup (main.py:12574)
- scan_post (main.py:13231)

## l (1개 함수)

- _sync_item_names_by_code (main.py:27762)

## login_history (2개 함수)

- create_session (auth/login.py:342)
- master_login_history_page (main.py:18241)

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

- _build_po_verify_excel (main.py:39665)
- _build_purchase_order_excel (main.py:39145)
- _parse_sales_xlsx (main.py:29773)
- master_daily_stocktake_export (main.py:10044)
- master_stocktake_result_export (main.py:29153)
- master_survey_responses_export (main.py:17965)
- master_vendor_eval_export (main.py:14741)
- purchase_tracking_status_export (main.py:27540)
- safety_stock_compare_export (main.py:40525)
- statement_check_export (main.py:43628)

## order_cycle_vendor_rule (4개 함수)

- _compute_purchase_order_candidates (main.py:24099)
- purchase_order_product_settings_page (main.py:25249)
- purchase_order_vendor_rule_delete (main.py:26986)
- purchase_order_vendor_rule_save (main.py:26937)

## order_policy (1개 함수)

- _parse_order_cycle (main.py:26530)

## page_presence (2개 함수)

- api_presence_heartbeat (main.py:9791)
- api_presence_list (main.py:9836)

## payment_day_snapshots (9개 함수)

- _closing_load_all (main.py:31241)
- _payment_available_branch_names (main.py:31128)
- _payment_available_dates (main.py:31121)
- _payment_insert_snapshot (main.py:30936)
- _payment_refresh_start_snapshot (main.py:30976)
- _payment_rows_for_date (main.py:31082)
- _payment_snapshot_row (main.py:30953)
- _security_page_html (main.py:22035)
- cron_backfill_payment_snapshots (main.py:917)

## payment_records (23개 함수)

- _cash_book_collect (main.py:33746)
- _cl_notify_panel (main.py:36382)
- _cl_notify_targets (main.py:36248)
- _closing_cash_carry (main.py:31643)
- _closing_guess_guardians (main.py:31526)
- _closing_load_all (main.py:31241)
- _closing_mslot_groups (main.py:32291)
- _closing_payment_fingerprint (main.py:31349)
- _closing_resolve_branch (main.py:31221)
- _closing_verify_current (main.py:35713)
- _payment_available_branch_names (main.py:31128)
- _payment_available_dates (main.py:31121)
- _payment_backfill_snapshots (main.py:31135)
- _payment_capture_start_snapshot (main.py:31028)
- _payment_cleanup_old_records (main.py:30256)
- _payment_create_final_snapshots (main.py:31043)
- _payment_live_rows (main.py:30894)
- _payment_rows_for_date (main.py:31082)
- _save_payment_rows (main.py:30054)
- closing_changes_page (main.py:32947)
- closing_page (main.py:32461)
- cron_backfill_payment_snapshots (main.py:917)
- master_cron_manage_page (main.py:41378)

## payment_slot_state (1개 함수)

- _save_payment_rows (main.py:30054)

## payment_sync_log (9개 함수)

- _payment_cleanup_old_records (main.py:30256)
- _payment_live_local_health (main.py:30204)
- _payment_log_insert (main.py:30184)
- _payment_prev_success (main.py:30120)
- closing_page (main.py:32461)
- closing_verify_page (main.py:35822)
- cron_check_external_data_freshness (main.py:37592)
- cron_fallback_status (main.py:37648)
- master_cron_manage_page (main.py:41378)

## permission_template (2개 함수)

- get_permission_templates (auth/login.py:479)
- save_permission_template (auth/login.py:500)

## permission_template_item (2개 함수)

- get_template_items (auth/login.py:489)
- save_permission_template (auth/login.py:500)

## pg_stat_user_tables (1개 함수)

- _db_admin_collect_overview (main.py:22767)

## pil (4개 함수)

- _compress_image_for_teams_upload (main.py:21049)
- _generate_app_icon (main.py:21783)
- closing_upload (main.py:34789)
- generate_qr_bytes (main.py:11804)

## product_lead_time (1개 함수)

- _process_lead_time_upload (main.py:37022)

## product_master (31개 함수)

- _cleanup_orphan_inventory (main.py:27813)
- _compute_purchase_order_candidates (main.py:24099)
- _compute_purchase_tracking_snapshot (main.py:36915)
- _compute_safety_recommendations (main.py:39925)
- _daily_stocktake_pm_map (main.py:7302)
- _demo_purchase_rows (main.py:537)
- _eod_alert_candidates (main.py:19495)
- _fetch_and_process_purchase_records_csv (main.py:37119)
- _item_cost_map (rollup_actuals.py:109)
- _po_get_unregistered_products (main.py:26369)
- _po_load_product_info (main.py:39126)
- _po_resolve_item_code (main.py:27102)
- _po_verify_build_context (main.py:39458)
- _process_product_master_csv_text (main.py:37839)
- _process_purchase_records_upload (main.py:36816)
- _set_manual_safety_override (main.py:26546)
- _set_min_safety_qty (main.py:26503)
- _set_order_cycle (main.py:26569)
- _stmt_products (main.py:42289)
- init_db (main.py:2464)
- is_item_consumable (main.py:181)
- purchase_order_product_master_bulk_apply (main.py:26828)
- purchase_order_product_master_bulk_save (main.py:26732)
- purchase_order_product_master_hide (main.py:26890)
- purchase_order_product_master_register_new (main.py:26436)
- purchase_order_product_master_save (main.py:26630)
- purchase_order_product_master_unhide_item (main.py:26913)
- purchase_order_product_master_upload (main.py:27002)
- purchase_order_product_settings_page (main.py:25249)
- purchase_order_settings_guide (main.py:26032)
- purchase_tracking_page (main.py:23667)

## psycopg2 (1개 함수)

- _capture_safety_stock_snapshot (main.py:24530)

## pull_requests (4개 함수)

- _create_pull_request (main.py:37372)
- cron_pull_request_complete (main.py:37456)
- cron_pull_request_pending (main.py:37425)
- master_pull_request_status (main.py:41766)

## purchase_approvals (2개 함수)

- cron_upload_purchase_approvals (main.py:37483)
- master_purchase_approvals_data (main.py:41791)

## purchase_order_monthly_exception (5개 함수)

- _compute_purchase_order_candidates (main.py:24099)
- purchase_order_monthly_exception_list (main.py:27113)
- purchase_order_monthly_exception_save (main.py:27133)
- purchase_order_product_settings_page (main.py:25249)
- purchase_order_settings_guide (main.py:26032)

## purchase_records (19개 함수)

- _compute_purchase_order_candidates (main.py:24099)
- _compute_purchase_tracking_snapshot (main.py:36915)
- _daily_stocktake_pm_map (main.py:7302)
- _eod_alert_candidates (main.py:19495)
- _fetch_and_process_purchase_records_csv (main.py:37119)
- _po_get_unregistered_products (main.py:26369)
- _process_purchase_records_upload (main.py:36816)
- _safety_stock_dormant_sweep (main.py:23998)
- _stmt_fetch_orders (main.py:42378)
- cron_check_external_data_freshness (main.py:37592)
- cron_fallback_status (main.py:37648)
- fetch_new_purchase_records_since (main.py:676)
- fetch_purchase_records (main.py:621)
- init_db (main.py:2464)
- master_cron_manage_page (main.py:41378)
- purchase_tracking_page (main.py:23667)
- purchase_tracking_status_export (main.py:27540)
- purchase_tracking_status_page (main.py:27207)
- recompute_month (rollup_actuals.py:134)

## purchase_tracking_snapshot (4개 함수)

- _compute_purchase_tracking_snapshot (main.py:36915)
- purchase_tracking_history_page (main.py:27653)
- purchase_tracking_status_export (main.py:27540)
- purchase_tracking_status_page (main.py:27207)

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

- _stmt_parse_pdf (main.py:42211)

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

- qr_init_upload (main.py:38914)
- qr_init_upload_ajax (main.py:38846)

## raw_inventory (25개 함수)

- _capture_stock_snapshot_on_input (main.py:30627)
- _cleanup_orphan_inventory (main.py:27813)
- _eod_alert_candidates (main.py:19495)
- _fetch_and_process_s3_csv (main.py:28043)
- _po_get_unregistered_products (main.py:26369)
- _process_raw_upload (main.py:38398)
- _process_raw_upload_master (main.py:38219)
- _raw_inventory_map_asof (main.py:24627)
- _select_stocktake_items (main.py:28394)
- _sync_item_names_by_code (main.py:27762)
- _take_stock_snapshot (main.py:30671)
- cron_check_external_data_freshness (main.py:37592)
- cron_fallback_status (main.py:37648)
- dashboard (main.py:11189)
- fetch_raw_inventory (main.py:5807)
- master_cron_manage_page (main.py:41378)
- master_data_add (main.py:23520)
- master_data_upload (main.py:23568)
- master_page (main.py:22265)
- master_stocktake_detail_page (main.py:28645)
- purchase_tracking_status_export (main.py:27540)
- purchase_tracking_status_page (main.py:27207)
- raw_branch_page (main.py:38598)
- raw_upload_clear (main.py:38574)
- raw_upload_page (main.py:25122)

## raw_inventory_history (3개 함수)

- _fetch_and_process_s3_csv (main.py:28043)
- _raw_inventory_map_asof (main.py:24627)
- stock_closing_verify (main.py:6673)

## raw_inventory_sync_state (5개 함수)

- _fetch_and_process_s3_csv (main.py:28043)
- cron_check_external_data_freshness (main.py:37592)
- cron_fallback_status (main.py:37648)
- dashboard (main.py:11189)
- master_cron_manage_page (main.py:41378)

## receipt_entries (4개 함수)

- _closing_load_all (main.py:31241)
- _closing_save_receipt_groups (main.py:32066)
- closing_receipt_page (main.py:33273)
- closing_receipt_save (main.py:33321)

## receipt_entry_lines (4개 함수)

- _closing_load_all (main.py:31241)
- _closing_save_receipt_groups (main.py:32066)
- closing_receipt_page (main.py:33273)
- closing_receipt_save (main.py:33321)

## receipt_images (8개 함수)

- _receipt_ocr_backfill (main.py:34598)
- closing_image (main.py:34872)
- closing_image_delete (main.py:35463)
- closing_page (main.py:32461)
- closing_receipt_view (main.py:35407)
- closing_upload (main.py:34789)
- init_db (main.py:2464)
- receipt_ocr_image (main.py:34701)

## receipt_ocr_corrections (1개 함수)

- _closing_save_receipt_groups (main.py:32066)

## receipt_ocr_jobs (7개 함수)

- _receipt_ocr_backfill (main.py:34598)
- _receipt_ocr_enqueue (main.py:34587)
- closing_page (main.py:32461)
- closing_upload (main.py:34789)
- receipt_ocr_claim (main.py:34647)
- receipt_ocr_image (main.py:34701)
- receipt_ocr_result (main.py:34726)

## receipt_ocr_parser (1개 함수)

- _receipt_ocr_clean_payload (main.py:34617)

## receipt_ocr_results (2개 함수)

- _closing_receipt_ocr_prefill (main.py:32144)
- receipt_ocr_result (main.py:34726)

## rollup_actuals (3개 함수)

- _rollup_dirty_quietly (main.py:36702)
- _save_sales_rows (main.py:29445)
- cron_rollup_monthly_actuals (main.py:36763)

## rollup_dirty_month (2개 함수)

- mark_rollup_dirty (rollup_actuals.py:79)
- rollup_months (rollup_actuals.py:215)

## safety_stock (12개 함수)

- _compute_purchase_order_candidates (main.py:24099)
- _compute_safety_recommendations (main.py:39925)
- _eod_alert_candidates (main.py:19495)
- _po_get_unregistered_products (main.py:26369)
- _po_verify_build_context (main.py:39458)
- _safety_stock_dormant_sweep (main.py:23998)
- safety_stock_compare_apply (main.py:40378)
- safety_stock_delete (main.py:41053)
- safety_stock_delete_all (main.py:41074)
- safety_stock_page (main.py:40629)
- safety_stock_save (main.py:40953)
- safety_stock_upload (main.py:40990)

## safety_stock_change_log (1개 함수)

- safety_stock_compare_apply (main.py:40378)

## safety_stock_daily_snapshot (5개 함수)

- _capture_safety_stock_snapshot (main.py:24530)
- _safety_tracking_fetch (main.py:24700)
- _safety_tracking_summary (main.py:24775)
- init_db (main.py:2464)
- safety_stock_tracking_page (main.py:24794)

## safety_stock_dormant (1개 함수)

- _safety_stock_dormant_sweep (main.py:23998)

## sales_excluded_summary (4개 함수)

- _cleanup_sales_retention (main.py:29588)
- _known_excluded_names (main.py:29412)
- _save_sales_excluded (main.py:29422)
- _sync_sales_records (main.py:29516)

## sales_item_alias (2개 함수)

- _sales_alias_map (main.py:29356)
- init_db (main.py:2464)

## sales_records (13개 함수)

- _auto_safety_daily_stats (main.py:24056)
- _cleanup_sales_retention (main.py:29588)
- _compute_safety_recommendations (main.py:39925)
- _eod_alert_candidates (main.py:19495)
- _safety_compare_load (main.py:40031)
- _safety_stock_dormant_sweep (main.py:23998)
- _save_sales_rows (main.py:29445)
- _sc_day_flows (main.py:5972)
- _sync_sales_records (main.py:29516)
- cron_check_external_data_freshness (main.py:37592)
- cron_fallback_status (main.py:37648)
- master_cron_manage_page (main.py:41378)
- recompute_month (rollup_actuals.py:134)

## scan_log (14개 함수)

- _do_scan_and_log (main.py:12911)
- _sc_day_flows (main.py:5972)
- _scan_confirm_core (main.py:12771)
- _scan_get_core (main.py:12467)
- _scan_speed_hit (main.py:12960)
- _stock_closing_live_items (main.py:5833)
- _today_scan_out_map (main.py:51)
- dashboard (main.py:11189)
- master_sc_estimate_test (main.py:6960)
- scan_done (main.py:12983)
- scan_log_delete (main.py:21655)
- scan_log_delete_all (main.py:21683)
- scan_log_page (main.py:13629)
- scan_post (main.py:13231)

## scan_pending_confirm (4개 함수)

- _scan_confirm_core (main.py:12771)
- _scan_get_core (main.py:12467)
- init_db (main.py:2464)
- scan_dup (main.py:12574)

## scan_probe_log (1개 함수)

- scan_probe (main.py:13192)

## scan_view_log (2개 함수)

- _scan_log_view (main.py:12346)
- scan_done (main.py:12983)

## sessions (9개 함수)

- _view_as_readonly_guard (main.py:237)
- create_session (auth/login.py:342)
- delete_session (auth/login.py:415)
- get_session (auth/login.py:359)
- init_auth_db (auth/login.py:53)
- master_view_as (main.py:22222)
- master_view_as_exit (main.py:22247)
- my_security_enroll (main.py:5627)
- revoke_device (auth/device.py:279)

## set (34개 함수)

- _apply_hq_targets (main.py:73)
- _capture_safety_stock_snapshot (main.py:24530)
- _compute_purchase_tracking_snapshot (main.py:36915)
- _dst_write_counts (main.py:9237)
- _fetch_and_process_purchase_records_csv (main.py:37119)
- _fetch_and_process_s3_csv (main.py:28043)
- _freshness_should_alert (main.py:37574)
- _payment_upsert_cash_movement (main.py:30922)
- _process_lead_time_upload (main.py:37022)
- _process_product_master_csv_text (main.py:37839)
- _process_purchase_records_upload (main.py:36816)
- _process_raw_upload (main.py:38398)
- _process_raw_upload_master (main.py:38219)
- _process_vendor_master_csv_text (main.py:38085)
- _sales_rolling_set_status (main.py:29629)
- api_daily_stocktake_draft_post (main.py:9635)
- api_presence_heartbeat (main.py:9791)
- closing_cash_save (main.py:33615)
- cron_upload_purchase_approvals (main.py:37483)
- mark_rollup_dirty (rollup_actuals.py:79)
- master_data_add (main.py:23520)
- master_data_upload (main.py:23568)
- master_survey_target_list_upload (main.py:17755)
- notice_popup_dismiss (main.py:1180)
- purchase_order_product_master_save (main.py:26630)
- purchase_order_product_master_upload (main.py:27002)
- qr_init_upload (main.py:38914)
- qr_init_upload_ajax (main.py:38846)
- receipt_ocr_result (main.py:34726)
- safety_stock_compare_apply (main.py:40378)
- safety_stock_save (main.py:40953)
- safety_stock_upload (main.py:40990)
- statement_check_alias_save (main.py:43779)
- upsert_suffix (db.py:81)

## sqlite_master (1개 함수)

- init_db (main.py:2464)

## starlette (1개 함수)

- _ui_v2_html_inject (main.py:338)

## statement_item_map (8개 함수)

- _stmt_alias_rows (main.py:42316)
- _stmt_import_file (main.py:43389)
- statement_check_alias_delete (main.py:43809)
- statement_check_alias_save (main.py:43779)
- statement_check_alias_update (main.py:43345)
- statement_check_aliases_page (main.py:43202)
- statement_check_export (main.py:43628)
- statement_check_save (main.py:43680)

## statement_rows (7개 함수)

- _stmt_compare (main.py:42435)
- _stmt_import_file (main.py:43389)
- statement_check_delete (main.py:43827)
- statement_check_export (main.py:43628)
- statement_check_month_page (main.py:43037)
- statement_check_page (main.py:43016)
- statement_check_save (main.py:43680)

## statement_uploads (8개 함수)

- _stmt_compare (main.py:42435)
- _stmt_detail_html (main.py:42563)
- _stmt_import_file (main.py:43389)
- statement_check_delete (main.py:43827)
- statement_check_export (main.py:43628)
- statement_check_month_page (main.py:43037)
- statement_check_page (main.py:43016)
- statement_check_save (main.py:43680)

## stock_closing_lines (6개 함수)

- _capture_stock_reflect_record (main.py:36563)
- init_db (main.py:2464)
- master_sc_estimate_test (main.py:6960)
- stock_closing_page (main.py:6162)
- stock_closing_save (main.py:7124)
- stock_closing_verify (main.py:6673)

## stock_closing_saves (11개 함수)

- _sc_mismatch_branches (main.py:10780)
- _sc_missing_branches (main.py:10740)
- _take_stock_snapshot (main.py:30671)
- cron_closing_changes_capture (main.py:36602)
- init_db (main.py:2464)
- master_sc_estimate_test (main.py:6960)
- stock_closing_page (main.py:6162)
- stock_closing_request (main.py:10668)
- stock_closing_save (main.py:7124)
- stock_closing_status_page (main.py:11063)
- stock_closing_verify (main.py:6673)

## stock_daily_snapshot (4개 함수)

- _capture_stock_snapshot_on_input (main.py:30627)
- _stock_closing_live_items (main.py:5833)
- _take_stock_snapshot (main.py:30671)
- stock_closing_save (main.py:7124)

## stock_reflect_records (1개 함수)

- _capture_stock_reflect_record (main.py:36563)

## stocktake_excluded_items (1개 함수)

- _select_stocktake_items (main.py:28394)

## stocktake_record (8개 함수)

- master_stocktake_detail_page (main.py:28645)
- master_stocktake_page (main.py:28536)
- master_stocktake_result_delete (main.py:29132)
- master_stocktake_result_export (main.py:29153)
- master_stocktake_result_page (main.py:28909)
- master_stocktake_result_resubmit (main.py:29094)
- master_stocktake_result_update (main.py:29066)
- master_stocktake_save (main.py:28861)

## stocktake_selection (4개 함수)

- _select_stocktake_items (main.py:28394)
- master_stocktake_detail_page (main.py:28645)
- master_stocktake_page (main.py:28536)
- master_stocktake_result_page (main.py:28909)

## style (15개 함수)

- _my_security_page (main.py:5570)
- _security_page_html (main.py:22035)
- _stmt_detail_html (main.py:42563)
- _stmt_list_html (main.py:42902)
- daily_stocktake_guide (main.py:8909)
- daily_stocktake_page (main.py:7458)
- master_cron_manage_page (main.py:41378)
- master_custom_channel_page (main.py:18764)
- master_qna_list (main.py:2036)
- master_stocktake_result_page (main.py:28909)
- purchase_order_new_product_guide (main.py:25922)
- purchase_order_product_settings_page (main.py:25249)
- qna_list_page (main.py:1667)
- statement_check_aliases_page (main.py:43202)
- statement_check_month_page (main.py:43037)

## survey (17개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19256)
- master_survey_answer_key_link (main.py:16388)
- master_survey_create (main.py:16515)
- master_survey_delete (main.py:16597)
- master_survey_duplicate (main.py:16608)
- master_survey_list_page (main.py:16077)
- master_survey_qr (main.py:16411)
- master_survey_questions_page (main.py:16689)
- master_survey_responses_export (main.py:17965)
- master_survey_responses_page (main.py:17439)
- master_survey_toggle (main.py:16552)
- master_survey_update_info (main.py:16565)
- survey_answer_key_page (main.py:16439)
- survey_edit_page (main.py:15801)
- survey_list_page (main.py:15057)
- survey_submit (main.py:15617)
- survey_write_page (main.py:15170)

## survey_answer (7개 함수)

- master_survey_question_delete (main.py:17417)
- master_survey_questions_page (main.py:16689)
- master_survey_responses_export (main.py:17965)
- master_survey_responses_page (main.py:17439)
- survey_edit_page (main.py:15801)
- survey_edit_submit (main.py:16019)
- survey_submit (main.py:15617)

## survey_question (14개 함수)

- master_survey_duplicate (main.py:16608)
- master_survey_list_page (main.py:16077)
- master_survey_question_delete (main.py:17417)
- master_survey_question_reorder (main.py:17312)
- master_survey_question_save (main.py:17236)
- master_survey_question_toggle (main.py:17403)
- master_survey_questions_page (main.py:16689)
- master_survey_responses_export (main.py:17965)
- master_survey_responses_page (main.py:17439)
- survey_answer_key_page (main.py:16439)
- survey_edit_page (main.py:15801)
- survey_edit_submit (main.py:16019)
- survey_submit (main.py:15617)
- survey_write_page (main.py:15170)

## survey_question_option (9개 함수)

- master_survey_duplicate (main.py:16608)
- master_survey_question_save (main.py:17236)
- master_survey_questions_page (main.py:16689)
- master_survey_responses_export (main.py:17965)
- master_survey_responses_page (main.py:17439)
- survey_answer_key_page (main.py:16439)
- survey_edit_page (main.py:15801)
- survey_submit (main.py:15617)
- survey_write_page (main.py:15170)

## survey_response (10개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19256)
- master_survey_list_page (main.py:16077)
- master_survey_responses_delete (main.py:17946)
- master_survey_responses_export (main.py:17965)
- master_survey_responses_page (main.py:17439)
- master_survey_responses_request_resubmit (main.py:17735)
- survey_edit_page (main.py:15801)
- survey_edit_submit (main.py:16019)
- survey_list_page (main.py:15057)
- survey_submit (main.py:15617)

## survey_score_legend (4개 함수)

- master_survey_create (main.py:16515)
- master_survey_duplicate (main.py:16608)
- survey_edit_page (main.py:15801)
- survey_write_page (main.py:15170)

## survey_section (8개 함수)

- master_survey_duplicate (main.py:16608)
- master_survey_question_reorder (main.py:17312)
- master_survey_questions_page (main.py:16689)
- master_survey_section_delete (main.py:17390)
- master_survey_section_save (main.py:17358)
- survey_answer_key_page (main.py:16439)
- survey_edit_page (main.py:15801)
- survey_write_page (main.py:15170)

## survey_target_list (5개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19256)
- master_survey_responses_export (main.py:17965)
- master_survey_responses_page (main.py:17439)
- master_survey_target_list_clear (main.py:17935)
- master_survey_target_list_upload (main.py:17755)

## system_settings (48개 함수)

- _apply_hq_targets (main.py:73)
- _cl_branch_on_set (main.py:36231)
- _cl_setting_on (main.py:36210)
- _cl_setting_set (main.py:36217)
- _compute_purchase_order_candidates (main.py:24099)
- _cron_failure_notifications_enabled (main.py:41134)
- _cron_job_enabled (main.py:41274)
- _cron_source_custom (main.py:41302)
- _freshness_should_alert (main.py:37574)
- _ns_teams_enabled (main.py:20247)
- _pagedesc_fetch (main.py:4091)
- _process_product_master_csv_text (main.py:37839)
- _process_vendor_master_csv_text (main.py:38085)
- _sales_rolling_set_status (main.py:29629)
- _sc_branch_on_set (main.py:10426)
- _sc_setting_on (main.py:10337)
- _sc_setting_text (main.py:10354)
- _scan_probe_enabled (main.py:13177)
- _select_stocktake_items (main.py:28394)
- _stocktake_send_announce (main.py:28343)
- api_page_desc (main.py:9755)
- closing_notify_toggle_branch_all (main.py:36497)
- column_defaults_save (main.py:4004)
- cron_check_new_purchase (main.py:19397)
- cron_check_qr_raw_mismatch (main.py:19335)
- cron_closing_reminder (main.py:36649)
- cron_fallback_status (main.py:37648)
- cron_send_eod_alert (main.py:19817)
- cron_send_unsubmitted_reminder (main.py:19183)
- cron_stock_closing_reminder (main.py:10999)
- master_cron_manage_page (main.py:41378)
- master_cron_manage_source_url (main.py:41855)
- master_cron_manage_toggle (main.py:41820)
- master_notification_settings_page (main.py:20176)
- master_teams_webhook_page (main.py:20362)
- master_test_eod_alert (main.py:19625)
- master_toggle_eod_alert (main.py:19702)
- master_toggle_eod_alert_test (main.py:19730)
- master_toggle_purchase_new_teams (main.py:20149)
- master_toggle_qr_raw_mismatch_teams (main.py:20122)

## tbody (1개 함수)

- _stmt_detail_html (main.py:42563)

## td (2개 함수)

- _closing_cash_html (main.py:31762)
- notice_list_page (main.py:1031)

## teams_custom_channel (5개 함수)

- cron_send_scheduled_messages (main.py:19137)
- master_custom_channel_add (main.py:19008)
- master_custom_channel_broadcast (main.py:19044)
- master_custom_channel_delete (main.py:19028)
- master_custom_channel_page (main.py:18764)

## teams_draft_message (4개 함수)

- master_draft_delete (main.py:21324)
- master_draft_list (main.py:21282)
- master_draft_save (main.py:21296)
- master_teams_webhook_page (main.py:20362)

## teams_scheduled_message (11개 함수)

- cron_send_scheduled_messages (main.py:19137)
- master_branch_schedule_add (main.py:21194)
- master_branch_schedule_delete (main.py:21269)
- master_branch_schedule_edit (main.py:21244)
- master_branch_schedule_list (main.py:21219)
- master_branch_schedule_toggle (main.py:21232)
- master_custom_channel_page (main.py:18764)
- master_schedule_add (main.py:19074)
- master_schedule_delete (main.py:19123)
- master_schedule_toggle (main.py:19108)
- master_teams_webhook_page (main.py:20362)

## teams_send_log (3개 함수)

- master_webhook_send_log_page (main.py:18133)
- send_teams_notification (main.py:5735)
- send_teams_notification_to_url (main.py:5690)

## teams_webhook (3개 함수)

- master_teams_webhook_page (main.py:20362)
- master_teams_webhook_save (main.py:21014)
- send_teams_notification (main.py:5735)

## trusted_devices (11개 함수)

- _my_security_page (main.py:5570)
- _retire_same_named_active_devices (main.py:5331)
- active_device_count (auth/device.py:239)
- create_trusted_device (auth/device.py:186)
- device_counts_by_login (auth/device.py:249)
- get_device_by_token (auth/device.py:210)
- get_session (auth/login.py:359)
- list_devices (auth/device.py:270)
- my_security_revoke (main.py:5656)
- revoke_device (auth/device.py:279)
- touch_device (auth/device.py:227)

## urllib (23개 함수)

- _build_scan_url (main.py:11791)
- _closing_back_url (main.py:31188)
- _closing_branch_compare_html (main.py:32392)
- _origin_host (main.py:288)
- _sc_adjust_cell (main.py:6132)
- api_popose_po_export (main.py:10180)
- closing_cash_book_xlsx (main.py:34049)
- closing_changes_page (main.py:32947)
- closing_guide_file (main.py:35041)
- closing_image_delete (main.py:35463)
- closing_page (main.py:32461)
- master_daily_stocktake_export (main.py:10044)
- master_qr_generate_bulk (main.py:39837)
- master_survey_responses_export (main.py:17965)
- master_vendor_eval_export (main.py:14741)
- purchase_order_preview_export (main.py:39234)
- purchase_order_verify_export (main.py:39807)
- purchase_tracking_status_export (main.py:27540)
- safety_stock_compare_export (main.py:40525)
- safety_stock_compare_page (main.py:40182)
- safety_stock_tracking_export (main.py:24944)
- statement_check_export (main.py:43628)
- stock_closing_status_page (main.py:11063)

## vendor_evaluation_answer (8개 함수)

- eval_criteria_delete (main.py:21545)
- eval_criteria_option_delete (main.py:21608)
- master_vendor_eval_export (main.py:14741)
- master_vendor_eval_page (main.py:14491)
- vendor_eval_edit_page (main.py:14184)
- vendor_eval_edit_submit (main.py:14330)
- vendor_eval_history (main.py:14109)
- vendor_eval_submit (main.py:14038)

## vendor_evaluation_v2 (14개 함수)

- _vendor_eval_completed_target_count (main.py:417)
- master_vendor_eval_delete (main.py:14698)
- master_vendor_eval_delete_all (main.py:14716)
- master_vendor_eval_export (main.py:14741)
- master_vendor_eval_page (main.py:14491)
- master_vendor_eval_request_resubmit (main.py:14681)
- master_vendor_eval_summary (main.py:14805)
- vendor_eval_edit_page (main.py:14184)
- vendor_eval_edit_submit (main.py:14330)
- vendor_eval_history (main.py:14109)
- vendor_eval_page (main.py:13802)
- vendor_eval_reeval_next (main.py:14394)
- vendor_eval_reeval_start (main.py:14165)
- vendor_eval_submit (main.py:14038)

## vendor_master (8개 함수)

- _demo_purchase_rows (main.py:537)
- _process_vendor_master_csv_text (main.py:38085)
- _vendor_eval_target_vendor_count (main.py:410)
- init_db (main.py:2464)
- master_page (main.py:22265)
- vendor_master_add (main.py:15016)
- vendor_master_delete (main.py:15040)
- vendor_master_page (main.py:14920)
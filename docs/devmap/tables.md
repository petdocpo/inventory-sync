# 테이블별 사용 함수


## accounts (19개 함수)

- _create_device_auto_session (main.py:5215)
- _device_branch_choices (main.py:5106)
- _security_page_html (main.py:21578)
- add_branch (auth/login.py:170)
- authenticate (auth/login.py:282)
- auto_login (main.py:5532)
- delete_branch (auth/login.py:241)
- get_branches (auth/login.py:148)
- get_session (auth/login.py:359)
- init_auth_db (auth/login.py:53)
- master_notice_list (main.py:1164)
- master_security_issue_code (main.py:21730)
- master_stocktake_detail_page (main.py:28180)
- master_stocktake_page (main.py:28071)
- master_stocktake_result_page (main.py:28444)
- master_stocktake_result_resubmit (main.py:28629)
- master_stocktake_save (main.py:28396)
- master_view_as (main.py:21753)
- update_branch_account (auth/login.py:197)

## adjustment_log (5개 함수)

- _apply_hq_targets (main.py:73)
- adjust_delete_all_logs (main.py:13146)
- adjust_delete_logs (main.py:13119)
- adjust_get (main.py:12831)
- adjust_post (main.py:13082)

## auto_login_tokens (2개 함수)

- create_auto_login_token (auth/login.py:422)
- get_auto_login_info (auth/login.py:438)

## calendar (3개 함수)

- _cash_book_collect (main.py:33279)
- closing_cash_book_page (main.py:33460)
- closing_cash_book_xlsx (main.py:33582)

## cand (1개 함수)

- _po_get_unregistered_products (main.py:25904)

## cash_daily_movements (2개 함수)

- _closing_cash_carry (main.py:31176)
- _payment_upsert_cash_movement (main.py:30455)

## class (10개 함수)

- _closing_cash_html (main.py:31295)
- _po_verify_render_section (main.py:39096)
- closing_cash_book_page (main.py:33460)
- master_notice_detail (main.py:1387)
- master_notice_list (main.py:1164)
- notice_list_page (main.py:986)
- purchase_order_product_settings_page (main.py:24784)
- safety_stock_compare_page (main.py:39701)
- safety_stock_page (main.py:40148)
- safety_stock_tracking_page (main.py:24329)

## closing_cash (5개 함수)

- _cash_book_collect (main.py:33279)
- _closing_cash_carry (main.py:31176)
- _closing_cash_load (main.py:31155)
- closing_cash_save (main.py:33148)
- closing_page (main.py:31994)

## closing_cash_lines (5개 함수)

- _cash_book_collect (main.py:33279)
- _closing_cash_carry (main.py:31176)
- _closing_cash_load (main.py:31155)
- closing_cash_save (main.py:33148)
- closing_page (main.py:31994)

## closing_change_records (1개 함수)

- _capture_closing_change_record (main.py:32457)

## closing_guide_files (4개 함수)

- _closing_guide_bar (main.py:31547)
- closing_guide_file (main.py:34574)
- closing_guide_upload (main.py:34438)
- closing_guide_view (main.py:34492)

## closing_issues (1개 함수)

- closing_save (main.py:33681)

## closing_memos (2개 함수)

- _closing_get_memos (main.py:31121)
- _closing_save_memo (main.py:31128)

## closing_row_orders (2개 함수)

- _closing_row_order (main.py:30845)
- closing_row_order_save (main.py:32993)

## closing_saves (8개 함수)

- _cl_notify_targets (main.py:35781)
- _closing_get_save (main.py:31112)
- _closing_verify_current (main.py:35246)
- _security_page_html (main.py:21578)
- closing_changes_page (main.py:32480)
- closing_page (main.py:31994)
- closing_save (main.py:33681)
- cron_closing_changes_capture (main.py:36135)

## collections (2개 함수)

- _capture_safety_stock_snapshot (main.py:24065)
- _closing_verify_day_diff (main.py:35280)

## cron_failure_log (3개 함수)

- _cron_last_failure (main.py:40877)
- cron_failure_log_page (main.py:40705)
- report_cron_failure (main.py:40667)

## daily_stocktake_drafts (2개 함수)

- api_daily_stocktake_draft_get (main.py:9458)
- api_daily_stocktake_draft_post (main.py:9498)

## daily_stocktake_lines (6개 함수)

- _dst_missing_items (main.py:9180)
- _dst_write_counts (main.py:9100)
- daily_stocktake_delete (main.py:9578)
- daily_stocktake_page (main.py:7321)
- init_db (main.py:2419)
- master_daily_stocktake_export (main.py:9907)

## daily_stocktake_saves (10개 함수)

- _dst_get_or_create_save (main.py:9075)
- _dst_write_counts (main.py:9100)
- api_daily_stocktake_status (main.py:9406)
- daily_stocktake_close (main.py:9280)
- daily_stocktake_delete (main.py:9578)
- daily_stocktake_page (main.py:7321)
- daily_stocktake_reopen (main.py:9357)
- init_db (main.py:2419)
- master_daily_stocktake_export (main.py:9907)
- master_daily_stocktake_page (main.py:9726)

## data (17개 함수)

- _closing_branch_compare_html (main.py:31925)
- _closing_receipt_form_html (main.py:32763)
- _closing_verify_compare_html (main.py:31846)
- closing_changes_page (main.py:32480)
- closing_page (main.py:31994)
- closing_payments_page (main.py:35043)
- closing_verify_page (main.py:35355)
- closing_verify_preview (main.py:35410)
- daily_stocktake_page (main.py:7321)
- daily_stocktake_test (main.py:8854)
- master_daily_stocktake_page (main.py:9726)
- purchase_order_preview_page (main.py:24520)
- purchase_order_settings_guide (main.py:25567)
- stock_closing_page (main.py:6025)
- stock_closing_status_page (main.py:10926)
- stock_closing_verify (main.py:6536)
- stock_closing_verify_sample (main.py:6757)

## datetime (90개 함수)

- _auto_safety_daily_stats (main.py:23591)
- _backfill_safety_stock_snapshots (main.py:24204)
- _capture_closing_change_record (main.py:32457)
- _capture_stock_reflect_record (main.py:36096)
- _capture_stock_snapshot_on_input (main.py:30160)
- _cash_book_collect (main.py:33279)
- _cleanup_orphan_inventory (main.py:27348)
- _cleanup_sales_retention (main.py:29123)
- _closing_cash_carry (main.py:31176)
- _closing_cash_html (main.py:31295)
- _compute_purchase_tracking_snapshot (main.py:36446)
- _compute_safety_recommendations (main.py:39444)
- _db_admin_collect_overview (main.py:22304)
- _demo_purchase_rows (main.py:493)
- _dst_validate_common (main.py:9201)
- _eod_alert_candidates (main.py:19038)
- _fallback_sweep_stale (main.py:27563)
- _fetch_and_process_purchase_records_csv (main.py:36648)
- _hours_ago (main.py:40888)
- _hq_today (main.py:68)
- _kst_now (main.py:38636)
- _kst_today (main.py:13349)
- _now (auth/device.py:25)
- _payment_backfill_snapshots (main.py:30668)
- _payment_cleanup_old_records (main.py:29789)
- _payment_freshness (main.py:29672)
- _payment_parse_kst_ts (main.py:29972)
- _payment_parse_s3_lm (main.py:29983)
- _payment_refresh_start_snapshot (main.py:30509)
- _receipt_ocr_backfill (main.py:34131)
- _safety_compare_load (main.py:39550)
- _safety_stock_dormant_sweep (main.py:23533)
- _sales_rolling_dates (main.py:29153)
- _sc_day_flows (main.py:5835)
- _sc_match_flows (main.py:5902)
- _security_page_html (main.py:21578)
- _select_stocktake_items (main.py:27929)
- _stock_closing_editable_dates (main.py:5689)
- _stock_closing_live_items (main.py:5696)
- _sync_payment_latest (main.py:29993)

## device_auth_pending (4개 함수)

- consume_pending_login (auth/device.py:320)
- create_pending_login (auth/device.py:292)
- get_pending_login (auth/device.py:308)
- increment_pending_attempt (auth/device.py:327)

## device_registration_codes (2개 함수)

- create_registration_code (auth/device.py:133)
- verify_registration_code (auth/device.py:152)

## email (3개 함수)

- _payment_freshness (main.py:29672)
- _payment_parse_s3_lm (main.py:29983)
- send_email (main.py:40611)

## eod_alert_exclusion (4개 함수)

- _eod_alert_candidates (main.py:19038)
- purchase_order_eod_exception_list (main.py:26702)
- purchase_order_eod_exception_save (main.py:26716)
- purchase_order_product_settings_page (main.py:24784)

## eod_alert_log (2개 함수)

- _eod_alert_candidates (main.py:19038)
- cron_send_eod_alert (main.py:19360)

## eval_criteria (11개 함수)

- eval_criteria_add (main.py:21043)
- eval_criteria_delete (main.py:21088)
- eval_criteria_option_add (main.py:21125)
- eval_criteria_page (main.py:20883)
- eval_criteria_toggle (main.py:21111)
- eval_criteria_update_info (main.py:21067)
- master_vendor_eval_export (main.py:14295)
- master_vendor_eval_page (main.py:14045)
- vendor_eval_edit_page (main.py:13738)
- vendor_eval_history (main.py:13663)
- vendor_eval_page (main.py:13356)

## eval_criteria_option (8개 함수)

- eval_criteria_option_add (main.py:21125)
- eval_criteria_option_delete (main.py:21151)
- eval_criteria_option_edit (main.py:21177)
- eval_criteria_page (main.py:20883)
- vendor_eval_edit_page (main.py:13738)
- vendor_eval_edit_submit (main.py:13884)
- vendor_eval_page (main.py:13356)
- vendor_eval_submit (main.py:13592)

## fallback_payloads (8개 함수)

- _fallback_discard (main.py:27548)
- _fallback_peek (main.py:27531)
- _fallback_put (main.py:27497)
- _fallback_sweep_stale (main.py:27563)
- _fallback_take (main.py:27512)
- _payment_live_local_health (main.py:29737)
- cron_fallback_status (main.py:37177)
- master_cron_manage_page (main.py:40897)

## fastapi (39개 함수)

- _dst_draft_scope (main.py:9438)
- _dst_parse_counts (main.py:9020)
- _dst_parse_locs (main.py:9048)
- _dst_validate_common (main.py:9201)
- _generate_app_icon (main.py:21326)
- api_daily_stocktake_draft_get (main.py:9458)
- api_daily_stocktake_draft_post (main.py:9498)
- api_daily_stocktake_status (main.py:9406)
- api_page_desc (main.py:9618)
- api_presence_heartbeat (main.py:9654)
- api_presence_list (main.py:9699)
- closing_guide_file (main.py:34574)
- closing_guide_official (main.py:34560)
- closing_image (main.py:34405)
- closing_notify_toggle (main.py:35983)
- closing_notify_toggle_branch (main.py:36008)
- closing_notify_toggle_branch_all (main.py:36030)
- closing_reminder_test (main.py:36065)
- daily_stocktake_close (main.py:9280)
- daily_stocktake_delete (main.py:9578)
- daily_stocktake_reopen (main.py:9357)
- daily_stocktake_save (main.py:9231)
- inquiry_photo (main.py:34905)
- pwa_manifest (main.py:21248)
- pwa_service_worker (main.py:21265)
- qr_download (main.py:11724)
- scan_probe (main.py:12746)
- stock_closing_notify_desc (main.py:10401)
- stock_closing_notify_toggle (main.py:10365)
- stock_closing_notify_toggle_branch (main.py:10432)
- stock_closing_notify_toggle_branch_all (main.py:10494)
- stock_closing_reminder_test (main.py:10824)
- stock_closing_request (main.py:10531)
- stock_closing_request_test (main.py:10786)
- stock_closing_save (main.py:6987)
- ui_fonts (main.py:21496)
- ui_mock_preview (main.py:21356)
- ui_preview (main.py:21398)
- ui_v2_css (main.py:21389)

## hq_bonus_log (2개 함수)

- _apply_hq_targets (main.py:73)
- init_db (main.py:2419)

## html (54개 함수)

- _cash_book_rows_html (main.py:33415)
- _cl_notify_panel (main.py:35915)
- _closing_box (main.py:31978)
- _closing_branch_compare_html (main.py:31925)
- _closing_cash_html (main.py:31295)
- _closing_compare_table_html (main.py:31730)
- _closing_guide_bar (main.py:31547)
- _closing_receipt_form_html (main.py:32763)
- _closing_stat_chip (main.py:30741)
- _closing_status_card (main.py:30731)
- _closing_verify_compare_html (main.py:31846)
- _closing_verify_example_html (main.py:35333)
- _device_profile_form_fields (main.py:5174)
- _device_verify_html (main.py:5377)
- _my_security_page (main.py:5439)
- _po_verify_export_form_html (main.py:39168)
- _po_verify_page_html (main.py:39130)
- _po_verify_render_section (main.py:39096)
- _purchase_record_status_badge (main.py:657)
- _security_page_html (main.py:21578)
- adjust_get (main.py:12831)
- closing_cash_book_page (main.py:33460)
- closing_changes_page (main.py:32480)
- closing_guide_view (main.py:34492)
- closing_page (main.py:31994)
- closing_payments_page (main.py:35043)
- closing_receipt_view (main.py:34940)
- closing_verify_page (main.py:35355)
- closing_verify_preview (main.py:35410)
- dashboard (main.py:11052)
- inquiry_page (main.py:34617)
- inventory_page (main.py:11362)
- master_cron_manage_page (main.py:40897)
- master_data_page (main.py:22886)
- master_inquiries_page (main.py:34794)
- master_login_history_page (main.py:17795)
- master_stocktake_result_page (main.py:28444)
- master_survey_responses_page (main.py:16993)
- master_vendor_eval_page (main.py:14045)
- master_webhook_send_log_page (main.py:17687)

## id (3개 함수)

- _stmt_detail_html (main.py:42082)
- master_db_admin_page (main.py:22648)
- purchase_tracking_status_page (main.py:26742)

## if (7개 함수)

- _capture_stock_reflect_record (main.py:36096)
- _ensure_closing_change_records (main.py:32448)
- cron_cleanup_old_data (main.py:776)
- ensure_rollup_tables (rollup_actuals.py:18)
- init_auth_db (auth/login.py:53)
- init_db (main.py:2419)
- init_device_auth_db (auth/device.py:54)

## in (3개 함수)

- _db_admin_build_metric_jobs (main.py:22226)
- _db_admin_collect_overview (main.py:22304)
- cron_cleanup_old_data (main.py:776)

## information_schema (1개 함수)

- _db_admin_collect_overview (main.py:22304)

## input (2개 함수)

- _closing_cash_html (main.py:31295)
- purchase_order_product_settings_page (main.py:24784)

## inquiries (5개 함수)

- inquiry_page (main.py:34617)
- inquiry_photo (main.py:34905)
- inquiry_submit (main.py:34700)
- master_inquiries_page (main.py:34794)
- master_inquiries_read (main.py:34879)

## inquiry_photos (3개 함수)

- inquiry_photo (main.py:34905)
- inquiry_submit (main.py:34700)
- master_inquiries_page (main.py:34794)

## inventory (22개 함수)

- _capture_stock_snapshot_on_input (main.py:30160)
- _cleanup_orphan_inventory (main.py:27348)
- _daily_stocktake_items (main.py:7240)
- _dst_base_version (main.py:7218)
- _fetch_and_process_s3_csv (main.py:27578)
- _process_raw_upload (main.py:37925)
- _process_raw_upload_master (main.py:37748)
- _safety_stock_dormant_sweep (main.py:23533)
- _stock_closing_live_items (main.py:5696)
- _take_stock_snapshot (main.py:30204)
- adjust_quantity (main.py:12069)
- api_qty (main.py:13161)
- cron_check_qr_raw_mismatch (main.py:18878)
- dashboard (main.py:11052)
- inventory_delete_selected (main.py:11528)
- inventory_page (main.py:11362)
- master_data_add (main.py:23057)
- master_data_upload (main.py:23105)
- master_stocktake_detail_page (main.py:28180)
- master_test_qr_raw_mismatch (main.py:19544)
- qr_init_upload (main.py:38437)
- qr_init_upload_ajax (main.py:38371)

## inventory_orphan_cleanup_log (2개 함수)

- _cleanup_orphan_inventory (main.py:27348)
- _log_row (main.py:27432)

## io (5개 함수)

- master_stocktake_result_export (main.py:28688)
- master_survey_target_list_upload (main.py:17309)
- purchase_order_product_master_upload (main.py:26537)
- safety_stock_compare_export (main.py:40044)
- safety_stock_upload (main.py:40509)

## items (22개 함수)

- _demo_purchase_rows (main.py:493)
- _do_scan_and_log (main.py:12506)
- _fetch_and_process_s3_csv (main.py:27578)
- _process_raw_upload (main.py:37925)
- _process_raw_upload_master (main.py:37748)
- _scan_get_core (main.py:12272)
- adjust_get (main.py:12831)
- adjust_post (main.py:13082)
- adjust_quantity (main.py:12069)
- generate_qr_image (main.py:11770)
- is_item_consumable (main.py:181)
- master_data_add (main.py:23057)
- master_data_delete_all (main.py:23190)
- master_data_delete_selected (main.py:23169)
- master_data_page (main.py:22886)
- master_data_upload (main.py:23105)
- master_page (main.py:21796)
- master_qr_generate_bulk (main.py:39356)
- qr_download (main.py:11724)
- qr_page (main.py:11793)
- scan_dup (main.py:12364)
- scan_post (main.py:12785)

## l (1개 함수)

- _sync_item_names_by_code (main.py:27297)

## login_history (2개 함수)

- create_session (auth/login.py:342)
- master_login_history_page (main.py:17795)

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

- master_notice_create (main.py:1363)
- master_notice_delete (main.py:1604)
- master_notice_detail (main.py:1387)
- master_notice_list (main.py:1164)
- master_notice_update (main.py:1579)
- notice_detail_page (main.py:1033)
- notice_list_page (main.py:986)
- notice_popup_check (main.py:1107)

## notice_popup_dismiss (3개 함수)

- master_notice_delete (main.py:1604)
- notice_popup_check (main.py:1107)
- notice_popup_dismiss (main.py:1135)

## notice_read_log (6개 함수)

- master_notice_delete (main.py:1604)
- master_notice_detail (main.py:1387)
- master_notice_list (main.py:1164)
- notice_detail_page (main.py:1033)
- notice_list_page (main.py:986)
- notice_mark_read (main.py:1086)

## notification_events (1개 함수)

- send_push_notification (main.py:927)

## on (1개 함수)

- init_db (main.py:2419)

## openpyxl (10개 함수)

- _build_po_verify_excel (main.py:39186)
- _build_purchase_order_excel (main.py:38666)
- _parse_sales_xlsx (main.py:29308)
- master_daily_stocktake_export (main.py:9907)
- master_stocktake_result_export (main.py:28688)
- master_survey_responses_export (main.py:17519)
- master_vendor_eval_export (main.py:14295)
- purchase_tracking_status_export (main.py:27075)
- safety_stock_compare_export (main.py:40044)
- statement_check_export (main.py:43133)

## order_cycle_vendor_rule (4개 함수)

- _compute_purchase_order_candidates (main.py:23634)
- purchase_order_product_settings_page (main.py:24784)
- purchase_order_vendor_rule_delete (main.py:26521)
- purchase_order_vendor_rule_save (main.py:26472)

## order_policy (1개 함수)

- _parse_order_cycle (main.py:26065)

## page_presence (2개 함수)

- api_presence_heartbeat (main.py:9654)
- api_presence_list (main.py:9699)

## payment_day_snapshots (9개 함수)

- _closing_load_all (main.py:30774)
- _payment_available_branch_names (main.py:30661)
- _payment_available_dates (main.py:30654)
- _payment_insert_snapshot (main.py:30469)
- _payment_refresh_start_snapshot (main.py:30509)
- _payment_rows_for_date (main.py:30615)
- _payment_snapshot_row (main.py:30486)
- _security_page_html (main.py:21578)
- cron_backfill_payment_snapshots (main.py:872)

## payment_records (23개 함수)

- _cash_book_collect (main.py:33279)
- _cl_notify_panel (main.py:35915)
- _cl_notify_targets (main.py:35781)
- _closing_cash_carry (main.py:31176)
- _closing_guess_guardians (main.py:31059)
- _closing_load_all (main.py:30774)
- _closing_mslot_groups (main.py:31824)
- _closing_payment_fingerprint (main.py:30882)
- _closing_resolve_branch (main.py:30754)
- _closing_verify_current (main.py:35246)
- _payment_available_branch_names (main.py:30661)
- _payment_available_dates (main.py:30654)
- _payment_backfill_snapshots (main.py:30668)
- _payment_capture_start_snapshot (main.py:30561)
- _payment_cleanup_old_records (main.py:29789)
- _payment_create_final_snapshots (main.py:30576)
- _payment_live_rows (main.py:30427)
- _payment_rows_for_date (main.py:30615)
- _save_payment_rows (main.py:29587)
- closing_changes_page (main.py:32480)
- closing_page (main.py:31994)
- cron_backfill_payment_snapshots (main.py:872)
- master_cron_manage_page (main.py:40897)

## payment_slot_state (1개 함수)

- _save_payment_rows (main.py:29587)

## payment_sync_log (9개 함수)

- _payment_cleanup_old_records (main.py:29789)
- _payment_live_local_health (main.py:29737)
- _payment_log_insert (main.py:29717)
- _payment_prev_success (main.py:29653)
- closing_page (main.py:31994)
- closing_verify_page (main.py:35355)
- cron_check_external_data_freshness (main.py:37121)
- cron_fallback_status (main.py:37177)
- master_cron_manage_page (main.py:40897)

## permission_template (2개 함수)

- get_permission_templates (auth/login.py:479)
- save_permission_template (auth/login.py:500)

## permission_template_item (2개 함수)

- get_template_items (auth/login.py:489)
- save_permission_template (auth/login.py:500)

## pg_stat_user_tables (1개 함수)

- _db_admin_collect_overview (main.py:22304)

## pil (4개 함수)

- _compress_image_for_teams_upload (main.py:20592)
- _generate_app_icon (main.py:21326)
- closing_upload (main.py:34322)
- generate_qr_bytes (main.py:11631)

## product_lead_time (1개 함수)

- _process_lead_time_upload (main.py:36553)

## product_master (31개 함수)

- _cleanup_orphan_inventory (main.py:27348)
- _compute_purchase_order_candidates (main.py:23634)
- _compute_purchase_tracking_snapshot (main.py:36446)
- _compute_safety_recommendations (main.py:39444)
- _daily_stocktake_pm_map (main.py:7165)
- _demo_purchase_rows (main.py:493)
- _eod_alert_candidates (main.py:19038)
- _fetch_and_process_purchase_records_csv (main.py:36648)
- _item_cost_map (rollup_actuals.py:109)
- _po_get_unregistered_products (main.py:25904)
- _po_load_product_info (main.py:38647)
- _po_resolve_item_code (main.py:26637)
- _po_verify_build_context (main.py:38979)
- _process_product_master_csv_text (main.py:37368)
- _process_purchase_records_upload (main.py:36349)
- _set_manual_safety_override (main.py:26081)
- _set_min_safety_qty (main.py:26038)
- _set_order_cycle (main.py:26104)
- _stmt_products (main.py:41808)
- init_db (main.py:2419)
- is_item_consumable (main.py:181)
- purchase_order_product_master_bulk_apply (main.py:26363)
- purchase_order_product_master_bulk_save (main.py:26267)
- purchase_order_product_master_hide (main.py:26425)
- purchase_order_product_master_register_new (main.py:25971)
- purchase_order_product_master_save (main.py:26165)
- purchase_order_product_master_unhide_item (main.py:26448)
- purchase_order_product_master_upload (main.py:26537)
- purchase_order_product_settings_page (main.py:24784)
- purchase_order_settings_guide (main.py:25567)
- purchase_tracking_page (main.py:23202)

## psycopg2 (1개 함수)

- _capture_safety_stock_snapshot (main.py:24065)

## pull_requests (4개 함수)

- _create_pull_request (main.py:36901)
- cron_pull_request_complete (main.py:36985)
- cron_pull_request_pending (main.py:36954)
- master_pull_request_status (main.py:41285)

## purchase_approvals (2개 함수)

- cron_upload_purchase_approvals (main.py:37012)
- master_purchase_approvals_data (main.py:41310)

## purchase_order_monthly_exception (5개 함수)

- _compute_purchase_order_candidates (main.py:23634)
- purchase_order_monthly_exception_list (main.py:26648)
- purchase_order_monthly_exception_save (main.py:26668)
- purchase_order_product_settings_page (main.py:24784)
- purchase_order_settings_guide (main.py:25567)

## purchase_records (19개 함수)

- _compute_purchase_order_candidates (main.py:23634)
- _compute_purchase_tracking_snapshot (main.py:36446)
- _daily_stocktake_pm_map (main.py:7165)
- _eod_alert_candidates (main.py:19038)
- _fetch_and_process_purchase_records_csv (main.py:36648)
- _po_get_unregistered_products (main.py:25904)
- _process_purchase_records_upload (main.py:36349)
- _safety_stock_dormant_sweep (main.py:23533)
- _stmt_fetch_orders (main.py:41897)
- cron_check_external_data_freshness (main.py:37121)
- cron_fallback_status (main.py:37177)
- fetch_new_purchase_records_since (main.py:632)
- fetch_purchase_records (main.py:577)
- init_db (main.py:2419)
- master_cron_manage_page (main.py:40897)
- purchase_tracking_page (main.py:23202)
- purchase_tracking_status_export (main.py:27075)
- purchase_tracking_status_page (main.py:26742)
- recompute_month (rollup_actuals.py:134)

## purchase_tracking_snapshot (4개 함수)

- _compute_purchase_tracking_snapshot (main.py:36446)
- purchase_tracking_history_page (main.py:27188)
- purchase_tracking_status_export (main.py:27075)
- purchase_tracking_status_page (main.py:26742)

## push_notification_settings (4개 함수)

- push_get_settings (main.py:2213)
- push_subscribe (main.py:2158)
- push_update_settings (main.py:2235)
- send_push_notification (main.py:927)

## push_subscriptions (4개 함수)

- push_get_settings (main.py:2213)
- push_subscribe (main.py:2158)
- push_update_settings (main.py:2235)
- send_push_notification (main.py:927)

## pypdf (1개 함수)

- _stmt_parse_pdf (main.py:41730)

## pywebpush (1개 함수)

- send_push_notification (main.py:927)

## qna_answer (7개 함수)

- master_qna_answer (main.py:2130)
- master_qna_delete (main.py:2117)
- master_qna_detail (main.py:2030)
- qna_delete (main.py:1966)
- qna_detail_page (main.py:1783)
- qna_edit_form (main.py:1862)
- qna_edit_submit (main.py:1933)

## qna_post (10개 함수)

- master_qna_answer (main.py:2130)
- master_qna_delete (main.py:2117)
- master_qna_detail (main.py:2030)
- master_qna_list (main.py:1991)
- qna_delete (main.py:1966)
- qna_detail_page (main.py:1783)
- qna_edit_form (main.py:1862)
- qna_edit_submit (main.py:1933)
- qna_list_page (main.py:1622)
- qna_write_submit (main.py:1729)

## qr_init_log (2개 함수)

- qr_init_upload (main.py:38437)
- qr_init_upload_ajax (main.py:38371)

## raw_inventory (25개 함수)

- _capture_stock_snapshot_on_input (main.py:30160)
- _cleanup_orphan_inventory (main.py:27348)
- _eod_alert_candidates (main.py:19038)
- _fetch_and_process_s3_csv (main.py:27578)
- _po_get_unregistered_products (main.py:25904)
- _process_raw_upload (main.py:37925)
- _process_raw_upload_master (main.py:37748)
- _raw_inventory_map_asof (main.py:24162)
- _select_stocktake_items (main.py:27929)
- _sync_item_names_by_code (main.py:27297)
- _take_stock_snapshot (main.py:30204)
- cron_check_external_data_freshness (main.py:37121)
- cron_fallback_status (main.py:37177)
- dashboard (main.py:11052)
- fetch_raw_inventory (main.py:5670)
- master_cron_manage_page (main.py:40897)
- master_data_add (main.py:23057)
- master_data_upload (main.py:23105)
- master_page (main.py:21796)
- master_stocktake_detail_page (main.py:28180)
- purchase_tracking_status_export (main.py:27075)
- purchase_tracking_status_page (main.py:26742)
- raw_branch_page (main.py:38123)
- raw_upload_clear (main.py:38099)
- raw_upload_page (main.py:24657)

## raw_inventory_history (3개 함수)

- _fetch_and_process_s3_csv (main.py:27578)
- _raw_inventory_map_asof (main.py:24162)
- stock_closing_verify (main.py:6536)

## raw_inventory_sync_state (5개 함수)

- _fetch_and_process_s3_csv (main.py:27578)
- cron_check_external_data_freshness (main.py:37121)
- cron_fallback_status (main.py:37177)
- dashboard (main.py:11052)
- master_cron_manage_page (main.py:40897)

## receipt_entries (4개 함수)

- _closing_load_all (main.py:30774)
- _closing_save_receipt_groups (main.py:31599)
- closing_receipt_page (main.py:32806)
- closing_receipt_save (main.py:32854)

## receipt_entry_lines (4개 함수)

- _closing_load_all (main.py:30774)
- _closing_save_receipt_groups (main.py:31599)
- closing_receipt_page (main.py:32806)
- closing_receipt_save (main.py:32854)

## receipt_images (8개 함수)

- _receipt_ocr_backfill (main.py:34131)
- closing_image (main.py:34405)
- closing_image_delete (main.py:34996)
- closing_page (main.py:31994)
- closing_receipt_view (main.py:34940)
- closing_upload (main.py:34322)
- init_db (main.py:2419)
- receipt_ocr_image (main.py:34234)

## receipt_ocr_corrections (1개 함수)

- _closing_save_receipt_groups (main.py:31599)

## receipt_ocr_jobs (7개 함수)

- _receipt_ocr_backfill (main.py:34131)
- _receipt_ocr_enqueue (main.py:34120)
- closing_page (main.py:31994)
- closing_upload (main.py:34322)
- receipt_ocr_claim (main.py:34180)
- receipt_ocr_image (main.py:34234)
- receipt_ocr_result (main.py:34259)

## receipt_ocr_parser (1개 함수)

- _receipt_ocr_clean_payload (main.py:34150)

## receipt_ocr_results (2개 함수)

- _closing_receipt_ocr_prefill (main.py:31677)
- receipt_ocr_result (main.py:34259)

## rollup_actuals (3개 함수)

- _rollup_dirty_quietly (main.py:36235)
- _save_sales_rows (main.py:28980)
- cron_rollup_monthly_actuals (main.py:36296)

## rollup_dirty_month (2개 함수)

- mark_rollup_dirty (rollup_actuals.py:79)
- rollup_months (rollup_actuals.py:215)

## safety_stock (12개 함수)

- _compute_purchase_order_candidates (main.py:23634)
- _compute_safety_recommendations (main.py:39444)
- _eod_alert_candidates (main.py:19038)
- _po_get_unregistered_products (main.py:25904)
- _po_verify_build_context (main.py:38979)
- _safety_stock_dormant_sweep (main.py:23533)
- safety_stock_compare_apply (main.py:39897)
- safety_stock_delete (main.py:40572)
- safety_stock_delete_all (main.py:40593)
- safety_stock_page (main.py:40148)
- safety_stock_save (main.py:40472)
- safety_stock_upload (main.py:40509)

## safety_stock_change_log (1개 함수)

- safety_stock_compare_apply (main.py:39897)

## safety_stock_daily_snapshot (5개 함수)

- _capture_safety_stock_snapshot (main.py:24065)
- _safety_tracking_fetch (main.py:24235)
- _safety_tracking_summary (main.py:24310)
- init_db (main.py:2419)
- safety_stock_tracking_page (main.py:24329)

## safety_stock_dormant (1개 함수)

- _safety_stock_dormant_sweep (main.py:23533)

## sales_excluded_summary (4개 함수)

- _cleanup_sales_retention (main.py:29123)
- _known_excluded_names (main.py:28947)
- _save_sales_excluded (main.py:28957)
- _sync_sales_records (main.py:29051)

## sales_item_alias (2개 함수)

- _sales_alias_map (main.py:28891)
- init_db (main.py:2419)

## sales_records (13개 함수)

- _auto_safety_daily_stats (main.py:23591)
- _cleanup_sales_retention (main.py:29123)
- _compute_safety_recommendations (main.py:39444)
- _eod_alert_candidates (main.py:19038)
- _safety_compare_load (main.py:39550)
- _safety_stock_dormant_sweep (main.py:23533)
- _save_sales_rows (main.py:28980)
- _sc_day_flows (main.py:5835)
- _sync_sales_records (main.py:29051)
- cron_check_external_data_freshness (main.py:37121)
- cron_fallback_status (main.py:37177)
- master_cron_manage_page (main.py:40897)
- recompute_month (rollup_actuals.py:134)

## scan_log (12개 함수)

- _do_scan_and_log (main.py:12506)
- _sc_day_flows (main.py:5835)
- _scan_get_core (main.py:12272)
- _stock_closing_live_items (main.py:5696)
- _today_scan_out_map (main.py:51)
- dashboard (main.py:11052)
- master_sc_estimate_test (main.py:6823)
- scan_done (main.py:12537)
- scan_log_delete (main.py:21198)
- scan_log_delete_all (main.py:21226)
- scan_log_page (main.py:13183)
- scan_post (main.py:12785)

## scan_pending_confirm (3개 함수)

- _scan_get_core (main.py:12272)
- scan_confirm (main.py:12471)
- scan_dup (main.py:12364)

## scan_probe_log (1개 함수)

- scan_probe (main.py:12746)

## scan_view_log (2개 함수)

- _scan_log_view (main.py:12151)
- scan_done (main.py:12537)

## sessions (9개 함수)

- _view_as_readonly_guard (main.py:227)
- create_session (auth/login.py:342)
- delete_session (auth/login.py:415)
- get_session (auth/login.py:359)
- init_auth_db (auth/login.py:53)
- master_view_as (main.py:21753)
- master_view_as_exit (main.py:21778)
- my_security_enroll (main.py:5490)
- revoke_device (auth/device.py:279)

## set (34개 함수)

- _apply_hq_targets (main.py:73)
- _capture_safety_stock_snapshot (main.py:24065)
- _compute_purchase_tracking_snapshot (main.py:36446)
- _dst_write_counts (main.py:9100)
- _fetch_and_process_purchase_records_csv (main.py:36648)
- _fetch_and_process_s3_csv (main.py:27578)
- _freshness_should_alert (main.py:37103)
- _payment_upsert_cash_movement (main.py:30455)
- _process_lead_time_upload (main.py:36553)
- _process_product_master_csv_text (main.py:37368)
- _process_purchase_records_upload (main.py:36349)
- _process_raw_upload (main.py:37925)
- _process_raw_upload_master (main.py:37748)
- _process_vendor_master_csv_text (main.py:37614)
- _sales_rolling_set_status (main.py:29164)
- api_daily_stocktake_draft_post (main.py:9498)
- api_presence_heartbeat (main.py:9654)
- closing_cash_save (main.py:33148)
- cron_upload_purchase_approvals (main.py:37012)
- mark_rollup_dirty (rollup_actuals.py:79)
- master_data_add (main.py:23057)
- master_data_upload (main.py:23105)
- master_survey_target_list_upload (main.py:17309)
- notice_popup_dismiss (main.py:1135)
- purchase_order_product_master_save (main.py:26165)
- purchase_order_product_master_upload (main.py:26537)
- qr_init_upload (main.py:38437)
- qr_init_upload_ajax (main.py:38371)
- receipt_ocr_result (main.py:34259)
- safety_stock_compare_apply (main.py:39897)
- safety_stock_save (main.py:40472)
- safety_stock_upload (main.py:40509)
- statement_check_alias_save (main.py:43284)
- upsert_suffix (db.py:81)

## sqlite_master (1개 함수)

- init_db (main.py:2419)

## starlette (1개 함수)

- _ui_v2_html_inject (main.py:294)

## statement_item_map (8개 함수)

- _stmt_alias_rows (main.py:41835)
- _stmt_import_file (main.py:42908)
- statement_check_alias_delete (main.py:43314)
- statement_check_alias_save (main.py:43284)
- statement_check_alias_update (main.py:42864)
- statement_check_aliases_page (main.py:42721)
- statement_check_export (main.py:43133)
- statement_check_save (main.py:43185)

## statement_rows (7개 함수)

- _stmt_compare (main.py:41954)
- _stmt_import_file (main.py:42908)
- statement_check_delete (main.py:43332)
- statement_check_export (main.py:43133)
- statement_check_month_page (main.py:42556)
- statement_check_page (main.py:42535)
- statement_check_save (main.py:43185)

## statement_uploads (8개 함수)

- _stmt_compare (main.py:41954)
- _stmt_detail_html (main.py:42082)
- _stmt_import_file (main.py:42908)
- statement_check_delete (main.py:43332)
- statement_check_export (main.py:43133)
- statement_check_month_page (main.py:42556)
- statement_check_page (main.py:42535)
- statement_check_save (main.py:43185)

## stock_closing_lines (6개 함수)

- _capture_stock_reflect_record (main.py:36096)
- init_db (main.py:2419)
- master_sc_estimate_test (main.py:6823)
- stock_closing_page (main.py:6025)
- stock_closing_save (main.py:6987)
- stock_closing_verify (main.py:6536)

## stock_closing_saves (11개 함수)

- _sc_mismatch_branches (main.py:10643)
- _sc_missing_branches (main.py:10603)
- _take_stock_snapshot (main.py:30204)
- cron_closing_changes_capture (main.py:36135)
- init_db (main.py:2419)
- master_sc_estimate_test (main.py:6823)
- stock_closing_page (main.py:6025)
- stock_closing_request (main.py:10531)
- stock_closing_save (main.py:6987)
- stock_closing_status_page (main.py:10926)
- stock_closing_verify (main.py:6536)

## stock_daily_snapshot (4개 함수)

- _capture_stock_snapshot_on_input (main.py:30160)
- _stock_closing_live_items (main.py:5696)
- _take_stock_snapshot (main.py:30204)
- stock_closing_save (main.py:6987)

## stock_reflect_records (1개 함수)

- _capture_stock_reflect_record (main.py:36096)

## stocktake_excluded_items (1개 함수)

- _select_stocktake_items (main.py:27929)

## stocktake_record (8개 함수)

- master_stocktake_detail_page (main.py:28180)
- master_stocktake_page (main.py:28071)
- master_stocktake_result_delete (main.py:28667)
- master_stocktake_result_export (main.py:28688)
- master_stocktake_result_page (main.py:28444)
- master_stocktake_result_resubmit (main.py:28629)
- master_stocktake_result_update (main.py:28601)
- master_stocktake_save (main.py:28396)

## stocktake_selection (4개 함수)

- _select_stocktake_items (main.py:27929)
- master_stocktake_detail_page (main.py:28180)
- master_stocktake_page (main.py:28071)
- master_stocktake_result_page (main.py:28444)

## style (15개 함수)

- _my_security_page (main.py:5439)
- _security_page_html (main.py:21578)
- _stmt_detail_html (main.py:42082)
- _stmt_list_html (main.py:42421)
- daily_stocktake_guide (main.py:8772)
- daily_stocktake_page (main.py:7321)
- master_cron_manage_page (main.py:40897)
- master_custom_channel_page (main.py:18307)
- master_qna_list (main.py:1991)
- master_stocktake_result_page (main.py:28444)
- purchase_order_new_product_guide (main.py:25457)
- purchase_order_product_settings_page (main.py:24784)
- qna_list_page (main.py:1622)
- statement_check_aliases_page (main.py:42721)
- statement_check_month_page (main.py:42556)

## survey (17개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:18799)
- master_survey_answer_key_link (main.py:15942)
- master_survey_create (main.py:16069)
- master_survey_delete (main.py:16151)
- master_survey_duplicate (main.py:16162)
- master_survey_list_page (main.py:15631)
- master_survey_qr (main.py:15965)
- master_survey_questions_page (main.py:16243)
- master_survey_responses_export (main.py:17519)
- master_survey_responses_page (main.py:16993)
- master_survey_toggle (main.py:16106)
- master_survey_update_info (main.py:16119)
- survey_answer_key_page (main.py:15993)
- survey_edit_page (main.py:15355)
- survey_list_page (main.py:14611)
- survey_submit (main.py:15171)
- survey_write_page (main.py:14724)

## survey_answer (7개 함수)

- master_survey_question_delete (main.py:16971)
- master_survey_questions_page (main.py:16243)
- master_survey_responses_export (main.py:17519)
- master_survey_responses_page (main.py:16993)
- survey_edit_page (main.py:15355)
- survey_edit_submit (main.py:15573)
- survey_submit (main.py:15171)

## survey_question (14개 함수)

- master_survey_duplicate (main.py:16162)
- master_survey_list_page (main.py:15631)
- master_survey_question_delete (main.py:16971)
- master_survey_question_reorder (main.py:16866)
- master_survey_question_save (main.py:16790)
- master_survey_question_toggle (main.py:16957)
- master_survey_questions_page (main.py:16243)
- master_survey_responses_export (main.py:17519)
- master_survey_responses_page (main.py:16993)
- survey_answer_key_page (main.py:15993)
- survey_edit_page (main.py:15355)
- survey_edit_submit (main.py:15573)
- survey_submit (main.py:15171)
- survey_write_page (main.py:14724)

## survey_question_option (9개 함수)

- master_survey_duplicate (main.py:16162)
- master_survey_question_save (main.py:16790)
- master_survey_questions_page (main.py:16243)
- master_survey_responses_export (main.py:17519)
- master_survey_responses_page (main.py:16993)
- survey_answer_key_page (main.py:15993)
- survey_edit_page (main.py:15355)
- survey_submit (main.py:15171)
- survey_write_page (main.py:14724)

## survey_response (10개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:18799)
- master_survey_list_page (main.py:15631)
- master_survey_responses_delete (main.py:17500)
- master_survey_responses_export (main.py:17519)
- master_survey_responses_page (main.py:16993)
- master_survey_responses_request_resubmit (main.py:17289)
- survey_edit_page (main.py:15355)
- survey_edit_submit (main.py:15573)
- survey_list_page (main.py:14611)
- survey_submit (main.py:15171)

## survey_score_legend (4개 함수)

- master_survey_create (main.py:16069)
- master_survey_duplicate (main.py:16162)
- survey_edit_page (main.py:15355)
- survey_write_page (main.py:14724)

## survey_section (8개 함수)

- master_survey_duplicate (main.py:16162)
- master_survey_question_reorder (main.py:16866)
- master_survey_questions_page (main.py:16243)
- master_survey_section_delete (main.py:16944)
- master_survey_section_save (main.py:16912)
- survey_answer_key_page (main.py:15993)
- survey_edit_page (main.py:15355)
- survey_write_page (main.py:14724)

## survey_target_list (5개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:18799)
- master_survey_responses_export (main.py:17519)
- master_survey_responses_page (main.py:16993)
- master_survey_target_list_clear (main.py:17489)
- master_survey_target_list_upload (main.py:17309)

## system_settings (48개 함수)

- _apply_hq_targets (main.py:73)
- _cl_branch_on_set (main.py:35764)
- _cl_setting_on (main.py:35743)
- _cl_setting_set (main.py:35750)
- _compute_purchase_order_candidates (main.py:23634)
- _cron_failure_notifications_enabled (main.py:40653)
- _cron_job_enabled (main.py:40793)
- _cron_source_custom (main.py:40821)
- _freshness_should_alert (main.py:37103)
- _ns_teams_enabled (main.py:19790)
- _pagedesc_fetch (main.py:3995)
- _process_product_master_csv_text (main.py:37368)
- _process_vendor_master_csv_text (main.py:37614)
- _sales_rolling_set_status (main.py:29164)
- _sc_branch_on_set (main.py:10289)
- _sc_setting_on (main.py:10200)
- _sc_setting_text (main.py:10217)
- _scan_probe_enabled (main.py:12731)
- _select_stocktake_items (main.py:27929)
- _stocktake_send_announce (main.py:27878)
- api_page_desc (main.py:9618)
- closing_notify_toggle_branch_all (main.py:36030)
- column_defaults_save (main.py:3908)
- cron_check_new_purchase (main.py:18940)
- cron_check_qr_raw_mismatch (main.py:18878)
- cron_closing_reminder (main.py:36182)
- cron_fallback_status (main.py:37177)
- cron_send_eod_alert (main.py:19360)
- cron_send_unsubmitted_reminder (main.py:18726)
- cron_stock_closing_reminder (main.py:10862)
- master_cron_manage_page (main.py:40897)
- master_cron_manage_source_url (main.py:41374)
- master_cron_manage_toggle (main.py:41339)
- master_notification_settings_page (main.py:19719)
- master_teams_webhook_page (main.py:19905)
- master_test_eod_alert (main.py:19168)
- master_toggle_eod_alert (main.py:19245)
- master_toggle_eod_alert_test (main.py:19273)
- master_toggle_purchase_new_teams (main.py:19692)
- master_toggle_qr_raw_mismatch_teams (main.py:19665)

## tbody (1개 함수)

- _stmt_detail_html (main.py:42082)

## td (2개 함수)

- _closing_cash_html (main.py:31295)
- notice_list_page (main.py:986)

## teams_custom_channel (5개 함수)

- cron_send_scheduled_messages (main.py:18680)
- master_custom_channel_add (main.py:18551)
- master_custom_channel_broadcast (main.py:18587)
- master_custom_channel_delete (main.py:18571)
- master_custom_channel_page (main.py:18307)

## teams_draft_message (4개 함수)

- master_draft_delete (main.py:20867)
- master_draft_list (main.py:20825)
- master_draft_save (main.py:20839)
- master_teams_webhook_page (main.py:19905)

## teams_scheduled_message (11개 함수)

- cron_send_scheduled_messages (main.py:18680)
- master_branch_schedule_add (main.py:20737)
- master_branch_schedule_delete (main.py:20812)
- master_branch_schedule_edit (main.py:20787)
- master_branch_schedule_list (main.py:20762)
- master_branch_schedule_toggle (main.py:20775)
- master_custom_channel_page (main.py:18307)
- master_schedule_add (main.py:18617)
- master_schedule_delete (main.py:18666)
- master_schedule_toggle (main.py:18651)
- master_teams_webhook_page (main.py:19905)

## teams_send_log (3개 함수)

- master_webhook_send_log_page (main.py:17687)
- send_teams_notification (main.py:5598)
- send_teams_notification_to_url (main.py:5553)

## teams_webhook (3개 함수)

- master_teams_webhook_page (main.py:19905)
- master_teams_webhook_save (main.py:20557)
- send_teams_notification (main.py:5598)

## trusted_devices (11개 함수)

- _my_security_page (main.py:5439)
- _retire_same_named_active_devices (main.py:5200)
- active_device_count (auth/device.py:239)
- create_trusted_device (auth/device.py:186)
- device_counts_by_login (auth/device.py:249)
- get_device_by_token (auth/device.py:210)
- get_session (auth/login.py:359)
- list_devices (auth/device.py:270)
- my_security_revoke (main.py:5519)
- revoke_device (auth/device.py:279)
- touch_device (auth/device.py:227)

## urllib (22개 함수)

- _build_scan_url (main.py:11618)
- _closing_back_url (main.py:30721)
- _closing_branch_compare_html (main.py:31925)
- _sc_adjust_cell (main.py:5995)
- api_popose_po_export (main.py:10043)
- closing_cash_book_xlsx (main.py:33582)
- closing_changes_page (main.py:32480)
- closing_guide_file (main.py:34574)
- closing_image_delete (main.py:34996)
- closing_page (main.py:31994)
- master_daily_stocktake_export (main.py:9907)
- master_qr_generate_bulk (main.py:39356)
- master_survey_responses_export (main.py:17519)
- master_vendor_eval_export (main.py:14295)
- purchase_order_preview_export (main.py:38755)
- purchase_order_verify_export (main.py:39326)
- purchase_tracking_status_export (main.py:27075)
- safety_stock_compare_export (main.py:40044)
- safety_stock_compare_page (main.py:39701)
- safety_stock_tracking_export (main.py:24479)
- statement_check_export (main.py:43133)
- stock_closing_status_page (main.py:10926)

## vendor_evaluation_answer (8개 함수)

- eval_criteria_delete (main.py:21088)
- eval_criteria_option_delete (main.py:21151)
- master_vendor_eval_export (main.py:14295)
- master_vendor_eval_page (main.py:14045)
- vendor_eval_edit_page (main.py:13738)
- vendor_eval_edit_submit (main.py:13884)
- vendor_eval_history (main.py:13663)
- vendor_eval_submit (main.py:13592)

## vendor_evaluation_v2 (14개 함수)

- _vendor_eval_completed_target_count (main.py:373)
- master_vendor_eval_delete (main.py:14252)
- master_vendor_eval_delete_all (main.py:14270)
- master_vendor_eval_export (main.py:14295)
- master_vendor_eval_page (main.py:14045)
- master_vendor_eval_request_resubmit (main.py:14235)
- master_vendor_eval_summary (main.py:14359)
- vendor_eval_edit_page (main.py:13738)
- vendor_eval_edit_submit (main.py:13884)
- vendor_eval_history (main.py:13663)
- vendor_eval_page (main.py:13356)
- vendor_eval_reeval_next (main.py:13948)
- vendor_eval_reeval_start (main.py:13719)
- vendor_eval_submit (main.py:13592)

## vendor_master (8개 함수)

- _demo_purchase_rows (main.py:493)
- _process_vendor_master_csv_text (main.py:37614)
- _vendor_eval_target_vendor_count (main.py:366)
- init_db (main.py:2419)
- master_page (main.py:21796)
- vendor_master_add (main.py:14570)
- vendor_master_delete (main.py:14594)
- vendor_master_page (main.py:14474)
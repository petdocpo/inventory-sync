# 테이블별 사용 함수


## accounts (18개 함수)

- _create_device_auto_session (main.py:5044)
- _device_branch_choices (main.py:4935)
- _security_page_html (main.py:21227)
- add_branch (auth/login.py:150)
- authenticate (auth/login.py:262)
- delete_branch (auth/login.py:221)
- get_branches (auth/login.py:128)
- get_session (auth/login.py:343)
- init_auth_db (auth/login.py:53)
- master_notice_list (main.py:1137)
- master_security_issue_code (main.py:21379)
- master_stocktake_detail_page (main.py:27742)
- master_stocktake_page (main.py:27633)
- master_stocktake_result_page (main.py:28006)
- master_stocktake_result_resubmit (main.py:28189)
- master_stocktake_save (main.py:27958)
- master_view_as (main.py:21402)
- update_branch_account (auth/login.py:177)

## adjustment_log (5개 함수)

- _apply_hq_targets (main.py:74)
- adjust_delete_all_logs (main.py:12830)
- adjust_delete_logs (main.py:12803)
- adjust_get (main.py:12522)
- adjust_post (main.py:12770)

## auto_login_tokens (2개 함수)

- create_auto_login_token (auth/login.py:406)
- get_auto_login_info (auth/login.py:418)

## calendar (3개 함수)

- _cash_book_collect (main.py:32744)
- closing_cash_book_page (main.py:32925)
- closing_cash_book_xlsx (main.py:33047)

## cand (1개 함수)

- _po_get_unregistered_products (main.py:25534)

## cash_daily_movements (2개 함수)

- _closing_cash_carry (main.py:30736)
- _payment_upsert_cash_movement (main.py:30015)

## class (10개 함수)

- _closing_cash_html (main.py:30855)
- _po_verify_render_section (main.py:38297)
- closing_cash_book_page (main.py:32925)
- master_notice_detail (main.py:1360)
- master_notice_list (main.py:1137)
- notice_list_page (main.py:959)
- purchase_order_product_settings_page (main.py:24416)
- safety_stock_compare_page (main.py:38902)
- safety_stock_page (main.py:39349)
- safety_stock_tracking_page (main.py:23969)

## closing_cash (5개 함수)

- _cash_book_collect (main.py:32744)
- _closing_cash_carry (main.py:30736)
- _closing_cash_load (main.py:30715)
- closing_cash_save (main.py:32613)
- closing_page (main.py:31486)

## closing_cash_lines (5개 함수)

- _cash_book_collect (main.py:32744)
- _closing_cash_carry (main.py:30736)
- _closing_cash_load (main.py:30715)
- closing_cash_save (main.py:32613)
- closing_page (main.py:31486)

## closing_change_records (1개 함수)

- _capture_closing_change_record (main.py:31922)

## closing_guide_files (4개 함수)

- _closing_guide_bar (main.py:31107)
- closing_guide_file (main.py:33820)
- closing_guide_upload (main.py:33684)
- closing_guide_view (main.py:33738)

## closing_issues (1개 함수)

- closing_save (main.py:33146)

## closing_memos (2개 함수)

- _closing_get_memos (main.py:30681)
- _closing_save_memo (main.py:30688)

## closing_row_orders (2개 함수)

- _closing_row_order (main.py:30405)
- closing_row_order_save (main.py:32458)

## closing_saves (8개 함수)

- _cl_notify_targets (main.py:35027)
- _closing_get_save (main.py:30672)
- _closing_verify_current (main.py:34492)
- _security_page_html (main.py:21227)
- closing_changes_page (main.py:31945)
- closing_page (main.py:31486)
- closing_save (main.py:33146)
- cron_closing_changes_capture (main.py:35381)

## collections (2개 함수)

- _capture_safety_stock_snapshot (main.py:23705)
- _closing_verify_day_diff (main.py:34526)

## cron_failure_log (3개 함수)

- _cron_last_failure (main.py:40059)
- cron_failure_log_page (main.py:39887)
- report_cron_failure (main.py:39852)

## daily_stocktake_drafts (2개 함수)

- api_daily_stocktake_draft_get (main.py:9236)
- api_daily_stocktake_draft_post (main.py:9276)

## daily_stocktake_lines (6개 함수)

- _dst_missing_items (main.py:8958)
- _dst_write_counts (main.py:8878)
- daily_stocktake_delete (main.py:9356)
- daily_stocktake_page (main.py:7116)
- init_db (main.py:2386)
- master_daily_stocktake_export (main.py:9685)

## daily_stocktake_saves (10개 함수)

- _dst_get_or_create_save (main.py:8853)
- _dst_write_counts (main.py:8878)
- api_daily_stocktake_status (main.py:9184)
- daily_stocktake_close (main.py:9058)
- daily_stocktake_delete (main.py:9356)
- daily_stocktake_page (main.py:7116)
- daily_stocktake_reopen (main.py:9135)
- init_db (main.py:2386)
- master_daily_stocktake_export (main.py:9685)
- master_daily_stocktake_page (main.py:9504)

## data (17개 함수)

- _closing_branch_compare_html (main.py:31417)
- _closing_receipt_form_html (main.py:32228)
- _closing_verify_compare_html (main.py:31338)
- closing_changes_page (main.py:31945)
- closing_page (main.py:31486)
- closing_payments_page (main.py:34289)
- closing_verify_page (main.py:34601)
- closing_verify_preview (main.py:34656)
- daily_stocktake_page (main.py:7116)
- daily_stocktake_test (main.py:8632)
- master_daily_stocktake_page (main.py:9504)
- purchase_order_preview_page (main.py:24160)
- purchase_order_settings_guide (main.py:25197)
- stock_closing_page (main.py:5842)
- stock_closing_status_page (main.py:10704)
- stock_closing_verify (main.py:6353)
- stock_closing_verify_sample (main.py:6574)

## datetime (88개 함수)

- _auto_safety_daily_stats (main.py:23231)
- _backfill_safety_stock_snapshots (main.py:23844)
- _capture_closing_change_record (main.py:31922)
- _capture_stock_reflect_record (main.py:35342)
- _capture_stock_snapshot_on_input (main.py:29720)
- _cash_book_collect (main.py:32744)
- _cleanup_orphan_inventory (main.py:26976)
- _cleanup_sales_retention (main.py:28683)
- _closing_cash_carry (main.py:30736)
- _closing_cash_html (main.py:30855)
- _compute_purchase_tracking_snapshot (main.py:35668)
- _compute_safety_recommendations (main.py:38645)
- _db_admin_collect_overview (main.py:21946)
- _demo_purchase_rows (main.py:477)
- _dst_validate_common (main.py:8979)
- _eod_alert_candidates (main.py:18711)
- _fallback_sweep_stale (main.py:27191)
- _fetch_and_process_purchase_records_csv (main.py:35870)
- _hours_ago (main.py:40070)
- _hq_today (main.py:69)
- _kst_now (main.py:37841)
- _kst_today (main.py:13028)
- _now (auth/device.py:25)
- _payment_backfill_snapshots (main.py:30228)
- _payment_cleanup_old_records (main.py:29349)
- _payment_freshness (main.py:29232)
- _payment_parse_kst_ts (main.py:29532)
- _payment_parse_s3_lm (main.py:29543)
- _payment_refresh_start_snapshot (main.py:30069)
- _safety_compare_load (main.py:38751)
- _safety_stock_dormant_sweep (main.py:23173)
- _sales_rolling_dates (main.py:28713)
- _sc_day_flows (main.py:5652)
- _sc_match_flows (main.py:5719)
- _security_page_html (main.py:21227)
- _select_stocktake_items (main.py:27491)
- _stock_closing_editable_dates (main.py:5506)
- _stock_closing_live_items (main.py:5513)
- _sync_payment_latest (main.py:29553)
- _sync_payment_records (main.py:29375)

## device_auth_pending (4개 함수)

- consume_pending_login (auth/device.py:320)
- create_pending_login (auth/device.py:292)
- get_pending_login (auth/device.py:308)
- increment_pending_attempt (auth/device.py:327)

## device_registration_codes (2개 함수)

- create_registration_code (auth/device.py:133)
- verify_registration_code (auth/device.py:152)

## email (3개 함수)

- _payment_freshness (main.py:29232)
- _payment_parse_s3_lm (main.py:29543)
- send_email (main.py:39810)

## eod_alert_exclusion (4개 함수)

- _eod_alert_candidates (main.py:18711)
- purchase_order_eod_exception_list (main.py:26332)
- purchase_order_eod_exception_save (main.py:26346)
- purchase_order_product_settings_page (main.py:24416)

## eod_alert_log (2개 함수)

- _eod_alert_candidates (main.py:18711)
- cron_send_eod_alert (main.py:19033)

## eval_criteria (11개 함수)

- eval_criteria_add (main.py:20716)
- eval_criteria_delete (main.py:20761)
- eval_criteria_option_add (main.py:20798)
- eval_criteria_page (main.py:20556)
- eval_criteria_toggle (main.py:20784)
- eval_criteria_update_info (main.py:20740)
- master_vendor_eval_export (main.py:13972)
- master_vendor_eval_page (main.py:13724)
- vendor_eval_edit_page (main.py:13417)
- vendor_eval_history (main.py:13342)
- vendor_eval_page (main.py:13035)

## eval_criteria_option (8개 함수)

- eval_criteria_option_add (main.py:20798)
- eval_criteria_option_delete (main.py:20824)
- eval_criteria_option_edit (main.py:20850)
- eval_criteria_page (main.py:20556)
- vendor_eval_edit_page (main.py:13417)
- vendor_eval_edit_submit (main.py:13563)
- vendor_eval_page (main.py:13035)
- vendor_eval_submit (main.py:13271)

## fallback_payloads (8개 함수)

- _fallback_discard (main.py:27176)
- _fallback_peek (main.py:27159)
- _fallback_put (main.py:27125)
- _fallback_sweep_stale (main.py:27191)
- _fallback_take (main.py:27140)
- _payment_live_local_health (main.py:29297)
- cron_fallback_status (main.py:36394)
- master_cron_manage_page (main.py:40079)

## fastapi (39개 함수)

- _dst_draft_scope (main.py:9216)
- _dst_parse_counts (main.py:8798)
- _dst_parse_locs (main.py:8826)
- _dst_validate_common (main.py:8979)
- _generate_app_icon (main.py:20994)
- api_daily_stocktake_draft_get (main.py:9236)
- api_daily_stocktake_draft_post (main.py:9276)
- api_daily_stocktake_status (main.py:9184)
- api_page_desc (main.py:9396)
- api_presence_heartbeat (main.py:9432)
- api_presence_list (main.py:9477)
- closing_guide_file (main.py:33820)
- closing_guide_official (main.py:33806)
- closing_image (main.py:33651)
- closing_notify_toggle (main.py:35229)
- closing_notify_toggle_branch (main.py:35254)
- closing_notify_toggle_branch_all (main.py:35276)
- closing_reminder_test (main.py:35311)
- daily_stocktake_close (main.py:9058)
- daily_stocktake_delete (main.py:9356)
- daily_stocktake_reopen (main.py:9135)
- daily_stocktake_save (main.py:9009)
- inquiry_photo (main.py:34151)
- pwa_manifest (main.py:20921)
- pwa_service_worker (main.py:20938)
- qr_download (main.py:11464)
- scan_probe (main.py:12437)
- stock_closing_notify_desc (main.py:10179)
- stock_closing_notify_toggle (main.py:10143)
- stock_closing_notify_toggle_branch (main.py:10210)
- stock_closing_notify_toggle_branch_all (main.py:10272)
- stock_closing_reminder_test (main.py:10602)
- stock_closing_request (main.py:10309)
- stock_closing_request_test (main.py:10564)
- stock_closing_save (main.py:6804)
- ui_fonts (main.py:21159)
- ui_mock_preview (main.py:21024)
- ui_preview (main.py:21061)
- ui_v2_css (main.py:21052)

## hq_bonus_log (2개 함수)

- _apply_hq_targets (main.py:74)
- init_db (main.py:2386)

## html (35개 함수)

- _cash_book_rows_html (main.py:32880)
- _cl_notify_panel (main.py:35161)
- _closing_box (main.py:31470)
- _closing_branch_compare_html (main.py:31417)
- _closing_cash_html (main.py:30855)
- _closing_compare_table_html (main.py:31222)
- _closing_guide_bar (main.py:31107)
- _closing_receipt_form_html (main.py:32228)
- _closing_stat_chip (main.py:30301)
- _closing_status_card (main.py:30291)
- _closing_verify_compare_html (main.py:31338)
- _closing_verify_example_html (main.py:34579)
- _device_profile_form_fields (main.py:5003)
- _device_verify_html (main.py:5206)
- _my_security_page (main.py:5268)
- _po_verify_export_form_html (main.py:38369)
- _po_verify_page_html (main.py:38331)
- _po_verify_render_section (main.py:38297)
- _purchase_record_status_badge (main.py:641)
- _security_page_html (main.py:21227)
- closing_cash_book_page (main.py:32925)
- closing_changes_page (main.py:31945)
- closing_guide_view (main.py:33738)
- closing_page (main.py:31486)
- closing_payments_page (main.py:34289)
- closing_receipt_view (main.py:34186)
- closing_verify_page (main.py:34601)
- closing_verify_preview (main.py:34656)
- inquiry_page (main.py:33863)
- master_cron_manage_page (main.py:40079)
- master_inquiries_page (main.py:34040)
- master_login_history_page (main.py:17468)
- purchase_history_page (main.py:2230)
- purchase_order_settings_guide (main.py:25197)
- safety_stock_compare_page (main.py:38902)

## id (3개 함수)

- _stmt_detail_html (main.py:41261)
- master_db_admin_page (main.py:22290)
- purchase_tracking_status_page (main.py:26372)

## if (8개 함수)

- _capture_stock_reflect_record (main.py:35342)
- _ensure_closing_change_records (main.py:31913)
- authenticate (auth/login.py:262)
- cron_cleanup_old_data (main.py:760)
- ensure_rollup_tables (rollup_actuals.py:18)
- init_auth_db (auth/login.py:53)
- init_db (main.py:2386)
- init_device_auth_db (auth/device.py:54)

## in (3개 함수)

- _db_admin_build_metric_jobs (main.py:21868)
- _db_admin_collect_overview (main.py:21946)
- cron_cleanup_old_data (main.py:760)

## information_schema (1개 함수)

- _db_admin_collect_overview (main.py:21946)

## input (2개 함수)

- _closing_cash_html (main.py:30855)
- purchase_order_product_settings_page (main.py:24416)

## inquiries (5개 함수)

- inquiry_page (main.py:33863)
- inquiry_photo (main.py:34151)
- inquiry_submit (main.py:33946)
- master_inquiries_page (main.py:34040)
- master_inquiries_read (main.py:34125)

## inquiry_photos (3개 함수)

- inquiry_photo (main.py:34151)
- inquiry_submit (main.py:33946)
- master_inquiries_page (main.py:34040)

## inventory (21개 함수)

- _capture_stock_snapshot_on_input (main.py:29720)
- _cleanup_orphan_inventory (main.py:26976)
- _daily_stocktake_items (main.py:7035)
- _fetch_and_process_s3_csv (main.py:27206)
- _process_raw_upload (main.py:37137)
- _process_raw_upload_master (main.py:36960)
- _safety_stock_dormant_sweep (main.py:23173)
- _stock_closing_live_items (main.py:5513)
- _take_stock_snapshot (main.py:29764)
- adjust_quantity (main.py:11796)
- api_qty (main.py:12845)
- cron_check_qr_raw_mismatch (main.py:18551)
- dashboard (main.py:10830)
- inventory_delete_selected (main.py:11291)
- inventory_page (main.py:11127)
- master_data_add (main.py:22697)
- master_data_upload (main.py:22745)
- master_stocktake_detail_page (main.py:27742)
- master_test_qr_raw_mismatch (main.py:19217)
- qr_init_upload (main.py:37647)
- qr_init_upload_ajax (main.py:37581)

## inventory_orphan_cleanup_log (2개 함수)

- _cleanup_orphan_inventory (main.py:26976)
- _log_row (main.py:27060)

## io (5개 함수)

- master_stocktake_result_export (main.py:28248)
- master_survey_target_list_upload (main.py:16984)
- purchase_order_product_master_upload (main.py:26167)
- safety_stock_compare_export (main.py:39245)
- safety_stock_upload (main.py:39708)

## items (22개 함수)

- _demo_purchase_rows (main.py:477)
- _do_scan_and_log (main.py:12197)
- _fetch_and_process_s3_csv (main.py:27206)
- _process_raw_upload (main.py:37137)
- _process_raw_upload_master (main.py:36960)
- _scan_get_core (main.py:11963)
- adjust_get (main.py:12522)
- adjust_post (main.py:12770)
- adjust_quantity (main.py:11796)
- generate_qr_image (main.py:11503)
- is_item_consumable (main.py:182)
- master_data_add (main.py:22697)
- master_data_delete_all (main.py:22830)
- master_data_delete_selected (main.py:22809)
- master_data_page (main.py:22528)
- master_data_upload (main.py:22745)
- master_page (main.py:21445)
- master_qr_generate_bulk (main.py:38557)
- qr_download (main.py:11464)
- qr_page (main.py:11526)
- scan_dup (main.py:12055)
- scan_post (main.py:12476)

## l (1개 함수)

- _sync_item_names_by_code (main.py:26925)

## login_history (2개 함수)

- create_session (auth/login.py:326)
- master_login_history_page (main.py:17468)

## login_security (1개 함수)

- authenticate (auth/login.py:262)

## menu_permission (3개 함수)

- get_menu_permissions (auth/login.py:437)
- has_menu_permission (auth/login.py:424)
- set_menu_permission (auth/login.py:448)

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

- master_notice_create (main.py:1336)
- master_notice_delete (main.py:1577)
- master_notice_detail (main.py:1360)
- master_notice_list (main.py:1137)
- master_notice_update (main.py:1552)
- notice_detail_page (main.py:1006)
- notice_list_page (main.py:959)
- notice_popup_check (main.py:1080)

## notice_popup_dismiss (3개 함수)

- master_notice_delete (main.py:1577)
- notice_popup_check (main.py:1080)
- notice_popup_dismiss (main.py:1108)

## notice_read_log (6개 함수)

- master_notice_delete (main.py:1577)
- master_notice_detail (main.py:1360)
- master_notice_list (main.py:1137)
- notice_detail_page (main.py:1006)
- notice_list_page (main.py:959)
- notice_mark_read (main.py:1059)

## notification_events (1개 함수)

- send_push_notification (main.py:900)

## on (1개 함수)

- init_db (main.py:2386)

## openpyxl (10개 함수)

- _build_po_verify_excel (main.py:38387)
- _build_purchase_order_excel (main.py:37871)
- _parse_sales_xlsx (main.py:28868)
- master_daily_stocktake_export (main.py:9685)
- master_stocktake_result_export (main.py:28248)
- master_survey_responses_export (main.py:17194)
- master_vendor_eval_export (main.py:13972)
- purchase_tracking_status_export (main.py:26705)
- safety_stock_compare_export (main.py:39245)
- statement_check_export (main.py:42312)

## order_cycle_vendor_rule (4개 함수)

- _compute_purchase_order_candidates (main.py:23274)
- purchase_order_product_settings_page (main.py:24416)
- purchase_order_vendor_rule_delete (main.py:26151)
- purchase_order_vendor_rule_save (main.py:26102)

## order_policy (1개 함수)

- _parse_order_cycle (main.py:25695)

## page_presence (2개 함수)

- api_presence_heartbeat (main.py:9432)
- api_presence_list (main.py:9477)

## payment_day_snapshots (9개 함수)

- _closing_load_all (main.py:30334)
- _payment_available_branch_names (main.py:30221)
- _payment_available_dates (main.py:30214)
- _payment_insert_snapshot (main.py:30029)
- _payment_refresh_start_snapshot (main.py:30069)
- _payment_rows_for_date (main.py:30175)
- _payment_snapshot_row (main.py:30046)
- _security_page_html (main.py:21227)
- cron_backfill_payment_snapshots (main.py:845)

## payment_records (23개 함수)

- _cash_book_collect (main.py:32744)
- _cl_notify_panel (main.py:35161)
- _cl_notify_targets (main.py:35027)
- _closing_cash_carry (main.py:30736)
- _closing_guess_guardians (main.py:30619)
- _closing_load_all (main.py:30334)
- _closing_mslot_groups (main.py:31316)
- _closing_payment_fingerprint (main.py:30442)
- _closing_resolve_branch (main.py:30314)
- _closing_verify_current (main.py:34492)
- _payment_available_branch_names (main.py:30221)
- _payment_available_dates (main.py:30214)
- _payment_backfill_snapshots (main.py:30228)
- _payment_capture_start_snapshot (main.py:30121)
- _payment_cleanup_old_records (main.py:29349)
- _payment_create_final_snapshots (main.py:30136)
- _payment_live_rows (main.py:29987)
- _payment_rows_for_date (main.py:30175)
- _save_payment_rows (main.py:29147)
- closing_changes_page (main.py:31945)
- closing_page (main.py:31486)
- cron_backfill_payment_snapshots (main.py:845)
- master_cron_manage_page (main.py:40079)

## payment_slot_state (1개 함수)

- _save_payment_rows (main.py:29147)

## payment_sync_log (9개 함수)

- _payment_cleanup_old_records (main.py:29349)
- _payment_live_local_health (main.py:29297)
- _payment_log_insert (main.py:29277)
- _payment_prev_success (main.py:29213)
- closing_page (main.py:31486)
- closing_verify_page (main.py:34601)
- cron_check_external_data_freshness (main.py:36343)
- cron_fallback_status (main.py:36394)
- master_cron_manage_page (main.py:40079)

## permission_template (2개 함수)

- get_permission_templates (auth/login.py:459)
- save_permission_template (auth/login.py:480)

## permission_template_item (2개 함수)

- get_template_items (auth/login.py:469)
- save_permission_template (auth/login.py:480)

## pg_stat_user_tables (1개 함수)

- _db_admin_collect_overview (main.py:21946)

## pil (3개 함수)

- _compress_image_for_teams_upload (main.py:20265)
- _generate_app_icon (main.py:20994)
- generate_qr_bytes (main.py:11365)

## product_lead_time (1개 함수)

- _process_lead_time_upload (main.py:35775)

## product_master (31개 함수)

- _cleanup_orphan_inventory (main.py:26976)
- _compute_purchase_order_candidates (main.py:23274)
- _compute_purchase_tracking_snapshot (main.py:35668)
- _compute_safety_recommendations (main.py:38645)
- _daily_stocktake_pm_map (main.py:6982)
- _demo_purchase_rows (main.py:477)
- _eod_alert_candidates (main.py:18711)
- _fetch_and_process_purchase_records_csv (main.py:35870)
- _item_cost_map (rollup_actuals.py:109)
- _po_get_unregistered_products (main.py:25534)
- _po_load_product_info (main.py:37852)
- _po_resolve_item_code (main.py:26267)
- _po_verify_build_context (main.py:38180)
- _process_product_master_csv_text (main.py:36580)
- _process_purchase_records_upload (main.py:35571)
- _set_manual_safety_override (main.py:25711)
- _set_min_safety_qty (main.py:25668)
- _set_order_cycle (main.py:25734)
- _stmt_products (main.py:40987)
- init_db (main.py:2386)
- is_item_consumable (main.py:182)
- purchase_order_product_master_bulk_apply (main.py:25993)
- purchase_order_product_master_bulk_save (main.py:25897)
- purchase_order_product_master_hide (main.py:26055)
- purchase_order_product_master_register_new (main.py:25601)
- purchase_order_product_master_save (main.py:25795)
- purchase_order_product_master_unhide_item (main.py:26078)
- purchase_order_product_master_upload (main.py:26167)
- purchase_order_product_settings_page (main.py:24416)
- purchase_order_settings_guide (main.py:25197)
- purchase_tracking_page (main.py:22842)

## psycopg2 (1개 함수)

- _capture_safety_stock_snapshot (main.py:23705)

## pull_requests (4개 함수)

- _create_pull_request (main.py:36123)
- cron_pull_request_complete (main.py:36207)
- cron_pull_request_pending (main.py:36176)
- master_pull_request_status (main.py:40464)

## purchase_approvals (2개 함수)

- cron_upload_purchase_approvals (main.py:36234)
- master_purchase_approvals_data (main.py:40489)

## purchase_order_monthly_exception (5개 함수)

- _compute_purchase_order_candidates (main.py:23274)
- purchase_order_monthly_exception_list (main.py:26278)
- purchase_order_monthly_exception_save (main.py:26298)
- purchase_order_product_settings_page (main.py:24416)
- purchase_order_settings_guide (main.py:25197)

## purchase_records (19개 함수)

- _compute_purchase_order_candidates (main.py:23274)
- _compute_purchase_tracking_snapshot (main.py:35668)
- _daily_stocktake_pm_map (main.py:6982)
- _eod_alert_candidates (main.py:18711)
- _fetch_and_process_purchase_records_csv (main.py:35870)
- _po_get_unregistered_products (main.py:25534)
- _process_purchase_records_upload (main.py:35571)
- _safety_stock_dormant_sweep (main.py:23173)
- _stmt_fetch_orders (main.py:41076)
- cron_check_external_data_freshness (main.py:36343)
- cron_fallback_status (main.py:36394)
- fetch_new_purchase_records_since (main.py:616)
- fetch_purchase_records (main.py:561)
- init_db (main.py:2386)
- master_cron_manage_page (main.py:40079)
- purchase_tracking_page (main.py:22842)
- purchase_tracking_status_export (main.py:26705)
- purchase_tracking_status_page (main.py:26372)
- recompute_month (rollup_actuals.py:134)

## purchase_tracking_snapshot (4개 함수)

- _compute_purchase_tracking_snapshot (main.py:35668)
- purchase_tracking_history_page (main.py:26818)
- purchase_tracking_status_export (main.py:26705)
- purchase_tracking_status_page (main.py:26372)

## push_notification_settings (4개 함수)

- push_get_settings (main.py:2180)
- push_subscribe (main.py:2125)
- push_update_settings (main.py:2202)
- send_push_notification (main.py:900)

## push_subscriptions (4개 함수)

- push_get_settings (main.py:2180)
- push_subscribe (main.py:2125)
- push_update_settings (main.py:2202)
- send_push_notification (main.py:900)

## pypdf (1개 함수)

- _stmt_parse_pdf (main.py:40909)

## pywebpush (1개 함수)

- send_push_notification (main.py:900)

## qna_answer (7개 함수)

- master_qna_answer (main.py:2097)
- master_qna_delete (main.py:2084)
- master_qna_detail (main.py:1997)
- qna_delete (main.py:1933)
- qna_detail_page (main.py:1754)
- qna_edit_form (main.py:1831)
- qna_edit_submit (main.py:1900)

## qna_post (10개 함수)

- master_qna_answer (main.py:2097)
- master_qna_delete (main.py:2084)
- master_qna_detail (main.py:1997)
- master_qna_list (main.py:1958)
- qna_delete (main.py:1933)
- qna_detail_page (main.py:1754)
- qna_edit_form (main.py:1831)
- qna_edit_submit (main.py:1900)
- qna_list_page (main.py:1595)
- qna_write_submit (main.py:1700)

## qr_init_log (2개 함수)

- qr_init_upload (main.py:37647)
- qr_init_upload_ajax (main.py:37581)

## raw_inventory (25개 함수)

- _capture_stock_snapshot_on_input (main.py:29720)
- _cleanup_orphan_inventory (main.py:26976)
- _eod_alert_candidates (main.py:18711)
- _fetch_and_process_s3_csv (main.py:27206)
- _po_get_unregistered_products (main.py:25534)
- _process_raw_upload (main.py:37137)
- _process_raw_upload_master (main.py:36960)
- _raw_inventory_map_asof (main.py:23802)
- _select_stocktake_items (main.py:27491)
- _sync_item_names_by_code (main.py:26925)
- _take_stock_snapshot (main.py:29764)
- cron_check_external_data_freshness (main.py:36343)
- cron_fallback_status (main.py:36394)
- dashboard (main.py:10830)
- fetch_raw_inventory (main.py:5487)
- master_cron_manage_page (main.py:40079)
- master_data_add (main.py:22697)
- master_data_upload (main.py:22745)
- master_page (main.py:21445)
- master_stocktake_detail_page (main.py:27742)
- purchase_tracking_status_export (main.py:26705)
- purchase_tracking_status_page (main.py:26372)
- raw_branch_page (main.py:37335)
- raw_upload_clear (main.py:37311)
- raw_upload_page (main.py:24291)

## raw_inventory_history (3개 함수)

- _fetch_and_process_s3_csv (main.py:27206)
- _raw_inventory_map_asof (main.py:23802)
- stock_closing_verify (main.py:6353)

## receipt_entries (4개 함수)

- _closing_load_all (main.py:30334)
- _closing_save_receipt_groups (main.py:31159)
- closing_receipt_page (main.py:32271)
- closing_receipt_save (main.py:32319)

## receipt_entry_lines (4개 함수)

- _closing_load_all (main.py:30334)
- _closing_save_receipt_groups (main.py:31159)
- closing_receipt_page (main.py:32271)
- closing_receipt_save (main.py:32319)

## receipt_images (5개 함수)

- closing_image (main.py:33651)
- closing_image_delete (main.py:34242)
- closing_page (main.py:31486)
- closing_receipt_view (main.py:34186)
- closing_upload (main.py:33586)

## rollup_actuals (3개 함수)

- _save_sales_rows (main.py:28540)
- cron_rollup_monthly_actuals (main.py:35524)
- cron_sync_sales_latest (main.py:35499)

## rollup_dirty_month (2개 함수)

- mark_rollup_dirty (rollup_actuals.py:79)
- rollup_months (rollup_actuals.py:215)

## safety_stock (12개 함수)

- _compute_purchase_order_candidates (main.py:23274)
- _compute_safety_recommendations (main.py:38645)
- _eod_alert_candidates (main.py:18711)
- _po_get_unregistered_products (main.py:25534)
- _po_verify_build_context (main.py:38180)
- _safety_stock_dormant_sweep (main.py:23173)
- safety_stock_compare_apply (main.py:39098)
- safety_stock_delete (main.py:39771)
- safety_stock_delete_all (main.py:39792)
- safety_stock_page (main.py:39349)
- safety_stock_save (main.py:39671)
- safety_stock_upload (main.py:39708)

## safety_stock_change_log (1개 함수)

- safety_stock_compare_apply (main.py:39098)

## safety_stock_daily_snapshot (5개 함수)

- _capture_safety_stock_snapshot (main.py:23705)
- _safety_tracking_fetch (main.py:23875)
- _safety_tracking_summary (main.py:23950)
- init_db (main.py:2386)
- safety_stock_tracking_page (main.py:23969)

## safety_stock_dormant (1개 함수)

- _safety_stock_dormant_sweep (main.py:23173)

## sales_excluded_summary (4개 함수)

- _cleanup_sales_retention (main.py:28683)
- _known_excluded_names (main.py:28507)
- _save_sales_excluded (main.py:28517)
- _sync_sales_records (main.py:28611)

## sales_item_alias (2개 함수)

- _sales_alias_map (main.py:28451)
- init_db (main.py:2386)

## sales_records (13개 함수)

- _auto_safety_daily_stats (main.py:23231)
- _cleanup_sales_retention (main.py:28683)
- _compute_safety_recommendations (main.py:38645)
- _eod_alert_candidates (main.py:18711)
- _safety_compare_load (main.py:38751)
- _safety_stock_dormant_sweep (main.py:23173)
- _save_sales_rows (main.py:28540)
- _sc_day_flows (main.py:5652)
- _sync_sales_records (main.py:28611)
- cron_check_external_data_freshness (main.py:36343)
- cron_fallback_status (main.py:36394)
- master_cron_manage_page (main.py:40079)
- recompute_month (rollup_actuals.py:134)

## scan_log (12개 함수)

- _do_scan_and_log (main.py:12197)
- _sc_day_flows (main.py:5652)
- _scan_get_core (main.py:11963)
- _stock_closing_live_items (main.py:5513)
- _today_scan_out_map (main.py:52)
- dashboard (main.py:10830)
- master_sc_estimate_test (main.py:6640)
- scan_done (main.py:12228)
- scan_log_delete (main.py:20871)
- scan_log_delete_all (main.py:20899)
- scan_log_page (main.py:12865)
- scan_post (main.py:12476)

## scan_pending_confirm (3개 함수)

- _scan_get_core (main.py:11963)
- scan_confirm (main.py:12162)
- scan_dup (main.py:12055)

## scan_probe_log (1개 함수)

- scan_probe (main.py:12437)

## scan_view_log (2개 함수)

- _scan_log_view (main.py:11878)
- scan_done (main.py:12228)

## sessions (9개 함수)

- _view_as_readonly_guard (main.py:228)
- create_session (auth/login.py:326)
- delete_session (auth/login.py:399)
- get_session (auth/login.py:343)
- init_auth_db (auth/login.py:53)
- master_view_as (main.py:21402)
- master_view_as_exit (main.py:21427)
- my_security_enroll (main.py:5319)
- revoke_device (auth/device.py:279)

## set (33개 함수)

- _apply_hq_targets (main.py:74)
- _capture_safety_stock_snapshot (main.py:23705)
- _compute_purchase_tracking_snapshot (main.py:35668)
- _dst_write_counts (main.py:8878)
- _fetch_and_process_purchase_records_csv (main.py:35870)
- _fetch_and_process_s3_csv (main.py:27206)
- _freshness_should_alert (main.py:36325)
- _payment_upsert_cash_movement (main.py:30015)
- _process_lead_time_upload (main.py:35775)
- _process_product_master_csv_text (main.py:36580)
- _process_purchase_records_upload (main.py:35571)
- _process_raw_upload (main.py:37137)
- _process_raw_upload_master (main.py:36960)
- _process_vendor_master_csv_text (main.py:36826)
- _sales_rolling_set_status (main.py:28724)
- api_daily_stocktake_draft_post (main.py:9276)
- api_presence_heartbeat (main.py:9432)
- closing_cash_save (main.py:32613)
- cron_upload_purchase_approvals (main.py:36234)
- mark_rollup_dirty (rollup_actuals.py:79)
- master_data_add (main.py:22697)
- master_data_upload (main.py:22745)
- master_survey_target_list_upload (main.py:16984)
- notice_popup_dismiss (main.py:1108)
- purchase_order_product_master_save (main.py:25795)
- purchase_order_product_master_upload (main.py:26167)
- qr_init_upload (main.py:37647)
- qr_init_upload_ajax (main.py:37581)
- safety_stock_compare_apply (main.py:39098)
- safety_stock_save (main.py:39671)
- safety_stock_upload (main.py:39708)
- statement_check_alias_save (main.py:42463)
- upsert_suffix (db.py:81)

## sqlite_master (1개 함수)

- init_db (main.py:2386)

## starlette (1개 함수)

- _ui_v2_html_inject (main.py:283)

## statement_item_map (8개 함수)

- _stmt_alias_rows (main.py:41014)
- _stmt_import_file (main.py:42087)
- statement_check_alias_delete (main.py:42493)
- statement_check_alias_save (main.py:42463)
- statement_check_alias_update (main.py:42043)
- statement_check_aliases_page (main.py:41900)
- statement_check_export (main.py:42312)
- statement_check_save (main.py:42364)

## statement_rows (7개 함수)

- _stmt_compare (main.py:41133)
- _stmt_import_file (main.py:42087)
- statement_check_delete (main.py:42511)
- statement_check_export (main.py:42312)
- statement_check_month_page (main.py:41735)
- statement_check_page (main.py:41714)
- statement_check_save (main.py:42364)

## statement_uploads (8개 함수)

- _stmt_compare (main.py:41133)
- _stmt_detail_html (main.py:41261)
- _stmt_import_file (main.py:42087)
- statement_check_delete (main.py:42511)
- statement_check_export (main.py:42312)
- statement_check_month_page (main.py:41735)
- statement_check_page (main.py:41714)
- statement_check_save (main.py:42364)

## stock_closing_lines (6개 함수)

- _capture_stock_reflect_record (main.py:35342)
- init_db (main.py:2386)
- master_sc_estimate_test (main.py:6640)
- stock_closing_page (main.py:5842)
- stock_closing_save (main.py:6804)
- stock_closing_verify (main.py:6353)

## stock_closing_saves (11개 함수)

- _sc_mismatch_branches (main.py:10421)
- _sc_missing_branches (main.py:10381)
- _take_stock_snapshot (main.py:29764)
- cron_closing_changes_capture (main.py:35381)
- init_db (main.py:2386)
- master_sc_estimate_test (main.py:6640)
- stock_closing_page (main.py:5842)
- stock_closing_request (main.py:10309)
- stock_closing_save (main.py:6804)
- stock_closing_status_page (main.py:10704)
- stock_closing_verify (main.py:6353)

## stock_daily_snapshot (4개 함수)

- _capture_stock_snapshot_on_input (main.py:29720)
- _stock_closing_live_items (main.py:5513)
- _take_stock_snapshot (main.py:29764)
- stock_closing_save (main.py:6804)

## stock_reflect_records (1개 함수)

- _capture_stock_reflect_record (main.py:35342)

## stocktake_excluded_items (1개 함수)

- _select_stocktake_items (main.py:27491)

## stocktake_record (8개 함수)

- master_stocktake_detail_page (main.py:27742)
- master_stocktake_page (main.py:27633)
- master_stocktake_result_delete (main.py:28227)
- master_stocktake_result_export (main.py:28248)
- master_stocktake_result_page (main.py:28006)
- master_stocktake_result_resubmit (main.py:28189)
- master_stocktake_result_update (main.py:28161)
- master_stocktake_save (main.py:27958)

## stocktake_selection (4개 함수)

- _select_stocktake_items (main.py:27491)
- master_stocktake_detail_page (main.py:27742)
- master_stocktake_page (main.py:27633)
- master_stocktake_result_page (main.py:28006)

## style (15개 함수)

- _my_security_page (main.py:5268)
- _security_page_html (main.py:21227)
- _stmt_detail_html (main.py:41261)
- _stmt_list_html (main.py:41600)
- daily_stocktake_guide (main.py:8550)
- daily_stocktake_page (main.py:7116)
- master_cron_manage_page (main.py:40079)
- master_custom_channel_page (main.py:17980)
- master_qna_list (main.py:1958)
- master_stocktake_result_page (main.py:28006)
- purchase_order_new_product_guide (main.py:25087)
- purchase_order_product_settings_page (main.py:24416)
- qna_list_page (main.py:1595)
- statement_check_aliases_page (main.py:41900)
- statement_check_month_page (main.py:41735)

## survey (17개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:18472)
- master_survey_answer_key_link (main.py:15619)
- master_survey_create (main.py:15746)
- master_survey_delete (main.py:15828)
- master_survey_duplicate (main.py:15839)
- master_survey_list_page (main.py:15308)
- master_survey_qr (main.py:15642)
- master_survey_questions_page (main.py:15920)
- master_survey_responses_export (main.py:17194)
- master_survey_responses_page (main.py:16670)
- master_survey_toggle (main.py:15783)
- master_survey_update_info (main.py:15796)
- survey_answer_key_page (main.py:15670)
- survey_edit_page (main.py:15032)
- survey_list_page (main.py:14288)
- survey_submit (main.py:14848)
- survey_write_page (main.py:14401)

## survey_answer (7개 함수)

- master_survey_question_delete (main.py:16648)
- master_survey_questions_page (main.py:15920)
- master_survey_responses_export (main.py:17194)
- master_survey_responses_page (main.py:16670)
- survey_edit_page (main.py:15032)
- survey_edit_submit (main.py:15250)
- survey_submit (main.py:14848)

## survey_question (14개 함수)

- master_survey_duplicate (main.py:15839)
- master_survey_list_page (main.py:15308)
- master_survey_question_delete (main.py:16648)
- master_survey_question_reorder (main.py:16543)
- master_survey_question_save (main.py:16467)
- master_survey_question_toggle (main.py:16634)
- master_survey_questions_page (main.py:15920)
- master_survey_responses_export (main.py:17194)
- master_survey_responses_page (main.py:16670)
- survey_answer_key_page (main.py:15670)
- survey_edit_page (main.py:15032)
- survey_edit_submit (main.py:15250)
- survey_submit (main.py:14848)
- survey_write_page (main.py:14401)

## survey_question_option (9개 함수)

- master_survey_duplicate (main.py:15839)
- master_survey_question_save (main.py:16467)
- master_survey_questions_page (main.py:15920)
- master_survey_responses_export (main.py:17194)
- master_survey_responses_page (main.py:16670)
- survey_answer_key_page (main.py:15670)
- survey_edit_page (main.py:15032)
- survey_submit (main.py:14848)
- survey_write_page (main.py:14401)

## survey_response (10개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:18472)
- master_survey_list_page (main.py:15308)
- master_survey_responses_delete (main.py:17175)
- master_survey_responses_export (main.py:17194)
- master_survey_responses_page (main.py:16670)
- master_survey_responses_request_resubmit (main.py:16964)
- survey_edit_page (main.py:15032)
- survey_edit_submit (main.py:15250)
- survey_list_page (main.py:14288)
- survey_submit (main.py:14848)

## survey_score_legend (4개 함수)

- master_survey_create (main.py:15746)
- master_survey_duplicate (main.py:15839)
- survey_edit_page (main.py:15032)
- survey_write_page (main.py:14401)

## survey_section (8개 함수)

- master_survey_duplicate (main.py:15839)
- master_survey_question_reorder (main.py:16543)
- master_survey_questions_page (main.py:15920)
- master_survey_section_delete (main.py:16621)
- master_survey_section_save (main.py:16589)
- survey_answer_key_page (main.py:15670)
- survey_edit_page (main.py:15032)
- survey_write_page (main.py:14401)

## survey_target_list (5개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:18472)
- master_survey_responses_export (main.py:17194)
- master_survey_responses_page (main.py:16670)
- master_survey_target_list_clear (main.py:17164)
- master_survey_target_list_upload (main.py:16984)

## system_settings (47개 함수)

- _apply_hq_targets (main.py:74)
- _cl_branch_on_set (main.py:35010)
- _cl_setting_on (main.py:34989)
- _cl_setting_set (main.py:34996)
- _compute_purchase_order_candidates (main.py:23274)
- _cron_job_enabled (main.py:39975)
- _cron_source_custom (main.py:40003)
- _freshness_should_alert (main.py:36325)
- _ns_teams_enabled (main.py:19463)
- _pagedesc_fetch (main.py:3862)
- _process_product_master_csv_text (main.py:36580)
- _process_vendor_master_csv_text (main.py:36826)
- _sales_rolling_set_status (main.py:28724)
- _sc_branch_on_set (main.py:10067)
- _sc_setting_on (main.py:9978)
- _sc_setting_text (main.py:9995)
- _scan_probe_enabled (main.py:12422)
- _select_stocktake_items (main.py:27491)
- _stocktake_send_announce (main.py:27440)
- api_page_desc (main.py:9396)
- closing_notify_toggle_branch_all (main.py:35276)
- column_defaults_save (main.py:3775)
- cron_check_new_purchase (main.py:18613)
- cron_check_qr_raw_mismatch (main.py:18551)
- cron_closing_reminder (main.py:35428)
- cron_fallback_status (main.py:36394)
- cron_send_eod_alert (main.py:19033)
- cron_send_unsubmitted_reminder (main.py:18399)
- cron_stock_closing_reminder (main.py:10640)
- master_cron_manage_page (main.py:40079)
- master_cron_manage_source_url (main.py:40553)
- master_cron_manage_toggle (main.py:40518)
- master_notification_settings_page (main.py:19392)
- master_teams_webhook_page (main.py:19578)
- master_test_eod_alert (main.py:18841)
- master_toggle_eod_alert (main.py:18918)
- master_toggle_eod_alert_test (main.py:18946)
- master_toggle_purchase_new_teams (main.py:19365)
- master_toggle_qr_raw_mismatch_teams (main.py:19338)
- master_toggle_scan_probe (main.py:18975)

## tbody (1개 함수)

- _stmt_detail_html (main.py:41261)

## td (2개 함수)

- _closing_cash_html (main.py:30855)
- notice_list_page (main.py:959)

## teams_custom_channel (5개 함수)

- cron_send_scheduled_messages (main.py:18353)
- master_custom_channel_add (main.py:18224)
- master_custom_channel_broadcast (main.py:18260)
- master_custom_channel_delete (main.py:18244)
- master_custom_channel_page (main.py:17980)

## teams_draft_message (4개 함수)

- master_draft_delete (main.py:20540)
- master_draft_list (main.py:20498)
- master_draft_save (main.py:20512)
- master_teams_webhook_page (main.py:19578)

## teams_scheduled_message (11개 함수)

- cron_send_scheduled_messages (main.py:18353)
- master_branch_schedule_add (main.py:20410)
- master_branch_schedule_delete (main.py:20485)
- master_branch_schedule_edit (main.py:20460)
- master_branch_schedule_list (main.py:20435)
- master_branch_schedule_toggle (main.py:20448)
- master_custom_channel_page (main.py:17980)
- master_schedule_add (main.py:18290)
- master_schedule_delete (main.py:18339)
- master_schedule_toggle (main.py:18324)
- master_teams_webhook_page (main.py:19578)

## teams_send_log (3개 함수)

- master_webhook_send_log_page (main.py:17362)
- send_teams_notification (main.py:5415)
- send_teams_notification_to_url (main.py:5370)

## teams_webhook (3개 함수)

- master_teams_webhook_page (main.py:19578)
- master_teams_webhook_save (main.py:20230)
- send_teams_notification (main.py:5415)

## trusted_devices (11개 함수)

- _my_security_page (main.py:5268)
- _retire_same_named_active_devices (main.py:5029)
- active_device_count (auth/device.py:239)
- create_trusted_device (auth/device.py:186)
- device_counts_by_login (auth/device.py:249)
- get_device_by_token (auth/device.py:210)
- get_session (auth/login.py:343)
- list_devices (auth/device.py:270)
- my_security_revoke (main.py:5348)
- revoke_device (auth/device.py:279)
- touch_device (auth/device.py:227)

## urllib (21개 함수)

- _closing_back_url (main.py:30281)
- _closing_branch_compare_html (main.py:31417)
- _sc_adjust_cell (main.py:5812)
- api_popose_po_export (main.py:9821)
- closing_cash_book_xlsx (main.py:33047)
- closing_changes_page (main.py:31945)
- closing_guide_file (main.py:33820)
- closing_image_delete (main.py:34242)
- closing_page (main.py:31486)
- master_daily_stocktake_export (main.py:9685)
- master_qr_generate_bulk (main.py:38557)
- master_survey_responses_export (main.py:17194)
- master_vendor_eval_export (main.py:13972)
- purchase_order_preview_export (main.py:37960)
- purchase_order_verify_export (main.py:38527)
- purchase_tracking_status_export (main.py:26705)
- safety_stock_compare_export (main.py:39245)
- safety_stock_compare_page (main.py:38902)
- safety_stock_tracking_export (main.py:24119)
- statement_check_export (main.py:42312)
- stock_closing_status_page (main.py:10704)

## vendor_evaluation_answer (8개 함수)

- eval_criteria_delete (main.py:20761)
- eval_criteria_option_delete (main.py:20824)
- master_vendor_eval_export (main.py:13972)
- master_vendor_eval_page (main.py:13724)
- vendor_eval_edit_page (main.py:13417)
- vendor_eval_edit_submit (main.py:13563)
- vendor_eval_history (main.py:13342)
- vendor_eval_submit (main.py:13271)

## vendor_evaluation_v2 (14개 함수)

- _vendor_eval_completed_target_count (main.py:358)
- master_vendor_eval_delete (main.py:13929)
- master_vendor_eval_delete_all (main.py:13947)
- master_vendor_eval_export (main.py:13972)
- master_vendor_eval_page (main.py:13724)
- master_vendor_eval_request_resubmit (main.py:13912)
- master_vendor_eval_summary (main.py:14036)
- vendor_eval_edit_page (main.py:13417)
- vendor_eval_edit_submit (main.py:13563)
- vendor_eval_history (main.py:13342)
- vendor_eval_page (main.py:13035)
- vendor_eval_reeval_next (main.py:13627)
- vendor_eval_reeval_start (main.py:13398)
- vendor_eval_submit (main.py:13271)

## vendor_master (8개 함수)

- _demo_purchase_rows (main.py:477)
- _process_vendor_master_csv_text (main.py:36826)
- _vendor_eval_target_vendor_count (main.py:351)
- init_db (main.py:2386)
- master_page (main.py:21445)
- vendor_master_add (main.py:14247)
- vendor_master_delete (main.py:14271)
- vendor_master_page (main.py:14151)
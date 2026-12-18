# 테이블별 사용 함수


## accounts (19개 함수)

- _create_device_auto_session (main.py:5291)
- _device_branch_choices (main.py:5182)
- _security_page_html (main.py:21786)
- add_branch (auth/login.py:170)
- authenticate (auth/login.py:282)
- auto_login (main.py:5608)
- delete_branch (auth/login.py:241)
- get_branches (auth/login.py:148)
- get_session (auth/login.py:359)
- init_auth_db (auth/login.py:53)
- master_notice_list (main.py:1208)
- master_security_issue_code (main.py:21938)
- master_stocktake_detail_page (main.py:28393)
- master_stocktake_page (main.py:28284)
- master_stocktake_result_page (main.py:28657)
- master_stocktake_result_resubmit (main.py:28842)
- master_stocktake_save (main.py:28609)
- master_view_as (main.py:21961)
- update_branch_account (auth/login.py:197)

## adjustment_log (5개 함수)

- _apply_hq_targets (main.py:73)
- adjust_delete_all_logs (main.py:13348)
- adjust_delete_logs (main.py:13321)
- adjust_get (main.py:13033)
- adjust_post (main.py:13284)

## auto_login_tokens (2개 함수)

- create_auto_login_token (auth/login.py:422)
- get_auto_login_info (auth/login.py:438)

## calendar (3개 함수)

- _cash_book_collect (main.py:33494)
- closing_cash_book_page (main.py:33675)
- closing_cash_book_xlsx (main.py:33797)

## cand (1개 함수)

- _po_get_unregistered_products (main.py:26117)

## cash_daily_movements (2개 함수)

- _closing_cash_carry (main.py:31391)
- _payment_upsert_cash_movement (main.py:30670)

## class (10개 함수)

- _closing_cash_html (main.py:31510)
- _po_verify_render_section (main.py:39323)
- closing_cash_book_page (main.py:33675)
- master_notice_detail (main.py:1431)
- master_notice_list (main.py:1208)
- notice_list_page (main.py:1030)
- purchase_order_product_settings_page (main.py:24997)
- safety_stock_compare_page (main.py:39930)
- safety_stock_page (main.py:40377)
- safety_stock_tracking_page (main.py:24542)

## closing_cash (5개 함수)

- _cash_book_collect (main.py:33494)
- _closing_cash_carry (main.py:31391)
- _closing_cash_load (main.py:31370)
- closing_cash_save (main.py:33363)
- closing_page (main.py:32209)

## closing_cash_lines (5개 함수)

- _cash_book_collect (main.py:33494)
- _closing_cash_carry (main.py:31391)
- _closing_cash_load (main.py:31370)
- closing_cash_save (main.py:33363)
- closing_page (main.py:32209)

## closing_change_records (1개 함수)

- _capture_closing_change_record (main.py:32672)

## closing_guide_files (4개 함수)

- _closing_guide_bar (main.py:31762)
- closing_guide_file (main.py:34789)
- closing_guide_upload (main.py:34653)
- closing_guide_view (main.py:34707)

## closing_issues (1개 함수)

- closing_save (main.py:33896)

## closing_memos (2개 함수)

- _closing_get_memos (main.py:31336)
- _closing_save_memo (main.py:31343)

## closing_row_orders (2개 함수)

- _closing_row_order (main.py:31060)
- closing_row_order_save (main.py:33208)

## closing_saves (8개 함수)

- _cl_notify_targets (main.py:35996)
- _closing_get_save (main.py:31327)
- _closing_verify_current (main.py:35461)
- _security_page_html (main.py:21786)
- closing_changes_page (main.py:32695)
- closing_page (main.py:32209)
- closing_save (main.py:33896)
- cron_closing_changes_capture (main.py:36350)

## collections (2개 함수)

- _capture_safety_stock_snapshot (main.py:24278)
- _closing_verify_day_diff (main.py:35495)

## cron_failure_log (3개 함수)

- _cron_last_failure (main.py:41106)
- cron_failure_log_page (main.py:40934)
- report_cron_failure (main.py:40896)

## daily_stocktake_drafts (2개 함수)

- api_daily_stocktake_draft_get (main.py:9534)
- api_daily_stocktake_draft_post (main.py:9574)

## daily_stocktake_lines (6개 함수)

- _dst_missing_items (main.py:9256)
- _dst_write_counts (main.py:9176)
- daily_stocktake_delete (main.py:9654)
- daily_stocktake_page (main.py:7397)
- init_db (main.py:2463)
- master_daily_stocktake_export (main.py:9983)

## daily_stocktake_saves (10개 함수)

- _dst_get_or_create_save (main.py:9151)
- _dst_write_counts (main.py:9176)
- api_daily_stocktake_status (main.py:9482)
- daily_stocktake_close (main.py:9356)
- daily_stocktake_delete (main.py:9654)
- daily_stocktake_page (main.py:7397)
- daily_stocktake_reopen (main.py:9433)
- init_db (main.py:2463)
- master_daily_stocktake_export (main.py:9983)
- master_daily_stocktake_page (main.py:9802)

## data (17개 함수)

- _closing_branch_compare_html (main.py:32140)
- _closing_receipt_form_html (main.py:32978)
- _closing_verify_compare_html (main.py:32061)
- closing_changes_page (main.py:32695)
- closing_page (main.py:32209)
- closing_payments_page (main.py:35258)
- closing_verify_page (main.py:35570)
- closing_verify_preview (main.py:35625)
- daily_stocktake_page (main.py:7397)
- daily_stocktake_test (main.py:8930)
- master_daily_stocktake_page (main.py:9802)
- purchase_order_preview_page (main.py:24733)
- purchase_order_settings_guide (main.py:25780)
- stock_closing_page (main.py:6101)
- stock_closing_status_page (main.py:11002)
- stock_closing_verify (main.py:6612)
- stock_closing_verify_sample (main.py:6833)

## datetime (93개 함수)

- _auto_safety_daily_stats (main.py:23804)
- _backfill_safety_stock_snapshots (main.py:24417)
- _capture_closing_change_record (main.py:32672)
- _capture_stock_reflect_record (main.py:36311)
- _capture_stock_snapshot_on_input (main.py:30375)
- _cash_book_collect (main.py:33494)
- _cleanup_orphan_inventory (main.py:27561)
- _cleanup_sales_retention (main.py:29336)
- _closing_cash_carry (main.py:31391)
- _closing_cash_html (main.py:31510)
- _compute_purchase_tracking_snapshot (main.py:36663)
- _compute_safety_recommendations (main.py:39673)
- _db_admin_collect_overview (main.py:22515)
- _demo_purchase_rows (main.py:537)
- _dst_validate_common (main.py:9277)
- _eod_alert_candidates (main.py:19246)
- _fallback_sweep_stale (main.py:27776)
- _fetch_and_process_purchase_records_csv (main.py:36867)
- _hours_ago (main.py:41117)
- _hq_today (main.py:68)
- _kst_now (main.py:38863)
- _kst_today (main.py:13551)
- _now (auth/device.py:25)
- _payment_backfill_snapshots (main.py:30883)
- _payment_cleanup_old_records (main.py:30004)
- _payment_freshness (main.py:29887)
- _payment_parse_kst_ts (main.py:30187)
- _payment_parse_s3_lm (main.py:30198)
- _payment_refresh_start_snapshot (main.py:30724)
- _receipt_ocr_backfill (main.py:34346)
- _safety_compare_load (main.py:39779)
- _safety_stock_dormant_sweep (main.py:23746)
- _sales_rolling_dates (main.py:29366)
- _sc_day_flows (main.py:5911)
- _sc_match_flows (main.py:5978)
- _scan_get_core (main.py:12391)
- _security_page_html (main.py:21786)
- _select_stocktake_items (main.py:28142)
- _stock_closing_editable_dates (main.py:5765)
- _stock_closing_live_items (main.py:5772)

## device_auth_pending (4개 함수)

- consume_pending_login (auth/device.py:320)
- create_pending_login (auth/device.py:292)
- get_pending_login (auth/device.py:308)
- increment_pending_attempt (auth/device.py:327)

## device_registration_codes (2개 함수)

- create_registration_code (auth/device.py:133)
- verify_registration_code (auth/device.py:152)

## email (3개 함수)

- _payment_freshness (main.py:29887)
- _payment_parse_s3_lm (main.py:30198)
- send_email (main.py:40840)

## eod_alert_exclusion (4개 함수)

- _eod_alert_candidates (main.py:19246)
- purchase_order_eod_exception_list (main.py:26915)
- purchase_order_eod_exception_save (main.py:26929)
- purchase_order_product_settings_page (main.py:24997)

## eod_alert_log (2개 함수)

- _eod_alert_candidates (main.py:19246)
- cron_send_eod_alert (main.py:19568)

## eval_criteria (11개 함수)

- eval_criteria_add (main.py:21251)
- eval_criteria_delete (main.py:21296)
- eval_criteria_option_add (main.py:21333)
- eval_criteria_page (main.py:21091)
- eval_criteria_toggle (main.py:21319)
- eval_criteria_update_info (main.py:21275)
- master_vendor_eval_export (main.py:14497)
- master_vendor_eval_page (main.py:14247)
- vendor_eval_edit_page (main.py:13940)
- vendor_eval_history (main.py:13865)
- vendor_eval_page (main.py:13558)

## eval_criteria_option (8개 함수)

- eval_criteria_option_add (main.py:21333)
- eval_criteria_option_delete (main.py:21359)
- eval_criteria_option_edit (main.py:21385)
- eval_criteria_page (main.py:21091)
- vendor_eval_edit_page (main.py:13940)
- vendor_eval_edit_submit (main.py:14086)
- vendor_eval_page (main.py:13558)
- vendor_eval_submit (main.py:13794)

## fallback_payloads (8개 함수)

- _fallback_discard (main.py:27761)
- _fallback_peek (main.py:27744)
- _fallback_put (main.py:27710)
- _fallback_sweep_stale (main.py:27776)
- _fallback_take (main.py:27725)
- _payment_live_local_health (main.py:29952)
- cron_fallback_status (main.py:37396)
- master_cron_manage_page (main.py:41126)

## fastapi (39개 함수)

- _dst_draft_scope (main.py:9514)
- _dst_parse_counts (main.py:9096)
- _dst_parse_locs (main.py:9124)
- _dst_validate_common (main.py:9277)
- _generate_app_icon (main.py:21534)
- api_daily_stocktake_draft_get (main.py:9534)
- api_daily_stocktake_draft_post (main.py:9574)
- api_daily_stocktake_status (main.py:9482)
- api_page_desc (main.py:9694)
- api_presence_heartbeat (main.py:9730)
- api_presence_list (main.py:9775)
- closing_guide_file (main.py:34789)
- closing_guide_official (main.py:34775)
- closing_image (main.py:34620)
- closing_notify_toggle (main.py:36198)
- closing_notify_toggle_branch (main.py:36223)
- closing_notify_toggle_branch_all (main.py:36245)
- closing_reminder_test (main.py:36280)
- daily_stocktake_close (main.py:9356)
- daily_stocktake_delete (main.py:9654)
- daily_stocktake_reopen (main.py:9433)
- daily_stocktake_save (main.py:9307)
- inquiry_photo (main.py:35120)
- pwa_manifest (main.py:21456)
- pwa_service_worker (main.py:21473)
- qr_download (main.py:11836)
- scan_probe (main.py:12948)
- stock_closing_notify_desc (main.py:10477)
- stock_closing_notify_toggle (main.py:10441)
- stock_closing_notify_toggle_branch (main.py:10508)
- stock_closing_notify_toggle_branch_all (main.py:10570)
- stock_closing_reminder_test (main.py:10900)
- stock_closing_request (main.py:10607)
- stock_closing_request_test (main.py:10862)
- stock_closing_save (main.py:7063)
- ui_fonts (main.py:21704)
- ui_mock_preview (main.py:21564)
- ui_preview (main.py:21606)
- ui_v2_css (main.py:21597)

## hq_bonus_log (2개 함수)

- _apply_hq_targets (main.py:73)
- init_db (main.py:2463)

## html (54개 함수)

- _cash_book_rows_html (main.py:33630)
- _cl_notify_panel (main.py:36130)
- _closing_box (main.py:32193)
- _closing_branch_compare_html (main.py:32140)
- _closing_cash_html (main.py:31510)
- _closing_compare_table_html (main.py:31945)
- _closing_guide_bar (main.py:31762)
- _closing_receipt_form_html (main.py:32978)
- _closing_stat_chip (main.py:30956)
- _closing_status_card (main.py:30946)
- _closing_verify_compare_html (main.py:32061)
- _closing_verify_example_html (main.py:35548)
- _device_profile_form_fields (main.py:5250)
- _device_verify_html (main.py:5453)
- _my_security_page (main.py:5515)
- _po_verify_export_form_html (main.py:39395)
- _po_verify_page_html (main.py:39357)
- _po_verify_render_section (main.py:39323)
- _purchase_record_status_badge (main.py:701)
- _security_page_html (main.py:21786)
- adjust_get (main.py:13033)
- closing_cash_book_page (main.py:33675)
- closing_changes_page (main.py:32695)
- closing_guide_view (main.py:34707)
- closing_page (main.py:32209)
- closing_payments_page (main.py:35258)
- closing_receipt_view (main.py:35155)
- closing_verify_page (main.py:35570)
- closing_verify_preview (main.py:35625)
- dashboard (main.py:11128)
- inquiry_page (main.py:34832)
- inventory_page (main.py:11438)
- master_cron_manage_page (main.py:41126)
- master_data_page (main.py:23097)
- master_inquiries_page (main.py:35009)
- master_login_history_page (main.py:17997)
- master_stocktake_result_page (main.py:28657)
- master_survey_responses_page (main.py:17195)
- master_vendor_eval_page (main.py:14247)
- master_webhook_send_log_page (main.py:17889)

## id (3개 함수)

- _stmt_detail_html (main.py:42311)
- master_db_admin_page (main.py:22859)
- purchase_tracking_status_page (main.py:26955)

## if (7개 함수)

- _capture_stock_reflect_record (main.py:36311)
- _ensure_closing_change_records (main.py:32663)
- cron_cleanup_old_data (main.py:820)
- ensure_rollup_tables (rollup_actuals.py:18)
- init_auth_db (auth/login.py:53)
- init_db (main.py:2463)
- init_device_auth_db (auth/device.py:54)

## in (3개 함수)

- _db_admin_build_metric_jobs (main.py:22437)
- _db_admin_collect_overview (main.py:22515)
- cron_cleanup_old_data (main.py:820)

## information_schema (1개 함수)

- _db_admin_collect_overview (main.py:22515)

## input (2개 함수)

- _closing_cash_html (main.py:31510)
- purchase_order_product_settings_page (main.py:24997)

## inquiries (5개 함수)

- inquiry_page (main.py:34832)
- inquiry_photo (main.py:35120)
- inquiry_submit (main.py:34915)
- master_inquiries_page (main.py:35009)
- master_inquiries_read (main.py:35094)

## inquiry_photos (3개 함수)

- inquiry_photo (main.py:35120)
- inquiry_submit (main.py:34915)
- master_inquiries_page (main.py:35009)

## inventory (22개 함수)

- _adjust_quantity_with_conn (main.py:12181)
- _capture_stock_snapshot_on_input (main.py:30375)
- _cleanup_orphan_inventory (main.py:27561)
- _daily_stocktake_items (main.py:7316)
- _dst_base_version (main.py:7294)
- _fetch_and_process_s3_csv (main.py:27791)
- _process_raw_upload (main.py:38146)
- _process_raw_upload_master (main.py:37967)
- _safety_stock_dormant_sweep (main.py:23746)
- _stock_closing_live_items (main.py:5772)
- _take_stock_snapshot (main.py:30419)
- api_qty (main.py:13363)
- cron_check_qr_raw_mismatch (main.py:19086)
- dashboard (main.py:11128)
- inventory_delete_selected (main.py:11604)
- inventory_page (main.py:11438)
- master_data_add (main.py:23268)
- master_data_upload (main.py:23316)
- master_stocktake_detail_page (main.py:28393)
- master_test_qr_raw_mismatch (main.py:19752)
- qr_init_upload (main.py:38662)
- qr_init_upload_ajax (main.py:38594)

## inventory_orphan_cleanup_log (2개 함수)

- _cleanup_orphan_inventory (main.py:27561)
- _log_row (main.py:27645)

## io (5개 함수)

- master_stocktake_result_export (main.py:28901)
- master_survey_target_list_upload (main.py:17511)
- purchase_order_product_master_upload (main.py:26750)
- safety_stock_compare_export (main.py:40273)
- safety_stock_upload (main.py:40738)

## items (22개 함수)

- _adjust_quantity_with_conn (main.py:12181)
- _demo_purchase_rows (main.py:537)
- _do_scan_and_log (main.py:12688)
- _fetch_and_process_s3_csv (main.py:27791)
- _process_raw_upload (main.py:38146)
- _process_raw_upload_master (main.py:37967)
- _scan_get_core (main.py:12391)
- adjust_get (main.py:13033)
- adjust_post (main.py:13284)
- generate_qr_image (main.py:11882)
- is_item_consumable (main.py:181)
- master_data_add (main.py:23268)
- master_data_delete_all (main.py:23403)
- master_data_delete_selected (main.py:23382)
- master_data_page (main.py:23097)
- master_data_upload (main.py:23316)
- master_page (main.py:22004)
- master_qr_generate_bulk (main.py:39585)
- qr_download (main.py:11836)
- qr_page (main.py:11905)
- scan_dup (main.py:12513)
- scan_post (main.py:12987)

## l (1개 함수)

- _sync_item_names_by_code (main.py:27510)

## login_history (2개 함수)

- create_session (auth/login.py:342)
- master_login_history_page (main.py:17997)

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

- master_notice_create (main.py:1407)
- master_notice_delete (main.py:1648)
- master_notice_detail (main.py:1431)
- master_notice_list (main.py:1208)
- master_notice_update (main.py:1623)
- notice_detail_page (main.py:1077)
- notice_list_page (main.py:1030)
- notice_popup_check (main.py:1151)

## notice_popup_dismiss (3개 함수)

- master_notice_delete (main.py:1648)
- notice_popup_check (main.py:1151)
- notice_popup_dismiss (main.py:1179)

## notice_read_log (6개 함수)

- master_notice_delete (main.py:1648)
- master_notice_detail (main.py:1431)
- master_notice_list (main.py:1208)
- notice_detail_page (main.py:1077)
- notice_list_page (main.py:1030)
- notice_mark_read (main.py:1130)

## notification_events (1개 함수)

- send_push_notification (main.py:971)

## on (1개 함수)

- init_db (main.py:2463)

## openpyxl (10개 함수)

- _build_po_verify_excel (main.py:39413)
- _build_purchase_order_excel (main.py:38893)
- _parse_sales_xlsx (main.py:29521)
- master_daily_stocktake_export (main.py:9983)
- master_stocktake_result_export (main.py:28901)
- master_survey_responses_export (main.py:17721)
- master_vendor_eval_export (main.py:14497)
- purchase_tracking_status_export (main.py:27288)
- safety_stock_compare_export (main.py:40273)
- statement_check_export (main.py:43376)

## order_cycle_vendor_rule (4개 함수)

- _compute_purchase_order_candidates (main.py:23847)
- purchase_order_product_settings_page (main.py:24997)
- purchase_order_vendor_rule_delete (main.py:26734)
- purchase_order_vendor_rule_save (main.py:26685)

## order_policy (1개 함수)

- _parse_order_cycle (main.py:26278)

## page_presence (2개 함수)

- api_presence_heartbeat (main.py:9730)
- api_presence_list (main.py:9775)

## payment_day_snapshots (9개 함수)

- _closing_load_all (main.py:30989)
- _payment_available_branch_names (main.py:30876)
- _payment_available_dates (main.py:30869)
- _payment_insert_snapshot (main.py:30684)
- _payment_refresh_start_snapshot (main.py:30724)
- _payment_rows_for_date (main.py:30830)
- _payment_snapshot_row (main.py:30701)
- _security_page_html (main.py:21786)
- cron_backfill_payment_snapshots (main.py:916)

## payment_records (23개 함수)

- _cash_book_collect (main.py:33494)
- _cl_notify_panel (main.py:36130)
- _cl_notify_targets (main.py:35996)
- _closing_cash_carry (main.py:31391)
- _closing_guess_guardians (main.py:31274)
- _closing_load_all (main.py:30989)
- _closing_mslot_groups (main.py:32039)
- _closing_payment_fingerprint (main.py:31097)
- _closing_resolve_branch (main.py:30969)
- _closing_verify_current (main.py:35461)
- _payment_available_branch_names (main.py:30876)
- _payment_available_dates (main.py:30869)
- _payment_backfill_snapshots (main.py:30883)
- _payment_capture_start_snapshot (main.py:30776)
- _payment_cleanup_old_records (main.py:30004)
- _payment_create_final_snapshots (main.py:30791)
- _payment_live_rows (main.py:30642)
- _payment_rows_for_date (main.py:30830)
- _save_payment_rows (main.py:29802)
- closing_changes_page (main.py:32695)
- closing_page (main.py:32209)
- cron_backfill_payment_snapshots (main.py:916)
- master_cron_manage_page (main.py:41126)

## payment_slot_state (1개 함수)

- _save_payment_rows (main.py:29802)

## payment_sync_log (9개 함수)

- _payment_cleanup_old_records (main.py:30004)
- _payment_live_local_health (main.py:29952)
- _payment_log_insert (main.py:29932)
- _payment_prev_success (main.py:29868)
- closing_page (main.py:32209)
- closing_verify_page (main.py:35570)
- cron_check_external_data_freshness (main.py:37340)
- cron_fallback_status (main.py:37396)
- master_cron_manage_page (main.py:41126)

## permission_template (2개 함수)

- get_permission_templates (auth/login.py:479)
- save_permission_template (auth/login.py:500)

## permission_template_item (2개 함수)

- get_template_items (auth/login.py:489)
- save_permission_template (auth/login.py:500)

## pg_stat_user_tables (1개 함수)

- _db_admin_collect_overview (main.py:22515)

## pil (4개 함수)

- _compress_image_for_teams_upload (main.py:20800)
- _generate_app_icon (main.py:21534)
- closing_upload (main.py:34537)
- generate_qr_bytes (main.py:11743)

## product_lead_time (1개 함수)

- _process_lead_time_upload (main.py:36770)

## product_master (31개 함수)

- _cleanup_orphan_inventory (main.py:27561)
- _compute_purchase_order_candidates (main.py:23847)
- _compute_purchase_tracking_snapshot (main.py:36663)
- _compute_safety_recommendations (main.py:39673)
- _daily_stocktake_pm_map (main.py:7241)
- _demo_purchase_rows (main.py:537)
- _eod_alert_candidates (main.py:19246)
- _fetch_and_process_purchase_records_csv (main.py:36867)
- _item_cost_map (rollup_actuals.py:109)
- _po_get_unregistered_products (main.py:26117)
- _po_load_product_info (main.py:38874)
- _po_resolve_item_code (main.py:26850)
- _po_verify_build_context (main.py:39206)
- _process_product_master_csv_text (main.py:37587)
- _process_purchase_records_upload (main.py:36564)
- _set_manual_safety_override (main.py:26294)
- _set_min_safety_qty (main.py:26251)
- _set_order_cycle (main.py:26317)
- _stmt_products (main.py:42037)
- init_db (main.py:2463)
- is_item_consumable (main.py:181)
- purchase_order_product_master_bulk_apply (main.py:26576)
- purchase_order_product_master_bulk_save (main.py:26480)
- purchase_order_product_master_hide (main.py:26638)
- purchase_order_product_master_register_new (main.py:26184)
- purchase_order_product_master_save (main.py:26378)
- purchase_order_product_master_unhide_item (main.py:26661)
- purchase_order_product_master_upload (main.py:26750)
- purchase_order_product_settings_page (main.py:24997)
- purchase_order_settings_guide (main.py:25780)
- purchase_tracking_page (main.py:23415)

## psycopg2 (1개 함수)

- _capture_safety_stock_snapshot (main.py:24278)

## pull_requests (4개 함수)

- _create_pull_request (main.py:37120)
- cron_pull_request_complete (main.py:37204)
- cron_pull_request_pending (main.py:37173)
- master_pull_request_status (main.py:41514)

## purchase_approvals (2개 함수)

- cron_upload_purchase_approvals (main.py:37231)
- master_purchase_approvals_data (main.py:41539)

## purchase_order_monthly_exception (5개 함수)

- _compute_purchase_order_candidates (main.py:23847)
- purchase_order_monthly_exception_list (main.py:26861)
- purchase_order_monthly_exception_save (main.py:26881)
- purchase_order_product_settings_page (main.py:24997)
- purchase_order_settings_guide (main.py:25780)

## purchase_records (19개 함수)

- _compute_purchase_order_candidates (main.py:23847)
- _compute_purchase_tracking_snapshot (main.py:36663)
- _daily_stocktake_pm_map (main.py:7241)
- _eod_alert_candidates (main.py:19246)
- _fetch_and_process_purchase_records_csv (main.py:36867)
- _po_get_unregistered_products (main.py:26117)
- _process_purchase_records_upload (main.py:36564)
- _safety_stock_dormant_sweep (main.py:23746)
- _stmt_fetch_orders (main.py:42126)
- cron_check_external_data_freshness (main.py:37340)
- cron_fallback_status (main.py:37396)
- fetch_new_purchase_records_since (main.py:676)
- fetch_purchase_records (main.py:621)
- init_db (main.py:2463)
- master_cron_manage_page (main.py:41126)
- purchase_tracking_page (main.py:23415)
- purchase_tracking_status_export (main.py:27288)
- purchase_tracking_status_page (main.py:26955)
- recompute_month (rollup_actuals.py:134)

## purchase_tracking_snapshot (4개 함수)

- _compute_purchase_tracking_snapshot (main.py:36663)
- purchase_tracking_history_page (main.py:27401)
- purchase_tracking_status_export (main.py:27288)
- purchase_tracking_status_page (main.py:26955)

## push_notification_settings (4개 함수)

- push_get_settings (main.py:2257)
- push_subscribe (main.py:2202)
- push_update_settings (main.py:2279)
- send_push_notification (main.py:971)

## push_subscriptions (4개 함수)

- push_get_settings (main.py:2257)
- push_subscribe (main.py:2202)
- push_update_settings (main.py:2279)
- send_push_notification (main.py:971)

## pypdf (1개 함수)

- _stmt_parse_pdf (main.py:41959)

## pywebpush (1개 함수)

- send_push_notification (main.py:971)

## qna_answer (7개 함수)

- master_qna_answer (main.py:2174)
- master_qna_delete (main.py:2161)
- master_qna_detail (main.py:2074)
- qna_delete (main.py:2010)
- qna_detail_page (main.py:1827)
- qna_edit_form (main.py:1906)
- qna_edit_submit (main.py:1977)

## qna_post (10개 함수)

- master_qna_answer (main.py:2174)
- master_qna_delete (main.py:2161)
- master_qna_detail (main.py:2074)
- master_qna_list (main.py:2035)
- qna_delete (main.py:2010)
- qna_detail_page (main.py:1827)
- qna_edit_form (main.py:1906)
- qna_edit_submit (main.py:1977)
- qna_list_page (main.py:1666)
- qna_write_submit (main.py:1773)

## qr_init_log (2개 함수)

- qr_init_upload (main.py:38662)
- qr_init_upload_ajax (main.py:38594)

## raw_inventory (25개 함수)

- _capture_stock_snapshot_on_input (main.py:30375)
- _cleanup_orphan_inventory (main.py:27561)
- _eod_alert_candidates (main.py:19246)
- _fetch_and_process_s3_csv (main.py:27791)
- _po_get_unregistered_products (main.py:26117)
- _process_raw_upload (main.py:38146)
- _process_raw_upload_master (main.py:37967)
- _raw_inventory_map_asof (main.py:24375)
- _select_stocktake_items (main.py:28142)
- _sync_item_names_by_code (main.py:27510)
- _take_stock_snapshot (main.py:30419)
- cron_check_external_data_freshness (main.py:37340)
- cron_fallback_status (main.py:37396)
- dashboard (main.py:11128)
- fetch_raw_inventory (main.py:5746)
- master_cron_manage_page (main.py:41126)
- master_data_add (main.py:23268)
- master_data_upload (main.py:23316)
- master_page (main.py:22004)
- master_stocktake_detail_page (main.py:28393)
- purchase_tracking_status_export (main.py:27288)
- purchase_tracking_status_page (main.py:26955)
- raw_branch_page (main.py:38346)
- raw_upload_clear (main.py:38322)
- raw_upload_page (main.py:24870)

## raw_inventory_history (3개 함수)

- _fetch_and_process_s3_csv (main.py:27791)
- _raw_inventory_map_asof (main.py:24375)
- stock_closing_verify (main.py:6612)

## raw_inventory_sync_state (5개 함수)

- _fetch_and_process_s3_csv (main.py:27791)
- cron_check_external_data_freshness (main.py:37340)
- cron_fallback_status (main.py:37396)
- dashboard (main.py:11128)
- master_cron_manage_page (main.py:41126)

## receipt_entries (4개 함수)

- _closing_load_all (main.py:30989)
- _closing_save_receipt_groups (main.py:31814)
- closing_receipt_page (main.py:33021)
- closing_receipt_save (main.py:33069)

## receipt_entry_lines (4개 함수)

- _closing_load_all (main.py:30989)
- _closing_save_receipt_groups (main.py:31814)
- closing_receipt_page (main.py:33021)
- closing_receipt_save (main.py:33069)

## receipt_images (8개 함수)

- _receipt_ocr_backfill (main.py:34346)
- closing_image (main.py:34620)
- closing_image_delete (main.py:35211)
- closing_page (main.py:32209)
- closing_receipt_view (main.py:35155)
- closing_upload (main.py:34537)
- init_db (main.py:2463)
- receipt_ocr_image (main.py:34449)

## receipt_ocr_corrections (1개 함수)

- _closing_save_receipt_groups (main.py:31814)

## receipt_ocr_jobs (7개 함수)

- _receipt_ocr_backfill (main.py:34346)
- _receipt_ocr_enqueue (main.py:34335)
- closing_page (main.py:32209)
- closing_upload (main.py:34537)
- receipt_ocr_claim (main.py:34395)
- receipt_ocr_image (main.py:34449)
- receipt_ocr_result (main.py:34474)

## receipt_ocr_parser (1개 함수)

- _receipt_ocr_clean_payload (main.py:34365)

## receipt_ocr_results (2개 함수)

- _closing_receipt_ocr_prefill (main.py:31892)
- receipt_ocr_result (main.py:34474)

## rollup_actuals (3개 함수)

- _rollup_dirty_quietly (main.py:36450)
- _save_sales_rows (main.py:29193)
- cron_rollup_monthly_actuals (main.py:36511)

## rollup_dirty_month (2개 함수)

- mark_rollup_dirty (rollup_actuals.py:79)
- rollup_months (rollup_actuals.py:215)

## safety_stock (12개 함수)

- _compute_purchase_order_candidates (main.py:23847)
- _compute_safety_recommendations (main.py:39673)
- _eod_alert_candidates (main.py:19246)
- _po_get_unregistered_products (main.py:26117)
- _po_verify_build_context (main.py:39206)
- _safety_stock_dormant_sweep (main.py:23746)
- safety_stock_compare_apply (main.py:40126)
- safety_stock_delete (main.py:40801)
- safety_stock_delete_all (main.py:40822)
- safety_stock_page (main.py:40377)
- safety_stock_save (main.py:40701)
- safety_stock_upload (main.py:40738)

## safety_stock_change_log (1개 함수)

- safety_stock_compare_apply (main.py:40126)

## safety_stock_daily_snapshot (5개 함수)

- _capture_safety_stock_snapshot (main.py:24278)
- _safety_tracking_fetch (main.py:24448)
- _safety_tracking_summary (main.py:24523)
- init_db (main.py:2463)
- safety_stock_tracking_page (main.py:24542)

## safety_stock_dormant (1개 함수)

- _safety_stock_dormant_sweep (main.py:23746)

## sales_excluded_summary (4개 함수)

- _cleanup_sales_retention (main.py:29336)
- _known_excluded_names (main.py:29160)
- _save_sales_excluded (main.py:29170)
- _sync_sales_records (main.py:29264)

## sales_item_alias (2개 함수)

- _sales_alias_map (main.py:29104)
- init_db (main.py:2463)

## sales_records (13개 함수)

- _auto_safety_daily_stats (main.py:23804)
- _cleanup_sales_retention (main.py:29336)
- _compute_safety_recommendations (main.py:39673)
- _eod_alert_candidates (main.py:19246)
- _safety_compare_load (main.py:39779)
- _safety_stock_dormant_sweep (main.py:23746)
- _save_sales_rows (main.py:29193)
- _sc_day_flows (main.py:5911)
- _sync_sales_records (main.py:29264)
- cron_check_external_data_freshness (main.py:37340)
- cron_fallback_status (main.py:37396)
- master_cron_manage_page (main.py:41126)
- recompute_month (rollup_actuals.py:134)

## scan_log (12개 함수)

- _do_scan_and_log (main.py:12688)
- _sc_day_flows (main.py:5911)
- _scan_get_core (main.py:12391)
- _stock_closing_live_items (main.py:5772)
- _today_scan_out_map (main.py:51)
- dashboard (main.py:11128)
- master_sc_estimate_test (main.py:6899)
- scan_done (main.py:12739)
- scan_log_delete (main.py:21406)
- scan_log_delete_all (main.py:21434)
- scan_log_page (main.py:13385)
- scan_post (main.py:12987)

## scan_pending_confirm (4개 함수)

- _scan_get_core (main.py:12391)
- init_db (main.py:2463)
- scan_confirm (main.py:12652)
- scan_dup (main.py:12513)

## scan_probe_log (1개 함수)

- scan_probe (main.py:12948)

## scan_view_log (2개 함수)

- _scan_log_view (main.py:12270)
- scan_done (main.py:12739)

## sessions (9개 함수)

- _view_as_readonly_guard (main.py:237)
- create_session (auth/login.py:342)
- delete_session (auth/login.py:415)
- get_session (auth/login.py:359)
- init_auth_db (auth/login.py:53)
- master_view_as (main.py:21961)
- master_view_as_exit (main.py:21986)
- my_security_enroll (main.py:5566)
- revoke_device (auth/device.py:279)

## set (34개 함수)

- _apply_hq_targets (main.py:73)
- _capture_safety_stock_snapshot (main.py:24278)
- _compute_purchase_tracking_snapshot (main.py:36663)
- _dst_write_counts (main.py:9176)
- _fetch_and_process_purchase_records_csv (main.py:36867)
- _fetch_and_process_s3_csv (main.py:27791)
- _freshness_should_alert (main.py:37322)
- _payment_upsert_cash_movement (main.py:30670)
- _process_lead_time_upload (main.py:36770)
- _process_product_master_csv_text (main.py:37587)
- _process_purchase_records_upload (main.py:36564)
- _process_raw_upload (main.py:38146)
- _process_raw_upload_master (main.py:37967)
- _process_vendor_master_csv_text (main.py:37833)
- _sales_rolling_set_status (main.py:29377)
- api_daily_stocktake_draft_post (main.py:9574)
- api_presence_heartbeat (main.py:9730)
- closing_cash_save (main.py:33363)
- cron_upload_purchase_approvals (main.py:37231)
- mark_rollup_dirty (rollup_actuals.py:79)
- master_data_add (main.py:23268)
- master_data_upload (main.py:23316)
- master_survey_target_list_upload (main.py:17511)
- notice_popup_dismiss (main.py:1179)
- purchase_order_product_master_save (main.py:26378)
- purchase_order_product_master_upload (main.py:26750)
- qr_init_upload (main.py:38662)
- qr_init_upload_ajax (main.py:38594)
- receipt_ocr_result (main.py:34474)
- safety_stock_compare_apply (main.py:40126)
- safety_stock_save (main.py:40701)
- safety_stock_upload (main.py:40738)
- statement_check_alias_save (main.py:43527)
- upsert_suffix (db.py:81)

## sqlite_master (1개 함수)

- init_db (main.py:2463)

## starlette (1개 함수)

- _ui_v2_html_inject (main.py:338)

## statement_item_map (8개 함수)

- _stmt_alias_rows (main.py:42064)
- _stmt_import_file (main.py:43137)
- statement_check_alias_delete (main.py:43557)
- statement_check_alias_save (main.py:43527)
- statement_check_alias_update (main.py:43093)
- statement_check_aliases_page (main.py:42950)
- statement_check_export (main.py:43376)
- statement_check_save (main.py:43428)

## statement_rows (7개 함수)

- _stmt_compare (main.py:42183)
- _stmt_import_file (main.py:43137)
- statement_check_delete (main.py:43575)
- statement_check_export (main.py:43376)
- statement_check_month_page (main.py:42785)
- statement_check_page (main.py:42764)
- statement_check_save (main.py:43428)

## statement_uploads (8개 함수)

- _stmt_compare (main.py:42183)
- _stmt_detail_html (main.py:42311)
- _stmt_import_file (main.py:43137)
- statement_check_delete (main.py:43575)
- statement_check_export (main.py:43376)
- statement_check_month_page (main.py:42785)
- statement_check_page (main.py:42764)
- statement_check_save (main.py:43428)

## stock_closing_lines (6개 함수)

- _capture_stock_reflect_record (main.py:36311)
- init_db (main.py:2463)
- master_sc_estimate_test (main.py:6899)
- stock_closing_page (main.py:6101)
- stock_closing_save (main.py:7063)
- stock_closing_verify (main.py:6612)

## stock_closing_saves (11개 함수)

- _sc_mismatch_branches (main.py:10719)
- _sc_missing_branches (main.py:10679)
- _take_stock_snapshot (main.py:30419)
- cron_closing_changes_capture (main.py:36350)
- init_db (main.py:2463)
- master_sc_estimate_test (main.py:6899)
- stock_closing_page (main.py:6101)
- stock_closing_request (main.py:10607)
- stock_closing_save (main.py:7063)
- stock_closing_status_page (main.py:11002)
- stock_closing_verify (main.py:6612)

## stock_daily_snapshot (4개 함수)

- _capture_stock_snapshot_on_input (main.py:30375)
- _stock_closing_live_items (main.py:5772)
- _take_stock_snapshot (main.py:30419)
- stock_closing_save (main.py:7063)

## stock_reflect_records (1개 함수)

- _capture_stock_reflect_record (main.py:36311)

## stocktake_excluded_items (1개 함수)

- _select_stocktake_items (main.py:28142)

## stocktake_record (8개 함수)

- master_stocktake_detail_page (main.py:28393)
- master_stocktake_page (main.py:28284)
- master_stocktake_result_delete (main.py:28880)
- master_stocktake_result_export (main.py:28901)
- master_stocktake_result_page (main.py:28657)
- master_stocktake_result_resubmit (main.py:28842)
- master_stocktake_result_update (main.py:28814)
- master_stocktake_save (main.py:28609)

## stocktake_selection (4개 함수)

- _select_stocktake_items (main.py:28142)
- master_stocktake_detail_page (main.py:28393)
- master_stocktake_page (main.py:28284)
- master_stocktake_result_page (main.py:28657)

## style (15개 함수)

- _my_security_page (main.py:5515)
- _security_page_html (main.py:21786)
- _stmt_detail_html (main.py:42311)
- _stmt_list_html (main.py:42650)
- daily_stocktake_guide (main.py:8848)
- daily_stocktake_page (main.py:7397)
- master_cron_manage_page (main.py:41126)
- master_custom_channel_page (main.py:18515)
- master_qna_list (main.py:2035)
- master_stocktake_result_page (main.py:28657)
- purchase_order_new_product_guide (main.py:25670)
- purchase_order_product_settings_page (main.py:24997)
- qna_list_page (main.py:1666)
- statement_check_aliases_page (main.py:42950)
- statement_check_month_page (main.py:42785)

## survey (17개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19007)
- master_survey_answer_key_link (main.py:16144)
- master_survey_create (main.py:16271)
- master_survey_delete (main.py:16353)
- master_survey_duplicate (main.py:16364)
- master_survey_list_page (main.py:15833)
- master_survey_qr (main.py:16167)
- master_survey_questions_page (main.py:16445)
- master_survey_responses_export (main.py:17721)
- master_survey_responses_page (main.py:17195)
- master_survey_toggle (main.py:16308)
- master_survey_update_info (main.py:16321)
- survey_answer_key_page (main.py:16195)
- survey_edit_page (main.py:15557)
- survey_list_page (main.py:14813)
- survey_submit (main.py:15373)
- survey_write_page (main.py:14926)

## survey_answer (7개 함수)

- master_survey_question_delete (main.py:17173)
- master_survey_questions_page (main.py:16445)
- master_survey_responses_export (main.py:17721)
- master_survey_responses_page (main.py:17195)
- survey_edit_page (main.py:15557)
- survey_edit_submit (main.py:15775)
- survey_submit (main.py:15373)

## survey_question (14개 함수)

- master_survey_duplicate (main.py:16364)
- master_survey_list_page (main.py:15833)
- master_survey_question_delete (main.py:17173)
- master_survey_question_reorder (main.py:17068)
- master_survey_question_save (main.py:16992)
- master_survey_question_toggle (main.py:17159)
- master_survey_questions_page (main.py:16445)
- master_survey_responses_export (main.py:17721)
- master_survey_responses_page (main.py:17195)
- survey_answer_key_page (main.py:16195)
- survey_edit_page (main.py:15557)
- survey_edit_submit (main.py:15775)
- survey_submit (main.py:15373)
- survey_write_page (main.py:14926)

## survey_question_option (9개 함수)

- master_survey_duplicate (main.py:16364)
- master_survey_question_save (main.py:16992)
- master_survey_questions_page (main.py:16445)
- master_survey_responses_export (main.py:17721)
- master_survey_responses_page (main.py:17195)
- survey_answer_key_page (main.py:16195)
- survey_edit_page (main.py:15557)
- survey_submit (main.py:15373)
- survey_write_page (main.py:14926)

## survey_response (10개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19007)
- master_survey_list_page (main.py:15833)
- master_survey_responses_delete (main.py:17702)
- master_survey_responses_export (main.py:17721)
- master_survey_responses_page (main.py:17195)
- master_survey_responses_request_resubmit (main.py:17491)
- survey_edit_page (main.py:15557)
- survey_edit_submit (main.py:15775)
- survey_list_page (main.py:14813)
- survey_submit (main.py:15373)

## survey_score_legend (4개 함수)

- master_survey_create (main.py:16271)
- master_survey_duplicate (main.py:16364)
- survey_edit_page (main.py:15557)
- survey_write_page (main.py:14926)

## survey_section (8개 함수)

- master_survey_duplicate (main.py:16364)
- master_survey_question_reorder (main.py:17068)
- master_survey_questions_page (main.py:16445)
- master_survey_section_delete (main.py:17146)
- master_survey_section_save (main.py:17114)
- survey_answer_key_page (main.py:16195)
- survey_edit_page (main.py:15557)
- survey_write_page (main.py:14926)

## survey_target_list (5개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19007)
- master_survey_responses_export (main.py:17721)
- master_survey_responses_page (main.py:17195)
- master_survey_target_list_clear (main.py:17691)
- master_survey_target_list_upload (main.py:17511)

## system_settings (48개 함수)

- _apply_hq_targets (main.py:73)
- _cl_branch_on_set (main.py:35979)
- _cl_setting_on (main.py:35958)
- _cl_setting_set (main.py:35965)
- _compute_purchase_order_candidates (main.py:23847)
- _cron_failure_notifications_enabled (main.py:40882)
- _cron_job_enabled (main.py:41022)
- _cron_source_custom (main.py:41050)
- _freshness_should_alert (main.py:37322)
- _ns_teams_enabled (main.py:19998)
- _pagedesc_fetch (main.py:4071)
- _process_product_master_csv_text (main.py:37587)
- _process_vendor_master_csv_text (main.py:37833)
- _sales_rolling_set_status (main.py:29377)
- _sc_branch_on_set (main.py:10365)
- _sc_setting_on (main.py:10276)
- _sc_setting_text (main.py:10293)
- _scan_probe_enabled (main.py:12933)
- _select_stocktake_items (main.py:28142)
- _stocktake_send_announce (main.py:28091)
- api_page_desc (main.py:9694)
- closing_notify_toggle_branch_all (main.py:36245)
- column_defaults_save (main.py:3984)
- cron_check_new_purchase (main.py:19148)
- cron_check_qr_raw_mismatch (main.py:19086)
- cron_closing_reminder (main.py:36397)
- cron_fallback_status (main.py:37396)
- cron_send_eod_alert (main.py:19568)
- cron_send_unsubmitted_reminder (main.py:18934)
- cron_stock_closing_reminder (main.py:10938)
- master_cron_manage_page (main.py:41126)
- master_cron_manage_source_url (main.py:41603)
- master_cron_manage_toggle (main.py:41568)
- master_notification_settings_page (main.py:19927)
- master_teams_webhook_page (main.py:20113)
- master_test_eod_alert (main.py:19376)
- master_toggle_eod_alert (main.py:19453)
- master_toggle_eod_alert_test (main.py:19481)
- master_toggle_purchase_new_teams (main.py:19900)
- master_toggle_qr_raw_mismatch_teams (main.py:19873)

## tbody (1개 함수)

- _stmt_detail_html (main.py:42311)

## td (2개 함수)

- _closing_cash_html (main.py:31510)
- notice_list_page (main.py:1030)

## teams_custom_channel (5개 함수)

- cron_send_scheduled_messages (main.py:18888)
- master_custom_channel_add (main.py:18759)
- master_custom_channel_broadcast (main.py:18795)
- master_custom_channel_delete (main.py:18779)
- master_custom_channel_page (main.py:18515)

## teams_draft_message (4개 함수)

- master_draft_delete (main.py:21075)
- master_draft_list (main.py:21033)
- master_draft_save (main.py:21047)
- master_teams_webhook_page (main.py:20113)

## teams_scheduled_message (11개 함수)

- cron_send_scheduled_messages (main.py:18888)
- master_branch_schedule_add (main.py:20945)
- master_branch_schedule_delete (main.py:21020)
- master_branch_schedule_edit (main.py:20995)
- master_branch_schedule_list (main.py:20970)
- master_branch_schedule_toggle (main.py:20983)
- master_custom_channel_page (main.py:18515)
- master_schedule_add (main.py:18825)
- master_schedule_delete (main.py:18874)
- master_schedule_toggle (main.py:18859)
- master_teams_webhook_page (main.py:20113)

## teams_send_log (3개 함수)

- master_webhook_send_log_page (main.py:17889)
- send_teams_notification (main.py:5674)
- send_teams_notification_to_url (main.py:5629)

## teams_webhook (3개 함수)

- master_teams_webhook_page (main.py:20113)
- master_teams_webhook_save (main.py:20765)
- send_teams_notification (main.py:5674)

## trusted_devices (11개 함수)

- _my_security_page (main.py:5515)
- _retire_same_named_active_devices (main.py:5276)
- active_device_count (auth/device.py:239)
- create_trusted_device (auth/device.py:186)
- device_counts_by_login (auth/device.py:249)
- get_device_by_token (auth/device.py:210)
- get_session (auth/login.py:359)
- list_devices (auth/device.py:270)
- my_security_revoke (main.py:5595)
- revoke_device (auth/device.py:279)
- touch_device (auth/device.py:227)

## urllib (23개 함수)

- _build_scan_url (main.py:11730)
- _closing_back_url (main.py:30936)
- _closing_branch_compare_html (main.py:32140)
- _origin_host (main.py:288)
- _sc_adjust_cell (main.py:6071)
- api_popose_po_export (main.py:10119)
- closing_cash_book_xlsx (main.py:33797)
- closing_changes_page (main.py:32695)
- closing_guide_file (main.py:34789)
- closing_image_delete (main.py:35211)
- closing_page (main.py:32209)
- master_daily_stocktake_export (main.py:9983)
- master_qr_generate_bulk (main.py:39585)
- master_survey_responses_export (main.py:17721)
- master_vendor_eval_export (main.py:14497)
- purchase_order_preview_export (main.py:38982)
- purchase_order_verify_export (main.py:39555)
- purchase_tracking_status_export (main.py:27288)
- safety_stock_compare_export (main.py:40273)
- safety_stock_compare_page (main.py:39930)
- safety_stock_tracking_export (main.py:24692)
- statement_check_export (main.py:43376)
- stock_closing_status_page (main.py:11002)

## vendor_evaluation_answer (8개 함수)

- eval_criteria_delete (main.py:21296)
- eval_criteria_option_delete (main.py:21359)
- master_vendor_eval_export (main.py:14497)
- master_vendor_eval_page (main.py:14247)
- vendor_eval_edit_page (main.py:13940)
- vendor_eval_edit_submit (main.py:14086)
- vendor_eval_history (main.py:13865)
- vendor_eval_submit (main.py:13794)

## vendor_evaluation_v2 (14개 함수)

- _vendor_eval_completed_target_count (main.py:417)
- master_vendor_eval_delete (main.py:14454)
- master_vendor_eval_delete_all (main.py:14472)
- master_vendor_eval_export (main.py:14497)
- master_vendor_eval_page (main.py:14247)
- master_vendor_eval_request_resubmit (main.py:14437)
- master_vendor_eval_summary (main.py:14561)
- vendor_eval_edit_page (main.py:13940)
- vendor_eval_edit_submit (main.py:14086)
- vendor_eval_history (main.py:13865)
- vendor_eval_page (main.py:13558)
- vendor_eval_reeval_next (main.py:14150)
- vendor_eval_reeval_start (main.py:13921)
- vendor_eval_submit (main.py:13794)

## vendor_master (8개 함수)

- _demo_purchase_rows (main.py:537)
- _process_vendor_master_csv_text (main.py:37833)
- _vendor_eval_target_vendor_count (main.py:410)
- init_db (main.py:2463)
- master_page (main.py:22004)
- vendor_master_add (main.py:14772)
- vendor_master_delete (main.py:14796)
- vendor_master_page (main.py:14676)
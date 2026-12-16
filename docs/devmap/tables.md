# 테이블별 사용 함수


## accounts (18개 함수)

- _create_device_auto_session (main.py:5052)
- _device_branch_choices (main.py:4943)
- _security_page_html (main.py:21286)
- add_branch (auth/login.py:154)
- authenticate (auth/login.py:266)
- delete_branch (auth/login.py:225)
- get_branches (auth/login.py:132)
- get_session (auth/login.py:343)
- init_auth_db (auth/login.py:53)
- master_notice_list (main.py:1139)
- master_security_issue_code (main.py:21438)
- master_stocktake_detail_page (main.py:27815)
- master_stocktake_page (main.py:27706)
- master_stocktake_result_page (main.py:28079)
- master_stocktake_result_resubmit (main.py:28264)
- master_stocktake_save (main.py:28031)
- master_view_as (main.py:21461)
- update_branch_account (auth/login.py:181)

## adjustment_log (5개 함수)

- _apply_hq_targets (main.py:75)
- adjust_delete_all_logs (main.py:12878)
- adjust_delete_logs (main.py:12851)
- adjust_get (main.py:12563)
- adjust_post (main.py:12814)

## auto_login_tokens (2개 함수)

- create_auto_login_token (auth/login.py:406)
- get_auto_login_info (auth/login.py:418)

## calendar (3개 함수)

- _cash_book_collect (main.py:32819)
- closing_cash_book_page (main.py:33000)
- closing_cash_book_xlsx (main.py:33122)

## cand (1개 함수)

- _po_get_unregistered_products (main.py:25605)

## cash_daily_movements (2개 함수)

- _closing_cash_carry (main.py:30811)
- _payment_upsert_cash_movement (main.py:30090)

## class (10개 함수)

- _closing_cash_html (main.py:30930)
- _po_verify_render_section (main.py:38383)
- closing_cash_book_page (main.py:33000)
- master_notice_detail (main.py:1362)
- master_notice_list (main.py:1139)
- notice_list_page (main.py:961)
- purchase_order_product_settings_page (main.py:24485)
- safety_stock_compare_page (main.py:38988)
- safety_stock_page (main.py:39435)
- safety_stock_tracking_page (main.py:24030)

## closing_cash (5개 함수)

- _cash_book_collect (main.py:32819)
- _closing_cash_carry (main.py:30811)
- _closing_cash_load (main.py:30790)
- closing_cash_save (main.py:32688)
- closing_page (main.py:31561)

## closing_cash_lines (5개 함수)

- _cash_book_collect (main.py:32819)
- _closing_cash_carry (main.py:30811)
- _closing_cash_load (main.py:30790)
- closing_cash_save (main.py:32688)
- closing_page (main.py:31561)

## closing_change_records (1개 함수)

- _capture_closing_change_record (main.py:31997)

## closing_guide_files (4개 함수)

- _closing_guide_bar (main.py:31182)
- closing_guide_file (main.py:33895)
- closing_guide_upload (main.py:33759)
- closing_guide_view (main.py:33813)

## closing_issues (1개 함수)

- closing_save (main.py:33221)

## closing_memos (2개 함수)

- _closing_get_memos (main.py:30756)
- _closing_save_memo (main.py:30763)

## closing_row_orders (2개 함수)

- _closing_row_order (main.py:30480)
- closing_row_order_save (main.py:32533)

## closing_saves (8개 함수)

- _cl_notify_targets (main.py:35102)
- _closing_get_save (main.py:30747)
- _closing_verify_current (main.py:34567)
- _security_page_html (main.py:21286)
- closing_changes_page (main.py:32020)
- closing_page (main.py:31561)
- closing_save (main.py:33221)
- cron_closing_changes_capture (main.py:35456)

## collections (2개 함수)

- _capture_safety_stock_snapshot (main.py:23766)
- _closing_verify_day_diff (main.py:34601)

## cron_failure_log (3개 함수)

- _cron_last_failure (main.py:40164)
- cron_failure_log_page (main.py:39992)
- report_cron_failure (main.py:39954)

## daily_stocktake_drafts (2개 함수)

- api_daily_stocktake_draft_get (main.py:9244)
- api_daily_stocktake_draft_post (main.py:9284)

## daily_stocktake_lines (6개 함수)

- _dst_missing_items (main.py:8966)
- _dst_write_counts (main.py:8886)
- daily_stocktake_delete (main.py:9364)
- daily_stocktake_page (main.py:7124)
- init_db (main.py:2394)
- master_daily_stocktake_export (main.py:9693)

## daily_stocktake_saves (10개 함수)

- _dst_get_or_create_save (main.py:8861)
- _dst_write_counts (main.py:8886)
- api_daily_stocktake_status (main.py:9192)
- daily_stocktake_close (main.py:9066)
- daily_stocktake_delete (main.py:9364)
- daily_stocktake_page (main.py:7124)
- daily_stocktake_reopen (main.py:9143)
- init_db (main.py:2394)
- master_daily_stocktake_export (main.py:9693)
- master_daily_stocktake_page (main.py:9512)

## data (17개 함수)

- _closing_branch_compare_html (main.py:31492)
- _closing_receipt_form_html (main.py:32303)
- _closing_verify_compare_html (main.py:31413)
- closing_changes_page (main.py:32020)
- closing_page (main.py:31561)
- closing_payments_page (main.py:34364)
- closing_verify_page (main.py:34676)
- closing_verify_preview (main.py:34731)
- daily_stocktake_page (main.py:7124)
- daily_stocktake_test (main.py:8640)
- master_daily_stocktake_page (main.py:9512)
- purchase_order_preview_page (main.py:24221)
- purchase_order_settings_guide (main.py:25268)
- stock_closing_page (main.py:5850)
- stock_closing_status_page (main.py:10712)
- stock_closing_verify (main.py:6361)
- stock_closing_verify_sample (main.py:6582)

## datetime (88개 함수)

- _auto_safety_daily_stats (main.py:23292)
- _backfill_safety_stock_snapshots (main.py:23905)
- _capture_closing_change_record (main.py:31997)
- _capture_stock_reflect_record (main.py:35417)
- _capture_stock_snapshot_on_input (main.py:29795)
- _cash_book_collect (main.py:32819)
- _cleanup_orphan_inventory (main.py:27049)
- _cleanup_sales_retention (main.py:28758)
- _closing_cash_carry (main.py:30811)
- _closing_cash_html (main.py:30930)
- _compute_purchase_tracking_snapshot (main.py:35743)
- _compute_safety_recommendations (main.py:38731)
- _db_admin_collect_overview (main.py:22005)
- _demo_purchase_rows (main.py:479)
- _dst_validate_common (main.py:8987)
- _eod_alert_candidates (main.py:18770)
- _fallback_sweep_stale (main.py:27264)
- _fetch_and_process_purchase_records_csv (main.py:35945)
- _hours_ago (main.py:40175)
- _hq_today (main.py:70)
- _kst_now (main.py:37923)
- _kst_today (main.py:13081)
- _now (auth/device.py:25)
- _payment_backfill_snapshots (main.py:30303)
- _payment_cleanup_old_records (main.py:29424)
- _payment_freshness (main.py:29307)
- _payment_parse_kst_ts (main.py:29607)
- _payment_parse_s3_lm (main.py:29618)
- _payment_refresh_start_snapshot (main.py:30144)
- _safety_compare_load (main.py:38837)
- _safety_stock_dormant_sweep (main.py:23234)
- _sales_rolling_dates (main.py:28788)
- _sc_day_flows (main.py:5660)
- _sc_match_flows (main.py:5727)
- _security_page_html (main.py:21286)
- _select_stocktake_items (main.py:27564)
- _stock_closing_editable_dates (main.py:5514)
- _stock_closing_live_items (main.py:5521)
- _sync_payment_latest (main.py:29628)
- _sync_payment_records (main.py:29450)

## device_auth_pending (4개 함수)

- consume_pending_login (auth/device.py:320)
- create_pending_login (auth/device.py:292)
- get_pending_login (auth/device.py:308)
- increment_pending_attempt (auth/device.py:327)

## device_registration_codes (2개 함수)

- create_registration_code (auth/device.py:133)
- verify_registration_code (auth/device.py:152)

## email (3개 함수)

- _payment_freshness (main.py:29307)
- _payment_parse_s3_lm (main.py:29618)
- send_email (main.py:39898)

## eod_alert_exclusion (4개 함수)

- _eod_alert_candidates (main.py:18770)
- purchase_order_eod_exception_list (main.py:26403)
- purchase_order_eod_exception_save (main.py:26417)
- purchase_order_product_settings_page (main.py:24485)

## eod_alert_log (2개 함수)

- _eod_alert_candidates (main.py:18770)
- cron_send_eod_alert (main.py:19092)

## eval_criteria (11개 함수)

- eval_criteria_add (main.py:20775)
- eval_criteria_delete (main.py:20820)
- eval_criteria_option_add (main.py:20857)
- eval_criteria_page (main.py:20615)
- eval_criteria_toggle (main.py:20843)
- eval_criteria_update_info (main.py:20799)
- master_vendor_eval_export (main.py:14027)
- master_vendor_eval_page (main.py:13777)
- vendor_eval_edit_page (main.py:13470)
- vendor_eval_history (main.py:13395)
- vendor_eval_page (main.py:13088)

## eval_criteria_option (8개 함수)

- eval_criteria_option_add (main.py:20857)
- eval_criteria_option_delete (main.py:20883)
- eval_criteria_option_edit (main.py:20909)
- eval_criteria_page (main.py:20615)
- vendor_eval_edit_page (main.py:13470)
- vendor_eval_edit_submit (main.py:13616)
- vendor_eval_page (main.py:13088)
- vendor_eval_submit (main.py:13324)

## fallback_payloads (8개 함수)

- _fallback_discard (main.py:27249)
- _fallback_peek (main.py:27232)
- _fallback_put (main.py:27198)
- _fallback_sweep_stale (main.py:27264)
- _fallback_take (main.py:27213)
- _payment_live_local_health (main.py:29372)
- cron_fallback_status (main.py:36469)
- master_cron_manage_page (main.py:40184)

## fastapi (39개 함수)

- _dst_draft_scope (main.py:9224)
- _dst_parse_counts (main.py:8806)
- _dst_parse_locs (main.py:8834)
- _dst_validate_common (main.py:8987)
- _generate_app_icon (main.py:21053)
- api_daily_stocktake_draft_get (main.py:9244)
- api_daily_stocktake_draft_post (main.py:9284)
- api_daily_stocktake_status (main.py:9192)
- api_page_desc (main.py:9404)
- api_presence_heartbeat (main.py:9440)
- api_presence_list (main.py:9485)
- closing_guide_file (main.py:33895)
- closing_guide_official (main.py:33881)
- closing_image (main.py:33726)
- closing_notify_toggle (main.py:35304)
- closing_notify_toggle_branch (main.py:35329)
- closing_notify_toggle_branch_all (main.py:35351)
- closing_reminder_test (main.py:35386)
- daily_stocktake_close (main.py:9066)
- daily_stocktake_delete (main.py:9364)
- daily_stocktake_reopen (main.py:9143)
- daily_stocktake_save (main.py:9017)
- inquiry_photo (main.py:34226)
- pwa_manifest (main.py:20980)
- pwa_service_worker (main.py:20997)
- qr_download (main.py:11492)
- scan_probe (main.py:12478)
- stock_closing_notify_desc (main.py:10187)
- stock_closing_notify_toggle (main.py:10151)
- stock_closing_notify_toggle_branch (main.py:10218)
- stock_closing_notify_toggle_branch_all (main.py:10280)
- stock_closing_reminder_test (main.py:10610)
- stock_closing_request (main.py:10317)
- stock_closing_request_test (main.py:10572)
- stock_closing_save (main.py:6812)
- ui_fonts (main.py:21218)
- ui_mock_preview (main.py:21083)
- ui_preview (main.py:21120)
- ui_v2_css (main.py:21111)

## hq_bonus_log (2개 함수)

- _apply_hq_targets (main.py:75)
- init_db (main.py:2394)

## html (54개 함수)

- _cash_book_rows_html (main.py:32955)
- _cl_notify_panel (main.py:35236)
- _closing_box (main.py:31545)
- _closing_branch_compare_html (main.py:31492)
- _closing_cash_html (main.py:30930)
- _closing_compare_table_html (main.py:31297)
- _closing_guide_bar (main.py:31182)
- _closing_receipt_form_html (main.py:32303)
- _closing_stat_chip (main.py:30376)
- _closing_status_card (main.py:30366)
- _closing_verify_compare_html (main.py:31413)
- _closing_verify_example_html (main.py:34654)
- _device_profile_form_fields (main.py:5011)
- _device_verify_html (main.py:5214)
- _my_security_page (main.py:5276)
- _po_verify_export_form_html (main.py:38455)
- _po_verify_page_html (main.py:38417)
- _po_verify_render_section (main.py:38383)
- _purchase_record_status_badge (main.py:643)
- _security_page_html (main.py:21286)
- adjust_get (main.py:12563)
- closing_cash_book_page (main.py:33000)
- closing_changes_page (main.py:32020)
- closing_guide_view (main.py:33813)
- closing_page (main.py:31561)
- closing_payments_page (main.py:34364)
- closing_receipt_view (main.py:34261)
- closing_verify_page (main.py:34676)
- closing_verify_preview (main.py:34731)
- dashboard (main.py:10838)
- inquiry_page (main.py:33938)
- inventory_page (main.py:11137)
- master_cron_manage_page (main.py:40184)
- master_data_page (main.py:22587)
- master_inquiries_page (main.py:34115)
- master_login_history_page (main.py:17527)
- master_stocktake_result_page (main.py:28079)
- master_survey_responses_page (main.py:16725)
- master_vendor_eval_page (main.py:13777)
- master_webhook_send_log_page (main.py:17419)

## id (3개 함수)

- _stmt_detail_html (main.py:41366)
- master_db_admin_page (main.py:22349)
- purchase_tracking_status_page (main.py:26443)

## if (7개 함수)

- _capture_stock_reflect_record (main.py:35417)
- _ensure_closing_change_records (main.py:31988)
- cron_cleanup_old_data (main.py:762)
- ensure_rollup_tables (rollup_actuals.py:18)
- init_auth_db (auth/login.py:53)
- init_db (main.py:2394)
- init_device_auth_db (auth/device.py:54)

## in (3개 함수)

- _db_admin_build_metric_jobs (main.py:21927)
- _db_admin_collect_overview (main.py:22005)
- cron_cleanup_old_data (main.py:762)

## information_schema (1개 함수)

- _db_admin_collect_overview (main.py:22005)

## input (2개 함수)

- _closing_cash_html (main.py:30930)
- purchase_order_product_settings_page (main.py:24485)

## inquiries (5개 함수)

- inquiry_page (main.py:33938)
- inquiry_photo (main.py:34226)
- inquiry_submit (main.py:34021)
- master_inquiries_page (main.py:34115)
- master_inquiries_read (main.py:34200)

## inquiry_photos (3개 함수)

- inquiry_photo (main.py:34226)
- inquiry_submit (main.py:34021)
- master_inquiries_page (main.py:34115)

## inventory (21개 함수)

- _capture_stock_snapshot_on_input (main.py:29795)
- _cleanup_orphan_inventory (main.py:27049)
- _daily_stocktake_items (main.py:7043)
- _fetch_and_process_s3_csv (main.py:27279)
- _process_raw_upload (main.py:37212)
- _process_raw_upload_master (main.py:37035)
- _safety_stock_dormant_sweep (main.py:23234)
- _stock_closing_live_items (main.py:5521)
- _take_stock_snapshot (main.py:29839)
- adjust_quantity (main.py:11837)
- api_qty (main.py:12893)
- cron_check_qr_raw_mismatch (main.py:18610)
- dashboard (main.py:10838)
- inventory_delete_selected (main.py:11303)
- inventory_page (main.py:11137)
- master_data_add (main.py:22758)
- master_data_upload (main.py:22806)
- master_stocktake_detail_page (main.py:27815)
- master_test_qr_raw_mismatch (main.py:19276)
- qr_init_upload (main.py:37724)
- qr_init_upload_ajax (main.py:37658)

## inventory_orphan_cleanup_log (2개 함수)

- _cleanup_orphan_inventory (main.py:27049)
- _log_row (main.py:27133)

## io (5개 함수)

- master_stocktake_result_export (main.py:28323)
- master_survey_target_list_upload (main.py:17041)
- purchase_order_product_master_upload (main.py:26238)
- safety_stock_compare_export (main.py:39331)
- safety_stock_upload (main.py:39796)

## items (22개 함수)

- _demo_purchase_rows (main.py:479)
- _do_scan_and_log (main.py:12238)
- _fetch_and_process_s3_csv (main.py:27279)
- _process_raw_upload (main.py:37212)
- _process_raw_upload_master (main.py:37035)
- _scan_get_core (main.py:12004)
- adjust_get (main.py:12563)
- adjust_post (main.py:12814)
- adjust_quantity (main.py:11837)
- generate_qr_image (main.py:11538)
- is_item_consumable (main.py:183)
- master_data_add (main.py:22758)
- master_data_delete_all (main.py:22891)
- master_data_delete_selected (main.py:22870)
- master_data_page (main.py:22587)
- master_data_upload (main.py:22806)
- master_page (main.py:21504)
- master_qr_generate_bulk (main.py:38643)
- qr_download (main.py:11492)
- qr_page (main.py:11561)
- scan_dup (main.py:12096)
- scan_post (main.py:12517)

## l (1개 함수)

- _sync_item_names_by_code (main.py:26998)

## login_history (2개 함수)

- create_session (auth/login.py:326)
- master_login_history_page (main.py:17527)

## login_security (1개 함수)

- authenticate (auth/login.py:266)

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

- master_notice_create (main.py:1338)
- master_notice_delete (main.py:1579)
- master_notice_detail (main.py:1362)
- master_notice_list (main.py:1139)
- master_notice_update (main.py:1554)
- notice_detail_page (main.py:1008)
- notice_list_page (main.py:961)
- notice_popup_check (main.py:1082)

## notice_popup_dismiss (3개 함수)

- master_notice_delete (main.py:1579)
- notice_popup_check (main.py:1082)
- notice_popup_dismiss (main.py:1110)

## notice_read_log (6개 함수)

- master_notice_delete (main.py:1579)
- master_notice_detail (main.py:1362)
- master_notice_list (main.py:1139)
- notice_detail_page (main.py:1008)
- notice_list_page (main.py:961)
- notice_mark_read (main.py:1061)

## notification_events (1개 함수)

- send_push_notification (main.py:902)

## on (1개 함수)

- init_db (main.py:2394)

## openpyxl (10개 함수)

- _build_po_verify_excel (main.py:38473)
- _build_purchase_order_excel (main.py:37953)
- _parse_sales_xlsx (main.py:28943)
- master_daily_stocktake_export (main.py:9693)
- master_stocktake_result_export (main.py:28323)
- master_survey_responses_export (main.py:17251)
- master_vendor_eval_export (main.py:14027)
- purchase_tracking_status_export (main.py:26776)
- safety_stock_compare_export (main.py:39331)
- statement_check_export (main.py:42417)

## order_cycle_vendor_rule (4개 함수)

- _compute_purchase_order_candidates (main.py:23335)
- purchase_order_product_settings_page (main.py:24485)
- purchase_order_vendor_rule_delete (main.py:26222)
- purchase_order_vendor_rule_save (main.py:26173)

## order_policy (1개 함수)

- _parse_order_cycle (main.py:25766)

## page_presence (2개 함수)

- api_presence_heartbeat (main.py:9440)
- api_presence_list (main.py:9485)

## payment_day_snapshots (9개 함수)

- _closing_load_all (main.py:30409)
- _payment_available_branch_names (main.py:30296)
- _payment_available_dates (main.py:30289)
- _payment_insert_snapshot (main.py:30104)
- _payment_refresh_start_snapshot (main.py:30144)
- _payment_rows_for_date (main.py:30250)
- _payment_snapshot_row (main.py:30121)
- _security_page_html (main.py:21286)
- cron_backfill_payment_snapshots (main.py:847)

## payment_records (23개 함수)

- _cash_book_collect (main.py:32819)
- _cl_notify_panel (main.py:35236)
- _cl_notify_targets (main.py:35102)
- _closing_cash_carry (main.py:30811)
- _closing_guess_guardians (main.py:30694)
- _closing_load_all (main.py:30409)
- _closing_mslot_groups (main.py:31391)
- _closing_payment_fingerprint (main.py:30517)
- _closing_resolve_branch (main.py:30389)
- _closing_verify_current (main.py:34567)
- _payment_available_branch_names (main.py:30296)
- _payment_available_dates (main.py:30289)
- _payment_backfill_snapshots (main.py:30303)
- _payment_capture_start_snapshot (main.py:30196)
- _payment_cleanup_old_records (main.py:29424)
- _payment_create_final_snapshots (main.py:30211)
- _payment_live_rows (main.py:30062)
- _payment_rows_for_date (main.py:30250)
- _save_payment_rows (main.py:29222)
- closing_changes_page (main.py:32020)
- closing_page (main.py:31561)
- cron_backfill_payment_snapshots (main.py:847)
- master_cron_manage_page (main.py:40184)

## payment_slot_state (1개 함수)

- _save_payment_rows (main.py:29222)

## payment_sync_log (9개 함수)

- _payment_cleanup_old_records (main.py:29424)
- _payment_live_local_health (main.py:29372)
- _payment_log_insert (main.py:29352)
- _payment_prev_success (main.py:29288)
- closing_page (main.py:31561)
- closing_verify_page (main.py:34676)
- cron_check_external_data_freshness (main.py:36418)
- cron_fallback_status (main.py:36469)
- master_cron_manage_page (main.py:40184)

## permission_template (2개 함수)

- get_permission_templates (auth/login.py:459)
- save_permission_template (auth/login.py:480)

## permission_template_item (2개 함수)

- get_template_items (auth/login.py:469)
- save_permission_template (auth/login.py:480)

## pg_stat_user_tables (1개 함수)

- _db_admin_collect_overview (main.py:22005)

## pil (3개 함수)

- _compress_image_for_teams_upload (main.py:20324)
- _generate_app_icon (main.py:21053)
- generate_qr_bytes (main.py:11393)

## product_lead_time (1개 함수)

- _process_lead_time_upload (main.py:35850)

## product_master (31개 함수)

- _cleanup_orphan_inventory (main.py:27049)
- _compute_purchase_order_candidates (main.py:23335)
- _compute_purchase_tracking_snapshot (main.py:35743)
- _compute_safety_recommendations (main.py:38731)
- _daily_stocktake_pm_map (main.py:6990)
- _demo_purchase_rows (main.py:479)
- _eod_alert_candidates (main.py:18770)
- _fetch_and_process_purchase_records_csv (main.py:35945)
- _item_cost_map (rollup_actuals.py:109)
- _po_get_unregistered_products (main.py:25605)
- _po_load_product_info (main.py:37934)
- _po_resolve_item_code (main.py:26338)
- _po_verify_build_context (main.py:38266)
- _process_product_master_csv_text (main.py:36655)
- _process_purchase_records_upload (main.py:35646)
- _set_manual_safety_override (main.py:25782)
- _set_min_safety_qty (main.py:25739)
- _set_order_cycle (main.py:25805)
- _stmt_products (main.py:41092)
- init_db (main.py:2394)
- is_item_consumable (main.py:183)
- purchase_order_product_master_bulk_apply (main.py:26064)
- purchase_order_product_master_bulk_save (main.py:25968)
- purchase_order_product_master_hide (main.py:26126)
- purchase_order_product_master_register_new (main.py:25672)
- purchase_order_product_master_save (main.py:25866)
- purchase_order_product_master_unhide_item (main.py:26149)
- purchase_order_product_master_upload (main.py:26238)
- purchase_order_product_settings_page (main.py:24485)
- purchase_order_settings_guide (main.py:25268)
- purchase_tracking_page (main.py:22903)

## psycopg2 (1개 함수)

- _capture_safety_stock_snapshot (main.py:23766)

## pull_requests (4개 함수)

- _create_pull_request (main.py:36198)
- cron_pull_request_complete (main.py:36282)
- cron_pull_request_pending (main.py:36251)
- master_pull_request_status (main.py:40569)

## purchase_approvals (2개 함수)

- cron_upload_purchase_approvals (main.py:36309)
- master_purchase_approvals_data (main.py:40594)

## purchase_order_monthly_exception (5개 함수)

- _compute_purchase_order_candidates (main.py:23335)
- purchase_order_monthly_exception_list (main.py:26349)
- purchase_order_monthly_exception_save (main.py:26369)
- purchase_order_product_settings_page (main.py:24485)
- purchase_order_settings_guide (main.py:25268)

## purchase_records (19개 함수)

- _compute_purchase_order_candidates (main.py:23335)
- _compute_purchase_tracking_snapshot (main.py:35743)
- _daily_stocktake_pm_map (main.py:6990)
- _eod_alert_candidates (main.py:18770)
- _fetch_and_process_purchase_records_csv (main.py:35945)
- _po_get_unregistered_products (main.py:25605)
- _process_purchase_records_upload (main.py:35646)
- _safety_stock_dormant_sweep (main.py:23234)
- _stmt_fetch_orders (main.py:41181)
- cron_check_external_data_freshness (main.py:36418)
- cron_fallback_status (main.py:36469)
- fetch_new_purchase_records_since (main.py:618)
- fetch_purchase_records (main.py:563)
- init_db (main.py:2394)
- master_cron_manage_page (main.py:40184)
- purchase_tracking_page (main.py:22903)
- purchase_tracking_status_export (main.py:26776)
- purchase_tracking_status_page (main.py:26443)
- recompute_month (rollup_actuals.py:134)

## purchase_tracking_snapshot (4개 함수)

- _compute_purchase_tracking_snapshot (main.py:35743)
- purchase_tracking_history_page (main.py:26889)
- purchase_tracking_status_export (main.py:26776)
- purchase_tracking_status_page (main.py:26443)

## push_notification_settings (4개 함수)

- push_get_settings (main.py:2188)
- push_subscribe (main.py:2133)
- push_update_settings (main.py:2210)
- send_push_notification (main.py:902)

## push_subscriptions (4개 함수)

- push_get_settings (main.py:2188)
- push_subscribe (main.py:2133)
- push_update_settings (main.py:2210)
- send_push_notification (main.py:902)

## pypdf (1개 함수)

- _stmt_parse_pdf (main.py:41014)

## pywebpush (1개 함수)

- send_push_notification (main.py:902)

## qna_answer (7개 함수)

- master_qna_answer (main.py:2105)
- master_qna_delete (main.py:2092)
- master_qna_detail (main.py:2005)
- qna_delete (main.py:1941)
- qna_detail_page (main.py:1758)
- qna_edit_form (main.py:1837)
- qna_edit_submit (main.py:1908)

## qna_post (10개 함수)

- master_qna_answer (main.py:2105)
- master_qna_delete (main.py:2092)
- master_qna_detail (main.py:2005)
- master_qna_list (main.py:1966)
- qna_delete (main.py:1941)
- qna_detail_page (main.py:1758)
- qna_edit_form (main.py:1837)
- qna_edit_submit (main.py:1908)
- qna_list_page (main.py:1597)
- qna_write_submit (main.py:1704)

## qr_init_log (2개 함수)

- qr_init_upload (main.py:37724)
- qr_init_upload_ajax (main.py:37658)

## raw_inventory (25개 함수)

- _capture_stock_snapshot_on_input (main.py:29795)
- _cleanup_orphan_inventory (main.py:27049)
- _eod_alert_candidates (main.py:18770)
- _fetch_and_process_s3_csv (main.py:27279)
- _po_get_unregistered_products (main.py:25605)
- _process_raw_upload (main.py:37212)
- _process_raw_upload_master (main.py:37035)
- _raw_inventory_map_asof (main.py:23863)
- _select_stocktake_items (main.py:27564)
- _sync_item_names_by_code (main.py:26998)
- _take_stock_snapshot (main.py:29839)
- cron_check_external_data_freshness (main.py:36418)
- cron_fallback_status (main.py:36469)
- dashboard (main.py:10838)
- fetch_raw_inventory (main.py:5495)
- master_cron_manage_page (main.py:40184)
- master_data_add (main.py:22758)
- master_data_upload (main.py:22806)
- master_page (main.py:21504)
- master_stocktake_detail_page (main.py:27815)
- purchase_tracking_status_export (main.py:26776)
- purchase_tracking_status_page (main.py:26443)
- raw_branch_page (main.py:37410)
- raw_upload_clear (main.py:37386)
- raw_upload_page (main.py:24358)

## raw_inventory_history (3개 함수)

- _fetch_and_process_s3_csv (main.py:27279)
- _raw_inventory_map_asof (main.py:23863)
- stock_closing_verify (main.py:6361)

## receipt_entries (4개 함수)

- _closing_load_all (main.py:30409)
- _closing_save_receipt_groups (main.py:31234)
- closing_receipt_page (main.py:32346)
- closing_receipt_save (main.py:32394)

## receipt_entry_lines (4개 함수)

- _closing_load_all (main.py:30409)
- _closing_save_receipt_groups (main.py:31234)
- closing_receipt_page (main.py:32346)
- closing_receipt_save (main.py:32394)

## receipt_images (5개 함수)

- closing_image (main.py:33726)
- closing_image_delete (main.py:34317)
- closing_page (main.py:31561)
- closing_receipt_view (main.py:34261)
- closing_upload (main.py:33661)

## rollup_actuals (3개 함수)

- _save_sales_rows (main.py:28615)
- cron_rollup_monthly_actuals (main.py:35599)
- cron_sync_sales_latest (main.py:35574)

## rollup_dirty_month (2개 함수)

- mark_rollup_dirty (rollup_actuals.py:79)
- rollup_months (rollup_actuals.py:215)

## safety_stock (12개 함수)

- _compute_purchase_order_candidates (main.py:23335)
- _compute_safety_recommendations (main.py:38731)
- _eod_alert_candidates (main.py:18770)
- _po_get_unregistered_products (main.py:25605)
- _po_verify_build_context (main.py:38266)
- _safety_stock_dormant_sweep (main.py:23234)
- safety_stock_compare_apply (main.py:39184)
- safety_stock_delete (main.py:39859)
- safety_stock_delete_all (main.py:39880)
- safety_stock_page (main.py:39435)
- safety_stock_save (main.py:39759)
- safety_stock_upload (main.py:39796)

## safety_stock_change_log (1개 함수)

- safety_stock_compare_apply (main.py:39184)

## safety_stock_daily_snapshot (5개 함수)

- _capture_safety_stock_snapshot (main.py:23766)
- _safety_tracking_fetch (main.py:23936)
- _safety_tracking_summary (main.py:24011)
- init_db (main.py:2394)
- safety_stock_tracking_page (main.py:24030)

## safety_stock_dormant (1개 함수)

- _safety_stock_dormant_sweep (main.py:23234)

## sales_excluded_summary (4개 함수)

- _cleanup_sales_retention (main.py:28758)
- _known_excluded_names (main.py:28582)
- _save_sales_excluded (main.py:28592)
- _sync_sales_records (main.py:28686)

## sales_item_alias (2개 함수)

- _sales_alias_map (main.py:28526)
- init_db (main.py:2394)

## sales_records (13개 함수)

- _auto_safety_daily_stats (main.py:23292)
- _cleanup_sales_retention (main.py:28758)
- _compute_safety_recommendations (main.py:38731)
- _eod_alert_candidates (main.py:18770)
- _safety_compare_load (main.py:38837)
- _safety_stock_dormant_sweep (main.py:23234)
- _save_sales_rows (main.py:28615)
- _sc_day_flows (main.py:5660)
- _sync_sales_records (main.py:28686)
- cron_check_external_data_freshness (main.py:36418)
- cron_fallback_status (main.py:36469)
- master_cron_manage_page (main.py:40184)
- recompute_month (rollup_actuals.py:134)

## scan_log (12개 함수)

- _do_scan_and_log (main.py:12238)
- _sc_day_flows (main.py:5660)
- _scan_get_core (main.py:12004)
- _stock_closing_live_items (main.py:5521)
- _today_scan_out_map (main.py:53)
- dashboard (main.py:10838)
- master_sc_estimate_test (main.py:6648)
- scan_done (main.py:12269)
- scan_log_delete (main.py:20930)
- scan_log_delete_all (main.py:20958)
- scan_log_page (main.py:12915)
- scan_post (main.py:12517)

## scan_pending_confirm (3개 함수)

- _scan_get_core (main.py:12004)
- scan_confirm (main.py:12203)
- scan_dup (main.py:12096)

## scan_probe_log (1개 함수)

- scan_probe (main.py:12478)

## scan_view_log (2개 함수)

- _scan_log_view (main.py:11919)
- scan_done (main.py:12269)

## sessions (9개 함수)

- _view_as_readonly_guard (main.py:230)
- create_session (auth/login.py:326)
- delete_session (auth/login.py:399)
- get_session (auth/login.py:343)
- init_auth_db (auth/login.py:53)
- master_view_as (main.py:21461)
- master_view_as_exit (main.py:21486)
- my_security_enroll (main.py:5327)
- revoke_device (auth/device.py:279)

## set (33개 함수)

- _apply_hq_targets (main.py:75)
- _capture_safety_stock_snapshot (main.py:23766)
- _compute_purchase_tracking_snapshot (main.py:35743)
- _dst_write_counts (main.py:8886)
- _fetch_and_process_purchase_records_csv (main.py:35945)
- _fetch_and_process_s3_csv (main.py:27279)
- _freshness_should_alert (main.py:36400)
- _payment_upsert_cash_movement (main.py:30090)
- _process_lead_time_upload (main.py:35850)
- _process_product_master_csv_text (main.py:36655)
- _process_purchase_records_upload (main.py:35646)
- _process_raw_upload (main.py:37212)
- _process_raw_upload_master (main.py:37035)
- _process_vendor_master_csv_text (main.py:36901)
- _sales_rolling_set_status (main.py:28799)
- api_daily_stocktake_draft_post (main.py:9284)
- api_presence_heartbeat (main.py:9440)
- closing_cash_save (main.py:32688)
- cron_upload_purchase_approvals (main.py:36309)
- mark_rollup_dirty (rollup_actuals.py:79)
- master_data_add (main.py:22758)
- master_data_upload (main.py:22806)
- master_survey_target_list_upload (main.py:17041)
- notice_popup_dismiss (main.py:1110)
- purchase_order_product_master_save (main.py:25866)
- purchase_order_product_master_upload (main.py:26238)
- qr_init_upload (main.py:37724)
- qr_init_upload_ajax (main.py:37658)
- safety_stock_compare_apply (main.py:39184)
- safety_stock_save (main.py:39759)
- safety_stock_upload (main.py:39796)
- statement_check_alias_save (main.py:42568)
- upsert_suffix (db.py:81)

## sqlite_master (1개 함수)

- init_db (main.py:2394)

## starlette (1개 함수)

- _ui_v2_html_inject (main.py:285)

## statement_item_map (8개 함수)

- _stmt_alias_rows (main.py:41119)
- _stmt_import_file (main.py:42192)
- statement_check_alias_delete (main.py:42598)
- statement_check_alias_save (main.py:42568)
- statement_check_alias_update (main.py:42148)
- statement_check_aliases_page (main.py:42005)
- statement_check_export (main.py:42417)
- statement_check_save (main.py:42469)

## statement_rows (7개 함수)

- _stmt_compare (main.py:41238)
- _stmt_import_file (main.py:42192)
- statement_check_delete (main.py:42616)
- statement_check_export (main.py:42417)
- statement_check_month_page (main.py:41840)
- statement_check_page (main.py:41819)
- statement_check_save (main.py:42469)

## statement_uploads (8개 함수)

- _stmt_compare (main.py:41238)
- _stmt_detail_html (main.py:41366)
- _stmt_import_file (main.py:42192)
- statement_check_delete (main.py:42616)
- statement_check_export (main.py:42417)
- statement_check_month_page (main.py:41840)
- statement_check_page (main.py:41819)
- statement_check_save (main.py:42469)

## stock_closing_lines (6개 함수)

- _capture_stock_reflect_record (main.py:35417)
- init_db (main.py:2394)
- master_sc_estimate_test (main.py:6648)
- stock_closing_page (main.py:5850)
- stock_closing_save (main.py:6812)
- stock_closing_verify (main.py:6361)

## stock_closing_saves (11개 함수)

- _sc_mismatch_branches (main.py:10429)
- _sc_missing_branches (main.py:10389)
- _take_stock_snapshot (main.py:29839)
- cron_closing_changes_capture (main.py:35456)
- init_db (main.py:2394)
- master_sc_estimate_test (main.py:6648)
- stock_closing_page (main.py:5850)
- stock_closing_request (main.py:10317)
- stock_closing_save (main.py:6812)
- stock_closing_status_page (main.py:10712)
- stock_closing_verify (main.py:6361)

## stock_daily_snapshot (4개 함수)

- _capture_stock_snapshot_on_input (main.py:29795)
- _stock_closing_live_items (main.py:5521)
- _take_stock_snapshot (main.py:29839)
- stock_closing_save (main.py:6812)

## stock_reflect_records (1개 함수)

- _capture_stock_reflect_record (main.py:35417)

## stocktake_excluded_items (1개 함수)

- _select_stocktake_items (main.py:27564)

## stocktake_record (8개 함수)

- master_stocktake_detail_page (main.py:27815)
- master_stocktake_page (main.py:27706)
- master_stocktake_result_delete (main.py:28302)
- master_stocktake_result_export (main.py:28323)
- master_stocktake_result_page (main.py:28079)
- master_stocktake_result_resubmit (main.py:28264)
- master_stocktake_result_update (main.py:28236)
- master_stocktake_save (main.py:28031)

## stocktake_selection (4개 함수)

- _select_stocktake_items (main.py:27564)
- master_stocktake_detail_page (main.py:27815)
- master_stocktake_page (main.py:27706)
- master_stocktake_result_page (main.py:28079)

## style (15개 함수)

- _my_security_page (main.py:5276)
- _security_page_html (main.py:21286)
- _stmt_detail_html (main.py:41366)
- _stmt_list_html (main.py:41705)
- daily_stocktake_guide (main.py:8558)
- daily_stocktake_page (main.py:7124)
- master_cron_manage_page (main.py:40184)
- master_custom_channel_page (main.py:18039)
- master_qna_list (main.py:1966)
- master_stocktake_result_page (main.py:28079)
- purchase_order_new_product_guide (main.py:25158)
- purchase_order_product_settings_page (main.py:24485)
- qna_list_page (main.py:1597)
- statement_check_aliases_page (main.py:42005)
- statement_check_month_page (main.py:41840)

## survey (17개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:18531)
- master_survey_answer_key_link (main.py:15674)
- master_survey_create (main.py:15801)
- master_survey_delete (main.py:15883)
- master_survey_duplicate (main.py:15894)
- master_survey_list_page (main.py:15363)
- master_survey_qr (main.py:15697)
- master_survey_questions_page (main.py:15975)
- master_survey_responses_export (main.py:17251)
- master_survey_responses_page (main.py:16725)
- master_survey_toggle (main.py:15838)
- master_survey_update_info (main.py:15851)
- survey_answer_key_page (main.py:15725)
- survey_edit_page (main.py:15087)
- survey_list_page (main.py:14343)
- survey_submit (main.py:14903)
- survey_write_page (main.py:14456)

## survey_answer (7개 함수)

- master_survey_question_delete (main.py:16703)
- master_survey_questions_page (main.py:15975)
- master_survey_responses_export (main.py:17251)
- master_survey_responses_page (main.py:16725)
- survey_edit_page (main.py:15087)
- survey_edit_submit (main.py:15305)
- survey_submit (main.py:14903)

## survey_question (14개 함수)

- master_survey_duplicate (main.py:15894)
- master_survey_list_page (main.py:15363)
- master_survey_question_delete (main.py:16703)
- master_survey_question_reorder (main.py:16598)
- master_survey_question_save (main.py:16522)
- master_survey_question_toggle (main.py:16689)
- master_survey_questions_page (main.py:15975)
- master_survey_responses_export (main.py:17251)
- master_survey_responses_page (main.py:16725)
- survey_answer_key_page (main.py:15725)
- survey_edit_page (main.py:15087)
- survey_edit_submit (main.py:15305)
- survey_submit (main.py:14903)
- survey_write_page (main.py:14456)

## survey_question_option (9개 함수)

- master_survey_duplicate (main.py:15894)
- master_survey_question_save (main.py:16522)
- master_survey_questions_page (main.py:15975)
- master_survey_responses_export (main.py:17251)
- master_survey_responses_page (main.py:16725)
- survey_answer_key_page (main.py:15725)
- survey_edit_page (main.py:15087)
- survey_submit (main.py:14903)
- survey_write_page (main.py:14456)

## survey_response (10개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:18531)
- master_survey_list_page (main.py:15363)
- master_survey_responses_delete (main.py:17232)
- master_survey_responses_export (main.py:17251)
- master_survey_responses_page (main.py:16725)
- master_survey_responses_request_resubmit (main.py:17021)
- survey_edit_page (main.py:15087)
- survey_edit_submit (main.py:15305)
- survey_list_page (main.py:14343)
- survey_submit (main.py:14903)

## survey_score_legend (4개 함수)

- master_survey_create (main.py:15801)
- master_survey_duplicate (main.py:15894)
- survey_edit_page (main.py:15087)
- survey_write_page (main.py:14456)

## survey_section (8개 함수)

- master_survey_duplicate (main.py:15894)
- master_survey_question_reorder (main.py:16598)
- master_survey_questions_page (main.py:15975)
- master_survey_section_delete (main.py:16676)
- master_survey_section_save (main.py:16644)
- survey_answer_key_page (main.py:15725)
- survey_edit_page (main.py:15087)
- survey_write_page (main.py:14456)

## survey_target_list (5개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:18531)
- master_survey_responses_export (main.py:17251)
- master_survey_responses_page (main.py:16725)
- master_survey_target_list_clear (main.py:17221)
- master_survey_target_list_upload (main.py:17041)

## system_settings (48개 함수)

- _apply_hq_targets (main.py:75)
- _cl_branch_on_set (main.py:35085)
- _cl_setting_on (main.py:35064)
- _cl_setting_set (main.py:35071)
- _compute_purchase_order_candidates (main.py:23335)
- _cron_failure_notifications_enabled (main.py:39940)
- _cron_job_enabled (main.py:40080)
- _cron_source_custom (main.py:40108)
- _freshness_should_alert (main.py:36400)
- _ns_teams_enabled (main.py:19522)
- _pagedesc_fetch (main.py:3870)
- _process_product_master_csv_text (main.py:36655)
- _process_vendor_master_csv_text (main.py:36901)
- _sales_rolling_set_status (main.py:28799)
- _sc_branch_on_set (main.py:10075)
- _sc_setting_on (main.py:9986)
- _sc_setting_text (main.py:10003)
- _scan_probe_enabled (main.py:12463)
- _select_stocktake_items (main.py:27564)
- _stocktake_send_announce (main.py:27513)
- api_page_desc (main.py:9404)
- closing_notify_toggle_branch_all (main.py:35351)
- column_defaults_save (main.py:3783)
- cron_check_new_purchase (main.py:18672)
- cron_check_qr_raw_mismatch (main.py:18610)
- cron_closing_reminder (main.py:35503)
- cron_fallback_status (main.py:36469)
- cron_send_eod_alert (main.py:19092)
- cron_send_unsubmitted_reminder (main.py:18458)
- cron_stock_closing_reminder (main.py:10648)
- master_cron_manage_page (main.py:40184)
- master_cron_manage_source_url (main.py:40658)
- master_cron_manage_toggle (main.py:40623)
- master_notification_settings_page (main.py:19451)
- master_teams_webhook_page (main.py:19637)
- master_test_eod_alert (main.py:18900)
- master_toggle_eod_alert (main.py:18977)
- master_toggle_eod_alert_test (main.py:19005)
- master_toggle_purchase_new_teams (main.py:19424)
- master_toggle_qr_raw_mismatch_teams (main.py:19397)

## tbody (1개 함수)

- _stmt_detail_html (main.py:41366)

## td (2개 함수)

- _closing_cash_html (main.py:30930)
- notice_list_page (main.py:961)

## teams_custom_channel (5개 함수)

- cron_send_scheduled_messages (main.py:18412)
- master_custom_channel_add (main.py:18283)
- master_custom_channel_broadcast (main.py:18319)
- master_custom_channel_delete (main.py:18303)
- master_custom_channel_page (main.py:18039)

## teams_draft_message (4개 함수)

- master_draft_delete (main.py:20599)
- master_draft_list (main.py:20557)
- master_draft_save (main.py:20571)
- master_teams_webhook_page (main.py:19637)

## teams_scheduled_message (11개 함수)

- cron_send_scheduled_messages (main.py:18412)
- master_branch_schedule_add (main.py:20469)
- master_branch_schedule_delete (main.py:20544)
- master_branch_schedule_edit (main.py:20519)
- master_branch_schedule_list (main.py:20494)
- master_branch_schedule_toggle (main.py:20507)
- master_custom_channel_page (main.py:18039)
- master_schedule_add (main.py:18349)
- master_schedule_delete (main.py:18398)
- master_schedule_toggle (main.py:18383)
- master_teams_webhook_page (main.py:19637)

## teams_send_log (3개 함수)

- master_webhook_send_log_page (main.py:17419)
- send_teams_notification (main.py:5423)
- send_teams_notification_to_url (main.py:5378)

## teams_webhook (3개 함수)

- master_teams_webhook_page (main.py:19637)
- master_teams_webhook_save (main.py:20289)
- send_teams_notification (main.py:5423)

## trusted_devices (11개 함수)

- _my_security_page (main.py:5276)
- _retire_same_named_active_devices (main.py:5037)
- active_device_count (auth/device.py:239)
- create_trusted_device (auth/device.py:186)
- device_counts_by_login (auth/device.py:249)
- get_device_by_token (auth/device.py:210)
- get_session (auth/login.py:343)
- list_devices (auth/device.py:270)
- my_security_revoke (main.py:5356)
- revoke_device (auth/device.py:279)
- touch_device (auth/device.py:227)

## urllib (21개 함수)

- _closing_back_url (main.py:30356)
- _closing_branch_compare_html (main.py:31492)
- _sc_adjust_cell (main.py:5820)
- api_popose_po_export (main.py:9829)
- closing_cash_book_xlsx (main.py:33122)
- closing_changes_page (main.py:32020)
- closing_guide_file (main.py:33895)
- closing_image_delete (main.py:34317)
- closing_page (main.py:31561)
- master_daily_stocktake_export (main.py:9693)
- master_qr_generate_bulk (main.py:38643)
- master_survey_responses_export (main.py:17251)
- master_vendor_eval_export (main.py:14027)
- purchase_order_preview_export (main.py:38042)
- purchase_order_verify_export (main.py:38613)
- purchase_tracking_status_export (main.py:26776)
- safety_stock_compare_export (main.py:39331)
- safety_stock_compare_page (main.py:38988)
- safety_stock_tracking_export (main.py:24180)
- statement_check_export (main.py:42417)
- stock_closing_status_page (main.py:10712)

## vendor_evaluation_answer (8개 함수)

- eval_criteria_delete (main.py:20820)
- eval_criteria_option_delete (main.py:20883)
- master_vendor_eval_export (main.py:14027)
- master_vendor_eval_page (main.py:13777)
- vendor_eval_edit_page (main.py:13470)
- vendor_eval_edit_submit (main.py:13616)
- vendor_eval_history (main.py:13395)
- vendor_eval_submit (main.py:13324)

## vendor_evaluation_v2 (14개 함수)

- _vendor_eval_completed_target_count (main.py:360)
- master_vendor_eval_delete (main.py:13984)
- master_vendor_eval_delete_all (main.py:14002)
- master_vendor_eval_export (main.py:14027)
- master_vendor_eval_page (main.py:13777)
- master_vendor_eval_request_resubmit (main.py:13967)
- master_vendor_eval_summary (main.py:14091)
- vendor_eval_edit_page (main.py:13470)
- vendor_eval_edit_submit (main.py:13616)
- vendor_eval_history (main.py:13395)
- vendor_eval_page (main.py:13088)
- vendor_eval_reeval_next (main.py:13680)
- vendor_eval_reeval_start (main.py:13451)
- vendor_eval_submit (main.py:13324)

## vendor_master (8개 함수)

- _demo_purchase_rows (main.py:479)
- _process_vendor_master_csv_text (main.py:36901)
- _vendor_eval_target_vendor_count (main.py:353)
- init_db (main.py:2394)
- master_page (main.py:21504)
- vendor_master_add (main.py:14302)
- vendor_master_delete (main.py:14326)
- vendor_master_page (main.py:14206)
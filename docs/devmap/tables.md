# 테이블별 사용 함수


## accounts (18개 함수)

- _create_device_auto_session (main.py:5044)
- _device_branch_choices (main.py:4935)
- _security_page_html (main.py:21258)
- add_branch (auth/login.py:150)
- authenticate (auth/login.py:262)
- delete_branch (auth/login.py:221)
- get_branches (auth/login.py:128)
- get_session (auth/login.py:343)
- init_auth_db (auth/login.py:53)
- master_notice_list (main.py:1137)
- master_security_issue_code (main.py:21410)
- master_stocktake_detail_page (main.py:27777)
- master_stocktake_page (main.py:27668)
- master_stocktake_result_page (main.py:28041)
- master_stocktake_result_resubmit (main.py:28224)
- master_stocktake_save (main.py:27993)
- master_view_as (main.py:21433)
- update_branch_account (auth/login.py:177)

## adjustment_log (5개 함수)

- _apply_hq_targets (main.py:74)
- adjust_delete_all_logs (main.py:12859)
- adjust_delete_logs (main.py:12832)
- adjust_get (main.py:12547)
- adjust_post (main.py:12795)

## auto_login_tokens (2개 함수)

- create_auto_login_token (auth/login.py:406)
- get_auto_login_info (auth/login.py:418)

## calendar (3개 함수)

- _cash_book_collect (main.py:32779)
- closing_cash_book_page (main.py:32960)
- closing_cash_book_xlsx (main.py:33082)

## cand (1개 함수)

- _po_get_unregistered_products (main.py:25569)

## cash_daily_movements (2개 함수)

- _closing_cash_carry (main.py:30771)
- _payment_upsert_cash_movement (main.py:30050)

## class (10개 함수)

- _closing_cash_html (main.py:30890)
- _po_verify_render_section (main.py:38341)
- closing_cash_book_page (main.py:32960)
- master_notice_detail (main.py:1360)
- master_notice_list (main.py:1137)
- notice_list_page (main.py:959)
- purchase_order_product_settings_page (main.py:24451)
- safety_stock_compare_page (main.py:38946)
- safety_stock_page (main.py:39393)
- safety_stock_tracking_page (main.py:24000)

## closing_cash (5개 함수)

- _cash_book_collect (main.py:32779)
- _closing_cash_carry (main.py:30771)
- _closing_cash_load (main.py:30750)
- closing_cash_save (main.py:32648)
- closing_page (main.py:31521)

## closing_cash_lines (5개 함수)

- _cash_book_collect (main.py:32779)
- _closing_cash_carry (main.py:30771)
- _closing_cash_load (main.py:30750)
- closing_cash_save (main.py:32648)
- closing_page (main.py:31521)

## closing_change_records (1개 함수)

- _capture_closing_change_record (main.py:31957)

## closing_guide_files (4개 함수)

- _closing_guide_bar (main.py:31142)
- closing_guide_file (main.py:33855)
- closing_guide_upload (main.py:33719)
- closing_guide_view (main.py:33773)

## closing_issues (1개 함수)

- closing_save (main.py:33181)

## closing_memos (2개 함수)

- _closing_get_memos (main.py:30716)
- _closing_save_memo (main.py:30723)

## closing_row_orders (2개 함수)

- _closing_row_order (main.py:30440)
- closing_row_order_save (main.py:32493)

## closing_saves (8개 함수)

- _cl_notify_targets (main.py:35062)
- _closing_get_save (main.py:30707)
- _closing_verify_current (main.py:34527)
- _security_page_html (main.py:21258)
- closing_changes_page (main.py:31980)
- closing_page (main.py:31521)
- closing_save (main.py:33181)
- cron_closing_changes_capture (main.py:35416)

## collections (2개 함수)

- _capture_safety_stock_snapshot (main.py:23736)
- _closing_verify_day_diff (main.py:34561)

## cron_failure_log (3개 함수)

- _cron_last_failure (main.py:40103)
- cron_failure_log_page (main.py:39931)
- report_cron_failure (main.py:39896)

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

- _closing_branch_compare_html (main.py:31452)
- _closing_receipt_form_html (main.py:32263)
- _closing_verify_compare_html (main.py:31373)
- closing_changes_page (main.py:31980)
- closing_page (main.py:31521)
- closing_payments_page (main.py:34324)
- closing_verify_page (main.py:34636)
- closing_verify_preview (main.py:34691)
- daily_stocktake_page (main.py:7116)
- daily_stocktake_test (main.py:8632)
- master_daily_stocktake_page (main.py:9504)
- purchase_order_preview_page (main.py:24191)
- purchase_order_settings_guide (main.py:25232)
- stock_closing_page (main.py:5842)
- stock_closing_status_page (main.py:10704)
- stock_closing_verify (main.py:6353)
- stock_closing_verify_sample (main.py:6574)

## datetime (88개 함수)

- _auto_safety_daily_stats (main.py:23262)
- _backfill_safety_stock_snapshots (main.py:23875)
- _capture_closing_change_record (main.py:31957)
- _capture_stock_reflect_record (main.py:35377)
- _capture_stock_snapshot_on_input (main.py:29755)
- _cash_book_collect (main.py:32779)
- _cleanup_orphan_inventory (main.py:27011)
- _cleanup_sales_retention (main.py:28718)
- _closing_cash_carry (main.py:30771)
- _closing_cash_html (main.py:30890)
- _compute_purchase_tracking_snapshot (main.py:35703)
- _compute_safety_recommendations (main.py:38689)
- _db_admin_collect_overview (main.py:21977)
- _demo_purchase_rows (main.py:477)
- _dst_validate_common (main.py:8979)
- _eod_alert_candidates (main.py:18742)
- _fallback_sweep_stale (main.py:27226)
- _fetch_and_process_purchase_records_csv (main.py:35905)
- _hours_ago (main.py:40114)
- _hq_today (main.py:69)
- _kst_now (main.py:37881)
- _kst_today (main.py:13059)
- _now (auth/device.py:25)
- _payment_backfill_snapshots (main.py:30263)
- _payment_cleanup_old_records (main.py:29384)
- _payment_freshness (main.py:29267)
- _payment_parse_kst_ts (main.py:29567)
- _payment_parse_s3_lm (main.py:29578)
- _payment_refresh_start_snapshot (main.py:30104)
- _safety_compare_load (main.py:38795)
- _safety_stock_dormant_sweep (main.py:23204)
- _sales_rolling_dates (main.py:28748)
- _sc_day_flows (main.py:5652)
- _sc_match_flows (main.py:5719)
- _security_page_html (main.py:21258)
- _select_stocktake_items (main.py:27526)
- _stock_closing_editable_dates (main.py:5506)
- _stock_closing_live_items (main.py:5513)
- _sync_payment_latest (main.py:29588)
- _sync_payment_records (main.py:29410)

## device_auth_pending (4개 함수)

- consume_pending_login (auth/device.py:320)
- create_pending_login (auth/device.py:292)
- get_pending_login (auth/device.py:308)
- increment_pending_attempt (auth/device.py:327)

## device_registration_codes (2개 함수)

- create_registration_code (auth/device.py:133)
- verify_registration_code (auth/device.py:152)

## email (3개 함수)

- _payment_freshness (main.py:29267)
- _payment_parse_s3_lm (main.py:29578)
- send_email (main.py:39854)

## eod_alert_exclusion (4개 함수)

- _eod_alert_candidates (main.py:18742)
- purchase_order_eod_exception_list (main.py:26367)
- purchase_order_eod_exception_save (main.py:26381)
- purchase_order_product_settings_page (main.py:24451)

## eod_alert_log (2개 함수)

- _eod_alert_candidates (main.py:18742)
- cron_send_eod_alert (main.py:19064)

## eval_criteria (11개 함수)

- eval_criteria_add (main.py:20747)
- eval_criteria_delete (main.py:20792)
- eval_criteria_option_add (main.py:20829)
- eval_criteria_page (main.py:20587)
- eval_criteria_toggle (main.py:20815)
- eval_criteria_update_info (main.py:20771)
- master_vendor_eval_export (main.py:14003)
- master_vendor_eval_page (main.py:13755)
- vendor_eval_edit_page (main.py:13448)
- vendor_eval_history (main.py:13373)
- vendor_eval_page (main.py:13066)

## eval_criteria_option (8개 함수)

- eval_criteria_option_add (main.py:20829)
- eval_criteria_option_delete (main.py:20855)
- eval_criteria_option_edit (main.py:20881)
- eval_criteria_page (main.py:20587)
- vendor_eval_edit_page (main.py:13448)
- vendor_eval_edit_submit (main.py:13594)
- vendor_eval_page (main.py:13066)
- vendor_eval_submit (main.py:13302)

## fallback_payloads (8개 함수)

- _fallback_discard (main.py:27211)
- _fallback_peek (main.py:27194)
- _fallback_put (main.py:27160)
- _fallback_sweep_stale (main.py:27226)
- _fallback_take (main.py:27175)
- _payment_live_local_health (main.py:29332)
- cron_fallback_status (main.py:36429)
- master_cron_manage_page (main.py:40123)

## fastapi (39개 함수)

- _dst_draft_scope (main.py:9216)
- _dst_parse_counts (main.py:8798)
- _dst_parse_locs (main.py:8826)
- _dst_validate_common (main.py:8979)
- _generate_app_icon (main.py:21025)
- api_daily_stocktake_draft_get (main.py:9236)
- api_daily_stocktake_draft_post (main.py:9276)
- api_daily_stocktake_status (main.py:9184)
- api_page_desc (main.py:9396)
- api_presence_heartbeat (main.py:9432)
- api_presence_list (main.py:9477)
- closing_guide_file (main.py:33855)
- closing_guide_official (main.py:33841)
- closing_image (main.py:33686)
- closing_notify_toggle (main.py:35264)
- closing_notify_toggle_branch (main.py:35289)
- closing_notify_toggle_branch_all (main.py:35311)
- closing_reminder_test (main.py:35346)
- daily_stocktake_close (main.py:9058)
- daily_stocktake_delete (main.py:9356)
- daily_stocktake_reopen (main.py:9135)
- daily_stocktake_save (main.py:9009)
- inquiry_photo (main.py:34186)
- pwa_manifest (main.py:20952)
- pwa_service_worker (main.py:20969)
- qr_download (main.py:11480)
- scan_probe (main.py:12462)
- stock_closing_notify_desc (main.py:10179)
- stock_closing_notify_toggle (main.py:10143)
- stock_closing_notify_toggle_branch (main.py:10210)
- stock_closing_notify_toggle_branch_all (main.py:10272)
- stock_closing_reminder_test (main.py:10602)
- stock_closing_request (main.py:10309)
- stock_closing_request_test (main.py:10564)
- stock_closing_save (main.py:6804)
- ui_fonts (main.py:21190)
- ui_mock_preview (main.py:21055)
- ui_preview (main.py:21092)
- ui_v2_css (main.py:21083)

## hq_bonus_log (2개 함수)

- _apply_hq_targets (main.py:74)
- init_db (main.py:2386)

## html (35개 함수)

- _cash_book_rows_html (main.py:32915)
- _cl_notify_panel (main.py:35196)
- _closing_box (main.py:31505)
- _closing_branch_compare_html (main.py:31452)
- _closing_cash_html (main.py:30890)
- _closing_compare_table_html (main.py:31257)
- _closing_guide_bar (main.py:31142)
- _closing_receipt_form_html (main.py:32263)
- _closing_stat_chip (main.py:30336)
- _closing_status_card (main.py:30326)
- _closing_verify_compare_html (main.py:31373)
- _closing_verify_example_html (main.py:34614)
- _device_profile_form_fields (main.py:5003)
- _device_verify_html (main.py:5206)
- _my_security_page (main.py:5268)
- _po_verify_export_form_html (main.py:38413)
- _po_verify_page_html (main.py:38375)
- _po_verify_render_section (main.py:38341)
- _purchase_record_status_badge (main.py:641)
- _security_page_html (main.py:21258)
- closing_cash_book_page (main.py:32960)
- closing_changes_page (main.py:31980)
- closing_guide_view (main.py:33773)
- closing_page (main.py:31521)
- closing_payments_page (main.py:34324)
- closing_receipt_view (main.py:34221)
- closing_verify_page (main.py:34636)
- closing_verify_preview (main.py:34691)
- inquiry_page (main.py:33898)
- master_cron_manage_page (main.py:40123)
- master_inquiries_page (main.py:34075)
- master_login_history_page (main.py:17499)
- purchase_history_page (main.py:2230)
- purchase_order_settings_guide (main.py:25232)
- safety_stock_compare_page (main.py:38946)

## id (3개 함수)

- _stmt_detail_html (main.py:41305)
- master_db_admin_page (main.py:22321)
- purchase_tracking_status_page (main.py:26407)

## if (8개 함수)

- _capture_stock_reflect_record (main.py:35377)
- _ensure_closing_change_records (main.py:31948)
- authenticate (auth/login.py:262)
- cron_cleanup_old_data (main.py:760)
- ensure_rollup_tables (rollup_actuals.py:18)
- init_auth_db (auth/login.py:53)
- init_db (main.py:2386)
- init_device_auth_db (auth/device.py:54)

## in (3개 함수)

- _db_admin_build_metric_jobs (main.py:21899)
- _db_admin_collect_overview (main.py:21977)
- cron_cleanup_old_data (main.py:760)

## information_schema (1개 함수)

- _db_admin_collect_overview (main.py:21977)

## input (2개 함수)

- _closing_cash_html (main.py:30890)
- purchase_order_product_settings_page (main.py:24451)

## inquiries (5개 함수)

- inquiry_page (main.py:33898)
- inquiry_photo (main.py:34186)
- inquiry_submit (main.py:33981)
- master_inquiries_page (main.py:34075)
- master_inquiries_read (main.py:34160)

## inquiry_photos (3개 함수)

- inquiry_photo (main.py:34186)
- inquiry_submit (main.py:33981)
- master_inquiries_page (main.py:34075)

## inventory (21개 함수)

- _capture_stock_snapshot_on_input (main.py:29755)
- _cleanup_orphan_inventory (main.py:27011)
- _daily_stocktake_items (main.py:7035)
- _fetch_and_process_s3_csv (main.py:27241)
- _process_raw_upload (main.py:37172)
- _process_raw_upload_master (main.py:36995)
- _safety_stock_dormant_sweep (main.py:23204)
- _stock_closing_live_items (main.py:5513)
- _take_stock_snapshot (main.py:29799)
- adjust_quantity (main.py:11821)
- api_qty (main.py:12874)
- cron_check_qr_raw_mismatch (main.py:18582)
- dashboard (main.py:10830)
- inventory_delete_selected (main.py:11291)
- inventory_page (main.py:11127)
- master_data_add (main.py:22728)
- master_data_upload (main.py:22776)
- master_stocktake_detail_page (main.py:27777)
- master_test_qr_raw_mismatch (main.py:19248)
- qr_init_upload (main.py:37682)
- qr_init_upload_ajax (main.py:37616)

## inventory_orphan_cleanup_log (2개 함수)

- _cleanup_orphan_inventory (main.py:27011)
- _log_row (main.py:27095)

## io (5개 함수)

- master_stocktake_result_export (main.py:28283)
- master_survey_target_list_upload (main.py:17015)
- purchase_order_product_master_upload (main.py:26202)
- safety_stock_compare_export (main.py:39289)
- safety_stock_upload (main.py:39752)

## items (22개 함수)

- _demo_purchase_rows (main.py:477)
- _do_scan_and_log (main.py:12222)
- _fetch_and_process_s3_csv (main.py:27241)
- _process_raw_upload (main.py:37172)
- _process_raw_upload_master (main.py:36995)
- _scan_get_core (main.py:11988)
- adjust_get (main.py:12547)
- adjust_post (main.py:12795)
- adjust_quantity (main.py:11821)
- generate_qr_image (main.py:11526)
- is_item_consumable (main.py:182)
- master_data_add (main.py:22728)
- master_data_delete_all (main.py:22861)
- master_data_delete_selected (main.py:22840)
- master_data_page (main.py:22559)
- master_data_upload (main.py:22776)
- master_page (main.py:21476)
- master_qr_generate_bulk (main.py:38601)
- qr_download (main.py:11480)
- qr_page (main.py:11549)
- scan_dup (main.py:12080)
- scan_post (main.py:12501)

## l (1개 함수)

- _sync_item_names_by_code (main.py:26960)

## login_history (2개 함수)

- create_session (auth/login.py:326)
- master_login_history_page (main.py:17499)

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

- _build_po_verify_excel (main.py:38431)
- _build_purchase_order_excel (main.py:37911)
- _parse_sales_xlsx (main.py:28903)
- master_daily_stocktake_export (main.py:9685)
- master_stocktake_result_export (main.py:28283)
- master_survey_responses_export (main.py:17225)
- master_vendor_eval_export (main.py:14003)
- purchase_tracking_status_export (main.py:26740)
- safety_stock_compare_export (main.py:39289)
- statement_check_export (main.py:42356)

## order_cycle_vendor_rule (4개 함수)

- _compute_purchase_order_candidates (main.py:23305)
- purchase_order_product_settings_page (main.py:24451)
- purchase_order_vendor_rule_delete (main.py:26186)
- purchase_order_vendor_rule_save (main.py:26137)

## order_policy (1개 함수)

- _parse_order_cycle (main.py:25730)

## page_presence (2개 함수)

- api_presence_heartbeat (main.py:9432)
- api_presence_list (main.py:9477)

## payment_day_snapshots (9개 함수)

- _closing_load_all (main.py:30369)
- _payment_available_branch_names (main.py:30256)
- _payment_available_dates (main.py:30249)
- _payment_insert_snapshot (main.py:30064)
- _payment_refresh_start_snapshot (main.py:30104)
- _payment_rows_for_date (main.py:30210)
- _payment_snapshot_row (main.py:30081)
- _security_page_html (main.py:21258)
- cron_backfill_payment_snapshots (main.py:845)

## payment_records (23개 함수)

- _cash_book_collect (main.py:32779)
- _cl_notify_panel (main.py:35196)
- _cl_notify_targets (main.py:35062)
- _closing_cash_carry (main.py:30771)
- _closing_guess_guardians (main.py:30654)
- _closing_load_all (main.py:30369)
- _closing_mslot_groups (main.py:31351)
- _closing_payment_fingerprint (main.py:30477)
- _closing_resolve_branch (main.py:30349)
- _closing_verify_current (main.py:34527)
- _payment_available_branch_names (main.py:30256)
- _payment_available_dates (main.py:30249)
- _payment_backfill_snapshots (main.py:30263)
- _payment_capture_start_snapshot (main.py:30156)
- _payment_cleanup_old_records (main.py:29384)
- _payment_create_final_snapshots (main.py:30171)
- _payment_live_rows (main.py:30022)
- _payment_rows_for_date (main.py:30210)
- _save_payment_rows (main.py:29182)
- closing_changes_page (main.py:31980)
- closing_page (main.py:31521)
- cron_backfill_payment_snapshots (main.py:845)
- master_cron_manage_page (main.py:40123)

## payment_slot_state (1개 함수)

- _save_payment_rows (main.py:29182)

## payment_sync_log (9개 함수)

- _payment_cleanup_old_records (main.py:29384)
- _payment_live_local_health (main.py:29332)
- _payment_log_insert (main.py:29312)
- _payment_prev_success (main.py:29248)
- closing_page (main.py:31521)
- closing_verify_page (main.py:34636)
- cron_check_external_data_freshness (main.py:36378)
- cron_fallback_status (main.py:36429)
- master_cron_manage_page (main.py:40123)

## permission_template (2개 함수)

- get_permission_templates (auth/login.py:459)
- save_permission_template (auth/login.py:480)

## permission_template_item (2개 함수)

- get_template_items (auth/login.py:469)
- save_permission_template (auth/login.py:480)

## pg_stat_user_tables (1개 함수)

- _db_admin_collect_overview (main.py:21977)

## pil (3개 함수)

- _compress_image_for_teams_upload (main.py:20296)
- _generate_app_icon (main.py:21025)
- generate_qr_bytes (main.py:11381)

## product_lead_time (1개 함수)

- _process_lead_time_upload (main.py:35810)

## product_master (31개 함수)

- _cleanup_orphan_inventory (main.py:27011)
- _compute_purchase_order_candidates (main.py:23305)
- _compute_purchase_tracking_snapshot (main.py:35703)
- _compute_safety_recommendations (main.py:38689)
- _daily_stocktake_pm_map (main.py:6982)
- _demo_purchase_rows (main.py:477)
- _eod_alert_candidates (main.py:18742)
- _fetch_and_process_purchase_records_csv (main.py:35905)
- _item_cost_map (rollup_actuals.py:109)
- _po_get_unregistered_products (main.py:25569)
- _po_load_product_info (main.py:37892)
- _po_resolve_item_code (main.py:26302)
- _po_verify_build_context (main.py:38224)
- _process_product_master_csv_text (main.py:36615)
- _process_purchase_records_upload (main.py:35606)
- _set_manual_safety_override (main.py:25746)
- _set_min_safety_qty (main.py:25703)
- _set_order_cycle (main.py:25769)
- _stmt_products (main.py:41031)
- init_db (main.py:2386)
- is_item_consumable (main.py:182)
- purchase_order_product_master_bulk_apply (main.py:26028)
- purchase_order_product_master_bulk_save (main.py:25932)
- purchase_order_product_master_hide (main.py:26090)
- purchase_order_product_master_register_new (main.py:25636)
- purchase_order_product_master_save (main.py:25830)
- purchase_order_product_master_unhide_item (main.py:26113)
- purchase_order_product_master_upload (main.py:26202)
- purchase_order_product_settings_page (main.py:24451)
- purchase_order_settings_guide (main.py:25232)
- purchase_tracking_page (main.py:22873)

## psycopg2 (1개 함수)

- _capture_safety_stock_snapshot (main.py:23736)

## pull_requests (4개 함수)

- _create_pull_request (main.py:36158)
- cron_pull_request_complete (main.py:36242)
- cron_pull_request_pending (main.py:36211)
- master_pull_request_status (main.py:40508)

## purchase_approvals (2개 함수)

- cron_upload_purchase_approvals (main.py:36269)
- master_purchase_approvals_data (main.py:40533)

## purchase_order_monthly_exception (5개 함수)

- _compute_purchase_order_candidates (main.py:23305)
- purchase_order_monthly_exception_list (main.py:26313)
- purchase_order_monthly_exception_save (main.py:26333)
- purchase_order_product_settings_page (main.py:24451)
- purchase_order_settings_guide (main.py:25232)

## purchase_records (19개 함수)

- _compute_purchase_order_candidates (main.py:23305)
- _compute_purchase_tracking_snapshot (main.py:35703)
- _daily_stocktake_pm_map (main.py:6982)
- _eod_alert_candidates (main.py:18742)
- _fetch_and_process_purchase_records_csv (main.py:35905)
- _po_get_unregistered_products (main.py:25569)
- _process_purchase_records_upload (main.py:35606)
- _safety_stock_dormant_sweep (main.py:23204)
- _stmt_fetch_orders (main.py:41120)
- cron_check_external_data_freshness (main.py:36378)
- cron_fallback_status (main.py:36429)
- fetch_new_purchase_records_since (main.py:616)
- fetch_purchase_records (main.py:561)
- init_db (main.py:2386)
- master_cron_manage_page (main.py:40123)
- purchase_tracking_page (main.py:22873)
- purchase_tracking_status_export (main.py:26740)
- purchase_tracking_status_page (main.py:26407)
- recompute_month (rollup_actuals.py:134)

## purchase_tracking_snapshot (4개 함수)

- _compute_purchase_tracking_snapshot (main.py:35703)
- purchase_tracking_history_page (main.py:26853)
- purchase_tracking_status_export (main.py:26740)
- purchase_tracking_status_page (main.py:26407)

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

- _stmt_parse_pdf (main.py:40953)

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

- qr_init_upload (main.py:37682)
- qr_init_upload_ajax (main.py:37616)

## raw_inventory (25개 함수)

- _capture_stock_snapshot_on_input (main.py:29755)
- _cleanup_orphan_inventory (main.py:27011)
- _eod_alert_candidates (main.py:18742)
- _fetch_and_process_s3_csv (main.py:27241)
- _po_get_unregistered_products (main.py:25569)
- _process_raw_upload (main.py:37172)
- _process_raw_upload_master (main.py:36995)
- _raw_inventory_map_asof (main.py:23833)
- _select_stocktake_items (main.py:27526)
- _sync_item_names_by_code (main.py:26960)
- _take_stock_snapshot (main.py:29799)
- cron_check_external_data_freshness (main.py:36378)
- cron_fallback_status (main.py:36429)
- dashboard (main.py:10830)
- fetch_raw_inventory (main.py:5487)
- master_cron_manage_page (main.py:40123)
- master_data_add (main.py:22728)
- master_data_upload (main.py:22776)
- master_page (main.py:21476)
- master_stocktake_detail_page (main.py:27777)
- purchase_tracking_status_export (main.py:26740)
- purchase_tracking_status_page (main.py:26407)
- raw_branch_page (main.py:37370)
- raw_upload_clear (main.py:37346)
- raw_upload_page (main.py:24326)

## raw_inventory_history (3개 함수)

- _fetch_and_process_s3_csv (main.py:27241)
- _raw_inventory_map_asof (main.py:23833)
- stock_closing_verify (main.py:6353)

## receipt_entries (4개 함수)

- _closing_load_all (main.py:30369)
- _closing_save_receipt_groups (main.py:31194)
- closing_receipt_page (main.py:32306)
- closing_receipt_save (main.py:32354)

## receipt_entry_lines (4개 함수)

- _closing_load_all (main.py:30369)
- _closing_save_receipt_groups (main.py:31194)
- closing_receipt_page (main.py:32306)
- closing_receipt_save (main.py:32354)

## receipt_images (5개 함수)

- closing_image (main.py:33686)
- closing_image_delete (main.py:34277)
- closing_page (main.py:31521)
- closing_receipt_view (main.py:34221)
- closing_upload (main.py:33621)

## rollup_actuals (3개 함수)

- _save_sales_rows (main.py:28575)
- cron_rollup_monthly_actuals (main.py:35559)
- cron_sync_sales_latest (main.py:35534)

## rollup_dirty_month (2개 함수)

- mark_rollup_dirty (rollup_actuals.py:79)
- rollup_months (rollup_actuals.py:215)

## safety_stock (12개 함수)

- _compute_purchase_order_candidates (main.py:23305)
- _compute_safety_recommendations (main.py:38689)
- _eod_alert_candidates (main.py:18742)
- _po_get_unregistered_products (main.py:25569)
- _po_verify_build_context (main.py:38224)
- _safety_stock_dormant_sweep (main.py:23204)
- safety_stock_compare_apply (main.py:39142)
- safety_stock_delete (main.py:39815)
- safety_stock_delete_all (main.py:39836)
- safety_stock_page (main.py:39393)
- safety_stock_save (main.py:39715)
- safety_stock_upload (main.py:39752)

## safety_stock_change_log (1개 함수)

- safety_stock_compare_apply (main.py:39142)

## safety_stock_daily_snapshot (5개 함수)

- _capture_safety_stock_snapshot (main.py:23736)
- _safety_tracking_fetch (main.py:23906)
- _safety_tracking_summary (main.py:23981)
- init_db (main.py:2386)
- safety_stock_tracking_page (main.py:24000)

## safety_stock_dormant (1개 함수)

- _safety_stock_dormant_sweep (main.py:23204)

## sales_excluded_summary (4개 함수)

- _cleanup_sales_retention (main.py:28718)
- _known_excluded_names (main.py:28542)
- _save_sales_excluded (main.py:28552)
- _sync_sales_records (main.py:28646)

## sales_item_alias (2개 함수)

- _sales_alias_map (main.py:28486)
- init_db (main.py:2386)

## sales_records (13개 함수)

- _auto_safety_daily_stats (main.py:23262)
- _cleanup_sales_retention (main.py:28718)
- _compute_safety_recommendations (main.py:38689)
- _eod_alert_candidates (main.py:18742)
- _safety_compare_load (main.py:38795)
- _safety_stock_dormant_sweep (main.py:23204)
- _save_sales_rows (main.py:28575)
- _sc_day_flows (main.py:5652)
- _sync_sales_records (main.py:28646)
- cron_check_external_data_freshness (main.py:36378)
- cron_fallback_status (main.py:36429)
- master_cron_manage_page (main.py:40123)
- recompute_month (rollup_actuals.py:134)

## scan_log (12개 함수)

- _do_scan_and_log (main.py:12222)
- _sc_day_flows (main.py:5652)
- _scan_get_core (main.py:11988)
- _stock_closing_live_items (main.py:5513)
- _today_scan_out_map (main.py:52)
- dashboard (main.py:10830)
- master_sc_estimate_test (main.py:6640)
- scan_done (main.py:12253)
- scan_log_delete (main.py:20902)
- scan_log_delete_all (main.py:20930)
- scan_log_page (main.py:12896)
- scan_post (main.py:12501)

## scan_pending_confirm (3개 함수)

- _scan_get_core (main.py:11988)
- scan_confirm (main.py:12187)
- scan_dup (main.py:12080)

## scan_probe_log (1개 함수)

- scan_probe (main.py:12462)

## scan_view_log (2개 함수)

- _scan_log_view (main.py:11903)
- scan_done (main.py:12253)

## sessions (9개 함수)

- _view_as_readonly_guard (main.py:228)
- create_session (auth/login.py:326)
- delete_session (auth/login.py:399)
- get_session (auth/login.py:343)
- init_auth_db (auth/login.py:53)
- master_view_as (main.py:21433)
- master_view_as_exit (main.py:21458)
- my_security_enroll (main.py:5319)
- revoke_device (auth/device.py:279)

## set (33개 함수)

- _apply_hq_targets (main.py:74)
- _capture_safety_stock_snapshot (main.py:23736)
- _compute_purchase_tracking_snapshot (main.py:35703)
- _dst_write_counts (main.py:8878)
- _fetch_and_process_purchase_records_csv (main.py:35905)
- _fetch_and_process_s3_csv (main.py:27241)
- _freshness_should_alert (main.py:36360)
- _payment_upsert_cash_movement (main.py:30050)
- _process_lead_time_upload (main.py:35810)
- _process_product_master_csv_text (main.py:36615)
- _process_purchase_records_upload (main.py:35606)
- _process_raw_upload (main.py:37172)
- _process_raw_upload_master (main.py:36995)
- _process_vendor_master_csv_text (main.py:36861)
- _sales_rolling_set_status (main.py:28759)
- api_daily_stocktake_draft_post (main.py:9276)
- api_presence_heartbeat (main.py:9432)
- closing_cash_save (main.py:32648)
- cron_upload_purchase_approvals (main.py:36269)
- mark_rollup_dirty (rollup_actuals.py:79)
- master_data_add (main.py:22728)
- master_data_upload (main.py:22776)
- master_survey_target_list_upload (main.py:17015)
- notice_popup_dismiss (main.py:1108)
- purchase_order_product_master_save (main.py:25830)
- purchase_order_product_master_upload (main.py:26202)
- qr_init_upload (main.py:37682)
- qr_init_upload_ajax (main.py:37616)
- safety_stock_compare_apply (main.py:39142)
- safety_stock_save (main.py:39715)
- safety_stock_upload (main.py:39752)
- statement_check_alias_save (main.py:42507)
- upsert_suffix (db.py:81)

## sqlite_master (1개 함수)

- init_db (main.py:2386)

## starlette (1개 함수)

- _ui_v2_html_inject (main.py:283)

## statement_item_map (8개 함수)

- _stmt_alias_rows (main.py:41058)
- _stmt_import_file (main.py:42131)
- statement_check_alias_delete (main.py:42537)
- statement_check_alias_save (main.py:42507)
- statement_check_alias_update (main.py:42087)
- statement_check_aliases_page (main.py:41944)
- statement_check_export (main.py:42356)
- statement_check_save (main.py:42408)

## statement_rows (7개 함수)

- _stmt_compare (main.py:41177)
- _stmt_import_file (main.py:42131)
- statement_check_delete (main.py:42555)
- statement_check_export (main.py:42356)
- statement_check_month_page (main.py:41779)
- statement_check_page (main.py:41758)
- statement_check_save (main.py:42408)

## statement_uploads (8개 함수)

- _stmt_compare (main.py:41177)
- _stmt_detail_html (main.py:41305)
- _stmt_import_file (main.py:42131)
- statement_check_delete (main.py:42555)
- statement_check_export (main.py:42356)
- statement_check_month_page (main.py:41779)
- statement_check_page (main.py:41758)
- statement_check_save (main.py:42408)

## stock_closing_lines (6개 함수)

- _capture_stock_reflect_record (main.py:35377)
- init_db (main.py:2386)
- master_sc_estimate_test (main.py:6640)
- stock_closing_page (main.py:5842)
- stock_closing_save (main.py:6804)
- stock_closing_verify (main.py:6353)

## stock_closing_saves (11개 함수)

- _sc_mismatch_branches (main.py:10421)
- _sc_missing_branches (main.py:10381)
- _take_stock_snapshot (main.py:29799)
- cron_closing_changes_capture (main.py:35416)
- init_db (main.py:2386)
- master_sc_estimate_test (main.py:6640)
- stock_closing_page (main.py:5842)
- stock_closing_request (main.py:10309)
- stock_closing_save (main.py:6804)
- stock_closing_status_page (main.py:10704)
- stock_closing_verify (main.py:6353)

## stock_daily_snapshot (4개 함수)

- _capture_stock_snapshot_on_input (main.py:29755)
- _stock_closing_live_items (main.py:5513)
- _take_stock_snapshot (main.py:29799)
- stock_closing_save (main.py:6804)

## stock_reflect_records (1개 함수)

- _capture_stock_reflect_record (main.py:35377)

## stocktake_excluded_items (1개 함수)

- _select_stocktake_items (main.py:27526)

## stocktake_record (8개 함수)

- master_stocktake_detail_page (main.py:27777)
- master_stocktake_page (main.py:27668)
- master_stocktake_result_delete (main.py:28262)
- master_stocktake_result_export (main.py:28283)
- master_stocktake_result_page (main.py:28041)
- master_stocktake_result_resubmit (main.py:28224)
- master_stocktake_result_update (main.py:28196)
- master_stocktake_save (main.py:27993)

## stocktake_selection (4개 함수)

- _select_stocktake_items (main.py:27526)
- master_stocktake_detail_page (main.py:27777)
- master_stocktake_page (main.py:27668)
- master_stocktake_result_page (main.py:28041)

## style (15개 함수)

- _my_security_page (main.py:5268)
- _security_page_html (main.py:21258)
- _stmt_detail_html (main.py:41305)
- _stmt_list_html (main.py:41644)
- daily_stocktake_guide (main.py:8550)
- daily_stocktake_page (main.py:7116)
- master_cron_manage_page (main.py:40123)
- master_custom_channel_page (main.py:18011)
- master_qna_list (main.py:1958)
- master_stocktake_result_page (main.py:28041)
- purchase_order_new_product_guide (main.py:25122)
- purchase_order_product_settings_page (main.py:24451)
- qna_list_page (main.py:1595)
- statement_check_aliases_page (main.py:41944)
- statement_check_month_page (main.py:41779)

## survey (17개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:18503)
- master_survey_answer_key_link (main.py:15650)
- master_survey_create (main.py:15777)
- master_survey_delete (main.py:15859)
- master_survey_duplicate (main.py:15870)
- master_survey_list_page (main.py:15339)
- master_survey_qr (main.py:15673)
- master_survey_questions_page (main.py:15951)
- master_survey_responses_export (main.py:17225)
- master_survey_responses_page (main.py:16701)
- master_survey_toggle (main.py:15814)
- master_survey_update_info (main.py:15827)
- survey_answer_key_page (main.py:15701)
- survey_edit_page (main.py:15063)
- survey_list_page (main.py:14319)
- survey_submit (main.py:14879)
- survey_write_page (main.py:14432)

## survey_answer (7개 함수)

- master_survey_question_delete (main.py:16679)
- master_survey_questions_page (main.py:15951)
- master_survey_responses_export (main.py:17225)
- master_survey_responses_page (main.py:16701)
- survey_edit_page (main.py:15063)
- survey_edit_submit (main.py:15281)
- survey_submit (main.py:14879)

## survey_question (14개 함수)

- master_survey_duplicate (main.py:15870)
- master_survey_list_page (main.py:15339)
- master_survey_question_delete (main.py:16679)
- master_survey_question_reorder (main.py:16574)
- master_survey_question_save (main.py:16498)
- master_survey_question_toggle (main.py:16665)
- master_survey_questions_page (main.py:15951)
- master_survey_responses_export (main.py:17225)
- master_survey_responses_page (main.py:16701)
- survey_answer_key_page (main.py:15701)
- survey_edit_page (main.py:15063)
- survey_edit_submit (main.py:15281)
- survey_submit (main.py:14879)
- survey_write_page (main.py:14432)

## survey_question_option (9개 함수)

- master_survey_duplicate (main.py:15870)
- master_survey_question_save (main.py:16498)
- master_survey_questions_page (main.py:15951)
- master_survey_responses_export (main.py:17225)
- master_survey_responses_page (main.py:16701)
- survey_answer_key_page (main.py:15701)
- survey_edit_page (main.py:15063)
- survey_submit (main.py:14879)
- survey_write_page (main.py:14432)

## survey_response (10개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:18503)
- master_survey_list_page (main.py:15339)
- master_survey_responses_delete (main.py:17206)
- master_survey_responses_export (main.py:17225)
- master_survey_responses_page (main.py:16701)
- master_survey_responses_request_resubmit (main.py:16995)
- survey_edit_page (main.py:15063)
- survey_edit_submit (main.py:15281)
- survey_list_page (main.py:14319)
- survey_submit (main.py:14879)

## survey_score_legend (4개 함수)

- master_survey_create (main.py:15777)
- master_survey_duplicate (main.py:15870)
- survey_edit_page (main.py:15063)
- survey_write_page (main.py:14432)

## survey_section (8개 함수)

- master_survey_duplicate (main.py:15870)
- master_survey_question_reorder (main.py:16574)
- master_survey_questions_page (main.py:15951)
- master_survey_section_delete (main.py:16652)
- master_survey_section_save (main.py:16620)
- survey_answer_key_page (main.py:15701)
- survey_edit_page (main.py:15063)
- survey_write_page (main.py:14432)

## survey_target_list (5개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:18503)
- master_survey_responses_export (main.py:17225)
- master_survey_responses_page (main.py:16701)
- master_survey_target_list_clear (main.py:17195)
- master_survey_target_list_upload (main.py:17015)

## system_settings (47개 함수)

- _apply_hq_targets (main.py:74)
- _cl_branch_on_set (main.py:35045)
- _cl_setting_on (main.py:35024)
- _cl_setting_set (main.py:35031)
- _compute_purchase_order_candidates (main.py:23305)
- _cron_job_enabled (main.py:40019)
- _cron_source_custom (main.py:40047)
- _freshness_should_alert (main.py:36360)
- _ns_teams_enabled (main.py:19494)
- _pagedesc_fetch (main.py:3862)
- _process_product_master_csv_text (main.py:36615)
- _process_vendor_master_csv_text (main.py:36861)
- _sales_rolling_set_status (main.py:28759)
- _sc_branch_on_set (main.py:10067)
- _sc_setting_on (main.py:9978)
- _sc_setting_text (main.py:9995)
- _scan_probe_enabled (main.py:12447)
- _select_stocktake_items (main.py:27526)
- _stocktake_send_announce (main.py:27475)
- api_page_desc (main.py:9396)
- closing_notify_toggle_branch_all (main.py:35311)
- column_defaults_save (main.py:3775)
- cron_check_new_purchase (main.py:18644)
- cron_check_qr_raw_mismatch (main.py:18582)
- cron_closing_reminder (main.py:35463)
- cron_fallback_status (main.py:36429)
- cron_send_eod_alert (main.py:19064)
- cron_send_unsubmitted_reminder (main.py:18430)
- cron_stock_closing_reminder (main.py:10640)
- master_cron_manage_page (main.py:40123)
- master_cron_manage_source_url (main.py:40597)
- master_cron_manage_toggle (main.py:40562)
- master_notification_settings_page (main.py:19423)
- master_teams_webhook_page (main.py:19609)
- master_test_eod_alert (main.py:18872)
- master_toggle_eod_alert (main.py:18949)
- master_toggle_eod_alert_test (main.py:18977)
- master_toggle_purchase_new_teams (main.py:19396)
- master_toggle_qr_raw_mismatch_teams (main.py:19369)
- master_toggle_scan_probe (main.py:19006)

## tbody (1개 함수)

- _stmt_detail_html (main.py:41305)

## td (2개 함수)

- _closing_cash_html (main.py:30890)
- notice_list_page (main.py:959)

## teams_custom_channel (5개 함수)

- cron_send_scheduled_messages (main.py:18384)
- master_custom_channel_add (main.py:18255)
- master_custom_channel_broadcast (main.py:18291)
- master_custom_channel_delete (main.py:18275)
- master_custom_channel_page (main.py:18011)

## teams_draft_message (4개 함수)

- master_draft_delete (main.py:20571)
- master_draft_list (main.py:20529)
- master_draft_save (main.py:20543)
- master_teams_webhook_page (main.py:19609)

## teams_scheduled_message (11개 함수)

- cron_send_scheduled_messages (main.py:18384)
- master_branch_schedule_add (main.py:20441)
- master_branch_schedule_delete (main.py:20516)
- master_branch_schedule_edit (main.py:20491)
- master_branch_schedule_list (main.py:20466)
- master_branch_schedule_toggle (main.py:20479)
- master_custom_channel_page (main.py:18011)
- master_schedule_add (main.py:18321)
- master_schedule_delete (main.py:18370)
- master_schedule_toggle (main.py:18355)
- master_teams_webhook_page (main.py:19609)

## teams_send_log (3개 함수)

- master_webhook_send_log_page (main.py:17393)
- send_teams_notification (main.py:5415)
- send_teams_notification_to_url (main.py:5370)

## teams_webhook (3개 함수)

- master_teams_webhook_page (main.py:19609)
- master_teams_webhook_save (main.py:20261)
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

- _closing_back_url (main.py:30316)
- _closing_branch_compare_html (main.py:31452)
- _sc_adjust_cell (main.py:5812)
- api_popose_po_export (main.py:9821)
- closing_cash_book_xlsx (main.py:33082)
- closing_changes_page (main.py:31980)
- closing_guide_file (main.py:33855)
- closing_image_delete (main.py:34277)
- closing_page (main.py:31521)
- master_daily_stocktake_export (main.py:9685)
- master_qr_generate_bulk (main.py:38601)
- master_survey_responses_export (main.py:17225)
- master_vendor_eval_export (main.py:14003)
- purchase_order_preview_export (main.py:38000)
- purchase_order_verify_export (main.py:38571)
- purchase_tracking_status_export (main.py:26740)
- safety_stock_compare_export (main.py:39289)
- safety_stock_compare_page (main.py:38946)
- safety_stock_tracking_export (main.py:24150)
- statement_check_export (main.py:42356)
- stock_closing_status_page (main.py:10704)

## vendor_evaluation_answer (8개 함수)

- eval_criteria_delete (main.py:20792)
- eval_criteria_option_delete (main.py:20855)
- master_vendor_eval_export (main.py:14003)
- master_vendor_eval_page (main.py:13755)
- vendor_eval_edit_page (main.py:13448)
- vendor_eval_edit_submit (main.py:13594)
- vendor_eval_history (main.py:13373)
- vendor_eval_submit (main.py:13302)

## vendor_evaluation_v2 (14개 함수)

- _vendor_eval_completed_target_count (main.py:358)
- master_vendor_eval_delete (main.py:13960)
- master_vendor_eval_delete_all (main.py:13978)
- master_vendor_eval_export (main.py:14003)
- master_vendor_eval_page (main.py:13755)
- master_vendor_eval_request_resubmit (main.py:13943)
- master_vendor_eval_summary (main.py:14067)
- vendor_eval_edit_page (main.py:13448)
- vendor_eval_edit_submit (main.py:13594)
- vendor_eval_history (main.py:13373)
- vendor_eval_page (main.py:13066)
- vendor_eval_reeval_next (main.py:13658)
- vendor_eval_reeval_start (main.py:13429)
- vendor_eval_submit (main.py:13302)

## vendor_master (8개 함수)

- _demo_purchase_rows (main.py:477)
- _process_vendor_master_csv_text (main.py:36861)
- _vendor_eval_target_vendor_count (main.py:351)
- init_db (main.py:2386)
- master_page (main.py:21476)
- vendor_master_add (main.py:14278)
- vendor_master_delete (main.py:14302)
- vendor_master_page (main.py:14182)
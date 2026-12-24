# 테이블별 사용 함수


## accounts (20개 함수)

- _create_device_auto_session (main.py:5773)
- _device_branch_choices (main.py:5664)
- _safety_stock_page_response (main.py:1384)
- _security_page_html (main.py:22861)
- add_branch (auth/login.py:170)
- authenticate (auth/login.py:282)
- auto_login (main.py:6086)
- delete_branch (auth/login.py:241)
- get_branches (auth/login.py:148)
- get_session (auth/login.py:362)
- init_auth_db (auth/login.py:53)
- master_notice_list (main.py:1481)
- master_security_issue_code (main.py:23025)
- master_stocktake_detail_page (main.py:29733)
- master_stocktake_page (main.py:29624)
- master_stocktake_result_page (main.py:29997)
- master_stocktake_result_resubmit (main.py:30182)
- master_stocktake_save (main.py:29949)
- master_view_as (main.py:23048)
- update_branch_account (auth/login.py:197)

## adjustment_log (5개 함수)

- _apply_hq_targets (main.py:74)
- adjust_delete_all_logs (main.py:14323)
- adjust_delete_logs (main.py:14296)
- adjust_get (main.py:14008)
- adjust_post (main.py:14259)

## auto_login_tokens (2개 함수)

- create_auto_login_token (auth/login.py:435)
- get_auto_login_info (auth/login.py:451)

## calendar (3개 함수)

- _cash_book_collect (main.py:34899)
- closing_cash_book_page (main.py:35080)
- closing_cash_book_xlsx (main.py:35202)

## cand (1개 함수)

- _po_get_unregistered_products (main.py:27226)

## cash_daily_movements (2개 함수)

- _closing_cash_carry (main.py:32796)
- _payment_upsert_cash_movement (main.py:32075)

## class (10개 함수)

- _closing_cash_html (main.py:32915)
- _po_verify_render_section (main.py:40774)
- closing_cash_book_page (main.py:35080)
- master_notice_detail (main.py:1704)
- master_notice_list (main.py:1481)
- notice_list_page (main.py:1182)
- purchase_order_product_settings_page (main.py:26105)
- safety_stock_compare_page (main.py:41381)
- safety_stock_page (main.py:41828)
- safety_stock_tracking_page (main.py:25650)

## closing_cash (5개 함수)

- _cash_book_collect (main.py:34899)
- _closing_cash_carry (main.py:32796)
- _closing_cash_load (main.py:32775)
- closing_cash_save (main.py:34768)
- closing_page (main.py:33614)

## closing_cash_lines (5개 함수)

- _cash_book_collect (main.py:34899)
- _closing_cash_carry (main.py:32796)
- _closing_cash_load (main.py:32775)
- closing_cash_save (main.py:34768)
- closing_page (main.py:33614)

## closing_change_records (1개 함수)

- _capture_closing_change_record (main.py:34077)

## closing_guide_files (4개 함수)

- _closing_guide_bar (main.py:33167)
- closing_guide_file (main.py:36194)
- closing_guide_upload (main.py:36058)
- closing_guide_view (main.py:36112)

## closing_issues (1개 함수)

- closing_save (main.py:35301)

## closing_memos (2개 함수)

- _closing_get_memos (main.py:32741)
- _closing_save_memo (main.py:32748)

## closing_row_orders (2개 함수)

- _closing_row_order (main.py:32465)
- closing_row_order_save (main.py:34613)

## closing_saves (8개 함수)

- _cl_notify_targets (main.py:37401)
- _closing_get_save (main.py:32732)
- _closing_verify_current (main.py:36866)
- _security_page_html (main.py:22861)
- closing_changes_page (main.py:34100)
- closing_page (main.py:33614)
- closing_save (main.py:35301)
- cron_closing_changes_capture (main.py:37755)

## collections (2개 함수)

- _capture_safety_stock_snapshot (main.py:25386)
- _closing_verify_day_diff (main.py:36900)

## cron_failure_log (3개 함수)

- _cron_last_failure (main.py:42559)
- cron_failure_log_page (main.py:42387)
- report_cron_failure (main.py:42349)

## daily_stocktake_drafts (4개 함수)

- api_daily_stocktake_draft_get (main.py:10227)
- api_daily_stocktake_draft_post (main.py:10267)
- daily_stocktake_close (main.py:10043)
- daily_stocktake_save (main.py:9987)

## daily_stocktake_lines (6개 함수)

- _dst_missing_items (main.py:9936)
- _dst_write_counts (main.py:9833)
- daily_stocktake_delete (main.py:10432)
- daily_stocktake_page (main.py:7875)
- init_db (main.py:2736)
- master_daily_stocktake_export (main.py:10764)

## daily_stocktake_saves (10개 함수)

- _dst_get_or_create_save (main.py:9808)
- _dst_write_counts (main.py:9833)
- api_daily_stocktake_status (main.py:10175)
- daily_stocktake_close (main.py:10043)
- daily_stocktake_delete (main.py:10432)
- daily_stocktake_page (main.py:7875)
- daily_stocktake_reopen (main.py:10126)
- init_db (main.py:2736)
- master_daily_stocktake_export (main.py:10764)
- master_daily_stocktake_page (main.py:10580)

## data (18개 함수)

- _closing_branch_compare_html (main.py:33545)
- _closing_receipt_form_html (main.py:34383)
- _closing_verify_compare_html (main.py:33466)
- _safety_stock_page_response (main.py:1384)
- closing_changes_page (main.py:34100)
- closing_page (main.py:33614)
- closing_payments_page (main.py:36663)
- closing_verify_page (main.py:36975)
- closing_verify_preview (main.py:37030)
- daily_stocktake_page (main.py:7875)
- daily_stocktake_test (main.py:9587)
- master_daily_stocktake_page (main.py:10580)
- purchase_order_preview_page (main.py:25841)
- purchase_order_settings_guide (main.py:26888)
- stock_closing_page (main.py:6579)
- stock_closing_status_page (main.py:11783)
- stock_closing_verify (main.py:7090)
- stock_closing_verify_sample (main.py:7311)

## datetime (98개 함수)

- _auto_safety_daily_stats (main.py:24898)
- _backfill_safety_stock_snapshots (main.py:25525)
- _capture_closing_change_record (main.py:34077)
- _capture_stock_reflect_record (main.py:37716)
- _capture_stock_snapshot_on_input (main.py:31780)
- _cash_book_collect (main.py:34899)
- _cleanup_orphan_inventory (main.py:28670)
- _cleanup_sales_retention (main.py:30716)
- _closing_cash_carry (main.py:32796)
- _closing_cash_html (main.py:32915)
- _compute_purchase_tracking_snapshot (main.py:38068)
- _compute_safety_recommendations (main.py:41124)
- _db_admin_collect_overview (main.py:23593)
- _demo_purchase_rows (main.py:686)
- _dst_validate_common (main.py:9957)
- _eod_alert_candidates (main.py:20315)
- _fallback_sweep_stale (main.py:29058)
- _fetch_and_process_purchase_records_csv (main.py:38272)
- _hours_ago (main.py:42570)
- _hq_today (main.py:69)
- _ingest_http_last_modified_iso (main.py:28823)
- _kst_now (main.py:40314)
- _kst_today (main.py:14526)
- _now (auth/device.py:25)
- _payment_backfill_snapshots (main.py:32288)
- _payment_cleanup_old_records (main.py:31409)
- _payment_freshness (main.py:31292)
- _payment_parse_kst_ts (main.py:31592)
- _payment_parse_s3_lm (main.py:31603)
- _payment_refresh_start_snapshot (main.py:32129)
- _public_watermark_html (main.py:15788)
- _receipt_ocr_backfill (main.py:35751)
- _safety_compare_load (main.py:41230)
- _safety_stock_dormant_sweep (main.py:24840)
- _sales_rolling_dates (main.py:30746)
- _sc_day_flows (main.py:6389)
- _sc_match_flows (main.py:6456)
- _scan_confirm_core (main.py:13502)
- _scan_get_core (main.py:13198)
- _scan_speed_hit (main.py:13691)

## device_auth_pending (4개 함수)

- consume_pending_login (auth/device.py:323)
- create_pending_login (auth/device.py:295)
- get_pending_login (auth/device.py:311)
- increment_pending_attempt (auth/device.py:330)

## device_registration_codes (2개 함수)

- create_registration_code (auth/device.py:133)
- verify_registration_code (auth/device.py:152)

## email (4개 함수)

- _ingest_http_last_modified_iso (main.py:28823)
- _payment_freshness (main.py:31292)
- _payment_parse_s3_lm (main.py:31603)
- send_email (main.py:42293)

## eod_alert_exclusion (4개 함수)

- _eod_alert_candidates (main.py:20315)
- purchase_order_eod_exception_list (main.py:28024)
- purchase_order_eod_exception_save (main.py:28038)
- purchase_order_product_settings_page (main.py:26105)

## eod_alert_log (2개 함수)

- _eod_alert_candidates (main.py:20315)
- cron_send_eod_alert (main.py:20637)

## eval_criteria (11개 함수)

- eval_criteria_add (main.py:22320)
- eval_criteria_delete (main.py:22365)
- eval_criteria_option_add (main.py:22402)
- eval_criteria_page (main.py:22160)
- eval_criteria_toggle (main.py:22388)
- eval_criteria_update_info (main.py:22344)
- master_vendor_eval_export (main.py:15472)
- master_vendor_eval_page (main.py:15222)
- vendor_eval_edit_page (main.py:14915)
- vendor_eval_history (main.py:14840)
- vendor_eval_page (main.py:14533)

## eval_criteria_option (8개 함수)

- eval_criteria_option_add (main.py:22402)
- eval_criteria_option_delete (main.py:22428)
- eval_criteria_option_edit (main.py:22454)
- eval_criteria_page (main.py:22160)
- vendor_eval_edit_page (main.py:14915)
- vendor_eval_edit_submit (main.py:15061)
- vendor_eval_page (main.py:14533)
- vendor_eval_submit (main.py:14769)

## external_ingest_receipts (6개 함수)

- _external_ingest_status (main.py:28961)
- _record_external_ingest_receipt (main.py:28899)
- cron_check_external_data_freshness (main.py:38778)
- cron_fallback_status (main.py:38841)
- dashboard (main.py:11909)
- master_cron_manage_page (main.py:42579)

## fallback_payloads (10개 함수)

- _fallback_discard (main.py:29043)
- _fallback_peek (main.py:29026)
- _fallback_peek_with_meta (main.py:29012)
- _fallback_put (main.py:28853)
- _fallback_sweep_stale (main.py:29058)
- _fallback_take_with_meta (main.py:28873)
- _payment_live_local_health (main.py:31357)
- cron_fallback_status (main.py:38841)
- init_db (main.py:2736)
- master_cron_manage_page (main.py:42579)

## fastapi (39개 함수)

- _dst_draft_scope (main.py:10207)
- _dst_parse_counts (main.py:9753)
- _dst_parse_locs (main.py:9781)
- _dst_validate_common (main.py:9957)
- _generate_app_icon (main.py:22603)
- api_daily_stocktake_draft_get (main.py:10227)
- api_daily_stocktake_draft_post (main.py:10267)
- api_daily_stocktake_status (main.py:10175)
- api_page_desc (main.py:10472)
- api_presence_heartbeat (main.py:10508)
- api_presence_list (main.py:10553)
- closing_guide_file (main.py:36194)
- closing_guide_official (main.py:36180)
- closing_image (main.py:36025)
- closing_notify_toggle (main.py:37603)
- closing_notify_toggle_branch (main.py:37628)
- closing_notify_toggle_branch_all (main.py:37650)
- closing_reminder_test (main.py:37685)
- daily_stocktake_close (main.py:10043)
- daily_stocktake_delete (main.py:10432)
- daily_stocktake_reopen (main.py:10126)
- daily_stocktake_save (main.py:9987)
- inquiry_photo (main.py:36525)
- pwa_manifest (main.py:22525)
- pwa_service_worker (main.py:22542)
- qr_download (main.py:12628)
- scan_probe (main.py:13923)
- stock_closing_notify_desc (main.py:11258)
- stock_closing_notify_toggle (main.py:11222)
- stock_closing_notify_toggle_branch (main.py:11289)
- stock_closing_notify_toggle_branch_all (main.py:11351)
- stock_closing_reminder_test (main.py:11681)
- stock_closing_request (main.py:11388)
- stock_closing_request_test (main.py:11643)
- stock_closing_save (main.py:7541)
- ui_fonts (main.py:22779)
- ui_mock_preview (main.py:22633)
- ui_preview (main.py:22681)
- ui_v2_css (main.py:22672)

## hq_bonus_log (2개 함수)

- _apply_hq_targets (main.py:74)
- init_db (main.py:2736)

## html (55개 함수)

- _cash_book_rows_html (main.py:35035)
- _cl_notify_panel (main.py:37535)
- _closing_box (main.py:33598)
- _closing_branch_compare_html (main.py:33545)
- _closing_cash_html (main.py:32915)
- _closing_compare_table_html (main.py:33350)
- _closing_guide_bar (main.py:33167)
- _closing_receipt_form_html (main.py:34383)
- _closing_stat_chip (main.py:32361)
- _closing_status_card (main.py:32351)
- _closing_verify_compare_html (main.py:33466)
- _closing_verify_example_html (main.py:36953)
- _device_profile_form_fields (main.py:5732)
- _device_verify_html (main.py:5925)
- _my_security_page (main.py:5987)
- _po_verify_export_form_html (main.py:40846)
- _po_verify_page_html (main.py:40808)
- _po_verify_render_section (main.py:40774)
- _purchase_record_status_badge (main.py:850)
- _safety_stock_page_response (main.py:1384)
- _security_page_html (main.py:22861)
- adjust_get (main.py:14008)
- closing_cash_book_page (main.py:35080)
- closing_changes_page (main.py:34100)
- closing_guide_view (main.py:36112)
- closing_page (main.py:33614)
- closing_payments_page (main.py:36663)
- closing_receipt_view (main.py:36560)
- closing_verify_page (main.py:36975)
- closing_verify_preview (main.py:37030)
- dashboard (main.py:11909)
- inquiry_page (main.py:36237)
- inventory_page (main.py:12230)
- master_cron_manage_page (main.py:42579)
- master_data_page (main.py:24175)
- master_inquiries_page (main.py:36414)
- master_login_history_page (main.py:19061)
- master_stocktake_result_page (main.py:29997)
- master_survey_responses_page (main.py:18259)
- master_vendor_eval_page (main.py:15222)

## id (3개 함수)

- _stmt_detail_html (main.py:43796)
- master_db_admin_page (main.py:23937)
- purchase_tracking_status_page (main.py:28064)

## if (7개 함수)

- _capture_stock_reflect_record (main.py:37716)
- _ensure_closing_change_records (main.py:34068)
- cron_cleanup_old_data (main.py:969)
- ensure_rollup_tables (rollup_actuals.py:18)
- init_auth_db (auth/login.py:53)
- init_db (main.py:2736)
- init_device_auth_db (auth/device.py:54)

## in (3개 함수)

- _db_admin_build_metric_jobs (main.py:23515)
- _db_admin_collect_overview (main.py:23593)
- cron_cleanup_old_data (main.py:969)

## information_schema (1개 함수)

- _db_admin_collect_overview (main.py:23593)

## input (2개 함수)

- _closing_cash_html (main.py:32915)
- purchase_order_product_settings_page (main.py:26105)

## inquiries (5개 함수)

- inquiry_page (main.py:36237)
- inquiry_photo (main.py:36525)
- inquiry_submit (main.py:36320)
- master_inquiries_page (main.py:36414)
- master_inquiries_read (main.py:36499)

## inquiry_photos (3개 함수)

- inquiry_photo (main.py:36525)
- inquiry_submit (main.py:36320)
- master_inquiries_page (main.py:36414)

## inventory (23개 함수)

- _adjust_quantity_with_conn (main.py:12973)
- _capture_stock_snapshot_on_input (main.py:31780)
- _cleanup_orphan_inventory (main.py:28670)
- _daily_stocktake_items (main.py:7794)
- _dst_base_version (main.py:7772)
- _fetch_and_process_s3_csv (main.py:29073)
- _process_raw_upload (main.py:39597)
- _process_raw_upload_master (main.py:39418)
- _safety_stock_dormant_sweep (main.py:24840)
- _stock_closing_live_items (main.py:6250)
- _take_stock_snapshot (main.py:31824)
- api_qty (main.py:14338)
- cron_check_qr_raw_mismatch (main.py:20155)
- dashboard (main.py:11909)
- inventory_delete_selected (main.py:12396)
- inventory_page (main.py:12230)
- master_data_add (main.py:24346)
- master_data_upload (main.py:24394)
- master_stocktake_detail_page (main.py:29733)
- master_test_qr_raw_mismatch (main.py:20821)
- qr_init_upload (main.py:40113)
- qr_init_upload_ajax (main.py:40045)
- voice_aliases_page (main.py:10347)

## inventory_orphan_cleanup_log (2개 함수)

- _cleanup_orphan_inventory (main.py:28670)
- _log_row (main.py:28754)

## io (5개 함수)

- master_stocktake_result_export (main.py:30241)
- master_survey_target_list_upload (main.py:18575)
- purchase_order_product_master_upload (main.py:27859)
- safety_stock_compare_export (main.py:41724)
- safety_stock_upload (main.py:42191)

## items (22개 함수)

- _adjust_quantity_with_conn (main.py:12973)
- _demo_purchase_rows (main.py:686)
- _do_scan_and_log (main.py:13642)
- _fetch_and_process_s3_csv (main.py:29073)
- _process_raw_upload (main.py:39597)
- _process_raw_upload_master (main.py:39418)
- _scan_get_core (main.py:13198)
- adjust_get (main.py:14008)
- adjust_post (main.py:14259)
- generate_qr_image (main.py:12674)
- is_item_consumable (main.py:182)
- master_data_add (main.py:24346)
- master_data_delete_all (main.py:24481)
- master_data_delete_selected (main.py:24460)
- master_data_page (main.py:24175)
- master_data_upload (main.py:24394)
- master_page (main.py:23091)
- master_qr_generate_bulk (main.py:41036)
- qr_download (main.py:12628)
- qr_page (main.py:12697)
- scan_dup (main.py:13305)
- scan_post (main.py:13962)

## l (1개 함수)

- _sync_item_names_by_code (main.py:28619)

## login_history (2개 함수)

- create_session (auth/login.py:345)
- master_login_history_page (main.py:19061)

## login_security (1개 함수)

- authenticate (auth/login.py:282)

## menu_permission (3개 함수)

- get_menu_permissions (auth/login.py:470)
- has_menu_permission (auth/login.py:457)
- set_menu_permission (auth/login.py:481)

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

- master_notice_create (main.py:1680)
- master_notice_delete (main.py:1921)
- master_notice_detail (main.py:1704)
- master_notice_list (main.py:1481)
- master_notice_update (main.py:1896)
- notice_detail_page (main.py:1229)
- notice_list_page (main.py:1182)
- notice_popup_check (main.py:1303)

## notice_popup_dismiss (3개 함수)

- master_notice_delete (main.py:1921)
- notice_popup_check (main.py:1303)
- notice_popup_dismiss (main.py:1331)

## notice_read_log (6개 함수)

- master_notice_delete (main.py:1921)
- master_notice_detail (main.py:1704)
- master_notice_list (main.py:1481)
- notice_detail_page (main.py:1229)
- notice_list_page (main.py:1182)
- notice_mark_read (main.py:1282)

## notification_events (1개 함수)

- send_push_notification (main.py:1123)

## on (1개 함수)

- init_db (main.py:2736)

## openpyxl (10개 함수)

- _build_po_verify_excel (main.py:40864)
- _build_purchase_order_excel (main.py:40344)
- _parse_sales_xlsx (main.py:30922)
- master_daily_stocktake_export (main.py:10764)
- master_stocktake_result_export (main.py:30241)
- master_survey_responses_export (main.py:18785)
- master_vendor_eval_export (main.py:15472)
- purchase_tracking_status_export (main.py:28397)
- safety_stock_compare_export (main.py:41724)
- statement_check_export (main.py:44861)

## order_cycle_vendor_rule (4개 함수)

- _compute_purchase_order_candidates (main.py:24941)
- purchase_order_product_settings_page (main.py:26105)
- purchase_order_vendor_rule_delete (main.py:27843)
- purchase_order_vendor_rule_save (main.py:27794)

## order_policy (1개 함수)

- _parse_order_cycle (main.py:27387)

## page_presence (2개 함수)

- api_presence_heartbeat (main.py:10508)
- api_presence_list (main.py:10553)

## payment_day_snapshots (9개 함수)

- _closing_load_all (main.py:32394)
- _payment_available_branch_names (main.py:32281)
- _payment_available_dates (main.py:32274)
- _payment_insert_snapshot (main.py:32089)
- _payment_refresh_start_snapshot (main.py:32129)
- _payment_rows_for_date (main.py:32235)
- _payment_snapshot_row (main.py:32106)
- _security_page_html (main.py:22861)
- cron_backfill_payment_snapshots (main.py:1068)

## payment_records (23개 함수)

- _cash_book_collect (main.py:34899)
- _cl_notify_panel (main.py:37535)
- _cl_notify_targets (main.py:37401)
- _closing_cash_carry (main.py:32796)
- _closing_guess_guardians (main.py:32679)
- _closing_load_all (main.py:32394)
- _closing_mslot_groups (main.py:33444)
- _closing_payment_fingerprint (main.py:32502)
- _closing_resolve_branch (main.py:32374)
- _closing_verify_current (main.py:36866)
- _payment_available_branch_names (main.py:32281)
- _payment_available_dates (main.py:32274)
- _payment_backfill_snapshots (main.py:32288)
- _payment_capture_start_snapshot (main.py:32181)
- _payment_cleanup_old_records (main.py:31409)
- _payment_create_final_snapshots (main.py:32196)
- _payment_live_rows (main.py:32047)
- _payment_rows_for_date (main.py:32235)
- _save_payment_rows (main.py:31207)
- closing_changes_page (main.py:34100)
- closing_page (main.py:33614)
- cron_backfill_payment_snapshots (main.py:1068)
- master_cron_manage_page (main.py:42579)

## payment_slot_state (1개 함수)

- _save_payment_rows (main.py:31207)

## payment_sync_log (9개 함수)

- _payment_cleanup_old_records (main.py:31409)
- _payment_live_local_health (main.py:31357)
- _payment_log_insert (main.py:31337)
- _payment_prev_success (main.py:31273)
- closing_page (main.py:33614)
- closing_verify_page (main.py:36975)
- cron_check_external_data_freshness (main.py:38778)
- cron_fallback_status (main.py:38841)
- master_cron_manage_page (main.py:42579)

## permission_template (2개 함수)

- get_permission_templates (auth/login.py:492)
- save_permission_template (auth/login.py:513)

## permission_template_item (2개 함수)

- get_template_items (auth/login.py:502)
- save_permission_template (auth/login.py:513)

## pg_stat_user_tables (1개 함수)

- _db_admin_collect_overview (main.py:23593)

## pil (4개 함수)

- _compress_image_for_teams_upload (main.py:21869)
- _generate_app_icon (main.py:22603)
- closing_upload (main.py:35942)
- generate_qr_bytes (main.py:12535)

## product_lead_time (1개 함수)

- _process_lead_time_upload (main.py:38175)

## product_master (31개 함수)

- _cleanup_orphan_inventory (main.py:28670)
- _compute_purchase_order_candidates (main.py:24941)
- _compute_purchase_tracking_snapshot (main.py:38068)
- _compute_safety_recommendations (main.py:41124)
- _daily_stocktake_pm_map (main.py:7719)
- _demo_purchase_rows (main.py:686)
- _eod_alert_candidates (main.py:20315)
- _fetch_and_process_purchase_records_csv (main.py:38272)
- _item_cost_map (rollup_actuals.py:109)
- _po_get_unregistered_products (main.py:27226)
- _po_load_product_info (main.py:40325)
- _po_resolve_item_code (main.py:27959)
- _po_verify_build_context (main.py:40657)
- _process_product_master_csv_text (main.py:39038)
- _process_purchase_records_upload (main.py:37969)
- _set_manual_safety_override (main.py:27403)
- _set_min_safety_qty (main.py:27360)
- _set_order_cycle (main.py:27426)
- _stmt_products (main.py:43522)
- init_db (main.py:2736)
- is_item_consumable (main.py:182)
- purchase_order_product_master_bulk_apply (main.py:27685)
- purchase_order_product_master_bulk_save (main.py:27589)
- purchase_order_product_master_hide (main.py:27747)
- purchase_order_product_master_register_new (main.py:27293)
- purchase_order_product_master_save (main.py:27487)
- purchase_order_product_master_unhide_item (main.py:27770)
- purchase_order_product_master_upload (main.py:27859)
- purchase_order_product_settings_page (main.py:26105)
- purchase_order_settings_guide (main.py:26888)
- purchase_tracking_page (main.py:24493)

## product_voice_alias (2개 함수)

- _voice_alias_map (main.py:9920)
- voice_aliases_save (main.py:10392)

## psycopg2 (1개 함수)

- _capture_safety_stock_snapshot (main.py:25386)

## pull_requests (4개 함수)

- _create_pull_request (main.py:38558)
- cron_pull_request_complete (main.py:38642)
- cron_pull_request_pending (main.py:38611)
- master_pull_request_status (main.py:42999)

## purchase_approvals (2개 함수)

- cron_upload_purchase_approvals (main.py:38669)
- master_purchase_approvals_data (main.py:43024)

## purchase_order_monthly_exception (5개 함수)

- _compute_purchase_order_candidates (main.py:24941)
- purchase_order_monthly_exception_list (main.py:27970)
- purchase_order_monthly_exception_save (main.py:27990)
- purchase_order_product_settings_page (main.py:26105)
- purchase_order_settings_guide (main.py:26888)

## purchase_records (17개 함수)

- _compute_purchase_order_candidates (main.py:24941)
- _compute_purchase_tracking_snapshot (main.py:38068)
- _daily_stocktake_pm_map (main.py:7719)
- _eod_alert_candidates (main.py:20315)
- _fetch_and_process_purchase_records_csv (main.py:38272)
- _po_get_unregistered_products (main.py:27226)
- _process_purchase_records_upload (main.py:37969)
- _safety_stock_dormant_sweep (main.py:24840)
- _stmt_fetch_orders (main.py:43611)
- fetch_new_purchase_records_since (main.py:825)
- fetch_purchase_records (main.py:770)
- init_db (main.py:2736)
- master_cron_manage_page (main.py:42579)
- purchase_tracking_page (main.py:24493)
- purchase_tracking_status_export (main.py:28397)
- purchase_tracking_status_page (main.py:28064)
- recompute_month (rollup_actuals.py:134)

## purchase_tracking_snapshot (4개 함수)

- _compute_purchase_tracking_snapshot (main.py:38068)
- purchase_tracking_history_page (main.py:28510)
- purchase_tracking_status_export (main.py:28397)
- purchase_tracking_status_page (main.py:28064)

## push_notification_settings (4개 함수)

- push_get_settings (main.py:2530)
- push_subscribe (main.py:2475)
- push_update_settings (main.py:2552)
- send_push_notification (main.py:1123)

## push_subscriptions (4개 함수)

- push_get_settings (main.py:2530)
- push_subscribe (main.py:2475)
- push_update_settings (main.py:2552)
- send_push_notification (main.py:1123)

## pypdf (1개 함수)

- _stmt_parse_pdf (main.py:43444)

## pywebpush (1개 함수)

- send_push_notification (main.py:1123)

## qna_answer (7개 함수)

- master_qna_answer (main.py:2447)
- master_qna_delete (main.py:2434)
- master_qna_detail (main.py:2347)
- qna_delete (main.py:2283)
- qna_detail_page (main.py:2100)
- qna_edit_form (main.py:2179)
- qna_edit_submit (main.py:2250)

## qna_post (10개 함수)

- master_qna_answer (main.py:2447)
- master_qna_delete (main.py:2434)
- master_qna_detail (main.py:2347)
- master_qna_list (main.py:2308)
- qna_delete (main.py:2283)
- qna_detail_page (main.py:2100)
- qna_edit_form (main.py:2179)
- qna_edit_submit (main.py:2250)
- qna_list_page (main.py:1939)
- qna_write_submit (main.py:2046)

## qr_init_log (2개 함수)

- qr_init_upload (main.py:40113)
- qr_init_upload_ajax (main.py:40045)

## raw_inventory (22개 함수)

- _capture_stock_snapshot_on_input (main.py:31780)
- _cleanup_orphan_inventory (main.py:28670)
- _eod_alert_candidates (main.py:20315)
- _fetch_and_process_s3_csv (main.py:29073)
- _po_get_unregistered_products (main.py:27226)
- _process_raw_upload (main.py:39597)
- _process_raw_upload_master (main.py:39418)
- _raw_inventory_map_asof (main.py:25483)
- _select_stocktake_items (main.py:29482)
- _sync_item_names_by_code (main.py:28619)
- _take_stock_snapshot (main.py:31824)
- dashboard (main.py:11909)
- fetch_raw_inventory (main.py:6224)
- master_data_add (main.py:24346)
- master_data_upload (main.py:24394)
- master_page (main.py:23091)
- master_stocktake_detail_page (main.py:29733)
- purchase_tracking_status_export (main.py:28397)
- purchase_tracking_status_page (main.py:28064)
- raw_branch_page (main.py:39797)
- raw_upload_clear (main.py:39773)
- raw_upload_page (main.py:25978)

## raw_inventory_history (3개 함수)

- _fetch_and_process_s3_csv (main.py:29073)
- _raw_inventory_map_asof (main.py:25483)
- stock_closing_verify (main.py:7090)

## raw_inventory_sync_state (3개 함수)

- _fetch_and_process_s3_csv (main.py:29073)
- dashboard (main.py:11909)
- init_db (main.py:2736)

## receipt_entries (4개 함수)

- _closing_load_all (main.py:32394)
- _closing_save_receipt_groups (main.py:33219)
- closing_receipt_page (main.py:34426)
- closing_receipt_save (main.py:34474)

## receipt_entry_lines (4개 함수)

- _closing_load_all (main.py:32394)
- _closing_save_receipt_groups (main.py:33219)
- closing_receipt_page (main.py:34426)
- closing_receipt_save (main.py:34474)

## receipt_images (8개 함수)

- _receipt_ocr_backfill (main.py:35751)
- closing_image (main.py:36025)
- closing_image_delete (main.py:36616)
- closing_page (main.py:33614)
- closing_receipt_view (main.py:36560)
- closing_upload (main.py:35942)
- init_db (main.py:2736)
- receipt_ocr_image (main.py:35854)

## receipt_ocr_corrections (1개 함수)

- _closing_save_receipt_groups (main.py:33219)

## receipt_ocr_jobs (7개 함수)

- _receipt_ocr_backfill (main.py:35751)
- _receipt_ocr_enqueue (main.py:35740)
- closing_page (main.py:33614)
- closing_upload (main.py:35942)
- receipt_ocr_claim (main.py:35800)
- receipt_ocr_image (main.py:35854)
- receipt_ocr_result (main.py:35879)

## receipt_ocr_parser (1개 함수)

- _receipt_ocr_clean_payload (main.py:35770)

## receipt_ocr_results (2개 함수)

- _closing_receipt_ocr_prefill (main.py:33297)
- receipt_ocr_result (main.py:35879)

## rollup_actuals (3개 함수)

- _rollup_dirty_quietly (main.py:37855)
- _save_sales_rows (main.py:30545)
- cron_rollup_monthly_actuals (main.py:37916)

## rollup_dirty_month (2개 함수)

- mark_rollup_dirty (rollup_actuals.py:79)
- rollup_months (rollup_actuals.py:215)

## safety_stock (12개 함수)

- _compute_purchase_order_candidates (main.py:24941)
- _compute_safety_recommendations (main.py:41124)
- _eod_alert_candidates (main.py:20315)
- _po_get_unregistered_products (main.py:27226)
- _po_verify_build_context (main.py:40657)
- _safety_stock_dormant_sweep (main.py:24840)
- safety_stock_compare_apply (main.py:41577)
- safety_stock_delete (main.py:42254)
- safety_stock_delete_all (main.py:42275)
- safety_stock_page (main.py:41828)
- safety_stock_save (main.py:42154)
- safety_stock_upload (main.py:42191)

## safety_stock_change_log (1개 함수)

- safety_stock_compare_apply (main.py:41577)

## safety_stock_daily_snapshot (5개 함수)

- _capture_safety_stock_snapshot (main.py:25386)
- _safety_tracking_fetch (main.py:25556)
- _safety_tracking_summary (main.py:25631)
- init_db (main.py:2736)
- safety_stock_tracking_page (main.py:25650)

## safety_stock_dormant (1개 함수)

- _safety_stock_dormant_sweep (main.py:24840)

## sales_excluded_summary (4개 함수)

- _cleanup_sales_retention (main.py:30716)
- _known_excluded_names (main.py:30512)
- _save_sales_excluded (main.py:30522)
- _sync_sales_records (main.py:30616)

## sales_item_alias (2개 함수)

- _sales_alias_map (main.py:30456)
- init_db (main.py:2736)

## sales_records (12개 함수)

- _auto_safety_daily_stats (main.py:24898)
- _branch_safety_rows (main.py:1359)
- _cleanup_sales_retention (main.py:30716)
- _compute_safety_recommendations (main.py:41124)
- _eod_alert_candidates (main.py:20315)
- _safety_compare_load (main.py:41230)
- _safety_stock_dormant_sweep (main.py:24840)
- _save_sales_rows (main.py:30545)
- _sc_day_flows (main.py:6389)
- _sync_sales_records (main.py:30616)
- master_cron_manage_page (main.py:42579)
- recompute_month (rollup_actuals.py:134)

## scan_log (14개 함수)

- _do_scan_and_log (main.py:13642)
- _sc_day_flows (main.py:6389)
- _scan_confirm_core (main.py:13502)
- _scan_get_core (main.py:13198)
- _scan_speed_hit (main.py:13691)
- _stock_closing_live_items (main.py:6250)
- _today_scan_out_map (main.py:52)
- dashboard (main.py:11909)
- master_sc_estimate_test (main.py:7377)
- scan_done (main.py:13714)
- scan_log_delete (main.py:22475)
- scan_log_delete_all (main.py:22503)
- scan_log_page (main.py:14360)
- scan_post (main.py:13962)

## scan_pending_confirm (4개 함수)

- _scan_confirm_core (main.py:13502)
- _scan_get_core (main.py:13198)
- init_db (main.py:2736)
- scan_dup (main.py:13305)

## scan_probe_log (1개 함수)

- scan_probe (main.py:13923)

## scan_view_log (2개 함수)

- _scan_log_view (main.py:13077)
- scan_done (main.py:13714)

## security_csp_reports (1개 함수)

- security_csp_report (main.py:386)

## sessions (9개 함수)

- _view_as_readonly_guard (main.py:238)
- create_session (auth/login.py:345)
- delete_session (auth/login.py:428)
- get_session (auth/login.py:362)
- init_auth_db (auth/login.py:53)
- master_view_as (main.py:23048)
- master_view_as_exit (main.py:23073)
- my_security_enroll (main.py:6044)
- revoke_device (auth/device.py:282)

## set (34개 함수)

- _apply_hq_targets (main.py:74)
- _capture_safety_stock_snapshot (main.py:25386)
- _compute_purchase_tracking_snapshot (main.py:38068)
- _dst_write_counts (main.py:9833)
- _fetch_and_process_purchase_records_csv (main.py:38272)
- _fetch_and_process_s3_csv (main.py:29073)
- _freshness_should_alert (main.py:38760)
- _payment_upsert_cash_movement (main.py:32075)
- _process_lead_time_upload (main.py:38175)
- _process_product_master_csv_text (main.py:39038)
- _process_purchase_records_upload (main.py:37969)
- _process_raw_upload (main.py:39597)
- _process_raw_upload_master (main.py:39418)
- _process_vendor_master_csv_text (main.py:39284)
- _sales_rolling_set_status (main.py:30757)
- api_daily_stocktake_draft_post (main.py:10267)
- api_presence_heartbeat (main.py:10508)
- closing_cash_save (main.py:34768)
- cron_upload_purchase_approvals (main.py:38669)
- mark_rollup_dirty (rollup_actuals.py:79)
- master_data_add (main.py:24346)
- master_data_upload (main.py:24394)
- master_survey_target_list_upload (main.py:18575)
- notice_popup_dismiss (main.py:1331)
- purchase_order_product_master_save (main.py:27487)
- purchase_order_product_master_upload (main.py:27859)
- qr_init_upload (main.py:40113)
- qr_init_upload_ajax (main.py:40045)
- receipt_ocr_result (main.py:35879)
- safety_stock_compare_apply (main.py:41577)
- safety_stock_save (main.py:42154)
- safety_stock_upload (main.py:42191)
- statement_check_alias_save (main.py:45012)
- upsert_suffix (db.py:81)

## sqlite_master (1개 함수)

- init_db (main.py:2736)

## starlette (1개 함수)

- _ui_v2_html_inject (main.py:487)

## statement_item_map (8개 함수)

- _stmt_alias_rows (main.py:43549)
- _stmt_import_file (main.py:44622)
- statement_check_alias_delete (main.py:45042)
- statement_check_alias_save (main.py:45012)
- statement_check_alias_update (main.py:44578)
- statement_check_aliases_page (main.py:44435)
- statement_check_export (main.py:44861)
- statement_check_save (main.py:44913)

## statement_rows (7개 함수)

- _stmt_compare (main.py:43668)
- _stmt_import_file (main.py:44622)
- statement_check_delete (main.py:45060)
- statement_check_export (main.py:44861)
- statement_check_month_page (main.py:44270)
- statement_check_page (main.py:44249)
- statement_check_save (main.py:44913)

## statement_uploads (8개 함수)

- _stmt_compare (main.py:43668)
- _stmt_detail_html (main.py:43796)
- _stmt_import_file (main.py:44622)
- statement_check_delete (main.py:45060)
- statement_check_export (main.py:44861)
- statement_check_month_page (main.py:44270)
- statement_check_page (main.py:44249)
- statement_check_save (main.py:44913)

## stock_closing_lines (6개 함수)

- _capture_stock_reflect_record (main.py:37716)
- init_db (main.py:2736)
- master_sc_estimate_test (main.py:7377)
- stock_closing_page (main.py:6579)
- stock_closing_save (main.py:7541)
- stock_closing_verify (main.py:7090)

## stock_closing_saves (11개 함수)

- _sc_mismatch_branches (main.py:11500)
- _sc_missing_branches (main.py:11460)
- _take_stock_snapshot (main.py:31824)
- cron_closing_changes_capture (main.py:37755)
- init_db (main.py:2736)
- master_sc_estimate_test (main.py:7377)
- stock_closing_page (main.py:6579)
- stock_closing_request (main.py:11388)
- stock_closing_save (main.py:7541)
- stock_closing_status_page (main.py:11783)
- stock_closing_verify (main.py:7090)

## stock_daily_snapshot (4개 함수)

- _capture_stock_snapshot_on_input (main.py:31780)
- _stock_closing_live_items (main.py:6250)
- _take_stock_snapshot (main.py:31824)
- stock_closing_save (main.py:7541)

## stock_reflect_records (1개 함수)

- _capture_stock_reflect_record (main.py:37716)

## stocktake_excluded_items (1개 함수)

- _select_stocktake_items (main.py:29482)

## stocktake_record (8개 함수)

- master_stocktake_detail_page (main.py:29733)
- master_stocktake_page (main.py:29624)
- master_stocktake_result_delete (main.py:30220)
- master_stocktake_result_export (main.py:30241)
- master_stocktake_result_page (main.py:29997)
- master_stocktake_result_resubmit (main.py:30182)
- master_stocktake_result_update (main.py:30154)
- master_stocktake_save (main.py:29949)

## stocktake_selection (4개 함수)

- _select_stocktake_items (main.py:29482)
- master_stocktake_detail_page (main.py:29733)
- master_stocktake_page (main.py:29624)
- master_stocktake_result_page (main.py:29997)

## style (15개 함수)

- _my_security_page (main.py:5987)
- _security_page_html (main.py:22861)
- _stmt_detail_html (main.py:43796)
- _stmt_list_html (main.py:44135)
- daily_stocktake_guide (main.py:9505)
- daily_stocktake_page (main.py:7875)
- master_cron_manage_page (main.py:42579)
- master_custom_channel_page (main.py:19584)
- master_qna_list (main.py:2308)
- master_stocktake_result_page (main.py:29997)
- purchase_order_new_product_guide (main.py:26778)
- purchase_order_product_settings_page (main.py:26105)
- qna_list_page (main.py:1939)
- statement_check_aliases_page (main.py:44435)
- statement_check_month_page (main.py:44270)

## survey (20개 함수)

- _survey_public_token (main.py:15806)
- cron_send_survey_unsubmitted_reminder (main.py:20076)
- master_survey_answer_key_link (main.py:17205)
- master_survey_create (main.py:17335)
- master_survey_delete (main.py:17417)
- master_survey_duplicate (main.py:17428)
- master_survey_list_page (main.py:16874)
- master_survey_public_link (main.py:17189)
- master_survey_qr (main.py:17228)
- master_survey_questions_page (main.py:17509)
- master_survey_responses_export (main.py:18785)
- master_survey_responses_page (main.py:18259)
- master_survey_toggle (main.py:17372)
- master_survey_update_info (main.py:17385)
- survey_answer_key_page (main.py:17258)
- survey_edit_page (main.py:16598)
- survey_list_page (main.py:15826)
- survey_public_token_page (main.py:15939)
- survey_submit (main.py:16399)
- survey_write_page (main.py:15949)

## survey_answer (7개 함수)

- master_survey_question_delete (main.py:18237)
- master_survey_questions_page (main.py:17509)
- master_survey_responses_export (main.py:18785)
- master_survey_responses_page (main.py:18259)
- survey_edit_page (main.py:16598)
- survey_edit_submit (main.py:16816)
- survey_submit (main.py:16399)

## survey_question (14개 함수)

- master_survey_duplicate (main.py:17428)
- master_survey_list_page (main.py:16874)
- master_survey_question_delete (main.py:18237)
- master_survey_question_reorder (main.py:18132)
- master_survey_question_save (main.py:18056)
- master_survey_question_toggle (main.py:18223)
- master_survey_questions_page (main.py:17509)
- master_survey_responses_export (main.py:18785)
- master_survey_responses_page (main.py:18259)
- survey_answer_key_page (main.py:17258)
- survey_edit_page (main.py:16598)
- survey_edit_submit (main.py:16816)
- survey_submit (main.py:16399)
- survey_write_page (main.py:15949)

## survey_question_option (9개 함수)

- master_survey_duplicate (main.py:17428)
- master_survey_question_save (main.py:18056)
- master_survey_questions_page (main.py:17509)
- master_survey_responses_export (main.py:18785)
- master_survey_responses_page (main.py:18259)
- survey_answer_key_page (main.py:17258)
- survey_edit_page (main.py:16598)
- survey_submit (main.py:16399)
- survey_write_page (main.py:15949)

## survey_response (10개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:20076)
- master_survey_list_page (main.py:16874)
- master_survey_responses_delete (main.py:18766)
- master_survey_responses_export (main.py:18785)
- master_survey_responses_page (main.py:18259)
- master_survey_responses_request_resubmit (main.py:18555)
- survey_edit_page (main.py:16598)
- survey_edit_submit (main.py:16816)
- survey_list_page (main.py:15826)
- survey_submit (main.py:16399)

## survey_score_legend (4개 함수)

- master_survey_create (main.py:17335)
- master_survey_duplicate (main.py:17428)
- survey_edit_page (main.py:16598)
- survey_write_page (main.py:15949)

## survey_section (8개 함수)

- master_survey_duplicate (main.py:17428)
- master_survey_question_reorder (main.py:18132)
- master_survey_questions_page (main.py:17509)
- master_survey_section_delete (main.py:18210)
- master_survey_section_save (main.py:18178)
- survey_answer_key_page (main.py:17258)
- survey_edit_page (main.py:16598)
- survey_write_page (main.py:15949)

## survey_target_list (5개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:20076)
- master_survey_responses_export (main.py:18785)
- master_survey_responses_page (main.py:18259)
- master_survey_target_list_clear (main.py:18755)
- master_survey_target_list_upload (main.py:18575)

## system_settings (48개 함수)

- _apply_hq_targets (main.py:74)
- _cl_branch_on_set (main.py:37384)
- _cl_setting_on (main.py:37363)
- _cl_setting_set (main.py:37370)
- _compute_purchase_order_candidates (main.py:24941)
- _cron_failure_notifications_enabled (main.py:42335)
- _cron_job_enabled (main.py:42475)
- _cron_source_custom (main.py:42503)
- _freshness_should_alert (main.py:38760)
- _ns_teams_enabled (main.py:21067)
- _pagedesc_fetch (main.py:4487)
- _process_product_master_csv_text (main.py:39038)
- _process_vendor_master_csv_text (main.py:39284)
- _sales_rolling_set_status (main.py:30757)
- _sc_branch_on_set (main.py:11146)
- _sc_setting_on (main.py:11057)
- _sc_setting_text (main.py:11074)
- _scan_probe_enabled (main.py:13908)
- _select_stocktake_items (main.py:29482)
- _stocktake_send_announce (main.py:29431)
- api_page_desc (main.py:10472)
- closing_notify_toggle_branch_all (main.py:37650)
- column_defaults_save (main.py:4392)
- cron_check_new_purchase (main.py:20217)
- cron_check_qr_raw_mismatch (main.py:20155)
- cron_closing_reminder (main.py:37802)
- cron_fallback_status (main.py:38841)
- cron_send_eod_alert (main.py:20637)
- cron_send_unsubmitted_reminder (main.py:20003)
- cron_stock_closing_reminder (main.py:11719)
- master_cron_manage_page (main.py:42579)
- master_cron_manage_source_url (main.py:43088)
- master_cron_manage_toggle (main.py:43053)
- master_notification_settings_page (main.py:20996)
- master_teams_webhook_page (main.py:21182)
- master_test_eod_alert (main.py:20445)
- master_toggle_eod_alert (main.py:20522)
- master_toggle_eod_alert_test (main.py:20550)
- master_toggle_purchase_new_teams (main.py:20969)
- master_toggle_qr_raw_mismatch_teams (main.py:20942)

## tbody (1개 함수)

- _stmt_detail_html (main.py:43796)

## td (2개 함수)

- _closing_cash_html (main.py:32915)
- notice_list_page (main.py:1182)

## teams_custom_channel (5개 함수)

- cron_send_scheduled_messages (main.py:19957)
- master_custom_channel_add (main.py:19828)
- master_custom_channel_broadcast (main.py:19864)
- master_custom_channel_delete (main.py:19848)
- master_custom_channel_page (main.py:19584)

## teams_draft_message (4개 함수)

- master_draft_delete (main.py:22144)
- master_draft_list (main.py:22102)
- master_draft_save (main.py:22116)
- master_teams_webhook_page (main.py:21182)

## teams_scheduled_message (11개 함수)

- cron_send_scheduled_messages (main.py:19957)
- master_branch_schedule_add (main.py:22014)
- master_branch_schedule_delete (main.py:22089)
- master_branch_schedule_edit (main.py:22064)
- master_branch_schedule_list (main.py:22039)
- master_branch_schedule_toggle (main.py:22052)
- master_custom_channel_page (main.py:19584)
- master_schedule_add (main.py:19894)
- master_schedule_delete (main.py:19943)
- master_schedule_toggle (main.py:19928)
- master_teams_webhook_page (main.py:21182)

## teams_send_log (3개 함수)

- master_webhook_send_log_page (main.py:18953)
- send_teams_notification (main.py:6152)
- send_teams_notification_to_url (main.py:6107)

## teams_webhook (3개 함수)

- master_teams_webhook_page (main.py:21182)
- master_teams_webhook_save (main.py:21834)
- send_teams_notification (main.py:6152)

## trusted_devices (11개 함수)

- _my_security_page (main.py:5987)
- _retire_same_named_active_devices (main.py:5758)
- active_device_count (auth/device.py:242)
- create_trusted_device (auth/device.py:189)
- device_counts_by_login (auth/device.py:252)
- get_device_by_token (auth/device.py:213)
- get_session (auth/login.py:362)
- list_devices (auth/device.py:273)
- my_security_revoke (main.py:6073)
- revoke_device (auth/device.py:282)
- touch_device (auth/device.py:230)

## urllib (24개 함수)

- _build_scan_url (main.py:12522)
- _closing_back_url (main.py:32341)
- _closing_branch_compare_html (main.py:33545)
- _csp_safe_uri (main.py:333)
- _origin_host (main.py:437)
- _sc_adjust_cell (main.py:6549)
- api_popose_po_export (main.py:10900)
- closing_cash_book_xlsx (main.py:35202)
- closing_changes_page (main.py:34100)
- closing_guide_file (main.py:36194)
- closing_image_delete (main.py:36616)
- closing_page (main.py:33614)
- master_daily_stocktake_export (main.py:10764)
- master_qr_generate_bulk (main.py:41036)
- master_survey_responses_export (main.py:18785)
- master_vendor_eval_export (main.py:15472)
- purchase_order_preview_export (main.py:40433)
- purchase_order_verify_export (main.py:41006)
- purchase_tracking_status_export (main.py:28397)
- safety_stock_compare_export (main.py:41724)
- safety_stock_compare_page (main.py:41381)
- safety_stock_tracking_export (main.py:25800)
- statement_check_export (main.py:44861)
- stock_closing_status_page (main.py:11783)

## vendor_evaluation_answer (8개 함수)

- eval_criteria_delete (main.py:22365)
- eval_criteria_option_delete (main.py:22428)
- master_vendor_eval_export (main.py:15472)
- master_vendor_eval_page (main.py:15222)
- vendor_eval_edit_page (main.py:14915)
- vendor_eval_edit_submit (main.py:15061)
- vendor_eval_history (main.py:14840)
- vendor_eval_submit (main.py:14769)

## vendor_evaluation_v2 (14개 함수)

- _vendor_eval_completed_target_count (main.py:566)
- master_vendor_eval_delete (main.py:15429)
- master_vendor_eval_delete_all (main.py:15447)
- master_vendor_eval_export (main.py:15472)
- master_vendor_eval_page (main.py:15222)
- master_vendor_eval_request_resubmit (main.py:15412)
- master_vendor_eval_summary (main.py:15536)
- vendor_eval_edit_page (main.py:14915)
- vendor_eval_edit_submit (main.py:15061)
- vendor_eval_history (main.py:14840)
- vendor_eval_page (main.py:14533)
- vendor_eval_reeval_next (main.py:15125)
- vendor_eval_reeval_start (main.py:14896)
- vendor_eval_submit (main.py:14769)

## vendor_master (8개 함수)

- _demo_purchase_rows (main.py:686)
- _process_vendor_master_csv_text (main.py:39284)
- _vendor_eval_target_vendor_count (main.py:559)
- init_db (main.py:2736)
- master_page (main.py:23091)
- vendor_master_add (main.py:15747)
- vendor_master_delete (main.py:15771)
- vendor_master_page (main.py:15651)
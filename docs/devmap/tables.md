# 테이블별 사용 함수


## accounts (18개 함수)

- _create_device_auto_session (main.py:5126)
- _device_branch_choices (main.py:5017)
- _security_page_html (main.py:21371)
- add_branch (auth/login.py:154)
- authenticate (auth/login.py:266)
- delete_branch (auth/login.py:225)
- get_branches (auth/login.py:132)
- get_session (auth/login.py:343)
- init_auth_db (auth/login.py:53)
- master_notice_list (main.py:1144)
- master_security_issue_code (main.py:21523)
- master_stocktake_detail_page (main.py:27966)
- master_stocktake_page (main.py:27857)
- master_stocktake_result_page (main.py:28230)
- master_stocktake_result_resubmit (main.py:28415)
- master_stocktake_save (main.py:28182)
- master_view_as (main.py:21546)
- update_branch_account (auth/login.py:181)

## adjustment_log (5개 함수)

- _apply_hq_targets (main.py:75)
- adjust_delete_all_logs (main.py:12963)
- adjust_delete_logs (main.py:12936)
- adjust_get (main.py:12648)
- adjust_post (main.py:12899)

## auto_login_tokens (2개 함수)

- create_auto_login_token (auth/login.py:406)
- get_auto_login_info (auth/login.py:418)

## calendar (3개 함수)

- _cash_book_collect (main.py:33050)
- closing_cash_book_page (main.py:33231)
- closing_cash_book_xlsx (main.py:33353)

## cand (1개 함수)

- _po_get_unregistered_products (main.py:25690)

## cash_daily_movements (2개 함수)

- _closing_cash_carry (main.py:30962)
- _payment_upsert_cash_movement (main.py:30241)

## class (10개 함수)

- _closing_cash_html (main.py:31081)
- _po_verify_render_section (main.py:38828)
- closing_cash_book_page (main.py:33231)
- master_notice_detail (main.py:1367)
- master_notice_list (main.py:1144)
- notice_list_page (main.py:966)
- purchase_order_product_settings_page (main.py:24570)
- safety_stock_compare_page (main.py:39433)
- safety_stock_page (main.py:39880)
- safety_stock_tracking_page (main.py:24115)

## closing_cash (5개 함수)

- _cash_book_collect (main.py:33050)
- _closing_cash_carry (main.py:30962)
- _closing_cash_load (main.py:30941)
- closing_cash_save (main.py:32919)
- closing_page (main.py:31765)

## closing_cash_lines (5개 함수)

- _cash_book_collect (main.py:33050)
- _closing_cash_carry (main.py:30962)
- _closing_cash_load (main.py:30941)
- closing_cash_save (main.py:32919)
- closing_page (main.py:31765)

## closing_change_records (1개 함수)

- _capture_closing_change_record (main.py:32228)

## closing_guide_files (4개 함수)

- _closing_guide_bar (main.py:31333)
- closing_guide_file (main.py:34330)
- closing_guide_upload (main.py:34194)
- closing_guide_view (main.py:34248)

## closing_issues (1개 함수)

- closing_save (main.py:33452)

## closing_memos (2개 함수)

- _closing_get_memos (main.py:30907)
- _closing_save_memo (main.py:30914)

## closing_row_orders (2개 함수)

- _closing_row_order (main.py:30631)
- closing_row_order_save (main.py:32764)

## closing_saves (8개 함수)

- _cl_notify_targets (main.py:35537)
- _closing_get_save (main.py:30898)
- _closing_verify_current (main.py:35002)
- _security_page_html (main.py:21371)
- closing_changes_page (main.py:32251)
- closing_page (main.py:31765)
- closing_save (main.py:33452)
- cron_closing_changes_capture (main.py:35891)

## collections (2개 함수)

- _capture_safety_stock_snapshot (main.py:23851)
- _closing_verify_day_diff (main.py:35036)

## cron_failure_log (3개 함수)

- _cron_last_failure (main.py:40609)
- cron_failure_log_page (main.py:40437)
- report_cron_failure (main.py:40399)

## daily_stocktake_drafts (2개 함수)

- api_daily_stocktake_draft_get (main.py:9318)
- api_daily_stocktake_draft_post (main.py:9358)

## daily_stocktake_lines (6개 함수)

- _dst_missing_items (main.py:9040)
- _dst_write_counts (main.py:8960)
- daily_stocktake_delete (main.py:9438)
- daily_stocktake_page (main.py:7198)
- init_db (main.py:2399)
- master_daily_stocktake_export (main.py:9767)

## daily_stocktake_saves (10개 함수)

- _dst_get_or_create_save (main.py:8935)
- _dst_write_counts (main.py:8960)
- api_daily_stocktake_status (main.py:9266)
- daily_stocktake_close (main.py:9140)
- daily_stocktake_delete (main.py:9438)
- daily_stocktake_page (main.py:7198)
- daily_stocktake_reopen (main.py:9217)
- init_db (main.py:2399)
- master_daily_stocktake_export (main.py:9767)
- master_daily_stocktake_page (main.py:9586)

## data (17개 함수)

- _closing_branch_compare_html (main.py:31696)
- _closing_receipt_form_html (main.py:32534)
- _closing_verify_compare_html (main.py:31617)
- closing_changes_page (main.py:32251)
- closing_page (main.py:31765)
- closing_payments_page (main.py:34799)
- closing_verify_page (main.py:35111)
- closing_verify_preview (main.py:35166)
- daily_stocktake_page (main.py:7198)
- daily_stocktake_test (main.py:8714)
- master_daily_stocktake_page (main.py:9586)
- purchase_order_preview_page (main.py:24306)
- purchase_order_settings_guide (main.py:25353)
- stock_closing_page (main.py:5924)
- stock_closing_status_page (main.py:10786)
- stock_closing_verify (main.py:6435)
- stock_closing_verify_sample (main.py:6656)

## datetime (90개 함수)

- _auto_safety_daily_stats (main.py:23377)
- _backfill_safety_stock_snapshots (main.py:23990)
- _capture_closing_change_record (main.py:32228)
- _capture_stock_reflect_record (main.py:35852)
- _capture_stock_snapshot_on_input (main.py:29946)
- _cash_book_collect (main.py:33050)
- _cleanup_orphan_inventory (main.py:27134)
- _cleanup_sales_retention (main.py:28909)
- _closing_cash_carry (main.py:30962)
- _closing_cash_html (main.py:31081)
- _compute_purchase_tracking_snapshot (main.py:36178)
- _compute_safety_recommendations (main.py:39176)
- _db_admin_collect_overview (main.py:22090)
- _demo_purchase_rows (main.py:482)
- _dst_validate_common (main.py:9061)
- _eod_alert_candidates (main.py:18855)
- _fallback_sweep_stale (main.py:27349)
- _fetch_and_process_purchase_records_csv (main.py:36380)
- _hours_ago (main.py:40620)
- _hq_today (main.py:70)
- _kst_now (main.py:38368)
- _kst_today (main.py:13166)
- _now (auth/device.py:25)
- _payment_backfill_snapshots (main.py:30454)
- _payment_cleanup_old_records (main.py:29575)
- _payment_freshness (main.py:29458)
- _payment_parse_kst_ts (main.py:29758)
- _payment_parse_s3_lm (main.py:29769)
- _payment_refresh_start_snapshot (main.py:30295)
- _receipt_ocr_backfill (main.py:33902)
- _safety_compare_load (main.py:39282)
- _safety_stock_dormant_sweep (main.py:23319)
- _sales_rolling_dates (main.py:28939)
- _sc_day_flows (main.py:5734)
- _sc_match_flows (main.py:5801)
- _security_page_html (main.py:21371)
- _select_stocktake_items (main.py:27715)
- _stock_closing_editable_dates (main.py:5588)
- _stock_closing_live_items (main.py:5595)
- _sync_payment_latest (main.py:29779)

## device_auth_pending (4개 함수)

- consume_pending_login (auth/device.py:320)
- create_pending_login (auth/device.py:292)
- get_pending_login (auth/device.py:308)
- increment_pending_attempt (auth/device.py:327)

## device_registration_codes (2개 함수)

- create_registration_code (auth/device.py:133)
- verify_registration_code (auth/device.py:152)

## email (3개 함수)

- _payment_freshness (main.py:29458)
- _payment_parse_s3_lm (main.py:29769)
- send_email (main.py:40343)

## eod_alert_exclusion (4개 함수)

- _eod_alert_candidates (main.py:18855)
- purchase_order_eod_exception_list (main.py:26488)
- purchase_order_eod_exception_save (main.py:26502)
- purchase_order_product_settings_page (main.py:24570)

## eod_alert_log (2개 함수)

- _eod_alert_candidates (main.py:18855)
- cron_send_eod_alert (main.py:19177)

## eval_criteria (11개 함수)

- eval_criteria_add (main.py:20860)
- eval_criteria_delete (main.py:20905)
- eval_criteria_option_add (main.py:20942)
- eval_criteria_page (main.py:20700)
- eval_criteria_toggle (main.py:20928)
- eval_criteria_update_info (main.py:20884)
- master_vendor_eval_export (main.py:14112)
- master_vendor_eval_page (main.py:13862)
- vendor_eval_edit_page (main.py:13555)
- vendor_eval_history (main.py:13480)
- vendor_eval_page (main.py:13173)

## eval_criteria_option (8개 함수)

- eval_criteria_option_add (main.py:20942)
- eval_criteria_option_delete (main.py:20968)
- eval_criteria_option_edit (main.py:20994)
- eval_criteria_page (main.py:20700)
- vendor_eval_edit_page (main.py:13555)
- vendor_eval_edit_submit (main.py:13701)
- vendor_eval_page (main.py:13173)
- vendor_eval_submit (main.py:13409)

## fallback_payloads (8개 함수)

- _fallback_discard (main.py:27334)
- _fallback_peek (main.py:27317)
- _fallback_put (main.py:27283)
- _fallback_sweep_stale (main.py:27349)
- _fallback_take (main.py:27298)
- _payment_live_local_health (main.py:29523)
- cron_fallback_status (main.py:36909)
- master_cron_manage_page (main.py:40629)

## fastapi (39개 함수)

- _dst_draft_scope (main.py:9298)
- _dst_parse_counts (main.py:8880)
- _dst_parse_locs (main.py:8908)
- _dst_validate_common (main.py:9061)
- _generate_app_icon (main.py:21138)
- api_daily_stocktake_draft_get (main.py:9318)
- api_daily_stocktake_draft_post (main.py:9358)
- api_daily_stocktake_status (main.py:9266)
- api_page_desc (main.py:9478)
- api_presence_heartbeat (main.py:9514)
- api_presence_list (main.py:9559)
- closing_guide_file (main.py:34330)
- closing_guide_official (main.py:34316)
- closing_image (main.py:34161)
- closing_notify_toggle (main.py:35739)
- closing_notify_toggle_branch (main.py:35764)
- closing_notify_toggle_branch_all (main.py:35786)
- closing_reminder_test (main.py:35821)
- daily_stocktake_close (main.py:9140)
- daily_stocktake_delete (main.py:9438)
- daily_stocktake_reopen (main.py:9217)
- daily_stocktake_save (main.py:9091)
- inquiry_photo (main.py:34661)
- pwa_manifest (main.py:21065)
- pwa_service_worker (main.py:21082)
- qr_download (main.py:11577)
- scan_probe (main.py:12563)
- stock_closing_notify_desc (main.py:10261)
- stock_closing_notify_toggle (main.py:10225)
- stock_closing_notify_toggle_branch (main.py:10292)
- stock_closing_notify_toggle_branch_all (main.py:10354)
- stock_closing_reminder_test (main.py:10684)
- stock_closing_request (main.py:10391)
- stock_closing_request_test (main.py:10646)
- stock_closing_save (main.py:6886)
- ui_fonts (main.py:21303)
- ui_mock_preview (main.py:21168)
- ui_preview (main.py:21205)
- ui_v2_css (main.py:21196)

## hq_bonus_log (2개 함수)

- _apply_hq_targets (main.py:75)
- init_db (main.py:2399)

## html (54개 함수)

- _cash_book_rows_html (main.py:33186)
- _cl_notify_panel (main.py:35671)
- _closing_box (main.py:31749)
- _closing_branch_compare_html (main.py:31696)
- _closing_cash_html (main.py:31081)
- _closing_compare_table_html (main.py:31501)
- _closing_guide_bar (main.py:31333)
- _closing_receipt_form_html (main.py:32534)
- _closing_stat_chip (main.py:30527)
- _closing_status_card (main.py:30517)
- _closing_verify_compare_html (main.py:31617)
- _closing_verify_example_html (main.py:35089)
- _device_profile_form_fields (main.py:5085)
- _device_verify_html (main.py:5288)
- _my_security_page (main.py:5350)
- _po_verify_export_form_html (main.py:38900)
- _po_verify_page_html (main.py:38862)
- _po_verify_render_section (main.py:38828)
- _purchase_record_status_badge (main.py:646)
- _security_page_html (main.py:21371)
- adjust_get (main.py:12648)
- closing_cash_book_page (main.py:33231)
- closing_changes_page (main.py:32251)
- closing_guide_view (main.py:34248)
- closing_page (main.py:31765)
- closing_payments_page (main.py:34799)
- closing_receipt_view (main.py:34696)
- closing_verify_page (main.py:35111)
- closing_verify_preview (main.py:35166)
- dashboard (main.py:10912)
- inquiry_page (main.py:34373)
- inventory_page (main.py:11222)
- master_cron_manage_page (main.py:40629)
- master_data_page (main.py:22672)
- master_inquiries_page (main.py:34550)
- master_login_history_page (main.py:17612)
- master_stocktake_result_page (main.py:28230)
- master_survey_responses_page (main.py:16810)
- master_vendor_eval_page (main.py:13862)
- master_webhook_send_log_page (main.py:17504)

## id (3개 함수)

- _stmt_detail_html (main.py:41814)
- master_db_admin_page (main.py:22434)
- purchase_tracking_status_page (main.py:26528)

## if (7개 함수)

- _capture_stock_reflect_record (main.py:35852)
- _ensure_closing_change_records (main.py:32219)
- cron_cleanup_old_data (main.py:765)
- ensure_rollup_tables (rollup_actuals.py:18)
- init_auth_db (auth/login.py:53)
- init_db (main.py:2399)
- init_device_auth_db (auth/device.py:54)

## in (3개 함수)

- _db_admin_build_metric_jobs (main.py:22012)
- _db_admin_collect_overview (main.py:22090)
- cron_cleanup_old_data (main.py:765)

## information_schema (1개 함수)

- _db_admin_collect_overview (main.py:22090)

## input (2개 함수)

- _closing_cash_html (main.py:31081)
- purchase_order_product_settings_page (main.py:24570)

## inquiries (5개 함수)

- inquiry_page (main.py:34373)
- inquiry_photo (main.py:34661)
- inquiry_submit (main.py:34456)
- master_inquiries_page (main.py:34550)
- master_inquiries_read (main.py:34635)

## inquiry_photos (3개 함수)

- inquiry_photo (main.py:34661)
- inquiry_submit (main.py:34456)
- master_inquiries_page (main.py:34550)

## inventory (21개 함수)

- _capture_stock_snapshot_on_input (main.py:29946)
- _cleanup_orphan_inventory (main.py:27134)
- _daily_stocktake_items (main.py:7117)
- _fetch_and_process_s3_csv (main.py:27364)
- _process_raw_upload (main.py:37657)
- _process_raw_upload_master (main.py:37480)
- _safety_stock_dormant_sweep (main.py:23319)
- _stock_closing_live_items (main.py:5595)
- _take_stock_snapshot (main.py:29990)
- adjust_quantity (main.py:11922)
- api_qty (main.py:12978)
- cron_check_qr_raw_mismatch (main.py:18695)
- dashboard (main.py:10912)
- inventory_delete_selected (main.py:11388)
- inventory_page (main.py:11222)
- master_data_add (main.py:22843)
- master_data_upload (main.py:22891)
- master_stocktake_detail_page (main.py:27966)
- master_test_qr_raw_mismatch (main.py:19361)
- qr_init_upload (main.py:38169)
- qr_init_upload_ajax (main.py:38103)

## inventory_orphan_cleanup_log (2개 함수)

- _cleanup_orphan_inventory (main.py:27134)
- _log_row (main.py:27218)

## io (5개 함수)

- master_stocktake_result_export (main.py:28474)
- master_survey_target_list_upload (main.py:17126)
- purchase_order_product_master_upload (main.py:26323)
- safety_stock_compare_export (main.py:39776)
- safety_stock_upload (main.py:40241)

## items (22개 함수)

- _demo_purchase_rows (main.py:482)
- _do_scan_and_log (main.py:12323)
- _fetch_and_process_s3_csv (main.py:27364)
- _process_raw_upload (main.py:37657)
- _process_raw_upload_master (main.py:37480)
- _scan_get_core (main.py:12089)
- adjust_get (main.py:12648)
- adjust_post (main.py:12899)
- adjust_quantity (main.py:11922)
- generate_qr_image (main.py:11623)
- is_item_consumable (main.py:183)
- master_data_add (main.py:22843)
- master_data_delete_all (main.py:22976)
- master_data_delete_selected (main.py:22955)
- master_data_page (main.py:22672)
- master_data_upload (main.py:22891)
- master_page (main.py:21589)
- master_qr_generate_bulk (main.py:39088)
- qr_download (main.py:11577)
- qr_page (main.py:11646)
- scan_dup (main.py:12181)
- scan_post (main.py:12602)

## l (1개 함수)

- _sync_item_names_by_code (main.py:27083)

## login_history (2개 함수)

- create_session (auth/login.py:326)
- master_login_history_page (main.py:17612)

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

- master_notice_create (main.py:1343)
- master_notice_delete (main.py:1584)
- master_notice_detail (main.py:1367)
- master_notice_list (main.py:1144)
- master_notice_update (main.py:1559)
- notice_detail_page (main.py:1013)
- notice_list_page (main.py:966)
- notice_popup_check (main.py:1087)

## notice_popup_dismiss (3개 함수)

- master_notice_delete (main.py:1584)
- notice_popup_check (main.py:1087)
- notice_popup_dismiss (main.py:1115)

## notice_read_log (6개 함수)

- master_notice_delete (main.py:1584)
- master_notice_detail (main.py:1367)
- master_notice_list (main.py:1144)
- notice_detail_page (main.py:1013)
- notice_list_page (main.py:966)
- notice_mark_read (main.py:1066)

## notification_events (1개 함수)

- send_push_notification (main.py:907)

## on (1개 함수)

- init_db (main.py:2399)

## openpyxl (10개 함수)

- _build_po_verify_excel (main.py:38918)
- _build_purchase_order_excel (main.py:38398)
- _parse_sales_xlsx (main.py:29094)
- master_daily_stocktake_export (main.py:9767)
- master_stocktake_result_export (main.py:28474)
- master_survey_responses_export (main.py:17336)
- master_vendor_eval_export (main.py:14112)
- purchase_tracking_status_export (main.py:26861)
- safety_stock_compare_export (main.py:39776)
- statement_check_export (main.py:42865)

## order_cycle_vendor_rule (4개 함수)

- _compute_purchase_order_candidates (main.py:23420)
- purchase_order_product_settings_page (main.py:24570)
- purchase_order_vendor_rule_delete (main.py:26307)
- purchase_order_vendor_rule_save (main.py:26258)

## order_policy (1개 함수)

- _parse_order_cycle (main.py:25851)

## page_presence (2개 함수)

- api_presence_heartbeat (main.py:9514)
- api_presence_list (main.py:9559)

## payment_day_snapshots (9개 함수)

- _closing_load_all (main.py:30560)
- _payment_available_branch_names (main.py:30447)
- _payment_available_dates (main.py:30440)
- _payment_insert_snapshot (main.py:30255)
- _payment_refresh_start_snapshot (main.py:30295)
- _payment_rows_for_date (main.py:30401)
- _payment_snapshot_row (main.py:30272)
- _security_page_html (main.py:21371)
- cron_backfill_payment_snapshots (main.py:852)

## payment_records (23개 함수)

- _cash_book_collect (main.py:33050)
- _cl_notify_panel (main.py:35671)
- _cl_notify_targets (main.py:35537)
- _closing_cash_carry (main.py:30962)
- _closing_guess_guardians (main.py:30845)
- _closing_load_all (main.py:30560)
- _closing_mslot_groups (main.py:31595)
- _closing_payment_fingerprint (main.py:30668)
- _closing_resolve_branch (main.py:30540)
- _closing_verify_current (main.py:35002)
- _payment_available_branch_names (main.py:30447)
- _payment_available_dates (main.py:30440)
- _payment_backfill_snapshots (main.py:30454)
- _payment_capture_start_snapshot (main.py:30347)
- _payment_cleanup_old_records (main.py:29575)
- _payment_create_final_snapshots (main.py:30362)
- _payment_live_rows (main.py:30213)
- _payment_rows_for_date (main.py:30401)
- _save_payment_rows (main.py:29373)
- closing_changes_page (main.py:32251)
- closing_page (main.py:31765)
- cron_backfill_payment_snapshots (main.py:852)
- master_cron_manage_page (main.py:40629)

## payment_slot_state (1개 함수)

- _save_payment_rows (main.py:29373)

## payment_sync_log (9개 함수)

- _payment_cleanup_old_records (main.py:29575)
- _payment_live_local_health (main.py:29523)
- _payment_log_insert (main.py:29503)
- _payment_prev_success (main.py:29439)
- closing_page (main.py:31765)
- closing_verify_page (main.py:35111)
- cron_check_external_data_freshness (main.py:36853)
- cron_fallback_status (main.py:36909)
- master_cron_manage_page (main.py:40629)

## permission_template (2개 함수)

- get_permission_templates (auth/login.py:459)
- save_permission_template (auth/login.py:480)

## permission_template_item (2개 함수)

- get_template_items (auth/login.py:469)
- save_permission_template (auth/login.py:480)

## pg_stat_user_tables (1개 함수)

- _db_admin_collect_overview (main.py:22090)

## pil (3개 함수)

- _compress_image_for_teams_upload (main.py:20409)
- _generate_app_icon (main.py:21138)
- generate_qr_bytes (main.py:11478)

## product_lead_time (1개 함수)

- _process_lead_time_upload (main.py:36285)

## product_master (31개 함수)

- _cleanup_orphan_inventory (main.py:27134)
- _compute_purchase_order_candidates (main.py:23420)
- _compute_purchase_tracking_snapshot (main.py:36178)
- _compute_safety_recommendations (main.py:39176)
- _daily_stocktake_pm_map (main.py:7064)
- _demo_purchase_rows (main.py:482)
- _eod_alert_candidates (main.py:18855)
- _fetch_and_process_purchase_records_csv (main.py:36380)
- _item_cost_map (rollup_actuals.py:109)
- _po_get_unregistered_products (main.py:25690)
- _po_load_product_info (main.py:38379)
- _po_resolve_item_code (main.py:26423)
- _po_verify_build_context (main.py:38711)
- _process_product_master_csv_text (main.py:37100)
- _process_purchase_records_upload (main.py:36081)
- _set_manual_safety_override (main.py:25867)
- _set_min_safety_qty (main.py:25824)
- _set_order_cycle (main.py:25890)
- _stmt_products (main.py:41540)
- init_db (main.py:2399)
- is_item_consumable (main.py:183)
- purchase_order_product_master_bulk_apply (main.py:26149)
- purchase_order_product_master_bulk_save (main.py:26053)
- purchase_order_product_master_hide (main.py:26211)
- purchase_order_product_master_register_new (main.py:25757)
- purchase_order_product_master_save (main.py:25951)
- purchase_order_product_master_unhide_item (main.py:26234)
- purchase_order_product_master_upload (main.py:26323)
- purchase_order_product_settings_page (main.py:24570)
- purchase_order_settings_guide (main.py:25353)
- purchase_tracking_page (main.py:22988)

## psycopg2 (1개 함수)

- _capture_safety_stock_snapshot (main.py:23851)

## pull_requests (4개 함수)

- _create_pull_request (main.py:36633)
- cron_pull_request_complete (main.py:36717)
- cron_pull_request_pending (main.py:36686)
- master_pull_request_status (main.py:41017)

## purchase_approvals (2개 함수)

- cron_upload_purchase_approvals (main.py:36744)
- master_purchase_approvals_data (main.py:41042)

## purchase_order_monthly_exception (5개 함수)

- _compute_purchase_order_candidates (main.py:23420)
- purchase_order_monthly_exception_list (main.py:26434)
- purchase_order_monthly_exception_save (main.py:26454)
- purchase_order_product_settings_page (main.py:24570)
- purchase_order_settings_guide (main.py:25353)

## purchase_records (19개 함수)

- _compute_purchase_order_candidates (main.py:23420)
- _compute_purchase_tracking_snapshot (main.py:36178)
- _daily_stocktake_pm_map (main.py:7064)
- _eod_alert_candidates (main.py:18855)
- _fetch_and_process_purchase_records_csv (main.py:36380)
- _po_get_unregistered_products (main.py:25690)
- _process_purchase_records_upload (main.py:36081)
- _safety_stock_dormant_sweep (main.py:23319)
- _stmt_fetch_orders (main.py:41629)
- cron_check_external_data_freshness (main.py:36853)
- cron_fallback_status (main.py:36909)
- fetch_new_purchase_records_since (main.py:621)
- fetch_purchase_records (main.py:566)
- init_db (main.py:2399)
- master_cron_manage_page (main.py:40629)
- purchase_tracking_page (main.py:22988)
- purchase_tracking_status_export (main.py:26861)
- purchase_tracking_status_page (main.py:26528)
- recompute_month (rollup_actuals.py:134)

## purchase_tracking_snapshot (4개 함수)

- _compute_purchase_tracking_snapshot (main.py:36178)
- purchase_tracking_history_page (main.py:26974)
- purchase_tracking_status_export (main.py:26861)
- purchase_tracking_status_page (main.py:26528)

## push_notification_settings (4개 함수)

- push_get_settings (main.py:2193)
- push_subscribe (main.py:2138)
- push_update_settings (main.py:2215)
- send_push_notification (main.py:907)

## push_subscriptions (4개 함수)

- push_get_settings (main.py:2193)
- push_subscribe (main.py:2138)
- push_update_settings (main.py:2215)
- send_push_notification (main.py:907)

## pypdf (1개 함수)

- _stmt_parse_pdf (main.py:41462)

## pywebpush (1개 함수)

- send_push_notification (main.py:907)

## qna_answer (7개 함수)

- master_qna_answer (main.py:2110)
- master_qna_delete (main.py:2097)
- master_qna_detail (main.py:2010)
- qna_delete (main.py:1946)
- qna_detail_page (main.py:1763)
- qna_edit_form (main.py:1842)
- qna_edit_submit (main.py:1913)

## qna_post (10개 함수)

- master_qna_answer (main.py:2110)
- master_qna_delete (main.py:2097)
- master_qna_detail (main.py:2010)
- master_qna_list (main.py:1971)
- qna_delete (main.py:1946)
- qna_detail_page (main.py:1763)
- qna_edit_form (main.py:1842)
- qna_edit_submit (main.py:1913)
- qna_list_page (main.py:1602)
- qna_write_submit (main.py:1709)

## qr_init_log (2개 함수)

- qr_init_upload (main.py:38169)
- qr_init_upload_ajax (main.py:38103)

## raw_inventory (25개 함수)

- _capture_stock_snapshot_on_input (main.py:29946)
- _cleanup_orphan_inventory (main.py:27134)
- _eod_alert_candidates (main.py:18855)
- _fetch_and_process_s3_csv (main.py:27364)
- _po_get_unregistered_products (main.py:25690)
- _process_raw_upload (main.py:37657)
- _process_raw_upload_master (main.py:37480)
- _raw_inventory_map_asof (main.py:23948)
- _select_stocktake_items (main.py:27715)
- _sync_item_names_by_code (main.py:27083)
- _take_stock_snapshot (main.py:29990)
- cron_check_external_data_freshness (main.py:36853)
- cron_fallback_status (main.py:36909)
- dashboard (main.py:10912)
- fetch_raw_inventory (main.py:5569)
- master_cron_manage_page (main.py:40629)
- master_data_add (main.py:22843)
- master_data_upload (main.py:22891)
- master_page (main.py:21589)
- master_stocktake_detail_page (main.py:27966)
- purchase_tracking_status_export (main.py:26861)
- purchase_tracking_status_page (main.py:26528)
- raw_branch_page (main.py:37855)
- raw_upload_clear (main.py:37831)
- raw_upload_page (main.py:24443)

## raw_inventory_history (3개 함수)

- _fetch_and_process_s3_csv (main.py:27364)
- _raw_inventory_map_asof (main.py:23948)
- stock_closing_verify (main.py:6435)

## raw_inventory_sync_state (5개 함수)

- _fetch_and_process_s3_csv (main.py:27364)
- cron_check_external_data_freshness (main.py:36853)
- cron_fallback_status (main.py:36909)
- dashboard (main.py:10912)
- master_cron_manage_page (main.py:40629)

## receipt_entries (4개 함수)

- _closing_load_all (main.py:30560)
- _closing_save_receipt_groups (main.py:31385)
- closing_receipt_page (main.py:32577)
- closing_receipt_save (main.py:32625)

## receipt_entry_lines (4개 함수)

- _closing_load_all (main.py:30560)
- _closing_save_receipt_groups (main.py:31385)
- closing_receipt_page (main.py:32577)
- closing_receipt_save (main.py:32625)

## receipt_images (7개 함수)

- _receipt_ocr_backfill (main.py:33902)
- closing_image (main.py:34161)
- closing_image_delete (main.py:34752)
- closing_page (main.py:31765)
- closing_receipt_view (main.py:34696)
- closing_upload (main.py:34093)
- receipt_ocr_image (main.py:34005)

## receipt_ocr_jobs (6개 함수)

- _receipt_ocr_backfill (main.py:33902)
- _receipt_ocr_enqueue (main.py:33891)
- closing_page (main.py:31765)
- receipt_ocr_claim (main.py:33951)
- receipt_ocr_image (main.py:34005)
- receipt_ocr_result (main.py:34030)

## receipt_ocr_parser (1개 함수)

- _receipt_ocr_clean_payload (main.py:33921)

## receipt_ocr_results (2개 함수)

- _closing_receipt_ocr_prefill (main.py:31448)
- receipt_ocr_result (main.py:34030)

## rollup_actuals (3개 함수)

- _save_sales_rows (main.py:28766)
- cron_rollup_monthly_actuals (main.py:36034)
- cron_sync_sales_latest (main.py:36009)

## rollup_dirty_month (2개 함수)

- mark_rollup_dirty (rollup_actuals.py:79)
- rollup_months (rollup_actuals.py:215)

## safety_stock (12개 함수)

- _compute_purchase_order_candidates (main.py:23420)
- _compute_safety_recommendations (main.py:39176)
- _eod_alert_candidates (main.py:18855)
- _po_get_unregistered_products (main.py:25690)
- _po_verify_build_context (main.py:38711)
- _safety_stock_dormant_sweep (main.py:23319)
- safety_stock_compare_apply (main.py:39629)
- safety_stock_delete (main.py:40304)
- safety_stock_delete_all (main.py:40325)
- safety_stock_page (main.py:39880)
- safety_stock_save (main.py:40204)
- safety_stock_upload (main.py:40241)

## safety_stock_change_log (1개 함수)

- safety_stock_compare_apply (main.py:39629)

## safety_stock_daily_snapshot (5개 함수)

- _capture_safety_stock_snapshot (main.py:23851)
- _safety_tracking_fetch (main.py:24021)
- _safety_tracking_summary (main.py:24096)
- init_db (main.py:2399)
- safety_stock_tracking_page (main.py:24115)

## safety_stock_dormant (1개 함수)

- _safety_stock_dormant_sweep (main.py:23319)

## sales_excluded_summary (4개 함수)

- _cleanup_sales_retention (main.py:28909)
- _known_excluded_names (main.py:28733)
- _save_sales_excluded (main.py:28743)
- _sync_sales_records (main.py:28837)

## sales_item_alias (2개 함수)

- _sales_alias_map (main.py:28677)
- init_db (main.py:2399)

## sales_records (13개 함수)

- _auto_safety_daily_stats (main.py:23377)
- _cleanup_sales_retention (main.py:28909)
- _compute_safety_recommendations (main.py:39176)
- _eod_alert_candidates (main.py:18855)
- _safety_compare_load (main.py:39282)
- _safety_stock_dormant_sweep (main.py:23319)
- _save_sales_rows (main.py:28766)
- _sc_day_flows (main.py:5734)
- _sync_sales_records (main.py:28837)
- cron_check_external_data_freshness (main.py:36853)
- cron_fallback_status (main.py:36909)
- master_cron_manage_page (main.py:40629)
- recompute_month (rollup_actuals.py:134)

## scan_log (12개 함수)

- _do_scan_and_log (main.py:12323)
- _sc_day_flows (main.py:5734)
- _scan_get_core (main.py:12089)
- _stock_closing_live_items (main.py:5595)
- _today_scan_out_map (main.py:53)
- dashboard (main.py:10912)
- master_sc_estimate_test (main.py:6722)
- scan_done (main.py:12354)
- scan_log_delete (main.py:21015)
- scan_log_delete_all (main.py:21043)
- scan_log_page (main.py:13000)
- scan_post (main.py:12602)

## scan_pending_confirm (3개 함수)

- _scan_get_core (main.py:12089)
- scan_confirm (main.py:12288)
- scan_dup (main.py:12181)

## scan_probe_log (1개 함수)

- scan_probe (main.py:12563)

## scan_view_log (2개 함수)

- _scan_log_view (main.py:12004)
- scan_done (main.py:12354)

## sessions (9개 함수)

- _view_as_readonly_guard (main.py:229)
- create_session (auth/login.py:326)
- delete_session (auth/login.py:399)
- get_session (auth/login.py:343)
- init_auth_db (auth/login.py:53)
- master_view_as (main.py:21546)
- master_view_as_exit (main.py:21571)
- my_security_enroll (main.py:5401)
- revoke_device (auth/device.py:279)

## set (34개 함수)

- _apply_hq_targets (main.py:75)
- _capture_safety_stock_snapshot (main.py:23851)
- _compute_purchase_tracking_snapshot (main.py:36178)
- _dst_write_counts (main.py:8960)
- _fetch_and_process_purchase_records_csv (main.py:36380)
- _fetch_and_process_s3_csv (main.py:27364)
- _freshness_should_alert (main.py:36835)
- _payment_upsert_cash_movement (main.py:30241)
- _process_lead_time_upload (main.py:36285)
- _process_product_master_csv_text (main.py:37100)
- _process_purchase_records_upload (main.py:36081)
- _process_raw_upload (main.py:37657)
- _process_raw_upload_master (main.py:37480)
- _process_vendor_master_csv_text (main.py:37346)
- _sales_rolling_set_status (main.py:28950)
- api_daily_stocktake_draft_post (main.py:9358)
- api_presence_heartbeat (main.py:9514)
- closing_cash_save (main.py:32919)
- cron_upload_purchase_approvals (main.py:36744)
- mark_rollup_dirty (rollup_actuals.py:79)
- master_data_add (main.py:22843)
- master_data_upload (main.py:22891)
- master_survey_target_list_upload (main.py:17126)
- notice_popup_dismiss (main.py:1115)
- purchase_order_product_master_save (main.py:25951)
- purchase_order_product_master_upload (main.py:26323)
- qr_init_upload (main.py:38169)
- qr_init_upload_ajax (main.py:38103)
- receipt_ocr_result (main.py:34030)
- safety_stock_compare_apply (main.py:39629)
- safety_stock_save (main.py:40204)
- safety_stock_upload (main.py:40241)
- statement_check_alias_save (main.py:43016)
- upsert_suffix (db.py:81)

## sqlite_master (1개 함수)

- init_db (main.py:2399)

## starlette (1개 함수)

- _ui_v2_html_inject (main.py:284)

## statement_item_map (8개 함수)

- _stmt_alias_rows (main.py:41567)
- _stmt_import_file (main.py:42640)
- statement_check_alias_delete (main.py:43046)
- statement_check_alias_save (main.py:43016)
- statement_check_alias_update (main.py:42596)
- statement_check_aliases_page (main.py:42453)
- statement_check_export (main.py:42865)
- statement_check_save (main.py:42917)

## statement_rows (7개 함수)

- _stmt_compare (main.py:41686)
- _stmt_import_file (main.py:42640)
- statement_check_delete (main.py:43064)
- statement_check_export (main.py:42865)
- statement_check_month_page (main.py:42288)
- statement_check_page (main.py:42267)
- statement_check_save (main.py:42917)

## statement_uploads (8개 함수)

- _stmt_compare (main.py:41686)
- _stmt_detail_html (main.py:41814)
- _stmt_import_file (main.py:42640)
- statement_check_delete (main.py:43064)
- statement_check_export (main.py:42865)
- statement_check_month_page (main.py:42288)
- statement_check_page (main.py:42267)
- statement_check_save (main.py:42917)

## stock_closing_lines (6개 함수)

- _capture_stock_reflect_record (main.py:35852)
- init_db (main.py:2399)
- master_sc_estimate_test (main.py:6722)
- stock_closing_page (main.py:5924)
- stock_closing_save (main.py:6886)
- stock_closing_verify (main.py:6435)

## stock_closing_saves (11개 함수)

- _sc_mismatch_branches (main.py:10503)
- _sc_missing_branches (main.py:10463)
- _take_stock_snapshot (main.py:29990)
- cron_closing_changes_capture (main.py:35891)
- init_db (main.py:2399)
- master_sc_estimate_test (main.py:6722)
- stock_closing_page (main.py:5924)
- stock_closing_request (main.py:10391)
- stock_closing_save (main.py:6886)
- stock_closing_status_page (main.py:10786)
- stock_closing_verify (main.py:6435)

## stock_daily_snapshot (4개 함수)

- _capture_stock_snapshot_on_input (main.py:29946)
- _stock_closing_live_items (main.py:5595)
- _take_stock_snapshot (main.py:29990)
- stock_closing_save (main.py:6886)

## stock_reflect_records (1개 함수)

- _capture_stock_reflect_record (main.py:35852)

## stocktake_excluded_items (1개 함수)

- _select_stocktake_items (main.py:27715)

## stocktake_record (8개 함수)

- master_stocktake_detail_page (main.py:27966)
- master_stocktake_page (main.py:27857)
- master_stocktake_result_delete (main.py:28453)
- master_stocktake_result_export (main.py:28474)
- master_stocktake_result_page (main.py:28230)
- master_stocktake_result_resubmit (main.py:28415)
- master_stocktake_result_update (main.py:28387)
- master_stocktake_save (main.py:28182)

## stocktake_selection (4개 함수)

- _select_stocktake_items (main.py:27715)
- master_stocktake_detail_page (main.py:27966)
- master_stocktake_page (main.py:27857)
- master_stocktake_result_page (main.py:28230)

## style (15개 함수)

- _my_security_page (main.py:5350)
- _security_page_html (main.py:21371)
- _stmt_detail_html (main.py:41814)
- _stmt_list_html (main.py:42153)
- daily_stocktake_guide (main.py:8632)
- daily_stocktake_page (main.py:7198)
- master_cron_manage_page (main.py:40629)
- master_custom_channel_page (main.py:18124)
- master_qna_list (main.py:1971)
- master_stocktake_result_page (main.py:28230)
- purchase_order_new_product_guide (main.py:25243)
- purchase_order_product_settings_page (main.py:24570)
- qna_list_page (main.py:1602)
- statement_check_aliases_page (main.py:42453)
- statement_check_month_page (main.py:42288)

## survey (17개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:18616)
- master_survey_answer_key_link (main.py:15759)
- master_survey_create (main.py:15886)
- master_survey_delete (main.py:15968)
- master_survey_duplicate (main.py:15979)
- master_survey_list_page (main.py:15448)
- master_survey_qr (main.py:15782)
- master_survey_questions_page (main.py:16060)
- master_survey_responses_export (main.py:17336)
- master_survey_responses_page (main.py:16810)
- master_survey_toggle (main.py:15923)
- master_survey_update_info (main.py:15936)
- survey_answer_key_page (main.py:15810)
- survey_edit_page (main.py:15172)
- survey_list_page (main.py:14428)
- survey_submit (main.py:14988)
- survey_write_page (main.py:14541)

## survey_answer (7개 함수)

- master_survey_question_delete (main.py:16788)
- master_survey_questions_page (main.py:16060)
- master_survey_responses_export (main.py:17336)
- master_survey_responses_page (main.py:16810)
- survey_edit_page (main.py:15172)
- survey_edit_submit (main.py:15390)
- survey_submit (main.py:14988)

## survey_question (14개 함수)

- master_survey_duplicate (main.py:15979)
- master_survey_list_page (main.py:15448)
- master_survey_question_delete (main.py:16788)
- master_survey_question_reorder (main.py:16683)
- master_survey_question_save (main.py:16607)
- master_survey_question_toggle (main.py:16774)
- master_survey_questions_page (main.py:16060)
- master_survey_responses_export (main.py:17336)
- master_survey_responses_page (main.py:16810)
- survey_answer_key_page (main.py:15810)
- survey_edit_page (main.py:15172)
- survey_edit_submit (main.py:15390)
- survey_submit (main.py:14988)
- survey_write_page (main.py:14541)

## survey_question_option (9개 함수)

- master_survey_duplicate (main.py:15979)
- master_survey_question_save (main.py:16607)
- master_survey_questions_page (main.py:16060)
- master_survey_responses_export (main.py:17336)
- master_survey_responses_page (main.py:16810)
- survey_answer_key_page (main.py:15810)
- survey_edit_page (main.py:15172)
- survey_submit (main.py:14988)
- survey_write_page (main.py:14541)

## survey_response (10개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:18616)
- master_survey_list_page (main.py:15448)
- master_survey_responses_delete (main.py:17317)
- master_survey_responses_export (main.py:17336)
- master_survey_responses_page (main.py:16810)
- master_survey_responses_request_resubmit (main.py:17106)
- survey_edit_page (main.py:15172)
- survey_edit_submit (main.py:15390)
- survey_list_page (main.py:14428)
- survey_submit (main.py:14988)

## survey_score_legend (4개 함수)

- master_survey_create (main.py:15886)
- master_survey_duplicate (main.py:15979)
- survey_edit_page (main.py:15172)
- survey_write_page (main.py:14541)

## survey_section (8개 함수)

- master_survey_duplicate (main.py:15979)
- master_survey_question_reorder (main.py:16683)
- master_survey_questions_page (main.py:16060)
- master_survey_section_delete (main.py:16761)
- master_survey_section_save (main.py:16729)
- survey_answer_key_page (main.py:15810)
- survey_edit_page (main.py:15172)
- survey_write_page (main.py:14541)

## survey_target_list (5개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:18616)
- master_survey_responses_export (main.py:17336)
- master_survey_responses_page (main.py:16810)
- master_survey_target_list_clear (main.py:17306)
- master_survey_target_list_upload (main.py:17126)

## system_settings (48개 함수)

- _apply_hq_targets (main.py:75)
- _cl_branch_on_set (main.py:35520)
- _cl_setting_on (main.py:35499)
- _cl_setting_set (main.py:35506)
- _compute_purchase_order_candidates (main.py:23420)
- _cron_failure_notifications_enabled (main.py:40385)
- _cron_job_enabled (main.py:40525)
- _cron_source_custom (main.py:40553)
- _freshness_should_alert (main.py:36835)
- _ns_teams_enabled (main.py:19607)
- _pagedesc_fetch (main.py:3944)
- _process_product_master_csv_text (main.py:37100)
- _process_vendor_master_csv_text (main.py:37346)
- _sales_rolling_set_status (main.py:28950)
- _sc_branch_on_set (main.py:10149)
- _sc_setting_on (main.py:10060)
- _sc_setting_text (main.py:10077)
- _scan_probe_enabled (main.py:12548)
- _select_stocktake_items (main.py:27715)
- _stocktake_send_announce (main.py:27664)
- api_page_desc (main.py:9478)
- closing_notify_toggle_branch_all (main.py:35786)
- column_defaults_save (main.py:3857)
- cron_check_new_purchase (main.py:18757)
- cron_check_qr_raw_mismatch (main.py:18695)
- cron_closing_reminder (main.py:35938)
- cron_fallback_status (main.py:36909)
- cron_send_eod_alert (main.py:19177)
- cron_send_unsubmitted_reminder (main.py:18543)
- cron_stock_closing_reminder (main.py:10722)
- master_cron_manage_page (main.py:40629)
- master_cron_manage_source_url (main.py:41106)
- master_cron_manage_toggle (main.py:41071)
- master_notification_settings_page (main.py:19536)
- master_teams_webhook_page (main.py:19722)
- master_test_eod_alert (main.py:18985)
- master_toggle_eod_alert (main.py:19062)
- master_toggle_eod_alert_test (main.py:19090)
- master_toggle_purchase_new_teams (main.py:19509)
- master_toggle_qr_raw_mismatch_teams (main.py:19482)

## tbody (1개 함수)

- _stmt_detail_html (main.py:41814)

## td (2개 함수)

- _closing_cash_html (main.py:31081)
- notice_list_page (main.py:966)

## teams_custom_channel (5개 함수)

- cron_send_scheduled_messages (main.py:18497)
- master_custom_channel_add (main.py:18368)
- master_custom_channel_broadcast (main.py:18404)
- master_custom_channel_delete (main.py:18388)
- master_custom_channel_page (main.py:18124)

## teams_draft_message (4개 함수)

- master_draft_delete (main.py:20684)
- master_draft_list (main.py:20642)
- master_draft_save (main.py:20656)
- master_teams_webhook_page (main.py:19722)

## teams_scheduled_message (11개 함수)

- cron_send_scheduled_messages (main.py:18497)
- master_branch_schedule_add (main.py:20554)
- master_branch_schedule_delete (main.py:20629)
- master_branch_schedule_edit (main.py:20604)
- master_branch_schedule_list (main.py:20579)
- master_branch_schedule_toggle (main.py:20592)
- master_custom_channel_page (main.py:18124)
- master_schedule_add (main.py:18434)
- master_schedule_delete (main.py:18483)
- master_schedule_toggle (main.py:18468)
- master_teams_webhook_page (main.py:19722)

## teams_send_log (3개 함수)

- master_webhook_send_log_page (main.py:17504)
- send_teams_notification (main.py:5497)
- send_teams_notification_to_url (main.py:5452)

## teams_webhook (3개 함수)

- master_teams_webhook_page (main.py:19722)
- master_teams_webhook_save (main.py:20374)
- send_teams_notification (main.py:5497)

## trusted_devices (11개 함수)

- _my_security_page (main.py:5350)
- _retire_same_named_active_devices (main.py:5111)
- active_device_count (auth/device.py:239)
- create_trusted_device (auth/device.py:186)
- device_counts_by_login (auth/device.py:249)
- get_device_by_token (auth/device.py:210)
- get_session (auth/login.py:343)
- list_devices (auth/device.py:270)
- my_security_revoke (main.py:5430)
- revoke_device (auth/device.py:279)
- touch_device (auth/device.py:227)

## urllib (21개 함수)

- _closing_back_url (main.py:30507)
- _closing_branch_compare_html (main.py:31696)
- _sc_adjust_cell (main.py:5894)
- api_popose_po_export (main.py:9903)
- closing_cash_book_xlsx (main.py:33353)
- closing_changes_page (main.py:32251)
- closing_guide_file (main.py:34330)
- closing_image_delete (main.py:34752)
- closing_page (main.py:31765)
- master_daily_stocktake_export (main.py:9767)
- master_qr_generate_bulk (main.py:39088)
- master_survey_responses_export (main.py:17336)
- master_vendor_eval_export (main.py:14112)
- purchase_order_preview_export (main.py:38487)
- purchase_order_verify_export (main.py:39058)
- purchase_tracking_status_export (main.py:26861)
- safety_stock_compare_export (main.py:39776)
- safety_stock_compare_page (main.py:39433)
- safety_stock_tracking_export (main.py:24265)
- statement_check_export (main.py:42865)
- stock_closing_status_page (main.py:10786)

## vendor_evaluation_answer (8개 함수)

- eval_criteria_delete (main.py:20905)
- eval_criteria_option_delete (main.py:20968)
- master_vendor_eval_export (main.py:14112)
- master_vendor_eval_page (main.py:13862)
- vendor_eval_edit_page (main.py:13555)
- vendor_eval_edit_submit (main.py:13701)
- vendor_eval_history (main.py:13480)
- vendor_eval_submit (main.py:13409)

## vendor_evaluation_v2 (14개 함수)

- _vendor_eval_completed_target_count (main.py:363)
- master_vendor_eval_delete (main.py:14069)
- master_vendor_eval_delete_all (main.py:14087)
- master_vendor_eval_export (main.py:14112)
- master_vendor_eval_page (main.py:13862)
- master_vendor_eval_request_resubmit (main.py:14052)
- master_vendor_eval_summary (main.py:14176)
- vendor_eval_edit_page (main.py:13555)
- vendor_eval_edit_submit (main.py:13701)
- vendor_eval_history (main.py:13480)
- vendor_eval_page (main.py:13173)
- vendor_eval_reeval_next (main.py:13765)
- vendor_eval_reeval_start (main.py:13536)
- vendor_eval_submit (main.py:13409)

## vendor_master (8개 함수)

- _demo_purchase_rows (main.py:482)
- _process_vendor_master_csv_text (main.py:37346)
- _vendor_eval_target_vendor_count (main.py:356)
- init_db (main.py:2399)
- master_page (main.py:21589)
- vendor_master_add (main.py:14387)
- vendor_master_delete (main.py:14411)
- vendor_master_page (main.py:14291)
# 테이블별 사용 함수


## accounts (20개 함수)

- _create_device_auto_session (main.py:5595)
- _device_branch_choices (main.py:5486)
- _security_page_html (main.py:22588)
- add_branch (auth/login.py:170)
- authenticate (auth/login.py:282)
- auto_login (main.py:5908)
- delete_branch (auth/login.py:241)
- get_branches (auth/login.py:148)
- get_session (auth/login.py:362)
- init_auth_db (auth/login.py:53)
- master_notice_list (main.py:1323)
- master_security_issue_code (main.py:22752)
- master_stocktake_detail_page (main.py:29460)
- master_stocktake_page (main.py:29351)
- master_stocktake_result_page (main.py:29724)
- master_stocktake_result_resubmit (main.py:29909)
- master_stocktake_save (main.py:29676)
- master_view_as (main.py:22775)
- my_safety_stock_page (main.py:1244)
- update_branch_account (auth/login.py:197)

## adjustment_log (5개 함수)

- _apply_hq_targets (main.py:73)
- adjust_delete_all_logs (main.py:14145)
- adjust_delete_logs (main.py:14118)
- adjust_get (main.py:13830)
- adjust_post (main.py:14081)

## auto_login_tokens (2개 함수)

- create_auto_login_token (auth/login.py:435)
- get_auto_login_info (auth/login.py:451)

## calendar (3개 함수)

- _cash_book_collect (main.py:34626)
- closing_cash_book_page (main.py:34807)
- closing_cash_book_xlsx (main.py:34929)

## cand (1개 함수)

- _po_get_unregistered_products (main.py:26953)

## cash_daily_movements (2개 함수)

- _closing_cash_carry (main.py:32523)
- _payment_upsert_cash_movement (main.py:31802)

## class (10개 함수)

- _closing_cash_html (main.py:32642)
- _po_verify_render_section (main.py:40501)
- closing_cash_book_page (main.py:34807)
- master_notice_detail (main.py:1546)
- master_notice_list (main.py:1323)
- notice_list_page (main.py:1032)
- purchase_order_product_settings_page (main.py:25832)
- safety_stock_compare_page (main.py:41108)
- safety_stock_page (main.py:41555)
- safety_stock_tracking_page (main.py:25377)

## closing_cash (5개 함수)

- _cash_book_collect (main.py:34626)
- _closing_cash_carry (main.py:32523)
- _closing_cash_load (main.py:32502)
- closing_cash_save (main.py:34495)
- closing_page (main.py:33341)

## closing_cash_lines (5개 함수)

- _cash_book_collect (main.py:34626)
- _closing_cash_carry (main.py:32523)
- _closing_cash_load (main.py:32502)
- closing_cash_save (main.py:34495)
- closing_page (main.py:33341)

## closing_change_records (1개 함수)

- _capture_closing_change_record (main.py:33804)

## closing_guide_files (4개 함수)

- _closing_guide_bar (main.py:32894)
- closing_guide_file (main.py:35921)
- closing_guide_upload (main.py:35785)
- closing_guide_view (main.py:35839)

## closing_issues (1개 함수)

- closing_save (main.py:35028)

## closing_memos (2개 함수)

- _closing_get_memos (main.py:32468)
- _closing_save_memo (main.py:32475)

## closing_row_orders (2개 함수)

- _closing_row_order (main.py:32192)
- closing_row_order_save (main.py:34340)

## closing_saves (8개 함수)

- _cl_notify_targets (main.py:37128)
- _closing_get_save (main.py:32459)
- _closing_verify_current (main.py:36593)
- _security_page_html (main.py:22588)
- closing_changes_page (main.py:33827)
- closing_page (main.py:33341)
- closing_save (main.py:35028)
- cron_closing_changes_capture (main.py:37482)

## collections (2개 함수)

- _capture_safety_stock_snapshot (main.py:25113)
- _closing_verify_day_diff (main.py:36627)

## cron_failure_log (3개 함수)

- _cron_last_failure (main.py:42286)
- cron_failure_log_page (main.py:42114)
- report_cron_failure (main.py:42076)

## daily_stocktake_drafts (4개 함수)

- api_daily_stocktake_draft_get (main.py:10049)
- api_daily_stocktake_draft_post (main.py:10089)
- daily_stocktake_close (main.py:9865)
- daily_stocktake_save (main.py:9809)

## daily_stocktake_lines (6개 함수)

- _dst_missing_items (main.py:9758)
- _dst_write_counts (main.py:9655)
- daily_stocktake_delete (main.py:10254)
- daily_stocktake_page (main.py:7697)
- init_db (main.py:2578)
- master_daily_stocktake_export (main.py:10586)

## daily_stocktake_saves (10개 함수)

- _dst_get_or_create_save (main.py:9630)
- _dst_write_counts (main.py:9655)
- api_daily_stocktake_status (main.py:9997)
- daily_stocktake_close (main.py:9865)
- daily_stocktake_delete (main.py:10254)
- daily_stocktake_page (main.py:7697)
- daily_stocktake_reopen (main.py:9948)
- init_db (main.py:2578)
- master_daily_stocktake_export (main.py:10586)
- master_daily_stocktake_page (main.py:10402)

## data (18개 함수)

- _closing_branch_compare_html (main.py:33272)
- _closing_receipt_form_html (main.py:34110)
- _closing_verify_compare_html (main.py:33193)
- closing_changes_page (main.py:33827)
- closing_page (main.py:33341)
- closing_payments_page (main.py:36390)
- closing_verify_page (main.py:36702)
- closing_verify_preview (main.py:36757)
- daily_stocktake_page (main.py:7697)
- daily_stocktake_test (main.py:9409)
- master_daily_stocktake_page (main.py:10402)
- my_safety_stock_page (main.py:1244)
- purchase_order_preview_page (main.py:25568)
- purchase_order_settings_guide (main.py:26615)
- stock_closing_page (main.py:6401)
- stock_closing_status_page (main.py:11605)
- stock_closing_verify (main.py:6912)
- stock_closing_verify_sample (main.py:7133)

## datetime (96개 함수)

- _auto_safety_daily_stats (main.py:24625)
- _backfill_safety_stock_snapshots (main.py:25252)
- _capture_closing_change_record (main.py:33804)
- _capture_stock_reflect_record (main.py:37443)
- _capture_stock_snapshot_on_input (main.py:31507)
- _cash_book_collect (main.py:34626)
- _cleanup_orphan_inventory (main.py:28397)
- _cleanup_sales_retention (main.py:30443)
- _closing_cash_carry (main.py:32523)
- _closing_cash_html (main.py:32642)
- _compute_purchase_tracking_snapshot (main.py:37795)
- _compute_safety_recommendations (main.py:40851)
- _db_admin_collect_overview (main.py:23320)
- _demo_purchase_rows (main.py:537)
- _dst_validate_common (main.py:9779)
- _eod_alert_candidates (main.py:20048)
- _fallback_sweep_stale (main.py:28785)
- _fetch_and_process_purchase_records_csv (main.py:37999)
- _hours_ago (main.py:42297)
- _hq_today (main.py:68)
- _ingest_http_last_modified_iso (main.py:28550)
- _kst_now (main.py:40041)
- _kst_today (main.py:14348)
- _now (auth/device.py:25)
- _payment_backfill_snapshots (main.py:32015)
- _payment_cleanup_old_records (main.py:31136)
- _payment_freshness (main.py:31019)
- _payment_parse_kst_ts (main.py:31319)
- _payment_parse_s3_lm (main.py:31330)
- _payment_refresh_start_snapshot (main.py:31856)
- _receipt_ocr_backfill (main.py:35478)
- _safety_compare_load (main.py:40957)
- _safety_stock_dormant_sweep (main.py:24567)
- _sales_rolling_dates (main.py:30473)
- _sc_day_flows (main.py:6211)
- _sc_match_flows (main.py:6278)
- _scan_confirm_core (main.py:13324)
- _scan_get_core (main.py:13020)
- _scan_speed_hit (main.py:13513)
- _security_page_html (main.py:22588)

## device_auth_pending (4개 함수)

- consume_pending_login (auth/device.py:323)
- create_pending_login (auth/device.py:295)
- get_pending_login (auth/device.py:311)
- increment_pending_attempt (auth/device.py:330)

## device_registration_codes (2개 함수)

- create_registration_code (auth/device.py:133)
- verify_registration_code (auth/device.py:152)

## email (4개 함수)

- _ingest_http_last_modified_iso (main.py:28550)
- _payment_freshness (main.py:31019)
- _payment_parse_s3_lm (main.py:31330)
- send_email (main.py:42020)

## eod_alert_exclusion (4개 함수)

- _eod_alert_candidates (main.py:20048)
- purchase_order_eod_exception_list (main.py:27751)
- purchase_order_eod_exception_save (main.py:27765)
- purchase_order_product_settings_page (main.py:25832)

## eod_alert_log (2개 함수)

- _eod_alert_candidates (main.py:20048)
- cron_send_eod_alert (main.py:20370)

## eval_criteria (11개 함수)

- eval_criteria_add (main.py:22053)
- eval_criteria_delete (main.py:22098)
- eval_criteria_option_add (main.py:22135)
- eval_criteria_page (main.py:21893)
- eval_criteria_toggle (main.py:22121)
- eval_criteria_update_info (main.py:22077)
- master_vendor_eval_export (main.py:15294)
- master_vendor_eval_page (main.py:15044)
- vendor_eval_edit_page (main.py:14737)
- vendor_eval_history (main.py:14662)
- vendor_eval_page (main.py:14355)

## eval_criteria_option (8개 함수)

- eval_criteria_option_add (main.py:22135)
- eval_criteria_option_delete (main.py:22161)
- eval_criteria_option_edit (main.py:22187)
- eval_criteria_page (main.py:21893)
- vendor_eval_edit_page (main.py:14737)
- vendor_eval_edit_submit (main.py:14883)
- vendor_eval_page (main.py:14355)
- vendor_eval_submit (main.py:14591)

## external_ingest_receipts (6개 함수)

- _external_ingest_status (main.py:28688)
- _record_external_ingest_receipt (main.py:28626)
- cron_check_external_data_freshness (main.py:38505)
- cron_fallback_status (main.py:38568)
- dashboard (main.py:11731)
- master_cron_manage_page (main.py:42306)

## fallback_payloads (10개 함수)

- _fallback_discard (main.py:28770)
- _fallback_peek (main.py:28753)
- _fallback_peek_with_meta (main.py:28739)
- _fallback_put (main.py:28580)
- _fallback_sweep_stale (main.py:28785)
- _fallback_take_with_meta (main.py:28600)
- _payment_live_local_health (main.py:31084)
- cron_fallback_status (main.py:38568)
- init_db (main.py:2578)
- master_cron_manage_page (main.py:42306)

## fastapi (39개 함수)

- _dst_draft_scope (main.py:10029)
- _dst_parse_counts (main.py:9575)
- _dst_parse_locs (main.py:9603)
- _dst_validate_common (main.py:9779)
- _generate_app_icon (main.py:22336)
- api_daily_stocktake_draft_get (main.py:10049)
- api_daily_stocktake_draft_post (main.py:10089)
- api_daily_stocktake_status (main.py:9997)
- api_page_desc (main.py:10294)
- api_presence_heartbeat (main.py:10330)
- api_presence_list (main.py:10375)
- closing_guide_file (main.py:35921)
- closing_guide_official (main.py:35907)
- closing_image (main.py:35752)
- closing_notify_toggle (main.py:37330)
- closing_notify_toggle_branch (main.py:37355)
- closing_notify_toggle_branch_all (main.py:37377)
- closing_reminder_test (main.py:37412)
- daily_stocktake_close (main.py:9865)
- daily_stocktake_delete (main.py:10254)
- daily_stocktake_reopen (main.py:9948)
- daily_stocktake_save (main.py:9809)
- inquiry_photo (main.py:36252)
- pwa_manifest (main.py:22258)
- pwa_service_worker (main.py:22275)
- qr_download (main.py:12450)
- scan_probe (main.py:13745)
- stock_closing_notify_desc (main.py:11080)
- stock_closing_notify_toggle (main.py:11044)
- stock_closing_notify_toggle_branch (main.py:11111)
- stock_closing_notify_toggle_branch_all (main.py:11173)
- stock_closing_reminder_test (main.py:11503)
- stock_closing_request (main.py:11210)
- stock_closing_request_test (main.py:11465)
- stock_closing_save (main.py:7363)
- ui_fonts (main.py:22506)
- ui_mock_preview (main.py:22366)
- ui_preview (main.py:22408)
- ui_v2_css (main.py:22399)

## hq_bonus_log (2개 함수)

- _apply_hq_targets (main.py:73)
- init_db (main.py:2578)

## html (55개 함수)

- _cash_book_rows_html (main.py:34762)
- _cl_notify_panel (main.py:37262)
- _closing_box (main.py:33325)
- _closing_branch_compare_html (main.py:33272)
- _closing_cash_html (main.py:32642)
- _closing_compare_table_html (main.py:33077)
- _closing_guide_bar (main.py:32894)
- _closing_receipt_form_html (main.py:34110)
- _closing_stat_chip (main.py:32088)
- _closing_status_card (main.py:32078)
- _closing_verify_compare_html (main.py:33193)
- _closing_verify_example_html (main.py:36680)
- _device_profile_form_fields (main.py:5554)
- _device_verify_html (main.py:5747)
- _my_security_page (main.py:5809)
- _po_verify_export_form_html (main.py:40573)
- _po_verify_page_html (main.py:40535)
- _po_verify_render_section (main.py:40501)
- _purchase_record_status_badge (main.py:701)
- _security_page_html (main.py:22588)
- adjust_get (main.py:13830)
- closing_cash_book_page (main.py:34807)
- closing_changes_page (main.py:33827)
- closing_guide_view (main.py:35839)
- closing_page (main.py:33341)
- closing_payments_page (main.py:36390)
- closing_receipt_view (main.py:36287)
- closing_verify_page (main.py:36702)
- closing_verify_preview (main.py:36757)
- dashboard (main.py:11731)
- inquiry_page (main.py:35964)
- inventory_page (main.py:12052)
- master_cron_manage_page (main.py:42306)
- master_data_page (main.py:23902)
- master_inquiries_page (main.py:36141)
- master_login_history_page (main.py:18794)
- master_stocktake_result_page (main.py:29724)
- master_survey_responses_page (main.py:17992)
- master_vendor_eval_page (main.py:15044)
- master_webhook_send_log_page (main.py:18686)

## id (3개 함수)

- _stmt_detail_html (main.py:43523)
- master_db_admin_page (main.py:23664)
- purchase_tracking_status_page (main.py:27791)

## if (7개 함수)

- _capture_stock_reflect_record (main.py:37443)
- _ensure_closing_change_records (main.py:33795)
- cron_cleanup_old_data (main.py:820)
- ensure_rollup_tables (rollup_actuals.py:18)
- init_auth_db (auth/login.py:53)
- init_db (main.py:2578)
- init_device_auth_db (auth/device.py:54)

## in (3개 함수)

- _db_admin_build_metric_jobs (main.py:23242)
- _db_admin_collect_overview (main.py:23320)
- cron_cleanup_old_data (main.py:820)

## information_schema (1개 함수)

- _db_admin_collect_overview (main.py:23320)

## input (2개 함수)

- _closing_cash_html (main.py:32642)
- purchase_order_product_settings_page (main.py:25832)

## inquiries (5개 함수)

- inquiry_page (main.py:35964)
- inquiry_photo (main.py:36252)
- inquiry_submit (main.py:36047)
- master_inquiries_page (main.py:36141)
- master_inquiries_read (main.py:36226)

## inquiry_photos (3개 함수)

- inquiry_photo (main.py:36252)
- inquiry_submit (main.py:36047)
- master_inquiries_page (main.py:36141)

## inventory (23개 함수)

- _adjust_quantity_with_conn (main.py:12795)
- _capture_stock_snapshot_on_input (main.py:31507)
- _cleanup_orphan_inventory (main.py:28397)
- _daily_stocktake_items (main.py:7616)
- _dst_base_version (main.py:7594)
- _fetch_and_process_s3_csv (main.py:28800)
- _process_raw_upload (main.py:39324)
- _process_raw_upload_master (main.py:39145)
- _safety_stock_dormant_sweep (main.py:24567)
- _stock_closing_live_items (main.py:6072)
- _take_stock_snapshot (main.py:31551)
- api_qty (main.py:14160)
- cron_check_qr_raw_mismatch (main.py:19888)
- dashboard (main.py:11731)
- inventory_delete_selected (main.py:12218)
- inventory_page (main.py:12052)
- master_data_add (main.py:24073)
- master_data_upload (main.py:24121)
- master_stocktake_detail_page (main.py:29460)
- master_test_qr_raw_mismatch (main.py:20554)
- qr_init_upload (main.py:39840)
- qr_init_upload_ajax (main.py:39772)
- voice_aliases_page (main.py:10169)

## inventory_orphan_cleanup_log (2개 함수)

- _cleanup_orphan_inventory (main.py:28397)
- _log_row (main.py:28481)

## io (5개 함수)

- master_stocktake_result_export (main.py:29968)
- master_survey_target_list_upload (main.py:18308)
- purchase_order_product_master_upload (main.py:27586)
- safety_stock_compare_export (main.py:41451)
- safety_stock_upload (main.py:41918)

## items (22개 함수)

- _adjust_quantity_with_conn (main.py:12795)
- _demo_purchase_rows (main.py:537)
- _do_scan_and_log (main.py:13464)
- _fetch_and_process_s3_csv (main.py:28800)
- _process_raw_upload (main.py:39324)
- _process_raw_upload_master (main.py:39145)
- _scan_get_core (main.py:13020)
- adjust_get (main.py:13830)
- adjust_post (main.py:14081)
- generate_qr_image (main.py:12496)
- is_item_consumable (main.py:181)
- master_data_add (main.py:24073)
- master_data_delete_all (main.py:24208)
- master_data_delete_selected (main.py:24187)
- master_data_page (main.py:23902)
- master_data_upload (main.py:24121)
- master_page (main.py:22818)
- master_qr_generate_bulk (main.py:40763)
- qr_download (main.py:12450)
- qr_page (main.py:12519)
- scan_dup (main.py:13127)
- scan_post (main.py:13784)

## l (1개 함수)

- _sync_item_names_by_code (main.py:28346)

## login_history (2개 함수)

- create_session (auth/login.py:345)
- master_login_history_page (main.py:18794)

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

- master_notice_create (main.py:1522)
- master_notice_delete (main.py:1763)
- master_notice_detail (main.py:1546)
- master_notice_list (main.py:1323)
- master_notice_update (main.py:1738)
- notice_detail_page (main.py:1079)
- notice_list_page (main.py:1032)
- notice_popup_check (main.py:1153)

## notice_popup_dismiss (3개 함수)

- master_notice_delete (main.py:1763)
- notice_popup_check (main.py:1153)
- notice_popup_dismiss (main.py:1181)

## notice_read_log (6개 함수)

- master_notice_delete (main.py:1763)
- master_notice_detail (main.py:1546)
- master_notice_list (main.py:1323)
- notice_detail_page (main.py:1079)
- notice_list_page (main.py:1032)
- notice_mark_read (main.py:1132)

## notification_events (1개 함수)

- send_push_notification (main.py:973)

## on (1개 함수)

- init_db (main.py:2578)

## openpyxl (10개 함수)

- _build_po_verify_excel (main.py:40591)
- _build_purchase_order_excel (main.py:40071)
- _parse_sales_xlsx (main.py:30649)
- master_daily_stocktake_export (main.py:10586)
- master_stocktake_result_export (main.py:29968)
- master_survey_responses_export (main.py:18518)
- master_vendor_eval_export (main.py:15294)
- purchase_tracking_status_export (main.py:28124)
- safety_stock_compare_export (main.py:41451)
- statement_check_export (main.py:44588)

## order_cycle_vendor_rule (4개 함수)

- _compute_purchase_order_candidates (main.py:24668)
- purchase_order_product_settings_page (main.py:25832)
- purchase_order_vendor_rule_delete (main.py:27570)
- purchase_order_vendor_rule_save (main.py:27521)

## order_policy (1개 함수)

- _parse_order_cycle (main.py:27114)

## page_presence (2개 함수)

- api_presence_heartbeat (main.py:10330)
- api_presence_list (main.py:10375)

## payment_day_snapshots (9개 함수)

- _closing_load_all (main.py:32121)
- _payment_available_branch_names (main.py:32008)
- _payment_available_dates (main.py:32001)
- _payment_insert_snapshot (main.py:31816)
- _payment_refresh_start_snapshot (main.py:31856)
- _payment_rows_for_date (main.py:31962)
- _payment_snapshot_row (main.py:31833)
- _security_page_html (main.py:22588)
- cron_backfill_payment_snapshots (main.py:918)

## payment_records (23개 함수)

- _cash_book_collect (main.py:34626)
- _cl_notify_panel (main.py:37262)
- _cl_notify_targets (main.py:37128)
- _closing_cash_carry (main.py:32523)
- _closing_guess_guardians (main.py:32406)
- _closing_load_all (main.py:32121)
- _closing_mslot_groups (main.py:33171)
- _closing_payment_fingerprint (main.py:32229)
- _closing_resolve_branch (main.py:32101)
- _closing_verify_current (main.py:36593)
- _payment_available_branch_names (main.py:32008)
- _payment_available_dates (main.py:32001)
- _payment_backfill_snapshots (main.py:32015)
- _payment_capture_start_snapshot (main.py:31908)
- _payment_cleanup_old_records (main.py:31136)
- _payment_create_final_snapshots (main.py:31923)
- _payment_live_rows (main.py:31774)
- _payment_rows_for_date (main.py:31962)
- _save_payment_rows (main.py:30934)
- closing_changes_page (main.py:33827)
- closing_page (main.py:33341)
- cron_backfill_payment_snapshots (main.py:918)
- master_cron_manage_page (main.py:42306)

## payment_slot_state (1개 함수)

- _save_payment_rows (main.py:30934)

## payment_sync_log (9개 함수)

- _payment_cleanup_old_records (main.py:31136)
- _payment_live_local_health (main.py:31084)
- _payment_log_insert (main.py:31064)
- _payment_prev_success (main.py:31000)
- closing_page (main.py:33341)
- closing_verify_page (main.py:36702)
- cron_check_external_data_freshness (main.py:38505)
- cron_fallback_status (main.py:38568)
- master_cron_manage_page (main.py:42306)

## permission_template (2개 함수)

- get_permission_templates (auth/login.py:492)
- save_permission_template (auth/login.py:513)

## permission_template_item (2개 함수)

- get_template_items (auth/login.py:502)
- save_permission_template (auth/login.py:513)

## pg_stat_user_tables (1개 함수)

- _db_admin_collect_overview (main.py:23320)

## pil (4개 함수)

- _compress_image_for_teams_upload (main.py:21602)
- _generate_app_icon (main.py:22336)
- closing_upload (main.py:35669)
- generate_qr_bytes (main.py:12357)

## product_lead_time (1개 함수)

- _process_lead_time_upload (main.py:37902)

## product_master (32개 함수)

- _cleanup_orphan_inventory (main.py:28397)
- _compute_purchase_order_candidates (main.py:24668)
- _compute_purchase_tracking_snapshot (main.py:37795)
- _compute_safety_recommendations (main.py:40851)
- _daily_stocktake_pm_map (main.py:7541)
- _demo_purchase_rows (main.py:537)
- _eod_alert_candidates (main.py:20048)
- _fetch_and_process_purchase_records_csv (main.py:37999)
- _item_cost_map (rollup_actuals.py:109)
- _po_get_unregistered_products (main.py:26953)
- _po_load_product_info (main.py:40052)
- _po_resolve_item_code (main.py:27686)
- _po_verify_build_context (main.py:40384)
- _process_product_master_csv_text (main.py:38765)
- _process_purchase_records_upload (main.py:37696)
- _set_manual_safety_override (main.py:27130)
- _set_min_safety_qty (main.py:27087)
- _set_order_cycle (main.py:27153)
- _stmt_products (main.py:43249)
- _suum_safety_rows (main.py:1209)
- init_db (main.py:2578)
- is_item_consumable (main.py:181)
- purchase_order_product_master_bulk_apply (main.py:27412)
- purchase_order_product_master_bulk_save (main.py:27316)
- purchase_order_product_master_hide (main.py:27474)
- purchase_order_product_master_register_new (main.py:27020)
- purchase_order_product_master_save (main.py:27214)
- purchase_order_product_master_unhide_item (main.py:27497)
- purchase_order_product_master_upload (main.py:27586)
- purchase_order_product_settings_page (main.py:25832)
- purchase_order_settings_guide (main.py:26615)
- purchase_tracking_page (main.py:24220)

## product_voice_alias (2개 함수)

- _voice_alias_map (main.py:9742)
- voice_aliases_save (main.py:10214)

## psycopg2 (1개 함수)

- _capture_safety_stock_snapshot (main.py:25113)

## pull_requests (4개 함수)

- _create_pull_request (main.py:38285)
- cron_pull_request_complete (main.py:38369)
- cron_pull_request_pending (main.py:38338)
- master_pull_request_status (main.py:42726)

## purchase_approvals (2개 함수)

- cron_upload_purchase_approvals (main.py:38396)
- master_purchase_approvals_data (main.py:42751)

## purchase_order_monthly_exception (5개 함수)

- _compute_purchase_order_candidates (main.py:24668)
- purchase_order_monthly_exception_list (main.py:27697)
- purchase_order_monthly_exception_save (main.py:27717)
- purchase_order_product_settings_page (main.py:25832)
- purchase_order_settings_guide (main.py:26615)

## purchase_records (17개 함수)

- _compute_purchase_order_candidates (main.py:24668)
- _compute_purchase_tracking_snapshot (main.py:37795)
- _daily_stocktake_pm_map (main.py:7541)
- _eod_alert_candidates (main.py:20048)
- _fetch_and_process_purchase_records_csv (main.py:37999)
- _po_get_unregistered_products (main.py:26953)
- _process_purchase_records_upload (main.py:37696)
- _safety_stock_dormant_sweep (main.py:24567)
- _stmt_fetch_orders (main.py:43338)
- fetch_new_purchase_records_since (main.py:676)
- fetch_purchase_records (main.py:621)
- init_db (main.py:2578)
- master_cron_manage_page (main.py:42306)
- purchase_tracking_page (main.py:24220)
- purchase_tracking_status_export (main.py:28124)
- purchase_tracking_status_page (main.py:27791)
- recompute_month (rollup_actuals.py:134)

## purchase_tracking_snapshot (4개 함수)

- _compute_purchase_tracking_snapshot (main.py:37795)
- purchase_tracking_history_page (main.py:28237)
- purchase_tracking_status_export (main.py:28124)
- purchase_tracking_status_page (main.py:27791)

## push_notification_settings (4개 함수)

- push_get_settings (main.py:2372)
- push_subscribe (main.py:2317)
- push_update_settings (main.py:2394)
- send_push_notification (main.py:973)

## push_subscriptions (4개 함수)

- push_get_settings (main.py:2372)
- push_subscribe (main.py:2317)
- push_update_settings (main.py:2394)
- send_push_notification (main.py:973)

## pypdf (1개 함수)

- _stmt_parse_pdf (main.py:43171)

## pywebpush (1개 함수)

- send_push_notification (main.py:973)

## qna_answer (7개 함수)

- master_qna_answer (main.py:2289)
- master_qna_delete (main.py:2276)
- master_qna_detail (main.py:2189)
- qna_delete (main.py:2125)
- qna_detail_page (main.py:1942)
- qna_edit_form (main.py:2021)
- qna_edit_submit (main.py:2092)

## qna_post (10개 함수)

- master_qna_answer (main.py:2289)
- master_qna_delete (main.py:2276)
- master_qna_detail (main.py:2189)
- master_qna_list (main.py:2150)
- qna_delete (main.py:2125)
- qna_detail_page (main.py:1942)
- qna_edit_form (main.py:2021)
- qna_edit_submit (main.py:2092)
- qna_list_page (main.py:1781)
- qna_write_submit (main.py:1888)

## qr_init_log (2개 함수)

- qr_init_upload (main.py:39840)
- qr_init_upload_ajax (main.py:39772)

## raw_inventory (23개 함수)

- _capture_stock_snapshot_on_input (main.py:31507)
- _cleanup_orphan_inventory (main.py:28397)
- _eod_alert_candidates (main.py:20048)
- _fetch_and_process_s3_csv (main.py:28800)
- _po_get_unregistered_products (main.py:26953)
- _process_raw_upload (main.py:39324)
- _process_raw_upload_master (main.py:39145)
- _raw_inventory_map_asof (main.py:25210)
- _select_stocktake_items (main.py:29209)
- _suum_safety_rows (main.py:1209)
- _sync_item_names_by_code (main.py:28346)
- _take_stock_snapshot (main.py:31551)
- dashboard (main.py:11731)
- fetch_raw_inventory (main.py:6046)
- master_data_add (main.py:24073)
- master_data_upload (main.py:24121)
- master_page (main.py:22818)
- master_stocktake_detail_page (main.py:29460)
- purchase_tracking_status_export (main.py:28124)
- purchase_tracking_status_page (main.py:27791)
- raw_branch_page (main.py:39524)
- raw_upload_clear (main.py:39500)
- raw_upload_page (main.py:25705)

## raw_inventory_history (3개 함수)

- _fetch_and_process_s3_csv (main.py:28800)
- _raw_inventory_map_asof (main.py:25210)
- stock_closing_verify (main.py:6912)

## raw_inventory_sync_state (3개 함수)

- _fetch_and_process_s3_csv (main.py:28800)
- dashboard (main.py:11731)
- init_db (main.py:2578)

## receipt_entries (4개 함수)

- _closing_load_all (main.py:32121)
- _closing_save_receipt_groups (main.py:32946)
- closing_receipt_page (main.py:34153)
- closing_receipt_save (main.py:34201)

## receipt_entry_lines (4개 함수)

- _closing_load_all (main.py:32121)
- _closing_save_receipt_groups (main.py:32946)
- closing_receipt_page (main.py:34153)
- closing_receipt_save (main.py:34201)

## receipt_images (8개 함수)

- _receipt_ocr_backfill (main.py:35478)
- closing_image (main.py:35752)
- closing_image_delete (main.py:36343)
- closing_page (main.py:33341)
- closing_receipt_view (main.py:36287)
- closing_upload (main.py:35669)
- init_db (main.py:2578)
- receipt_ocr_image (main.py:35581)

## receipt_ocr_corrections (1개 함수)

- _closing_save_receipt_groups (main.py:32946)

## receipt_ocr_jobs (7개 함수)

- _receipt_ocr_backfill (main.py:35478)
- _receipt_ocr_enqueue (main.py:35467)
- closing_page (main.py:33341)
- closing_upload (main.py:35669)
- receipt_ocr_claim (main.py:35527)
- receipt_ocr_image (main.py:35581)
- receipt_ocr_result (main.py:35606)

## receipt_ocr_parser (1개 함수)

- _receipt_ocr_clean_payload (main.py:35497)

## receipt_ocr_results (2개 함수)

- _closing_receipt_ocr_prefill (main.py:33024)
- receipt_ocr_result (main.py:35606)

## rollup_actuals (3개 함수)

- _rollup_dirty_quietly (main.py:37582)
- _save_sales_rows (main.py:30272)
- cron_rollup_monthly_actuals (main.py:37643)

## rollup_dirty_month (2개 함수)

- mark_rollup_dirty (rollup_actuals.py:79)
- rollup_months (rollup_actuals.py:215)

## safety_stock (13개 함수)

- _compute_purchase_order_candidates (main.py:24668)
- _compute_safety_recommendations (main.py:40851)
- _eod_alert_candidates (main.py:20048)
- _po_get_unregistered_products (main.py:26953)
- _po_verify_build_context (main.py:40384)
- _safety_stock_dormant_sweep (main.py:24567)
- _suum_safety_rows (main.py:1209)
- safety_stock_compare_apply (main.py:41304)
- safety_stock_delete (main.py:41981)
- safety_stock_delete_all (main.py:42002)
- safety_stock_page (main.py:41555)
- safety_stock_save (main.py:41881)
- safety_stock_upload (main.py:41918)

## safety_stock_change_log (1개 함수)

- safety_stock_compare_apply (main.py:41304)

## safety_stock_daily_snapshot (5개 함수)

- _capture_safety_stock_snapshot (main.py:25113)
- _safety_tracking_fetch (main.py:25283)
- _safety_tracking_summary (main.py:25358)
- init_db (main.py:2578)
- safety_stock_tracking_page (main.py:25377)

## safety_stock_dormant (1개 함수)

- _safety_stock_dormant_sweep (main.py:24567)

## sales_excluded_summary (4개 함수)

- _cleanup_sales_retention (main.py:30443)
- _known_excluded_names (main.py:30239)
- _save_sales_excluded (main.py:30249)
- _sync_sales_records (main.py:30343)

## sales_item_alias (2개 함수)

- _sales_alias_map (main.py:30183)
- init_db (main.py:2578)

## sales_records (12개 함수)

- _auto_safety_daily_stats (main.py:24625)
- _cleanup_sales_retention (main.py:30443)
- _compute_safety_recommendations (main.py:40851)
- _eod_alert_candidates (main.py:20048)
- _safety_compare_load (main.py:40957)
- _safety_stock_dormant_sweep (main.py:24567)
- _save_sales_rows (main.py:30272)
- _sc_day_flows (main.py:6211)
- _suum_safety_rows (main.py:1209)
- _sync_sales_records (main.py:30343)
- master_cron_manage_page (main.py:42306)
- recompute_month (rollup_actuals.py:134)

## scan_log (14개 함수)

- _do_scan_and_log (main.py:13464)
- _sc_day_flows (main.py:6211)
- _scan_confirm_core (main.py:13324)
- _scan_get_core (main.py:13020)
- _scan_speed_hit (main.py:13513)
- _stock_closing_live_items (main.py:6072)
- _today_scan_out_map (main.py:51)
- dashboard (main.py:11731)
- master_sc_estimate_test (main.py:7199)
- scan_done (main.py:13536)
- scan_log_delete (main.py:22208)
- scan_log_delete_all (main.py:22236)
- scan_log_page (main.py:14182)
- scan_post (main.py:13784)

## scan_pending_confirm (4개 함수)

- _scan_confirm_core (main.py:13324)
- _scan_get_core (main.py:13020)
- init_db (main.py:2578)
- scan_dup (main.py:13127)

## scan_probe_log (1개 함수)

- scan_probe (main.py:13745)

## scan_view_log (2개 함수)

- _scan_log_view (main.py:12899)
- scan_done (main.py:13536)

## sessions (9개 함수)

- _view_as_readonly_guard (main.py:237)
- create_session (auth/login.py:345)
- delete_session (auth/login.py:428)
- get_session (auth/login.py:362)
- init_auth_db (auth/login.py:53)
- master_view_as (main.py:22775)
- master_view_as_exit (main.py:22800)
- my_security_enroll (main.py:5866)
- revoke_device (auth/device.py:282)

## set (34개 함수)

- _apply_hq_targets (main.py:73)
- _capture_safety_stock_snapshot (main.py:25113)
- _compute_purchase_tracking_snapshot (main.py:37795)
- _dst_write_counts (main.py:9655)
- _fetch_and_process_purchase_records_csv (main.py:37999)
- _fetch_and_process_s3_csv (main.py:28800)
- _freshness_should_alert (main.py:38487)
- _payment_upsert_cash_movement (main.py:31802)
- _process_lead_time_upload (main.py:37902)
- _process_product_master_csv_text (main.py:38765)
- _process_purchase_records_upload (main.py:37696)
- _process_raw_upload (main.py:39324)
- _process_raw_upload_master (main.py:39145)
- _process_vendor_master_csv_text (main.py:39011)
- _sales_rolling_set_status (main.py:30484)
- api_daily_stocktake_draft_post (main.py:10089)
- api_presence_heartbeat (main.py:10330)
- closing_cash_save (main.py:34495)
- cron_upload_purchase_approvals (main.py:38396)
- mark_rollup_dirty (rollup_actuals.py:79)
- master_data_add (main.py:24073)
- master_data_upload (main.py:24121)
- master_survey_target_list_upload (main.py:18308)
- notice_popup_dismiss (main.py:1181)
- purchase_order_product_master_save (main.py:27214)
- purchase_order_product_master_upload (main.py:27586)
- qr_init_upload (main.py:39840)
- qr_init_upload_ajax (main.py:39772)
- receipt_ocr_result (main.py:35606)
- safety_stock_compare_apply (main.py:41304)
- safety_stock_save (main.py:41881)
- safety_stock_upload (main.py:41918)
- statement_check_alias_save (main.py:44739)
- upsert_suffix (db.py:81)

## sqlite_master (1개 함수)

- init_db (main.py:2578)

## starlette (1개 함수)

- _ui_v2_html_inject (main.py:338)

## statement_item_map (8개 함수)

- _stmt_alias_rows (main.py:43276)
- _stmt_import_file (main.py:44349)
- statement_check_alias_delete (main.py:44769)
- statement_check_alias_save (main.py:44739)
- statement_check_alias_update (main.py:44305)
- statement_check_aliases_page (main.py:44162)
- statement_check_export (main.py:44588)
- statement_check_save (main.py:44640)

## statement_rows (7개 함수)

- _stmt_compare (main.py:43395)
- _stmt_import_file (main.py:44349)
- statement_check_delete (main.py:44787)
- statement_check_export (main.py:44588)
- statement_check_month_page (main.py:43997)
- statement_check_page (main.py:43976)
- statement_check_save (main.py:44640)

## statement_uploads (8개 함수)

- _stmt_compare (main.py:43395)
- _stmt_detail_html (main.py:43523)
- _stmt_import_file (main.py:44349)
- statement_check_delete (main.py:44787)
- statement_check_export (main.py:44588)
- statement_check_month_page (main.py:43997)
- statement_check_page (main.py:43976)
- statement_check_save (main.py:44640)

## stock_closing_lines (6개 함수)

- _capture_stock_reflect_record (main.py:37443)
- init_db (main.py:2578)
- master_sc_estimate_test (main.py:7199)
- stock_closing_page (main.py:6401)
- stock_closing_save (main.py:7363)
- stock_closing_verify (main.py:6912)

## stock_closing_saves (11개 함수)

- _sc_mismatch_branches (main.py:11322)
- _sc_missing_branches (main.py:11282)
- _take_stock_snapshot (main.py:31551)
- cron_closing_changes_capture (main.py:37482)
- init_db (main.py:2578)
- master_sc_estimate_test (main.py:7199)
- stock_closing_page (main.py:6401)
- stock_closing_request (main.py:11210)
- stock_closing_save (main.py:7363)
- stock_closing_status_page (main.py:11605)
- stock_closing_verify (main.py:6912)

## stock_daily_snapshot (4개 함수)

- _capture_stock_snapshot_on_input (main.py:31507)
- _stock_closing_live_items (main.py:6072)
- _take_stock_snapshot (main.py:31551)
- stock_closing_save (main.py:7363)

## stock_reflect_records (1개 함수)

- _capture_stock_reflect_record (main.py:37443)

## stocktake_excluded_items (1개 함수)

- _select_stocktake_items (main.py:29209)

## stocktake_record (8개 함수)

- master_stocktake_detail_page (main.py:29460)
- master_stocktake_page (main.py:29351)
- master_stocktake_result_delete (main.py:29947)
- master_stocktake_result_export (main.py:29968)
- master_stocktake_result_page (main.py:29724)
- master_stocktake_result_resubmit (main.py:29909)
- master_stocktake_result_update (main.py:29881)
- master_stocktake_save (main.py:29676)

## stocktake_selection (4개 함수)

- _select_stocktake_items (main.py:29209)
- master_stocktake_detail_page (main.py:29460)
- master_stocktake_page (main.py:29351)
- master_stocktake_result_page (main.py:29724)

## style (15개 함수)

- _my_security_page (main.py:5809)
- _security_page_html (main.py:22588)
- _stmt_detail_html (main.py:43523)
- _stmt_list_html (main.py:43862)
- daily_stocktake_guide (main.py:9327)
- daily_stocktake_page (main.py:7697)
- master_cron_manage_page (main.py:42306)
- master_custom_channel_page (main.py:19317)
- master_qna_list (main.py:2150)
- master_stocktake_result_page (main.py:29724)
- purchase_order_new_product_guide (main.py:26505)
- purchase_order_product_settings_page (main.py:25832)
- qna_list_page (main.py:1781)
- statement_check_aliases_page (main.py:44162)
- statement_check_month_page (main.py:43997)

## survey (17개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19809)
- master_survey_answer_key_link (main.py:16941)
- master_survey_create (main.py:17068)
- master_survey_delete (main.py:17150)
- master_survey_duplicate (main.py:17161)
- master_survey_list_page (main.py:16630)
- master_survey_qr (main.py:16964)
- master_survey_questions_page (main.py:17242)
- master_survey_responses_export (main.py:18518)
- master_survey_responses_page (main.py:17992)
- master_survey_toggle (main.py:17105)
- master_survey_update_info (main.py:17118)
- survey_answer_key_page (main.py:16992)
- survey_edit_page (main.py:16354)
- survey_list_page (main.py:15610)
- survey_submit (main.py:16170)
- survey_write_page (main.py:15723)

## survey_answer (7개 함수)

- master_survey_question_delete (main.py:17970)
- master_survey_questions_page (main.py:17242)
- master_survey_responses_export (main.py:18518)
- master_survey_responses_page (main.py:17992)
- survey_edit_page (main.py:16354)
- survey_edit_submit (main.py:16572)
- survey_submit (main.py:16170)

## survey_question (14개 함수)

- master_survey_duplicate (main.py:17161)
- master_survey_list_page (main.py:16630)
- master_survey_question_delete (main.py:17970)
- master_survey_question_reorder (main.py:17865)
- master_survey_question_save (main.py:17789)
- master_survey_question_toggle (main.py:17956)
- master_survey_questions_page (main.py:17242)
- master_survey_responses_export (main.py:18518)
- master_survey_responses_page (main.py:17992)
- survey_answer_key_page (main.py:16992)
- survey_edit_page (main.py:16354)
- survey_edit_submit (main.py:16572)
- survey_submit (main.py:16170)
- survey_write_page (main.py:15723)

## survey_question_option (9개 함수)

- master_survey_duplicate (main.py:17161)
- master_survey_question_save (main.py:17789)
- master_survey_questions_page (main.py:17242)
- master_survey_responses_export (main.py:18518)
- master_survey_responses_page (main.py:17992)
- survey_answer_key_page (main.py:16992)
- survey_edit_page (main.py:16354)
- survey_submit (main.py:16170)
- survey_write_page (main.py:15723)

## survey_response (10개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19809)
- master_survey_list_page (main.py:16630)
- master_survey_responses_delete (main.py:18499)
- master_survey_responses_export (main.py:18518)
- master_survey_responses_page (main.py:17992)
- master_survey_responses_request_resubmit (main.py:18288)
- survey_edit_page (main.py:16354)
- survey_edit_submit (main.py:16572)
- survey_list_page (main.py:15610)
- survey_submit (main.py:16170)

## survey_score_legend (4개 함수)

- master_survey_create (main.py:17068)
- master_survey_duplicate (main.py:17161)
- survey_edit_page (main.py:16354)
- survey_write_page (main.py:15723)

## survey_section (8개 함수)

- master_survey_duplicate (main.py:17161)
- master_survey_question_reorder (main.py:17865)
- master_survey_questions_page (main.py:17242)
- master_survey_section_delete (main.py:17943)
- master_survey_section_save (main.py:17911)
- survey_answer_key_page (main.py:16992)
- survey_edit_page (main.py:16354)
- survey_write_page (main.py:15723)

## survey_target_list (5개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19809)
- master_survey_responses_export (main.py:18518)
- master_survey_responses_page (main.py:17992)
- master_survey_target_list_clear (main.py:18488)
- master_survey_target_list_upload (main.py:18308)

## system_settings (48개 함수)

- _apply_hq_targets (main.py:73)
- _cl_branch_on_set (main.py:37111)
- _cl_setting_on (main.py:37090)
- _cl_setting_set (main.py:37097)
- _compute_purchase_order_candidates (main.py:24668)
- _cron_failure_notifications_enabled (main.py:42062)
- _cron_job_enabled (main.py:42202)
- _cron_source_custom (main.py:42230)
- _freshness_should_alert (main.py:38487)
- _ns_teams_enabled (main.py:20800)
- _pagedesc_fetch (main.py:4310)
- _process_product_master_csv_text (main.py:38765)
- _process_vendor_master_csv_text (main.py:39011)
- _sales_rolling_set_status (main.py:30484)
- _sc_branch_on_set (main.py:10968)
- _sc_setting_on (main.py:10879)
- _sc_setting_text (main.py:10896)
- _scan_probe_enabled (main.py:13730)
- _select_stocktake_items (main.py:29209)
- _stocktake_send_announce (main.py:29158)
- api_page_desc (main.py:10294)
- closing_notify_toggle_branch_all (main.py:37377)
- column_defaults_save (main.py:4215)
- cron_check_new_purchase (main.py:19950)
- cron_check_qr_raw_mismatch (main.py:19888)
- cron_closing_reminder (main.py:37529)
- cron_fallback_status (main.py:38568)
- cron_send_eod_alert (main.py:20370)
- cron_send_unsubmitted_reminder (main.py:19736)
- cron_stock_closing_reminder (main.py:11541)
- master_cron_manage_page (main.py:42306)
- master_cron_manage_source_url (main.py:42815)
- master_cron_manage_toggle (main.py:42780)
- master_notification_settings_page (main.py:20729)
- master_teams_webhook_page (main.py:20915)
- master_test_eod_alert (main.py:20178)
- master_toggle_eod_alert (main.py:20255)
- master_toggle_eod_alert_test (main.py:20283)
- master_toggle_purchase_new_teams (main.py:20702)
- master_toggle_qr_raw_mismatch_teams (main.py:20675)

## tbody (1개 함수)

- _stmt_detail_html (main.py:43523)

## td (2개 함수)

- _closing_cash_html (main.py:32642)
- notice_list_page (main.py:1032)

## teams_custom_channel (5개 함수)

- cron_send_scheduled_messages (main.py:19690)
- master_custom_channel_add (main.py:19561)
- master_custom_channel_broadcast (main.py:19597)
- master_custom_channel_delete (main.py:19581)
- master_custom_channel_page (main.py:19317)

## teams_draft_message (4개 함수)

- master_draft_delete (main.py:21877)
- master_draft_list (main.py:21835)
- master_draft_save (main.py:21849)
- master_teams_webhook_page (main.py:20915)

## teams_scheduled_message (11개 함수)

- cron_send_scheduled_messages (main.py:19690)
- master_branch_schedule_add (main.py:21747)
- master_branch_schedule_delete (main.py:21822)
- master_branch_schedule_edit (main.py:21797)
- master_branch_schedule_list (main.py:21772)
- master_branch_schedule_toggle (main.py:21785)
- master_custom_channel_page (main.py:19317)
- master_schedule_add (main.py:19627)
- master_schedule_delete (main.py:19676)
- master_schedule_toggle (main.py:19661)
- master_teams_webhook_page (main.py:20915)

## teams_send_log (3개 함수)

- master_webhook_send_log_page (main.py:18686)
- send_teams_notification (main.py:5974)
- send_teams_notification_to_url (main.py:5929)

## teams_webhook (3개 함수)

- master_teams_webhook_page (main.py:20915)
- master_teams_webhook_save (main.py:21567)
- send_teams_notification (main.py:5974)

## trusted_devices (11개 함수)

- _my_security_page (main.py:5809)
- _retire_same_named_active_devices (main.py:5580)
- active_device_count (auth/device.py:242)
- create_trusted_device (auth/device.py:189)
- device_counts_by_login (auth/device.py:252)
- get_device_by_token (auth/device.py:213)
- get_session (auth/login.py:362)
- list_devices (auth/device.py:273)
- my_security_revoke (main.py:5895)
- revoke_device (auth/device.py:282)
- touch_device (auth/device.py:230)

## urllib (23개 함수)

- _build_scan_url (main.py:12344)
- _closing_back_url (main.py:32068)
- _closing_branch_compare_html (main.py:33272)
- _origin_host (main.py:288)
- _sc_adjust_cell (main.py:6371)
- api_popose_po_export (main.py:10722)
- closing_cash_book_xlsx (main.py:34929)
- closing_changes_page (main.py:33827)
- closing_guide_file (main.py:35921)
- closing_image_delete (main.py:36343)
- closing_page (main.py:33341)
- master_daily_stocktake_export (main.py:10586)
- master_qr_generate_bulk (main.py:40763)
- master_survey_responses_export (main.py:18518)
- master_vendor_eval_export (main.py:15294)
- purchase_order_preview_export (main.py:40160)
- purchase_order_verify_export (main.py:40733)
- purchase_tracking_status_export (main.py:28124)
- safety_stock_compare_export (main.py:41451)
- safety_stock_compare_page (main.py:41108)
- safety_stock_tracking_export (main.py:25527)
- statement_check_export (main.py:44588)
- stock_closing_status_page (main.py:11605)

## vendor_evaluation_answer (8개 함수)

- eval_criteria_delete (main.py:22098)
- eval_criteria_option_delete (main.py:22161)
- master_vendor_eval_export (main.py:15294)
- master_vendor_eval_page (main.py:15044)
- vendor_eval_edit_page (main.py:14737)
- vendor_eval_edit_submit (main.py:14883)
- vendor_eval_history (main.py:14662)
- vendor_eval_submit (main.py:14591)

## vendor_evaluation_v2 (14개 함수)

- _vendor_eval_completed_target_count (main.py:417)
- master_vendor_eval_delete (main.py:15251)
- master_vendor_eval_delete_all (main.py:15269)
- master_vendor_eval_export (main.py:15294)
- master_vendor_eval_page (main.py:15044)
- master_vendor_eval_request_resubmit (main.py:15234)
- master_vendor_eval_summary (main.py:15358)
- vendor_eval_edit_page (main.py:14737)
- vendor_eval_edit_submit (main.py:14883)
- vendor_eval_history (main.py:14662)
- vendor_eval_page (main.py:14355)
- vendor_eval_reeval_next (main.py:14947)
- vendor_eval_reeval_start (main.py:14718)
- vendor_eval_submit (main.py:14591)

## vendor_master (8개 함수)

- _demo_purchase_rows (main.py:537)
- _process_vendor_master_csv_text (main.py:39011)
- _vendor_eval_target_vendor_count (main.py:410)
- init_db (main.py:2578)
- master_page (main.py:22818)
- vendor_master_add (main.py:15569)
- vendor_master_delete (main.py:15593)
- vendor_master_page (main.py:15473)
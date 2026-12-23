# 테이블별 사용 함수


## accounts (20개 함수)

- _create_device_auto_session (main.py:5594)
- _device_branch_choices (main.py:5485)
- _security_page_html (main.py:22587)
- add_branch (auth/login.py:170)
- authenticate (auth/login.py:282)
- auto_login (main.py:5907)
- delete_branch (auth/login.py:241)
- get_branches (auth/login.py:148)
- get_session (auth/login.py:362)
- init_auth_db (auth/login.py:53)
- master_notice_list (main.py:1322)
- master_security_issue_code (main.py:22751)
- master_stocktake_detail_page (main.py:29459)
- master_stocktake_page (main.py:29350)
- master_stocktake_result_page (main.py:29723)
- master_stocktake_result_resubmit (main.py:29908)
- master_stocktake_save (main.py:29675)
- master_view_as (main.py:22774)
- my_safety_stock_page (main.py:1244)
- update_branch_account (auth/login.py:197)

## adjustment_log (5개 함수)

- _apply_hq_targets (main.py:73)
- adjust_delete_all_logs (main.py:14144)
- adjust_delete_logs (main.py:14117)
- adjust_get (main.py:13829)
- adjust_post (main.py:14080)

## auto_login_tokens (2개 함수)

- create_auto_login_token (auth/login.py:435)
- get_auto_login_info (auth/login.py:451)

## calendar (3개 함수)

- _cash_book_collect (main.py:34625)
- closing_cash_book_page (main.py:34806)
- closing_cash_book_xlsx (main.py:34928)

## cand (1개 함수)

- _po_get_unregistered_products (main.py:26952)

## cash_daily_movements (2개 함수)

- _closing_cash_carry (main.py:32522)
- _payment_upsert_cash_movement (main.py:31801)

## class (10개 함수)

- _closing_cash_html (main.py:32641)
- _po_verify_render_section (main.py:40500)
- closing_cash_book_page (main.py:34806)
- master_notice_detail (main.py:1545)
- master_notice_list (main.py:1322)
- notice_list_page (main.py:1032)
- purchase_order_product_settings_page (main.py:25831)
- safety_stock_compare_page (main.py:41107)
- safety_stock_page (main.py:41554)
- safety_stock_tracking_page (main.py:25376)

## closing_cash (5개 함수)

- _cash_book_collect (main.py:34625)
- _closing_cash_carry (main.py:32522)
- _closing_cash_load (main.py:32501)
- closing_cash_save (main.py:34494)
- closing_page (main.py:33340)

## closing_cash_lines (5개 함수)

- _cash_book_collect (main.py:34625)
- _closing_cash_carry (main.py:32522)
- _closing_cash_load (main.py:32501)
- closing_cash_save (main.py:34494)
- closing_page (main.py:33340)

## closing_change_records (1개 함수)

- _capture_closing_change_record (main.py:33803)

## closing_guide_files (4개 함수)

- _closing_guide_bar (main.py:32893)
- closing_guide_file (main.py:35920)
- closing_guide_upload (main.py:35784)
- closing_guide_view (main.py:35838)

## closing_issues (1개 함수)

- closing_save (main.py:35027)

## closing_memos (2개 함수)

- _closing_get_memos (main.py:32467)
- _closing_save_memo (main.py:32474)

## closing_row_orders (2개 함수)

- _closing_row_order (main.py:32191)
- closing_row_order_save (main.py:34339)

## closing_saves (8개 함수)

- _cl_notify_targets (main.py:37127)
- _closing_get_save (main.py:32458)
- _closing_verify_current (main.py:36592)
- _security_page_html (main.py:22587)
- closing_changes_page (main.py:33826)
- closing_page (main.py:33340)
- closing_save (main.py:35027)
- cron_closing_changes_capture (main.py:37481)

## collections (2개 함수)

- _capture_safety_stock_snapshot (main.py:25112)
- _closing_verify_day_diff (main.py:36626)

## cron_failure_log (3개 함수)

- _cron_last_failure (main.py:42285)
- cron_failure_log_page (main.py:42113)
- report_cron_failure (main.py:42075)

## daily_stocktake_drafts (4개 함수)

- api_daily_stocktake_draft_get (main.py:10048)
- api_daily_stocktake_draft_post (main.py:10088)
- daily_stocktake_close (main.py:9864)
- daily_stocktake_save (main.py:9808)

## daily_stocktake_lines (6개 함수)

- _dst_missing_items (main.py:9757)
- _dst_write_counts (main.py:9654)
- daily_stocktake_delete (main.py:10253)
- daily_stocktake_page (main.py:7696)
- init_db (main.py:2577)
- master_daily_stocktake_export (main.py:10585)

## daily_stocktake_saves (10개 함수)

- _dst_get_or_create_save (main.py:9629)
- _dst_write_counts (main.py:9654)
- api_daily_stocktake_status (main.py:9996)
- daily_stocktake_close (main.py:9864)
- daily_stocktake_delete (main.py:10253)
- daily_stocktake_page (main.py:7696)
- daily_stocktake_reopen (main.py:9947)
- init_db (main.py:2577)
- master_daily_stocktake_export (main.py:10585)
- master_daily_stocktake_page (main.py:10401)

## data (18개 함수)

- _closing_branch_compare_html (main.py:33271)
- _closing_receipt_form_html (main.py:34109)
- _closing_verify_compare_html (main.py:33192)
- closing_changes_page (main.py:33826)
- closing_page (main.py:33340)
- closing_payments_page (main.py:36389)
- closing_verify_page (main.py:36701)
- closing_verify_preview (main.py:36756)
- daily_stocktake_page (main.py:7696)
- daily_stocktake_test (main.py:9408)
- master_daily_stocktake_page (main.py:10401)
- my_safety_stock_page (main.py:1244)
- purchase_order_preview_page (main.py:25567)
- purchase_order_settings_guide (main.py:26614)
- stock_closing_page (main.py:6400)
- stock_closing_status_page (main.py:11604)
- stock_closing_verify (main.py:6911)
- stock_closing_verify_sample (main.py:7132)

## datetime (96개 함수)

- _auto_safety_daily_stats (main.py:24624)
- _backfill_safety_stock_snapshots (main.py:25251)
- _capture_closing_change_record (main.py:33803)
- _capture_stock_reflect_record (main.py:37442)
- _capture_stock_snapshot_on_input (main.py:31506)
- _cash_book_collect (main.py:34625)
- _cleanup_orphan_inventory (main.py:28396)
- _cleanup_sales_retention (main.py:30442)
- _closing_cash_carry (main.py:32522)
- _closing_cash_html (main.py:32641)
- _compute_purchase_tracking_snapshot (main.py:37794)
- _compute_safety_recommendations (main.py:40850)
- _db_admin_collect_overview (main.py:23319)
- _demo_purchase_rows (main.py:537)
- _dst_validate_common (main.py:9778)
- _eod_alert_candidates (main.py:20047)
- _fallback_sweep_stale (main.py:28784)
- _fetch_and_process_purchase_records_csv (main.py:37998)
- _hours_ago (main.py:42296)
- _hq_today (main.py:68)
- _ingest_http_last_modified_iso (main.py:28549)
- _kst_now (main.py:40040)
- _kst_today (main.py:14347)
- _now (auth/device.py:25)
- _payment_backfill_snapshots (main.py:32014)
- _payment_cleanup_old_records (main.py:31135)
- _payment_freshness (main.py:31018)
- _payment_parse_kst_ts (main.py:31318)
- _payment_parse_s3_lm (main.py:31329)
- _payment_refresh_start_snapshot (main.py:31855)
- _receipt_ocr_backfill (main.py:35477)
- _safety_compare_load (main.py:40956)
- _safety_stock_dormant_sweep (main.py:24566)
- _sales_rolling_dates (main.py:30472)
- _sc_day_flows (main.py:6210)
- _sc_match_flows (main.py:6277)
- _scan_confirm_core (main.py:13323)
- _scan_get_core (main.py:13019)
- _scan_speed_hit (main.py:13512)
- _security_page_html (main.py:22587)

## device_auth_pending (4개 함수)

- consume_pending_login (auth/device.py:323)
- create_pending_login (auth/device.py:295)
- get_pending_login (auth/device.py:311)
- increment_pending_attempt (auth/device.py:330)

## device_registration_codes (2개 함수)

- create_registration_code (auth/device.py:133)
- verify_registration_code (auth/device.py:152)

## email (4개 함수)

- _ingest_http_last_modified_iso (main.py:28549)
- _payment_freshness (main.py:31018)
- _payment_parse_s3_lm (main.py:31329)
- send_email (main.py:42019)

## eod_alert_exclusion (4개 함수)

- _eod_alert_candidates (main.py:20047)
- purchase_order_eod_exception_list (main.py:27750)
- purchase_order_eod_exception_save (main.py:27764)
- purchase_order_product_settings_page (main.py:25831)

## eod_alert_log (2개 함수)

- _eod_alert_candidates (main.py:20047)
- cron_send_eod_alert (main.py:20369)

## eval_criteria (11개 함수)

- eval_criteria_add (main.py:22052)
- eval_criteria_delete (main.py:22097)
- eval_criteria_option_add (main.py:22134)
- eval_criteria_page (main.py:21892)
- eval_criteria_toggle (main.py:22120)
- eval_criteria_update_info (main.py:22076)
- master_vendor_eval_export (main.py:15293)
- master_vendor_eval_page (main.py:15043)
- vendor_eval_edit_page (main.py:14736)
- vendor_eval_history (main.py:14661)
- vendor_eval_page (main.py:14354)

## eval_criteria_option (8개 함수)

- eval_criteria_option_add (main.py:22134)
- eval_criteria_option_delete (main.py:22160)
- eval_criteria_option_edit (main.py:22186)
- eval_criteria_page (main.py:21892)
- vendor_eval_edit_page (main.py:14736)
- vendor_eval_edit_submit (main.py:14882)
- vendor_eval_page (main.py:14354)
- vendor_eval_submit (main.py:14590)

## external_ingest_receipts (6개 함수)

- _external_ingest_status (main.py:28687)
- _record_external_ingest_receipt (main.py:28625)
- cron_check_external_data_freshness (main.py:38504)
- cron_fallback_status (main.py:38567)
- dashboard (main.py:11730)
- master_cron_manage_page (main.py:42305)

## fallback_payloads (10개 함수)

- _fallback_discard (main.py:28769)
- _fallback_peek (main.py:28752)
- _fallback_peek_with_meta (main.py:28738)
- _fallback_put (main.py:28579)
- _fallback_sweep_stale (main.py:28784)
- _fallback_take_with_meta (main.py:28599)
- _payment_live_local_health (main.py:31083)
- cron_fallback_status (main.py:38567)
- init_db (main.py:2577)
- master_cron_manage_page (main.py:42305)

## fastapi (39개 함수)

- _dst_draft_scope (main.py:10028)
- _dst_parse_counts (main.py:9574)
- _dst_parse_locs (main.py:9602)
- _dst_validate_common (main.py:9778)
- _generate_app_icon (main.py:22335)
- api_daily_stocktake_draft_get (main.py:10048)
- api_daily_stocktake_draft_post (main.py:10088)
- api_daily_stocktake_status (main.py:9996)
- api_page_desc (main.py:10293)
- api_presence_heartbeat (main.py:10329)
- api_presence_list (main.py:10374)
- closing_guide_file (main.py:35920)
- closing_guide_official (main.py:35906)
- closing_image (main.py:35751)
- closing_notify_toggle (main.py:37329)
- closing_notify_toggle_branch (main.py:37354)
- closing_notify_toggle_branch_all (main.py:37376)
- closing_reminder_test (main.py:37411)
- daily_stocktake_close (main.py:9864)
- daily_stocktake_delete (main.py:10253)
- daily_stocktake_reopen (main.py:9947)
- daily_stocktake_save (main.py:9808)
- inquiry_photo (main.py:36251)
- pwa_manifest (main.py:22257)
- pwa_service_worker (main.py:22274)
- qr_download (main.py:12449)
- scan_probe (main.py:13744)
- stock_closing_notify_desc (main.py:11079)
- stock_closing_notify_toggle (main.py:11043)
- stock_closing_notify_toggle_branch (main.py:11110)
- stock_closing_notify_toggle_branch_all (main.py:11172)
- stock_closing_reminder_test (main.py:11502)
- stock_closing_request (main.py:11209)
- stock_closing_request_test (main.py:11464)
- stock_closing_save (main.py:7362)
- ui_fonts (main.py:22505)
- ui_mock_preview (main.py:22365)
- ui_preview (main.py:22407)
- ui_v2_css (main.py:22398)

## hq_bonus_log (2개 함수)

- _apply_hq_targets (main.py:73)
- init_db (main.py:2577)

## html (55개 함수)

- _cash_book_rows_html (main.py:34761)
- _cl_notify_panel (main.py:37261)
- _closing_box (main.py:33324)
- _closing_branch_compare_html (main.py:33271)
- _closing_cash_html (main.py:32641)
- _closing_compare_table_html (main.py:33076)
- _closing_guide_bar (main.py:32893)
- _closing_receipt_form_html (main.py:34109)
- _closing_stat_chip (main.py:32087)
- _closing_status_card (main.py:32077)
- _closing_verify_compare_html (main.py:33192)
- _closing_verify_example_html (main.py:36679)
- _device_profile_form_fields (main.py:5553)
- _device_verify_html (main.py:5746)
- _my_security_page (main.py:5808)
- _po_verify_export_form_html (main.py:40572)
- _po_verify_page_html (main.py:40534)
- _po_verify_render_section (main.py:40500)
- _purchase_record_status_badge (main.py:701)
- _security_page_html (main.py:22587)
- adjust_get (main.py:13829)
- closing_cash_book_page (main.py:34806)
- closing_changes_page (main.py:33826)
- closing_guide_view (main.py:35838)
- closing_page (main.py:33340)
- closing_payments_page (main.py:36389)
- closing_receipt_view (main.py:36286)
- closing_verify_page (main.py:36701)
- closing_verify_preview (main.py:36756)
- dashboard (main.py:11730)
- inquiry_page (main.py:35963)
- inventory_page (main.py:12051)
- master_cron_manage_page (main.py:42305)
- master_data_page (main.py:23901)
- master_inquiries_page (main.py:36140)
- master_login_history_page (main.py:18793)
- master_stocktake_result_page (main.py:29723)
- master_survey_responses_page (main.py:17991)
- master_vendor_eval_page (main.py:15043)
- master_webhook_send_log_page (main.py:18685)

## id (3개 함수)

- _stmt_detail_html (main.py:43522)
- master_db_admin_page (main.py:23663)
- purchase_tracking_status_page (main.py:27790)

## if (7개 함수)

- _capture_stock_reflect_record (main.py:37442)
- _ensure_closing_change_records (main.py:33794)
- cron_cleanup_old_data (main.py:820)
- ensure_rollup_tables (rollup_actuals.py:18)
- init_auth_db (auth/login.py:53)
- init_db (main.py:2577)
- init_device_auth_db (auth/device.py:54)

## in (3개 함수)

- _db_admin_build_metric_jobs (main.py:23241)
- _db_admin_collect_overview (main.py:23319)
- cron_cleanup_old_data (main.py:820)

## information_schema (1개 함수)

- _db_admin_collect_overview (main.py:23319)

## input (2개 함수)

- _closing_cash_html (main.py:32641)
- purchase_order_product_settings_page (main.py:25831)

## inquiries (5개 함수)

- inquiry_page (main.py:35963)
- inquiry_photo (main.py:36251)
- inquiry_submit (main.py:36046)
- master_inquiries_page (main.py:36140)
- master_inquiries_read (main.py:36225)

## inquiry_photos (3개 함수)

- inquiry_photo (main.py:36251)
- inquiry_submit (main.py:36046)
- master_inquiries_page (main.py:36140)

## inventory (23개 함수)

- _adjust_quantity_with_conn (main.py:12794)
- _capture_stock_snapshot_on_input (main.py:31506)
- _cleanup_orphan_inventory (main.py:28396)
- _daily_stocktake_items (main.py:7615)
- _dst_base_version (main.py:7593)
- _fetch_and_process_s3_csv (main.py:28799)
- _process_raw_upload (main.py:39323)
- _process_raw_upload_master (main.py:39144)
- _safety_stock_dormant_sweep (main.py:24566)
- _stock_closing_live_items (main.py:6071)
- _take_stock_snapshot (main.py:31550)
- api_qty (main.py:14159)
- cron_check_qr_raw_mismatch (main.py:19887)
- dashboard (main.py:11730)
- inventory_delete_selected (main.py:12217)
- inventory_page (main.py:12051)
- master_data_add (main.py:24072)
- master_data_upload (main.py:24120)
- master_stocktake_detail_page (main.py:29459)
- master_test_qr_raw_mismatch (main.py:20553)
- qr_init_upload (main.py:39839)
- qr_init_upload_ajax (main.py:39771)
- voice_aliases_page (main.py:10168)

## inventory_orphan_cleanup_log (2개 함수)

- _cleanup_orphan_inventory (main.py:28396)
- _log_row (main.py:28480)

## io (5개 함수)

- master_stocktake_result_export (main.py:29967)
- master_survey_target_list_upload (main.py:18307)
- purchase_order_product_master_upload (main.py:27585)
- safety_stock_compare_export (main.py:41450)
- safety_stock_upload (main.py:41917)

## items (22개 함수)

- _adjust_quantity_with_conn (main.py:12794)
- _demo_purchase_rows (main.py:537)
- _do_scan_and_log (main.py:13463)
- _fetch_and_process_s3_csv (main.py:28799)
- _process_raw_upload (main.py:39323)
- _process_raw_upload_master (main.py:39144)
- _scan_get_core (main.py:13019)
- adjust_get (main.py:13829)
- adjust_post (main.py:14080)
- generate_qr_image (main.py:12495)
- is_item_consumable (main.py:181)
- master_data_add (main.py:24072)
- master_data_delete_all (main.py:24207)
- master_data_delete_selected (main.py:24186)
- master_data_page (main.py:23901)
- master_data_upload (main.py:24120)
- master_page (main.py:22817)
- master_qr_generate_bulk (main.py:40762)
- qr_download (main.py:12449)
- qr_page (main.py:12518)
- scan_dup (main.py:13126)
- scan_post (main.py:13783)

## l (1개 함수)

- _sync_item_names_by_code (main.py:28345)

## login_history (2개 함수)

- create_session (auth/login.py:345)
- master_login_history_page (main.py:18793)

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

- master_notice_create (main.py:1521)
- master_notice_delete (main.py:1762)
- master_notice_detail (main.py:1545)
- master_notice_list (main.py:1322)
- master_notice_update (main.py:1737)
- notice_detail_page (main.py:1079)
- notice_list_page (main.py:1032)
- notice_popup_check (main.py:1153)

## notice_popup_dismiss (3개 함수)

- master_notice_delete (main.py:1762)
- notice_popup_check (main.py:1153)
- notice_popup_dismiss (main.py:1181)

## notice_read_log (6개 함수)

- master_notice_delete (main.py:1762)
- master_notice_detail (main.py:1545)
- master_notice_list (main.py:1322)
- notice_detail_page (main.py:1079)
- notice_list_page (main.py:1032)
- notice_mark_read (main.py:1132)

## notification_events (1개 함수)

- send_push_notification (main.py:973)

## on (1개 함수)

- init_db (main.py:2577)

## openpyxl (10개 함수)

- _build_po_verify_excel (main.py:40590)
- _build_purchase_order_excel (main.py:40070)
- _parse_sales_xlsx (main.py:30648)
- master_daily_stocktake_export (main.py:10585)
- master_stocktake_result_export (main.py:29967)
- master_survey_responses_export (main.py:18517)
- master_vendor_eval_export (main.py:15293)
- purchase_tracking_status_export (main.py:28123)
- safety_stock_compare_export (main.py:41450)
- statement_check_export (main.py:44587)

## order_cycle_vendor_rule (4개 함수)

- _compute_purchase_order_candidates (main.py:24667)
- purchase_order_product_settings_page (main.py:25831)
- purchase_order_vendor_rule_delete (main.py:27569)
- purchase_order_vendor_rule_save (main.py:27520)

## order_policy (1개 함수)

- _parse_order_cycle (main.py:27113)

## page_presence (2개 함수)

- api_presence_heartbeat (main.py:10329)
- api_presence_list (main.py:10374)

## payment_day_snapshots (9개 함수)

- _closing_load_all (main.py:32120)
- _payment_available_branch_names (main.py:32007)
- _payment_available_dates (main.py:32000)
- _payment_insert_snapshot (main.py:31815)
- _payment_refresh_start_snapshot (main.py:31855)
- _payment_rows_for_date (main.py:31961)
- _payment_snapshot_row (main.py:31832)
- _security_page_html (main.py:22587)
- cron_backfill_payment_snapshots (main.py:918)

## payment_records (23개 함수)

- _cash_book_collect (main.py:34625)
- _cl_notify_panel (main.py:37261)
- _cl_notify_targets (main.py:37127)
- _closing_cash_carry (main.py:32522)
- _closing_guess_guardians (main.py:32405)
- _closing_load_all (main.py:32120)
- _closing_mslot_groups (main.py:33170)
- _closing_payment_fingerprint (main.py:32228)
- _closing_resolve_branch (main.py:32100)
- _closing_verify_current (main.py:36592)
- _payment_available_branch_names (main.py:32007)
- _payment_available_dates (main.py:32000)
- _payment_backfill_snapshots (main.py:32014)
- _payment_capture_start_snapshot (main.py:31907)
- _payment_cleanup_old_records (main.py:31135)
- _payment_create_final_snapshots (main.py:31922)
- _payment_live_rows (main.py:31773)
- _payment_rows_for_date (main.py:31961)
- _save_payment_rows (main.py:30933)
- closing_changes_page (main.py:33826)
- closing_page (main.py:33340)
- cron_backfill_payment_snapshots (main.py:918)
- master_cron_manage_page (main.py:42305)

## payment_slot_state (1개 함수)

- _save_payment_rows (main.py:30933)

## payment_sync_log (9개 함수)

- _payment_cleanup_old_records (main.py:31135)
- _payment_live_local_health (main.py:31083)
- _payment_log_insert (main.py:31063)
- _payment_prev_success (main.py:30999)
- closing_page (main.py:33340)
- closing_verify_page (main.py:36701)
- cron_check_external_data_freshness (main.py:38504)
- cron_fallback_status (main.py:38567)
- master_cron_manage_page (main.py:42305)

## permission_template (2개 함수)

- get_permission_templates (auth/login.py:492)
- save_permission_template (auth/login.py:513)

## permission_template_item (2개 함수)

- get_template_items (auth/login.py:502)
- save_permission_template (auth/login.py:513)

## pg_stat_user_tables (1개 함수)

- _db_admin_collect_overview (main.py:23319)

## pil (4개 함수)

- _compress_image_for_teams_upload (main.py:21601)
- _generate_app_icon (main.py:22335)
- closing_upload (main.py:35668)
- generate_qr_bytes (main.py:12356)

## product_lead_time (1개 함수)

- _process_lead_time_upload (main.py:37901)

## product_master (32개 함수)

- _cleanup_orphan_inventory (main.py:28396)
- _compute_purchase_order_candidates (main.py:24667)
- _compute_purchase_tracking_snapshot (main.py:37794)
- _compute_safety_recommendations (main.py:40850)
- _daily_stocktake_pm_map (main.py:7540)
- _demo_purchase_rows (main.py:537)
- _eod_alert_candidates (main.py:20047)
- _fetch_and_process_purchase_records_csv (main.py:37998)
- _item_cost_map (rollup_actuals.py:109)
- _po_get_unregistered_products (main.py:26952)
- _po_load_product_info (main.py:40051)
- _po_resolve_item_code (main.py:27685)
- _po_verify_build_context (main.py:40383)
- _process_product_master_csv_text (main.py:38764)
- _process_purchase_records_upload (main.py:37695)
- _set_manual_safety_override (main.py:27129)
- _set_min_safety_qty (main.py:27086)
- _set_order_cycle (main.py:27152)
- _stmt_products (main.py:43248)
- _suum_safety_rows (main.py:1209)
- init_db (main.py:2577)
- is_item_consumable (main.py:181)
- purchase_order_product_master_bulk_apply (main.py:27411)
- purchase_order_product_master_bulk_save (main.py:27315)
- purchase_order_product_master_hide (main.py:27473)
- purchase_order_product_master_register_new (main.py:27019)
- purchase_order_product_master_save (main.py:27213)
- purchase_order_product_master_unhide_item (main.py:27496)
- purchase_order_product_master_upload (main.py:27585)
- purchase_order_product_settings_page (main.py:25831)
- purchase_order_settings_guide (main.py:26614)
- purchase_tracking_page (main.py:24219)

## product_voice_alias (2개 함수)

- _voice_alias_map (main.py:9741)
- voice_aliases_save (main.py:10213)

## psycopg2 (1개 함수)

- _capture_safety_stock_snapshot (main.py:25112)

## pull_requests (4개 함수)

- _create_pull_request (main.py:38284)
- cron_pull_request_complete (main.py:38368)
- cron_pull_request_pending (main.py:38337)
- master_pull_request_status (main.py:42725)

## purchase_approvals (2개 함수)

- cron_upload_purchase_approvals (main.py:38395)
- master_purchase_approvals_data (main.py:42750)

## purchase_order_monthly_exception (5개 함수)

- _compute_purchase_order_candidates (main.py:24667)
- purchase_order_monthly_exception_list (main.py:27696)
- purchase_order_monthly_exception_save (main.py:27716)
- purchase_order_product_settings_page (main.py:25831)
- purchase_order_settings_guide (main.py:26614)

## purchase_records (17개 함수)

- _compute_purchase_order_candidates (main.py:24667)
- _compute_purchase_tracking_snapshot (main.py:37794)
- _daily_stocktake_pm_map (main.py:7540)
- _eod_alert_candidates (main.py:20047)
- _fetch_and_process_purchase_records_csv (main.py:37998)
- _po_get_unregistered_products (main.py:26952)
- _process_purchase_records_upload (main.py:37695)
- _safety_stock_dormant_sweep (main.py:24566)
- _stmt_fetch_orders (main.py:43337)
- fetch_new_purchase_records_since (main.py:676)
- fetch_purchase_records (main.py:621)
- init_db (main.py:2577)
- master_cron_manage_page (main.py:42305)
- purchase_tracking_page (main.py:24219)
- purchase_tracking_status_export (main.py:28123)
- purchase_tracking_status_page (main.py:27790)
- recompute_month (rollup_actuals.py:134)

## purchase_tracking_snapshot (4개 함수)

- _compute_purchase_tracking_snapshot (main.py:37794)
- purchase_tracking_history_page (main.py:28236)
- purchase_tracking_status_export (main.py:28123)
- purchase_tracking_status_page (main.py:27790)

## push_notification_settings (4개 함수)

- push_get_settings (main.py:2371)
- push_subscribe (main.py:2316)
- push_update_settings (main.py:2393)
- send_push_notification (main.py:973)

## push_subscriptions (4개 함수)

- push_get_settings (main.py:2371)
- push_subscribe (main.py:2316)
- push_update_settings (main.py:2393)
- send_push_notification (main.py:973)

## pypdf (1개 함수)

- _stmt_parse_pdf (main.py:43170)

## pywebpush (1개 함수)

- send_push_notification (main.py:973)

## qna_answer (7개 함수)

- master_qna_answer (main.py:2288)
- master_qna_delete (main.py:2275)
- master_qna_detail (main.py:2188)
- qna_delete (main.py:2124)
- qna_detail_page (main.py:1941)
- qna_edit_form (main.py:2020)
- qna_edit_submit (main.py:2091)

## qna_post (10개 함수)

- master_qna_answer (main.py:2288)
- master_qna_delete (main.py:2275)
- master_qna_detail (main.py:2188)
- master_qna_list (main.py:2149)
- qna_delete (main.py:2124)
- qna_detail_page (main.py:1941)
- qna_edit_form (main.py:2020)
- qna_edit_submit (main.py:2091)
- qna_list_page (main.py:1780)
- qna_write_submit (main.py:1887)

## qr_init_log (2개 함수)

- qr_init_upload (main.py:39839)
- qr_init_upload_ajax (main.py:39771)

## raw_inventory (23개 함수)

- _capture_stock_snapshot_on_input (main.py:31506)
- _cleanup_orphan_inventory (main.py:28396)
- _eod_alert_candidates (main.py:20047)
- _fetch_and_process_s3_csv (main.py:28799)
- _po_get_unregistered_products (main.py:26952)
- _process_raw_upload (main.py:39323)
- _process_raw_upload_master (main.py:39144)
- _raw_inventory_map_asof (main.py:25209)
- _select_stocktake_items (main.py:29208)
- _suum_safety_rows (main.py:1209)
- _sync_item_names_by_code (main.py:28345)
- _take_stock_snapshot (main.py:31550)
- dashboard (main.py:11730)
- fetch_raw_inventory (main.py:6045)
- master_data_add (main.py:24072)
- master_data_upload (main.py:24120)
- master_page (main.py:22817)
- master_stocktake_detail_page (main.py:29459)
- purchase_tracking_status_export (main.py:28123)
- purchase_tracking_status_page (main.py:27790)
- raw_branch_page (main.py:39523)
- raw_upload_clear (main.py:39499)
- raw_upload_page (main.py:25704)

## raw_inventory_history (3개 함수)

- _fetch_and_process_s3_csv (main.py:28799)
- _raw_inventory_map_asof (main.py:25209)
- stock_closing_verify (main.py:6911)

## raw_inventory_sync_state (3개 함수)

- _fetch_and_process_s3_csv (main.py:28799)
- dashboard (main.py:11730)
- init_db (main.py:2577)

## receipt_entries (4개 함수)

- _closing_load_all (main.py:32120)
- _closing_save_receipt_groups (main.py:32945)
- closing_receipt_page (main.py:34152)
- closing_receipt_save (main.py:34200)

## receipt_entry_lines (4개 함수)

- _closing_load_all (main.py:32120)
- _closing_save_receipt_groups (main.py:32945)
- closing_receipt_page (main.py:34152)
- closing_receipt_save (main.py:34200)

## receipt_images (8개 함수)

- _receipt_ocr_backfill (main.py:35477)
- closing_image (main.py:35751)
- closing_image_delete (main.py:36342)
- closing_page (main.py:33340)
- closing_receipt_view (main.py:36286)
- closing_upload (main.py:35668)
- init_db (main.py:2577)
- receipt_ocr_image (main.py:35580)

## receipt_ocr_corrections (1개 함수)

- _closing_save_receipt_groups (main.py:32945)

## receipt_ocr_jobs (7개 함수)

- _receipt_ocr_backfill (main.py:35477)
- _receipt_ocr_enqueue (main.py:35466)
- closing_page (main.py:33340)
- closing_upload (main.py:35668)
- receipt_ocr_claim (main.py:35526)
- receipt_ocr_image (main.py:35580)
- receipt_ocr_result (main.py:35605)

## receipt_ocr_parser (1개 함수)

- _receipt_ocr_clean_payload (main.py:35496)

## receipt_ocr_results (2개 함수)

- _closing_receipt_ocr_prefill (main.py:33023)
- receipt_ocr_result (main.py:35605)

## rollup_actuals (3개 함수)

- _rollup_dirty_quietly (main.py:37581)
- _save_sales_rows (main.py:30271)
- cron_rollup_monthly_actuals (main.py:37642)

## rollup_dirty_month (2개 함수)

- mark_rollup_dirty (rollup_actuals.py:79)
- rollup_months (rollup_actuals.py:215)

## safety_stock (13개 함수)

- _compute_purchase_order_candidates (main.py:24667)
- _compute_safety_recommendations (main.py:40850)
- _eod_alert_candidates (main.py:20047)
- _po_get_unregistered_products (main.py:26952)
- _po_verify_build_context (main.py:40383)
- _safety_stock_dormant_sweep (main.py:24566)
- _suum_safety_rows (main.py:1209)
- safety_stock_compare_apply (main.py:41303)
- safety_stock_delete (main.py:41980)
- safety_stock_delete_all (main.py:42001)
- safety_stock_page (main.py:41554)
- safety_stock_save (main.py:41880)
- safety_stock_upload (main.py:41917)

## safety_stock_change_log (1개 함수)

- safety_stock_compare_apply (main.py:41303)

## safety_stock_daily_snapshot (5개 함수)

- _capture_safety_stock_snapshot (main.py:25112)
- _safety_tracking_fetch (main.py:25282)
- _safety_tracking_summary (main.py:25357)
- init_db (main.py:2577)
- safety_stock_tracking_page (main.py:25376)

## safety_stock_dormant (1개 함수)

- _safety_stock_dormant_sweep (main.py:24566)

## sales_excluded_summary (4개 함수)

- _cleanup_sales_retention (main.py:30442)
- _known_excluded_names (main.py:30238)
- _save_sales_excluded (main.py:30248)
- _sync_sales_records (main.py:30342)

## sales_item_alias (2개 함수)

- _sales_alias_map (main.py:30182)
- init_db (main.py:2577)

## sales_records (12개 함수)

- _auto_safety_daily_stats (main.py:24624)
- _cleanup_sales_retention (main.py:30442)
- _compute_safety_recommendations (main.py:40850)
- _eod_alert_candidates (main.py:20047)
- _safety_compare_load (main.py:40956)
- _safety_stock_dormant_sweep (main.py:24566)
- _save_sales_rows (main.py:30271)
- _sc_day_flows (main.py:6210)
- _suum_safety_rows (main.py:1209)
- _sync_sales_records (main.py:30342)
- master_cron_manage_page (main.py:42305)
- recompute_month (rollup_actuals.py:134)

## scan_log (14개 함수)

- _do_scan_and_log (main.py:13463)
- _sc_day_flows (main.py:6210)
- _scan_confirm_core (main.py:13323)
- _scan_get_core (main.py:13019)
- _scan_speed_hit (main.py:13512)
- _stock_closing_live_items (main.py:6071)
- _today_scan_out_map (main.py:51)
- dashboard (main.py:11730)
- master_sc_estimate_test (main.py:7198)
- scan_done (main.py:13535)
- scan_log_delete (main.py:22207)
- scan_log_delete_all (main.py:22235)
- scan_log_page (main.py:14181)
- scan_post (main.py:13783)

## scan_pending_confirm (4개 함수)

- _scan_confirm_core (main.py:13323)
- _scan_get_core (main.py:13019)
- init_db (main.py:2577)
- scan_dup (main.py:13126)

## scan_probe_log (1개 함수)

- scan_probe (main.py:13744)

## scan_view_log (2개 함수)

- _scan_log_view (main.py:12898)
- scan_done (main.py:13535)

## sessions (9개 함수)

- _view_as_readonly_guard (main.py:237)
- create_session (auth/login.py:345)
- delete_session (auth/login.py:428)
- get_session (auth/login.py:362)
- init_auth_db (auth/login.py:53)
- master_view_as (main.py:22774)
- master_view_as_exit (main.py:22799)
- my_security_enroll (main.py:5865)
- revoke_device (auth/device.py:282)

## set (34개 함수)

- _apply_hq_targets (main.py:73)
- _capture_safety_stock_snapshot (main.py:25112)
- _compute_purchase_tracking_snapshot (main.py:37794)
- _dst_write_counts (main.py:9654)
- _fetch_and_process_purchase_records_csv (main.py:37998)
- _fetch_and_process_s3_csv (main.py:28799)
- _freshness_should_alert (main.py:38486)
- _payment_upsert_cash_movement (main.py:31801)
- _process_lead_time_upload (main.py:37901)
- _process_product_master_csv_text (main.py:38764)
- _process_purchase_records_upload (main.py:37695)
- _process_raw_upload (main.py:39323)
- _process_raw_upload_master (main.py:39144)
- _process_vendor_master_csv_text (main.py:39010)
- _sales_rolling_set_status (main.py:30483)
- api_daily_stocktake_draft_post (main.py:10088)
- api_presence_heartbeat (main.py:10329)
- closing_cash_save (main.py:34494)
- cron_upload_purchase_approvals (main.py:38395)
- mark_rollup_dirty (rollup_actuals.py:79)
- master_data_add (main.py:24072)
- master_data_upload (main.py:24120)
- master_survey_target_list_upload (main.py:18307)
- notice_popup_dismiss (main.py:1181)
- purchase_order_product_master_save (main.py:27213)
- purchase_order_product_master_upload (main.py:27585)
- qr_init_upload (main.py:39839)
- qr_init_upload_ajax (main.py:39771)
- receipt_ocr_result (main.py:35605)
- safety_stock_compare_apply (main.py:41303)
- safety_stock_save (main.py:41880)
- safety_stock_upload (main.py:41917)
- statement_check_alias_save (main.py:44738)
- upsert_suffix (db.py:81)

## sqlite_master (1개 함수)

- init_db (main.py:2577)

## starlette (1개 함수)

- _ui_v2_html_inject (main.py:338)

## statement_item_map (8개 함수)

- _stmt_alias_rows (main.py:43275)
- _stmt_import_file (main.py:44348)
- statement_check_alias_delete (main.py:44768)
- statement_check_alias_save (main.py:44738)
- statement_check_alias_update (main.py:44304)
- statement_check_aliases_page (main.py:44161)
- statement_check_export (main.py:44587)
- statement_check_save (main.py:44639)

## statement_rows (7개 함수)

- _stmt_compare (main.py:43394)
- _stmt_import_file (main.py:44348)
- statement_check_delete (main.py:44786)
- statement_check_export (main.py:44587)
- statement_check_month_page (main.py:43996)
- statement_check_page (main.py:43975)
- statement_check_save (main.py:44639)

## statement_uploads (8개 함수)

- _stmt_compare (main.py:43394)
- _stmt_detail_html (main.py:43522)
- _stmt_import_file (main.py:44348)
- statement_check_delete (main.py:44786)
- statement_check_export (main.py:44587)
- statement_check_month_page (main.py:43996)
- statement_check_page (main.py:43975)
- statement_check_save (main.py:44639)

## stock_closing_lines (6개 함수)

- _capture_stock_reflect_record (main.py:37442)
- init_db (main.py:2577)
- master_sc_estimate_test (main.py:7198)
- stock_closing_page (main.py:6400)
- stock_closing_save (main.py:7362)
- stock_closing_verify (main.py:6911)

## stock_closing_saves (11개 함수)

- _sc_mismatch_branches (main.py:11321)
- _sc_missing_branches (main.py:11281)
- _take_stock_snapshot (main.py:31550)
- cron_closing_changes_capture (main.py:37481)
- init_db (main.py:2577)
- master_sc_estimate_test (main.py:7198)
- stock_closing_page (main.py:6400)
- stock_closing_request (main.py:11209)
- stock_closing_save (main.py:7362)
- stock_closing_status_page (main.py:11604)
- stock_closing_verify (main.py:6911)

## stock_daily_snapshot (4개 함수)

- _capture_stock_snapshot_on_input (main.py:31506)
- _stock_closing_live_items (main.py:6071)
- _take_stock_snapshot (main.py:31550)
- stock_closing_save (main.py:7362)

## stock_reflect_records (1개 함수)

- _capture_stock_reflect_record (main.py:37442)

## stocktake_excluded_items (1개 함수)

- _select_stocktake_items (main.py:29208)

## stocktake_record (8개 함수)

- master_stocktake_detail_page (main.py:29459)
- master_stocktake_page (main.py:29350)
- master_stocktake_result_delete (main.py:29946)
- master_stocktake_result_export (main.py:29967)
- master_stocktake_result_page (main.py:29723)
- master_stocktake_result_resubmit (main.py:29908)
- master_stocktake_result_update (main.py:29880)
- master_stocktake_save (main.py:29675)

## stocktake_selection (4개 함수)

- _select_stocktake_items (main.py:29208)
- master_stocktake_detail_page (main.py:29459)
- master_stocktake_page (main.py:29350)
- master_stocktake_result_page (main.py:29723)

## style (15개 함수)

- _my_security_page (main.py:5808)
- _security_page_html (main.py:22587)
- _stmt_detail_html (main.py:43522)
- _stmt_list_html (main.py:43861)
- daily_stocktake_guide (main.py:9326)
- daily_stocktake_page (main.py:7696)
- master_cron_manage_page (main.py:42305)
- master_custom_channel_page (main.py:19316)
- master_qna_list (main.py:2149)
- master_stocktake_result_page (main.py:29723)
- purchase_order_new_product_guide (main.py:26504)
- purchase_order_product_settings_page (main.py:25831)
- qna_list_page (main.py:1780)
- statement_check_aliases_page (main.py:44161)
- statement_check_month_page (main.py:43996)

## survey (17개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19808)
- master_survey_answer_key_link (main.py:16940)
- master_survey_create (main.py:17067)
- master_survey_delete (main.py:17149)
- master_survey_duplicate (main.py:17160)
- master_survey_list_page (main.py:16629)
- master_survey_qr (main.py:16963)
- master_survey_questions_page (main.py:17241)
- master_survey_responses_export (main.py:18517)
- master_survey_responses_page (main.py:17991)
- master_survey_toggle (main.py:17104)
- master_survey_update_info (main.py:17117)
- survey_answer_key_page (main.py:16991)
- survey_edit_page (main.py:16353)
- survey_list_page (main.py:15609)
- survey_submit (main.py:16169)
- survey_write_page (main.py:15722)

## survey_answer (7개 함수)

- master_survey_question_delete (main.py:17969)
- master_survey_questions_page (main.py:17241)
- master_survey_responses_export (main.py:18517)
- master_survey_responses_page (main.py:17991)
- survey_edit_page (main.py:16353)
- survey_edit_submit (main.py:16571)
- survey_submit (main.py:16169)

## survey_question (14개 함수)

- master_survey_duplicate (main.py:17160)
- master_survey_list_page (main.py:16629)
- master_survey_question_delete (main.py:17969)
- master_survey_question_reorder (main.py:17864)
- master_survey_question_save (main.py:17788)
- master_survey_question_toggle (main.py:17955)
- master_survey_questions_page (main.py:17241)
- master_survey_responses_export (main.py:18517)
- master_survey_responses_page (main.py:17991)
- survey_answer_key_page (main.py:16991)
- survey_edit_page (main.py:16353)
- survey_edit_submit (main.py:16571)
- survey_submit (main.py:16169)
- survey_write_page (main.py:15722)

## survey_question_option (9개 함수)

- master_survey_duplicate (main.py:17160)
- master_survey_question_save (main.py:17788)
- master_survey_questions_page (main.py:17241)
- master_survey_responses_export (main.py:18517)
- master_survey_responses_page (main.py:17991)
- survey_answer_key_page (main.py:16991)
- survey_edit_page (main.py:16353)
- survey_submit (main.py:16169)
- survey_write_page (main.py:15722)

## survey_response (10개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19808)
- master_survey_list_page (main.py:16629)
- master_survey_responses_delete (main.py:18498)
- master_survey_responses_export (main.py:18517)
- master_survey_responses_page (main.py:17991)
- master_survey_responses_request_resubmit (main.py:18287)
- survey_edit_page (main.py:16353)
- survey_edit_submit (main.py:16571)
- survey_list_page (main.py:15609)
- survey_submit (main.py:16169)

## survey_score_legend (4개 함수)

- master_survey_create (main.py:17067)
- master_survey_duplicate (main.py:17160)
- survey_edit_page (main.py:16353)
- survey_write_page (main.py:15722)

## survey_section (8개 함수)

- master_survey_duplicate (main.py:17160)
- master_survey_question_reorder (main.py:17864)
- master_survey_questions_page (main.py:17241)
- master_survey_section_delete (main.py:17942)
- master_survey_section_save (main.py:17910)
- survey_answer_key_page (main.py:16991)
- survey_edit_page (main.py:16353)
- survey_write_page (main.py:15722)

## survey_target_list (5개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19808)
- master_survey_responses_export (main.py:18517)
- master_survey_responses_page (main.py:17991)
- master_survey_target_list_clear (main.py:18487)
- master_survey_target_list_upload (main.py:18307)

## system_settings (48개 함수)

- _apply_hq_targets (main.py:73)
- _cl_branch_on_set (main.py:37110)
- _cl_setting_on (main.py:37089)
- _cl_setting_set (main.py:37096)
- _compute_purchase_order_candidates (main.py:24667)
- _cron_failure_notifications_enabled (main.py:42061)
- _cron_job_enabled (main.py:42201)
- _cron_source_custom (main.py:42229)
- _freshness_should_alert (main.py:38486)
- _ns_teams_enabled (main.py:20799)
- _pagedesc_fetch (main.py:4309)
- _process_product_master_csv_text (main.py:38764)
- _process_vendor_master_csv_text (main.py:39010)
- _sales_rolling_set_status (main.py:30483)
- _sc_branch_on_set (main.py:10967)
- _sc_setting_on (main.py:10878)
- _sc_setting_text (main.py:10895)
- _scan_probe_enabled (main.py:13729)
- _select_stocktake_items (main.py:29208)
- _stocktake_send_announce (main.py:29157)
- api_page_desc (main.py:10293)
- closing_notify_toggle_branch_all (main.py:37376)
- column_defaults_save (main.py:4214)
- cron_check_new_purchase (main.py:19949)
- cron_check_qr_raw_mismatch (main.py:19887)
- cron_closing_reminder (main.py:37528)
- cron_fallback_status (main.py:38567)
- cron_send_eod_alert (main.py:20369)
- cron_send_unsubmitted_reminder (main.py:19735)
- cron_stock_closing_reminder (main.py:11540)
- master_cron_manage_page (main.py:42305)
- master_cron_manage_source_url (main.py:42814)
- master_cron_manage_toggle (main.py:42779)
- master_notification_settings_page (main.py:20728)
- master_teams_webhook_page (main.py:20914)
- master_test_eod_alert (main.py:20177)
- master_toggle_eod_alert (main.py:20254)
- master_toggle_eod_alert_test (main.py:20282)
- master_toggle_purchase_new_teams (main.py:20701)
- master_toggle_qr_raw_mismatch_teams (main.py:20674)

## tbody (1개 함수)

- _stmt_detail_html (main.py:43522)

## td (2개 함수)

- _closing_cash_html (main.py:32641)
- notice_list_page (main.py:1032)

## teams_custom_channel (5개 함수)

- cron_send_scheduled_messages (main.py:19689)
- master_custom_channel_add (main.py:19560)
- master_custom_channel_broadcast (main.py:19596)
- master_custom_channel_delete (main.py:19580)
- master_custom_channel_page (main.py:19316)

## teams_draft_message (4개 함수)

- master_draft_delete (main.py:21876)
- master_draft_list (main.py:21834)
- master_draft_save (main.py:21848)
- master_teams_webhook_page (main.py:20914)

## teams_scheduled_message (11개 함수)

- cron_send_scheduled_messages (main.py:19689)
- master_branch_schedule_add (main.py:21746)
- master_branch_schedule_delete (main.py:21821)
- master_branch_schedule_edit (main.py:21796)
- master_branch_schedule_list (main.py:21771)
- master_branch_schedule_toggle (main.py:21784)
- master_custom_channel_page (main.py:19316)
- master_schedule_add (main.py:19626)
- master_schedule_delete (main.py:19675)
- master_schedule_toggle (main.py:19660)
- master_teams_webhook_page (main.py:20914)

## teams_send_log (3개 함수)

- master_webhook_send_log_page (main.py:18685)
- send_teams_notification (main.py:5973)
- send_teams_notification_to_url (main.py:5928)

## teams_webhook (3개 함수)

- master_teams_webhook_page (main.py:20914)
- master_teams_webhook_save (main.py:21566)
- send_teams_notification (main.py:5973)

## trusted_devices (11개 함수)

- _my_security_page (main.py:5808)
- _retire_same_named_active_devices (main.py:5579)
- active_device_count (auth/device.py:242)
- create_trusted_device (auth/device.py:189)
- device_counts_by_login (auth/device.py:252)
- get_device_by_token (auth/device.py:213)
- get_session (auth/login.py:362)
- list_devices (auth/device.py:273)
- my_security_revoke (main.py:5894)
- revoke_device (auth/device.py:282)
- touch_device (auth/device.py:230)

## urllib (23개 함수)

- _build_scan_url (main.py:12343)
- _closing_back_url (main.py:32067)
- _closing_branch_compare_html (main.py:33271)
- _origin_host (main.py:288)
- _sc_adjust_cell (main.py:6370)
- api_popose_po_export (main.py:10721)
- closing_cash_book_xlsx (main.py:34928)
- closing_changes_page (main.py:33826)
- closing_guide_file (main.py:35920)
- closing_image_delete (main.py:36342)
- closing_page (main.py:33340)
- master_daily_stocktake_export (main.py:10585)
- master_qr_generate_bulk (main.py:40762)
- master_survey_responses_export (main.py:18517)
- master_vendor_eval_export (main.py:15293)
- purchase_order_preview_export (main.py:40159)
- purchase_order_verify_export (main.py:40732)
- purchase_tracking_status_export (main.py:28123)
- safety_stock_compare_export (main.py:41450)
- safety_stock_compare_page (main.py:41107)
- safety_stock_tracking_export (main.py:25526)
- statement_check_export (main.py:44587)
- stock_closing_status_page (main.py:11604)

## vendor_evaluation_answer (8개 함수)

- eval_criteria_delete (main.py:22097)
- eval_criteria_option_delete (main.py:22160)
- master_vendor_eval_export (main.py:15293)
- master_vendor_eval_page (main.py:15043)
- vendor_eval_edit_page (main.py:14736)
- vendor_eval_edit_submit (main.py:14882)
- vendor_eval_history (main.py:14661)
- vendor_eval_submit (main.py:14590)

## vendor_evaluation_v2 (14개 함수)

- _vendor_eval_completed_target_count (main.py:417)
- master_vendor_eval_delete (main.py:15250)
- master_vendor_eval_delete_all (main.py:15268)
- master_vendor_eval_export (main.py:15293)
- master_vendor_eval_page (main.py:15043)
- master_vendor_eval_request_resubmit (main.py:15233)
- master_vendor_eval_summary (main.py:15357)
- vendor_eval_edit_page (main.py:14736)
- vendor_eval_edit_submit (main.py:14882)
- vendor_eval_history (main.py:14661)
- vendor_eval_page (main.py:14354)
- vendor_eval_reeval_next (main.py:14946)
- vendor_eval_reeval_start (main.py:14717)
- vendor_eval_submit (main.py:14590)

## vendor_master (8개 함수)

- _demo_purchase_rows (main.py:537)
- _process_vendor_master_csv_text (main.py:39010)
- _vendor_eval_target_vendor_count (main.py:410)
- init_db (main.py:2577)
- master_page (main.py:22817)
- vendor_master_add (main.py:15568)
- vendor_master_delete (main.py:15592)
- vendor_master_page (main.py:15472)
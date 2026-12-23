# 테이블별 사용 함수


## accounts (20개 함수)

- _create_device_auto_session (main.py:5614)
- _device_branch_choices (main.py:5505)
- _safety_stock_page_response (main.py:1244)
- _security_page_html (main.py:22607)
- add_branch (auth/login.py:170)
- authenticate (auth/login.py:282)
- auto_login (main.py:5927)
- delete_branch (auth/login.py:241)
- get_branches (auth/login.py:148)
- get_session (auth/login.py:362)
- init_auth_db (auth/login.py:53)
- master_notice_list (main.py:1341)
- master_security_issue_code (main.py:22771)
- master_stocktake_detail_page (main.py:29479)
- master_stocktake_page (main.py:29370)
- master_stocktake_result_page (main.py:29743)
- master_stocktake_result_resubmit (main.py:29928)
- master_stocktake_save (main.py:29695)
- master_view_as (main.py:22794)
- update_branch_account (auth/login.py:197)

## adjustment_log (5개 함수)

- _apply_hq_targets (main.py:73)
- adjust_delete_all_logs (main.py:14164)
- adjust_delete_logs (main.py:14137)
- adjust_get (main.py:13849)
- adjust_post (main.py:14100)

## auto_login_tokens (2개 함수)

- create_auto_login_token (auth/login.py:435)
- get_auto_login_info (auth/login.py:451)

## calendar (3개 함수)

- _cash_book_collect (main.py:34645)
- closing_cash_book_page (main.py:34826)
- closing_cash_book_xlsx (main.py:34948)

## cand (1개 함수)

- _po_get_unregistered_products (main.py:26972)

## cash_daily_movements (2개 함수)

- _closing_cash_carry (main.py:32542)
- _payment_upsert_cash_movement (main.py:31821)

## class (10개 함수)

- _closing_cash_html (main.py:32661)
- _po_verify_render_section (main.py:40520)
- closing_cash_book_page (main.py:34826)
- master_notice_detail (main.py:1564)
- master_notice_list (main.py:1341)
- notice_list_page (main.py:1032)
- purchase_order_product_settings_page (main.py:25851)
- safety_stock_compare_page (main.py:41127)
- safety_stock_page (main.py:41574)
- safety_stock_tracking_page (main.py:25396)

## closing_cash (5개 함수)

- _cash_book_collect (main.py:34645)
- _closing_cash_carry (main.py:32542)
- _closing_cash_load (main.py:32521)
- closing_cash_save (main.py:34514)
- closing_page (main.py:33360)

## closing_cash_lines (5개 함수)

- _cash_book_collect (main.py:34645)
- _closing_cash_carry (main.py:32542)
- _closing_cash_load (main.py:32521)
- closing_cash_save (main.py:34514)
- closing_page (main.py:33360)

## closing_change_records (1개 함수)

- _capture_closing_change_record (main.py:33823)

## closing_guide_files (4개 함수)

- _closing_guide_bar (main.py:32913)
- closing_guide_file (main.py:35940)
- closing_guide_upload (main.py:35804)
- closing_guide_view (main.py:35858)

## closing_issues (1개 함수)

- closing_save (main.py:35047)

## closing_memos (2개 함수)

- _closing_get_memos (main.py:32487)
- _closing_save_memo (main.py:32494)

## closing_row_orders (2개 함수)

- _closing_row_order (main.py:32211)
- closing_row_order_save (main.py:34359)

## closing_saves (8개 함수)

- _cl_notify_targets (main.py:37147)
- _closing_get_save (main.py:32478)
- _closing_verify_current (main.py:36612)
- _security_page_html (main.py:22607)
- closing_changes_page (main.py:33846)
- closing_page (main.py:33360)
- closing_save (main.py:35047)
- cron_closing_changes_capture (main.py:37501)

## collections (2개 함수)

- _capture_safety_stock_snapshot (main.py:25132)
- _closing_verify_day_diff (main.py:36646)

## cron_failure_log (3개 함수)

- _cron_last_failure (main.py:42305)
- cron_failure_log_page (main.py:42133)
- report_cron_failure (main.py:42095)

## daily_stocktake_drafts (4개 함수)

- api_daily_stocktake_draft_get (main.py:10068)
- api_daily_stocktake_draft_post (main.py:10108)
- daily_stocktake_close (main.py:9884)
- daily_stocktake_save (main.py:9828)

## daily_stocktake_lines (6개 함수)

- _dst_missing_items (main.py:9777)
- _dst_write_counts (main.py:9674)
- daily_stocktake_delete (main.py:10273)
- daily_stocktake_page (main.py:7716)
- init_db (main.py:2596)
- master_daily_stocktake_export (main.py:10605)

## daily_stocktake_saves (10개 함수)

- _dst_get_or_create_save (main.py:9649)
- _dst_write_counts (main.py:9674)
- api_daily_stocktake_status (main.py:10016)
- daily_stocktake_close (main.py:9884)
- daily_stocktake_delete (main.py:10273)
- daily_stocktake_page (main.py:7716)
- daily_stocktake_reopen (main.py:9967)
- init_db (main.py:2596)
- master_daily_stocktake_export (main.py:10605)
- master_daily_stocktake_page (main.py:10421)

## data (18개 함수)

- _closing_branch_compare_html (main.py:33291)
- _closing_receipt_form_html (main.py:34129)
- _closing_verify_compare_html (main.py:33212)
- _safety_stock_page_response (main.py:1244)
- closing_changes_page (main.py:33846)
- closing_page (main.py:33360)
- closing_payments_page (main.py:36409)
- closing_verify_page (main.py:36721)
- closing_verify_preview (main.py:36776)
- daily_stocktake_page (main.py:7716)
- daily_stocktake_test (main.py:9428)
- master_daily_stocktake_page (main.py:10421)
- purchase_order_preview_page (main.py:25587)
- purchase_order_settings_guide (main.py:26634)
- stock_closing_page (main.py:6420)
- stock_closing_status_page (main.py:11624)
- stock_closing_verify (main.py:6931)
- stock_closing_verify_sample (main.py:7152)

## datetime (96개 함수)

- _auto_safety_daily_stats (main.py:24644)
- _backfill_safety_stock_snapshots (main.py:25271)
- _capture_closing_change_record (main.py:33823)
- _capture_stock_reflect_record (main.py:37462)
- _capture_stock_snapshot_on_input (main.py:31526)
- _cash_book_collect (main.py:34645)
- _cleanup_orphan_inventory (main.py:28416)
- _cleanup_sales_retention (main.py:30462)
- _closing_cash_carry (main.py:32542)
- _closing_cash_html (main.py:32661)
- _compute_purchase_tracking_snapshot (main.py:37814)
- _compute_safety_recommendations (main.py:40870)
- _db_admin_collect_overview (main.py:23339)
- _demo_purchase_rows (main.py:537)
- _dst_validate_common (main.py:9798)
- _eod_alert_candidates (main.py:20067)
- _fallback_sweep_stale (main.py:28804)
- _fetch_and_process_purchase_records_csv (main.py:38018)
- _hours_ago (main.py:42316)
- _hq_today (main.py:68)
- _ingest_http_last_modified_iso (main.py:28569)
- _kst_now (main.py:40060)
- _kst_today (main.py:14367)
- _now (auth/device.py:25)
- _payment_backfill_snapshots (main.py:32034)
- _payment_cleanup_old_records (main.py:31155)
- _payment_freshness (main.py:31038)
- _payment_parse_kst_ts (main.py:31338)
- _payment_parse_s3_lm (main.py:31349)
- _payment_refresh_start_snapshot (main.py:31875)
- _receipt_ocr_backfill (main.py:35497)
- _safety_compare_load (main.py:40976)
- _safety_stock_dormant_sweep (main.py:24586)
- _sales_rolling_dates (main.py:30492)
- _sc_day_flows (main.py:6230)
- _sc_match_flows (main.py:6297)
- _scan_confirm_core (main.py:13343)
- _scan_get_core (main.py:13039)
- _scan_speed_hit (main.py:13532)
- _security_page_html (main.py:22607)

## device_auth_pending (4개 함수)

- consume_pending_login (auth/device.py:323)
- create_pending_login (auth/device.py:295)
- get_pending_login (auth/device.py:311)
- increment_pending_attempt (auth/device.py:330)

## device_registration_codes (2개 함수)

- create_registration_code (auth/device.py:133)
- verify_registration_code (auth/device.py:152)

## email (4개 함수)

- _ingest_http_last_modified_iso (main.py:28569)
- _payment_freshness (main.py:31038)
- _payment_parse_s3_lm (main.py:31349)
- send_email (main.py:42039)

## eod_alert_exclusion (4개 함수)

- _eod_alert_candidates (main.py:20067)
- purchase_order_eod_exception_list (main.py:27770)
- purchase_order_eod_exception_save (main.py:27784)
- purchase_order_product_settings_page (main.py:25851)

## eod_alert_log (2개 함수)

- _eod_alert_candidates (main.py:20067)
- cron_send_eod_alert (main.py:20389)

## eval_criteria (11개 함수)

- eval_criteria_add (main.py:22072)
- eval_criteria_delete (main.py:22117)
- eval_criteria_option_add (main.py:22154)
- eval_criteria_page (main.py:21912)
- eval_criteria_toggle (main.py:22140)
- eval_criteria_update_info (main.py:22096)
- master_vendor_eval_export (main.py:15313)
- master_vendor_eval_page (main.py:15063)
- vendor_eval_edit_page (main.py:14756)
- vendor_eval_history (main.py:14681)
- vendor_eval_page (main.py:14374)

## eval_criteria_option (8개 함수)

- eval_criteria_option_add (main.py:22154)
- eval_criteria_option_delete (main.py:22180)
- eval_criteria_option_edit (main.py:22206)
- eval_criteria_page (main.py:21912)
- vendor_eval_edit_page (main.py:14756)
- vendor_eval_edit_submit (main.py:14902)
- vendor_eval_page (main.py:14374)
- vendor_eval_submit (main.py:14610)

## external_ingest_receipts (6개 함수)

- _external_ingest_status (main.py:28707)
- _record_external_ingest_receipt (main.py:28645)
- cron_check_external_data_freshness (main.py:38524)
- cron_fallback_status (main.py:38587)
- dashboard (main.py:11750)
- master_cron_manage_page (main.py:42325)

## fallback_payloads (10개 함수)

- _fallback_discard (main.py:28789)
- _fallback_peek (main.py:28772)
- _fallback_peek_with_meta (main.py:28758)
- _fallback_put (main.py:28599)
- _fallback_sweep_stale (main.py:28804)
- _fallback_take_with_meta (main.py:28619)
- _payment_live_local_health (main.py:31103)
- cron_fallback_status (main.py:38587)
- init_db (main.py:2596)
- master_cron_manage_page (main.py:42325)

## fastapi (39개 함수)

- _dst_draft_scope (main.py:10048)
- _dst_parse_counts (main.py:9594)
- _dst_parse_locs (main.py:9622)
- _dst_validate_common (main.py:9798)
- _generate_app_icon (main.py:22355)
- api_daily_stocktake_draft_get (main.py:10068)
- api_daily_stocktake_draft_post (main.py:10108)
- api_daily_stocktake_status (main.py:10016)
- api_page_desc (main.py:10313)
- api_presence_heartbeat (main.py:10349)
- api_presence_list (main.py:10394)
- closing_guide_file (main.py:35940)
- closing_guide_official (main.py:35926)
- closing_image (main.py:35771)
- closing_notify_toggle (main.py:37349)
- closing_notify_toggle_branch (main.py:37374)
- closing_notify_toggle_branch_all (main.py:37396)
- closing_reminder_test (main.py:37431)
- daily_stocktake_close (main.py:9884)
- daily_stocktake_delete (main.py:10273)
- daily_stocktake_reopen (main.py:9967)
- daily_stocktake_save (main.py:9828)
- inquiry_photo (main.py:36271)
- pwa_manifest (main.py:22277)
- pwa_service_worker (main.py:22294)
- qr_download (main.py:12469)
- scan_probe (main.py:13764)
- stock_closing_notify_desc (main.py:11099)
- stock_closing_notify_toggle (main.py:11063)
- stock_closing_notify_toggle_branch (main.py:11130)
- stock_closing_notify_toggle_branch_all (main.py:11192)
- stock_closing_reminder_test (main.py:11522)
- stock_closing_request (main.py:11229)
- stock_closing_request_test (main.py:11484)
- stock_closing_save (main.py:7382)
- ui_fonts (main.py:22525)
- ui_mock_preview (main.py:22385)
- ui_preview (main.py:22427)
- ui_v2_css (main.py:22418)

## hq_bonus_log (2개 함수)

- _apply_hq_targets (main.py:73)
- init_db (main.py:2596)

## html (55개 함수)

- _cash_book_rows_html (main.py:34781)
- _cl_notify_panel (main.py:37281)
- _closing_box (main.py:33344)
- _closing_branch_compare_html (main.py:33291)
- _closing_cash_html (main.py:32661)
- _closing_compare_table_html (main.py:33096)
- _closing_guide_bar (main.py:32913)
- _closing_receipt_form_html (main.py:34129)
- _closing_stat_chip (main.py:32107)
- _closing_status_card (main.py:32097)
- _closing_verify_compare_html (main.py:33212)
- _closing_verify_example_html (main.py:36699)
- _device_profile_form_fields (main.py:5573)
- _device_verify_html (main.py:5766)
- _my_security_page (main.py:5828)
- _po_verify_export_form_html (main.py:40592)
- _po_verify_page_html (main.py:40554)
- _po_verify_render_section (main.py:40520)
- _purchase_record_status_badge (main.py:701)
- _safety_stock_page_response (main.py:1244)
- _security_page_html (main.py:22607)
- adjust_get (main.py:13849)
- closing_cash_book_page (main.py:34826)
- closing_changes_page (main.py:33846)
- closing_guide_view (main.py:35858)
- closing_page (main.py:33360)
- closing_payments_page (main.py:36409)
- closing_receipt_view (main.py:36306)
- closing_verify_page (main.py:36721)
- closing_verify_preview (main.py:36776)
- dashboard (main.py:11750)
- inquiry_page (main.py:35983)
- inventory_page (main.py:12071)
- master_cron_manage_page (main.py:42325)
- master_data_page (main.py:23921)
- master_inquiries_page (main.py:36160)
- master_login_history_page (main.py:18813)
- master_stocktake_result_page (main.py:29743)
- master_survey_responses_page (main.py:18011)
- master_vendor_eval_page (main.py:15063)

## id (3개 함수)

- _stmt_detail_html (main.py:43542)
- master_db_admin_page (main.py:23683)
- purchase_tracking_status_page (main.py:27810)

## if (7개 함수)

- _capture_stock_reflect_record (main.py:37462)
- _ensure_closing_change_records (main.py:33814)
- cron_cleanup_old_data (main.py:820)
- ensure_rollup_tables (rollup_actuals.py:18)
- init_auth_db (auth/login.py:53)
- init_db (main.py:2596)
- init_device_auth_db (auth/device.py:54)

## in (3개 함수)

- _db_admin_build_metric_jobs (main.py:23261)
- _db_admin_collect_overview (main.py:23339)
- cron_cleanup_old_data (main.py:820)

## information_schema (1개 함수)

- _db_admin_collect_overview (main.py:23339)

## input (2개 함수)

- _closing_cash_html (main.py:32661)
- purchase_order_product_settings_page (main.py:25851)

## inquiries (5개 함수)

- inquiry_page (main.py:35983)
- inquiry_photo (main.py:36271)
- inquiry_submit (main.py:36066)
- master_inquiries_page (main.py:36160)
- master_inquiries_read (main.py:36245)

## inquiry_photos (3개 함수)

- inquiry_photo (main.py:36271)
- inquiry_submit (main.py:36066)
- master_inquiries_page (main.py:36160)

## inventory (23개 함수)

- _adjust_quantity_with_conn (main.py:12814)
- _capture_stock_snapshot_on_input (main.py:31526)
- _cleanup_orphan_inventory (main.py:28416)
- _daily_stocktake_items (main.py:7635)
- _dst_base_version (main.py:7613)
- _fetch_and_process_s3_csv (main.py:28819)
- _process_raw_upload (main.py:39343)
- _process_raw_upload_master (main.py:39164)
- _safety_stock_dormant_sweep (main.py:24586)
- _stock_closing_live_items (main.py:6091)
- _take_stock_snapshot (main.py:31570)
- api_qty (main.py:14179)
- cron_check_qr_raw_mismatch (main.py:19907)
- dashboard (main.py:11750)
- inventory_delete_selected (main.py:12237)
- inventory_page (main.py:12071)
- master_data_add (main.py:24092)
- master_data_upload (main.py:24140)
- master_stocktake_detail_page (main.py:29479)
- master_test_qr_raw_mismatch (main.py:20573)
- qr_init_upload (main.py:39859)
- qr_init_upload_ajax (main.py:39791)
- voice_aliases_page (main.py:10188)

## inventory_orphan_cleanup_log (2개 함수)

- _cleanup_orphan_inventory (main.py:28416)
- _log_row (main.py:28500)

## io (5개 함수)

- master_stocktake_result_export (main.py:29987)
- master_survey_target_list_upload (main.py:18327)
- purchase_order_product_master_upload (main.py:27605)
- safety_stock_compare_export (main.py:41470)
- safety_stock_upload (main.py:41937)

## items (22개 함수)

- _adjust_quantity_with_conn (main.py:12814)
- _demo_purchase_rows (main.py:537)
- _do_scan_and_log (main.py:13483)
- _fetch_and_process_s3_csv (main.py:28819)
- _process_raw_upload (main.py:39343)
- _process_raw_upload_master (main.py:39164)
- _scan_get_core (main.py:13039)
- adjust_get (main.py:13849)
- adjust_post (main.py:14100)
- generate_qr_image (main.py:12515)
- is_item_consumable (main.py:181)
- master_data_add (main.py:24092)
- master_data_delete_all (main.py:24227)
- master_data_delete_selected (main.py:24206)
- master_data_page (main.py:23921)
- master_data_upload (main.py:24140)
- master_page (main.py:22837)
- master_qr_generate_bulk (main.py:40782)
- qr_download (main.py:12469)
- qr_page (main.py:12538)
- scan_dup (main.py:13146)
- scan_post (main.py:13803)

## l (1개 함수)

- _sync_item_names_by_code (main.py:28365)

## login_history (2개 함수)

- create_session (auth/login.py:345)
- master_login_history_page (main.py:18813)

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

- master_notice_create (main.py:1540)
- master_notice_delete (main.py:1781)
- master_notice_detail (main.py:1564)
- master_notice_list (main.py:1341)
- master_notice_update (main.py:1756)
- notice_detail_page (main.py:1079)
- notice_list_page (main.py:1032)
- notice_popup_check (main.py:1153)

## notice_popup_dismiss (3개 함수)

- master_notice_delete (main.py:1781)
- notice_popup_check (main.py:1153)
- notice_popup_dismiss (main.py:1181)

## notice_read_log (6개 함수)

- master_notice_delete (main.py:1781)
- master_notice_detail (main.py:1564)
- master_notice_list (main.py:1341)
- notice_detail_page (main.py:1079)
- notice_list_page (main.py:1032)
- notice_mark_read (main.py:1132)

## notification_events (1개 함수)

- send_push_notification (main.py:973)

## on (1개 함수)

- init_db (main.py:2596)

## openpyxl (10개 함수)

- _build_po_verify_excel (main.py:40610)
- _build_purchase_order_excel (main.py:40090)
- _parse_sales_xlsx (main.py:30668)
- master_daily_stocktake_export (main.py:10605)
- master_stocktake_result_export (main.py:29987)
- master_survey_responses_export (main.py:18537)
- master_vendor_eval_export (main.py:15313)
- purchase_tracking_status_export (main.py:28143)
- safety_stock_compare_export (main.py:41470)
- statement_check_export (main.py:44607)

## order_cycle_vendor_rule (4개 함수)

- _compute_purchase_order_candidates (main.py:24687)
- purchase_order_product_settings_page (main.py:25851)
- purchase_order_vendor_rule_delete (main.py:27589)
- purchase_order_vendor_rule_save (main.py:27540)

## order_policy (1개 함수)

- _parse_order_cycle (main.py:27133)

## page_presence (2개 함수)

- api_presence_heartbeat (main.py:10349)
- api_presence_list (main.py:10394)

## payment_day_snapshots (9개 함수)

- _closing_load_all (main.py:32140)
- _payment_available_branch_names (main.py:32027)
- _payment_available_dates (main.py:32020)
- _payment_insert_snapshot (main.py:31835)
- _payment_refresh_start_snapshot (main.py:31875)
- _payment_rows_for_date (main.py:31981)
- _payment_snapshot_row (main.py:31852)
- _security_page_html (main.py:22607)
- cron_backfill_payment_snapshots (main.py:918)

## payment_records (23개 함수)

- _cash_book_collect (main.py:34645)
- _cl_notify_panel (main.py:37281)
- _cl_notify_targets (main.py:37147)
- _closing_cash_carry (main.py:32542)
- _closing_guess_guardians (main.py:32425)
- _closing_load_all (main.py:32140)
- _closing_mslot_groups (main.py:33190)
- _closing_payment_fingerprint (main.py:32248)
- _closing_resolve_branch (main.py:32120)
- _closing_verify_current (main.py:36612)
- _payment_available_branch_names (main.py:32027)
- _payment_available_dates (main.py:32020)
- _payment_backfill_snapshots (main.py:32034)
- _payment_capture_start_snapshot (main.py:31927)
- _payment_cleanup_old_records (main.py:31155)
- _payment_create_final_snapshots (main.py:31942)
- _payment_live_rows (main.py:31793)
- _payment_rows_for_date (main.py:31981)
- _save_payment_rows (main.py:30953)
- closing_changes_page (main.py:33846)
- closing_page (main.py:33360)
- cron_backfill_payment_snapshots (main.py:918)
- master_cron_manage_page (main.py:42325)

## payment_slot_state (1개 함수)

- _save_payment_rows (main.py:30953)

## payment_sync_log (9개 함수)

- _payment_cleanup_old_records (main.py:31155)
- _payment_live_local_health (main.py:31103)
- _payment_log_insert (main.py:31083)
- _payment_prev_success (main.py:31019)
- closing_page (main.py:33360)
- closing_verify_page (main.py:36721)
- cron_check_external_data_freshness (main.py:38524)
- cron_fallback_status (main.py:38587)
- master_cron_manage_page (main.py:42325)

## permission_template (2개 함수)

- get_permission_templates (auth/login.py:492)
- save_permission_template (auth/login.py:513)

## permission_template_item (2개 함수)

- get_template_items (auth/login.py:502)
- save_permission_template (auth/login.py:513)

## pg_stat_user_tables (1개 함수)

- _db_admin_collect_overview (main.py:23339)

## pil (4개 함수)

- _compress_image_for_teams_upload (main.py:21621)
- _generate_app_icon (main.py:22355)
- closing_upload (main.py:35688)
- generate_qr_bytes (main.py:12376)

## product_lead_time (1개 함수)

- _process_lead_time_upload (main.py:37921)

## product_master (32개 함수)

- _cleanup_orphan_inventory (main.py:28416)
- _compute_purchase_order_candidates (main.py:24687)
- _compute_purchase_tracking_snapshot (main.py:37814)
- _compute_safety_recommendations (main.py:40870)
- _daily_stocktake_pm_map (main.py:7560)
- _demo_purchase_rows (main.py:537)
- _eod_alert_candidates (main.py:20067)
- _fetch_and_process_purchase_records_csv (main.py:38018)
- _item_cost_map (rollup_actuals.py:109)
- _po_get_unregistered_products (main.py:26972)
- _po_load_product_info (main.py:40071)
- _po_resolve_item_code (main.py:27705)
- _po_verify_build_context (main.py:40403)
- _process_product_master_csv_text (main.py:38784)
- _process_purchase_records_upload (main.py:37715)
- _set_manual_safety_override (main.py:27149)
- _set_min_safety_qty (main.py:27106)
- _set_order_cycle (main.py:27172)
- _stmt_products (main.py:43268)
- _suum_safety_rows (main.py:1209)
- init_db (main.py:2596)
- is_item_consumable (main.py:181)
- purchase_order_product_master_bulk_apply (main.py:27431)
- purchase_order_product_master_bulk_save (main.py:27335)
- purchase_order_product_master_hide (main.py:27493)
- purchase_order_product_master_register_new (main.py:27039)
- purchase_order_product_master_save (main.py:27233)
- purchase_order_product_master_unhide_item (main.py:27516)
- purchase_order_product_master_upload (main.py:27605)
- purchase_order_product_settings_page (main.py:25851)
- purchase_order_settings_guide (main.py:26634)
- purchase_tracking_page (main.py:24239)

## product_voice_alias (2개 함수)

- _voice_alias_map (main.py:9761)
- voice_aliases_save (main.py:10233)

## psycopg2 (1개 함수)

- _capture_safety_stock_snapshot (main.py:25132)

## pull_requests (4개 함수)

- _create_pull_request (main.py:38304)
- cron_pull_request_complete (main.py:38388)
- cron_pull_request_pending (main.py:38357)
- master_pull_request_status (main.py:42745)

## purchase_approvals (2개 함수)

- cron_upload_purchase_approvals (main.py:38415)
- master_purchase_approvals_data (main.py:42770)

## purchase_order_monthly_exception (5개 함수)

- _compute_purchase_order_candidates (main.py:24687)
- purchase_order_monthly_exception_list (main.py:27716)
- purchase_order_monthly_exception_save (main.py:27736)
- purchase_order_product_settings_page (main.py:25851)
- purchase_order_settings_guide (main.py:26634)

## purchase_records (17개 함수)

- _compute_purchase_order_candidates (main.py:24687)
- _compute_purchase_tracking_snapshot (main.py:37814)
- _daily_stocktake_pm_map (main.py:7560)
- _eod_alert_candidates (main.py:20067)
- _fetch_and_process_purchase_records_csv (main.py:38018)
- _po_get_unregistered_products (main.py:26972)
- _process_purchase_records_upload (main.py:37715)
- _safety_stock_dormant_sweep (main.py:24586)
- _stmt_fetch_orders (main.py:43357)
- fetch_new_purchase_records_since (main.py:676)
- fetch_purchase_records (main.py:621)
- init_db (main.py:2596)
- master_cron_manage_page (main.py:42325)
- purchase_tracking_page (main.py:24239)
- purchase_tracking_status_export (main.py:28143)
- purchase_tracking_status_page (main.py:27810)
- recompute_month (rollup_actuals.py:134)

## purchase_tracking_snapshot (4개 함수)

- _compute_purchase_tracking_snapshot (main.py:37814)
- purchase_tracking_history_page (main.py:28256)
- purchase_tracking_status_export (main.py:28143)
- purchase_tracking_status_page (main.py:27810)

## push_notification_settings (4개 함수)

- push_get_settings (main.py:2390)
- push_subscribe (main.py:2335)
- push_update_settings (main.py:2412)
- send_push_notification (main.py:973)

## push_subscriptions (4개 함수)

- push_get_settings (main.py:2390)
- push_subscribe (main.py:2335)
- push_update_settings (main.py:2412)
- send_push_notification (main.py:973)

## pypdf (1개 함수)

- _stmt_parse_pdf (main.py:43190)

## pywebpush (1개 함수)

- send_push_notification (main.py:973)

## qna_answer (7개 함수)

- master_qna_answer (main.py:2307)
- master_qna_delete (main.py:2294)
- master_qna_detail (main.py:2207)
- qna_delete (main.py:2143)
- qna_detail_page (main.py:1960)
- qna_edit_form (main.py:2039)
- qna_edit_submit (main.py:2110)

## qna_post (10개 함수)

- master_qna_answer (main.py:2307)
- master_qna_delete (main.py:2294)
- master_qna_detail (main.py:2207)
- master_qna_list (main.py:2168)
- qna_delete (main.py:2143)
- qna_detail_page (main.py:1960)
- qna_edit_form (main.py:2039)
- qna_edit_submit (main.py:2110)
- qna_list_page (main.py:1799)
- qna_write_submit (main.py:1906)

## qr_init_log (2개 함수)

- qr_init_upload (main.py:39859)
- qr_init_upload_ajax (main.py:39791)

## raw_inventory (23개 함수)

- _capture_stock_snapshot_on_input (main.py:31526)
- _cleanup_orphan_inventory (main.py:28416)
- _eod_alert_candidates (main.py:20067)
- _fetch_and_process_s3_csv (main.py:28819)
- _po_get_unregistered_products (main.py:26972)
- _process_raw_upload (main.py:39343)
- _process_raw_upload_master (main.py:39164)
- _raw_inventory_map_asof (main.py:25229)
- _select_stocktake_items (main.py:29228)
- _suum_safety_rows (main.py:1209)
- _sync_item_names_by_code (main.py:28365)
- _take_stock_snapshot (main.py:31570)
- dashboard (main.py:11750)
- fetch_raw_inventory (main.py:6065)
- master_data_add (main.py:24092)
- master_data_upload (main.py:24140)
- master_page (main.py:22837)
- master_stocktake_detail_page (main.py:29479)
- purchase_tracking_status_export (main.py:28143)
- purchase_tracking_status_page (main.py:27810)
- raw_branch_page (main.py:39543)
- raw_upload_clear (main.py:39519)
- raw_upload_page (main.py:25724)

## raw_inventory_history (3개 함수)

- _fetch_and_process_s3_csv (main.py:28819)
- _raw_inventory_map_asof (main.py:25229)
- stock_closing_verify (main.py:6931)

## raw_inventory_sync_state (3개 함수)

- _fetch_and_process_s3_csv (main.py:28819)
- dashboard (main.py:11750)
- init_db (main.py:2596)

## receipt_entries (4개 함수)

- _closing_load_all (main.py:32140)
- _closing_save_receipt_groups (main.py:32965)
- closing_receipt_page (main.py:34172)
- closing_receipt_save (main.py:34220)

## receipt_entry_lines (4개 함수)

- _closing_load_all (main.py:32140)
- _closing_save_receipt_groups (main.py:32965)
- closing_receipt_page (main.py:34172)
- closing_receipt_save (main.py:34220)

## receipt_images (8개 함수)

- _receipt_ocr_backfill (main.py:35497)
- closing_image (main.py:35771)
- closing_image_delete (main.py:36362)
- closing_page (main.py:33360)
- closing_receipt_view (main.py:36306)
- closing_upload (main.py:35688)
- init_db (main.py:2596)
- receipt_ocr_image (main.py:35600)

## receipt_ocr_corrections (1개 함수)

- _closing_save_receipt_groups (main.py:32965)

## receipt_ocr_jobs (7개 함수)

- _receipt_ocr_backfill (main.py:35497)
- _receipt_ocr_enqueue (main.py:35486)
- closing_page (main.py:33360)
- closing_upload (main.py:35688)
- receipt_ocr_claim (main.py:35546)
- receipt_ocr_image (main.py:35600)
- receipt_ocr_result (main.py:35625)

## receipt_ocr_parser (1개 함수)

- _receipt_ocr_clean_payload (main.py:35516)

## receipt_ocr_results (2개 함수)

- _closing_receipt_ocr_prefill (main.py:33043)
- receipt_ocr_result (main.py:35625)

## rollup_actuals (3개 함수)

- _rollup_dirty_quietly (main.py:37601)
- _save_sales_rows (main.py:30291)
- cron_rollup_monthly_actuals (main.py:37662)

## rollup_dirty_month (2개 함수)

- mark_rollup_dirty (rollup_actuals.py:79)
- rollup_months (rollup_actuals.py:215)

## safety_stock (13개 함수)

- _compute_purchase_order_candidates (main.py:24687)
- _compute_safety_recommendations (main.py:40870)
- _eod_alert_candidates (main.py:20067)
- _po_get_unregistered_products (main.py:26972)
- _po_verify_build_context (main.py:40403)
- _safety_stock_dormant_sweep (main.py:24586)
- _suum_safety_rows (main.py:1209)
- safety_stock_compare_apply (main.py:41323)
- safety_stock_delete (main.py:42000)
- safety_stock_delete_all (main.py:42021)
- safety_stock_page (main.py:41574)
- safety_stock_save (main.py:41900)
- safety_stock_upload (main.py:41937)

## safety_stock_change_log (1개 함수)

- safety_stock_compare_apply (main.py:41323)

## safety_stock_daily_snapshot (5개 함수)

- _capture_safety_stock_snapshot (main.py:25132)
- _safety_tracking_fetch (main.py:25302)
- _safety_tracking_summary (main.py:25377)
- init_db (main.py:2596)
- safety_stock_tracking_page (main.py:25396)

## safety_stock_dormant (1개 함수)

- _safety_stock_dormant_sweep (main.py:24586)

## sales_excluded_summary (4개 함수)

- _cleanup_sales_retention (main.py:30462)
- _known_excluded_names (main.py:30258)
- _save_sales_excluded (main.py:30268)
- _sync_sales_records (main.py:30362)

## sales_item_alias (2개 함수)

- _sales_alias_map (main.py:30202)
- init_db (main.py:2596)

## sales_records (12개 함수)

- _auto_safety_daily_stats (main.py:24644)
- _cleanup_sales_retention (main.py:30462)
- _compute_safety_recommendations (main.py:40870)
- _eod_alert_candidates (main.py:20067)
- _safety_compare_load (main.py:40976)
- _safety_stock_dormant_sweep (main.py:24586)
- _save_sales_rows (main.py:30291)
- _sc_day_flows (main.py:6230)
- _suum_safety_rows (main.py:1209)
- _sync_sales_records (main.py:30362)
- master_cron_manage_page (main.py:42325)
- recompute_month (rollup_actuals.py:134)

## scan_log (14개 함수)

- _do_scan_and_log (main.py:13483)
- _sc_day_flows (main.py:6230)
- _scan_confirm_core (main.py:13343)
- _scan_get_core (main.py:13039)
- _scan_speed_hit (main.py:13532)
- _stock_closing_live_items (main.py:6091)
- _today_scan_out_map (main.py:51)
- dashboard (main.py:11750)
- master_sc_estimate_test (main.py:7218)
- scan_done (main.py:13555)
- scan_log_delete (main.py:22227)
- scan_log_delete_all (main.py:22255)
- scan_log_page (main.py:14201)
- scan_post (main.py:13803)

## scan_pending_confirm (4개 함수)

- _scan_confirm_core (main.py:13343)
- _scan_get_core (main.py:13039)
- init_db (main.py:2596)
- scan_dup (main.py:13146)

## scan_probe_log (1개 함수)

- scan_probe (main.py:13764)

## scan_view_log (2개 함수)

- _scan_log_view (main.py:12918)
- scan_done (main.py:13555)

## sessions (9개 함수)

- _view_as_readonly_guard (main.py:237)
- create_session (auth/login.py:345)
- delete_session (auth/login.py:428)
- get_session (auth/login.py:362)
- init_auth_db (auth/login.py:53)
- master_view_as (main.py:22794)
- master_view_as_exit (main.py:22819)
- my_security_enroll (main.py:5885)
- revoke_device (auth/device.py:282)

## set (34개 함수)

- _apply_hq_targets (main.py:73)
- _capture_safety_stock_snapshot (main.py:25132)
- _compute_purchase_tracking_snapshot (main.py:37814)
- _dst_write_counts (main.py:9674)
- _fetch_and_process_purchase_records_csv (main.py:38018)
- _fetch_and_process_s3_csv (main.py:28819)
- _freshness_should_alert (main.py:38506)
- _payment_upsert_cash_movement (main.py:31821)
- _process_lead_time_upload (main.py:37921)
- _process_product_master_csv_text (main.py:38784)
- _process_purchase_records_upload (main.py:37715)
- _process_raw_upload (main.py:39343)
- _process_raw_upload_master (main.py:39164)
- _process_vendor_master_csv_text (main.py:39030)
- _sales_rolling_set_status (main.py:30503)
- api_daily_stocktake_draft_post (main.py:10108)
- api_presence_heartbeat (main.py:10349)
- closing_cash_save (main.py:34514)
- cron_upload_purchase_approvals (main.py:38415)
- mark_rollup_dirty (rollup_actuals.py:79)
- master_data_add (main.py:24092)
- master_data_upload (main.py:24140)
- master_survey_target_list_upload (main.py:18327)
- notice_popup_dismiss (main.py:1181)
- purchase_order_product_master_save (main.py:27233)
- purchase_order_product_master_upload (main.py:27605)
- qr_init_upload (main.py:39859)
- qr_init_upload_ajax (main.py:39791)
- receipt_ocr_result (main.py:35625)
- safety_stock_compare_apply (main.py:41323)
- safety_stock_save (main.py:41900)
- safety_stock_upload (main.py:41937)
- statement_check_alias_save (main.py:44758)
- upsert_suffix (db.py:81)

## sqlite_master (1개 함수)

- init_db (main.py:2596)

## starlette (1개 함수)

- _ui_v2_html_inject (main.py:338)

## statement_item_map (8개 함수)

- _stmt_alias_rows (main.py:43295)
- _stmt_import_file (main.py:44368)
- statement_check_alias_delete (main.py:44788)
- statement_check_alias_save (main.py:44758)
- statement_check_alias_update (main.py:44324)
- statement_check_aliases_page (main.py:44181)
- statement_check_export (main.py:44607)
- statement_check_save (main.py:44659)

## statement_rows (7개 함수)

- _stmt_compare (main.py:43414)
- _stmt_import_file (main.py:44368)
- statement_check_delete (main.py:44806)
- statement_check_export (main.py:44607)
- statement_check_month_page (main.py:44016)
- statement_check_page (main.py:43995)
- statement_check_save (main.py:44659)

## statement_uploads (8개 함수)

- _stmt_compare (main.py:43414)
- _stmt_detail_html (main.py:43542)
- _stmt_import_file (main.py:44368)
- statement_check_delete (main.py:44806)
- statement_check_export (main.py:44607)
- statement_check_month_page (main.py:44016)
- statement_check_page (main.py:43995)
- statement_check_save (main.py:44659)

## stock_closing_lines (6개 함수)

- _capture_stock_reflect_record (main.py:37462)
- init_db (main.py:2596)
- master_sc_estimate_test (main.py:7218)
- stock_closing_page (main.py:6420)
- stock_closing_save (main.py:7382)
- stock_closing_verify (main.py:6931)

## stock_closing_saves (11개 함수)

- _sc_mismatch_branches (main.py:11341)
- _sc_missing_branches (main.py:11301)
- _take_stock_snapshot (main.py:31570)
- cron_closing_changes_capture (main.py:37501)
- init_db (main.py:2596)
- master_sc_estimate_test (main.py:7218)
- stock_closing_page (main.py:6420)
- stock_closing_request (main.py:11229)
- stock_closing_save (main.py:7382)
- stock_closing_status_page (main.py:11624)
- stock_closing_verify (main.py:6931)

## stock_daily_snapshot (4개 함수)

- _capture_stock_snapshot_on_input (main.py:31526)
- _stock_closing_live_items (main.py:6091)
- _take_stock_snapshot (main.py:31570)
- stock_closing_save (main.py:7382)

## stock_reflect_records (1개 함수)

- _capture_stock_reflect_record (main.py:37462)

## stocktake_excluded_items (1개 함수)

- _select_stocktake_items (main.py:29228)

## stocktake_record (8개 함수)

- master_stocktake_detail_page (main.py:29479)
- master_stocktake_page (main.py:29370)
- master_stocktake_result_delete (main.py:29966)
- master_stocktake_result_export (main.py:29987)
- master_stocktake_result_page (main.py:29743)
- master_stocktake_result_resubmit (main.py:29928)
- master_stocktake_result_update (main.py:29900)
- master_stocktake_save (main.py:29695)

## stocktake_selection (4개 함수)

- _select_stocktake_items (main.py:29228)
- master_stocktake_detail_page (main.py:29479)
- master_stocktake_page (main.py:29370)
- master_stocktake_result_page (main.py:29743)

## style (15개 함수)

- _my_security_page (main.py:5828)
- _security_page_html (main.py:22607)
- _stmt_detail_html (main.py:43542)
- _stmt_list_html (main.py:43881)
- daily_stocktake_guide (main.py:9346)
- daily_stocktake_page (main.py:7716)
- master_cron_manage_page (main.py:42325)
- master_custom_channel_page (main.py:19336)
- master_qna_list (main.py:2168)
- master_stocktake_result_page (main.py:29743)
- purchase_order_new_product_guide (main.py:26524)
- purchase_order_product_settings_page (main.py:25851)
- qna_list_page (main.py:1799)
- statement_check_aliases_page (main.py:44181)
- statement_check_month_page (main.py:44016)

## survey (17개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19828)
- master_survey_answer_key_link (main.py:16960)
- master_survey_create (main.py:17087)
- master_survey_delete (main.py:17169)
- master_survey_duplicate (main.py:17180)
- master_survey_list_page (main.py:16649)
- master_survey_qr (main.py:16983)
- master_survey_questions_page (main.py:17261)
- master_survey_responses_export (main.py:18537)
- master_survey_responses_page (main.py:18011)
- master_survey_toggle (main.py:17124)
- master_survey_update_info (main.py:17137)
- survey_answer_key_page (main.py:17011)
- survey_edit_page (main.py:16373)
- survey_list_page (main.py:15629)
- survey_submit (main.py:16189)
- survey_write_page (main.py:15742)

## survey_answer (7개 함수)

- master_survey_question_delete (main.py:17989)
- master_survey_questions_page (main.py:17261)
- master_survey_responses_export (main.py:18537)
- master_survey_responses_page (main.py:18011)
- survey_edit_page (main.py:16373)
- survey_edit_submit (main.py:16591)
- survey_submit (main.py:16189)

## survey_question (14개 함수)

- master_survey_duplicate (main.py:17180)
- master_survey_list_page (main.py:16649)
- master_survey_question_delete (main.py:17989)
- master_survey_question_reorder (main.py:17884)
- master_survey_question_save (main.py:17808)
- master_survey_question_toggle (main.py:17975)
- master_survey_questions_page (main.py:17261)
- master_survey_responses_export (main.py:18537)
- master_survey_responses_page (main.py:18011)
- survey_answer_key_page (main.py:17011)
- survey_edit_page (main.py:16373)
- survey_edit_submit (main.py:16591)
- survey_submit (main.py:16189)
- survey_write_page (main.py:15742)

## survey_question_option (9개 함수)

- master_survey_duplicate (main.py:17180)
- master_survey_question_save (main.py:17808)
- master_survey_questions_page (main.py:17261)
- master_survey_responses_export (main.py:18537)
- master_survey_responses_page (main.py:18011)
- survey_answer_key_page (main.py:17011)
- survey_edit_page (main.py:16373)
- survey_submit (main.py:16189)
- survey_write_page (main.py:15742)

## survey_response (10개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19828)
- master_survey_list_page (main.py:16649)
- master_survey_responses_delete (main.py:18518)
- master_survey_responses_export (main.py:18537)
- master_survey_responses_page (main.py:18011)
- master_survey_responses_request_resubmit (main.py:18307)
- survey_edit_page (main.py:16373)
- survey_edit_submit (main.py:16591)
- survey_list_page (main.py:15629)
- survey_submit (main.py:16189)

## survey_score_legend (4개 함수)

- master_survey_create (main.py:17087)
- master_survey_duplicate (main.py:17180)
- survey_edit_page (main.py:16373)
- survey_write_page (main.py:15742)

## survey_section (8개 함수)

- master_survey_duplicate (main.py:17180)
- master_survey_question_reorder (main.py:17884)
- master_survey_questions_page (main.py:17261)
- master_survey_section_delete (main.py:17962)
- master_survey_section_save (main.py:17930)
- survey_answer_key_page (main.py:17011)
- survey_edit_page (main.py:16373)
- survey_write_page (main.py:15742)

## survey_target_list (5개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19828)
- master_survey_responses_export (main.py:18537)
- master_survey_responses_page (main.py:18011)
- master_survey_target_list_clear (main.py:18507)
- master_survey_target_list_upload (main.py:18327)

## system_settings (48개 함수)

- _apply_hq_targets (main.py:73)
- _cl_branch_on_set (main.py:37130)
- _cl_setting_on (main.py:37109)
- _cl_setting_set (main.py:37116)
- _compute_purchase_order_candidates (main.py:24687)
- _cron_failure_notifications_enabled (main.py:42081)
- _cron_job_enabled (main.py:42221)
- _cron_source_custom (main.py:42249)
- _freshness_should_alert (main.py:38506)
- _ns_teams_enabled (main.py:20819)
- _pagedesc_fetch (main.py:4328)
- _process_product_master_csv_text (main.py:38784)
- _process_vendor_master_csv_text (main.py:39030)
- _sales_rolling_set_status (main.py:30503)
- _sc_branch_on_set (main.py:10987)
- _sc_setting_on (main.py:10898)
- _sc_setting_text (main.py:10915)
- _scan_probe_enabled (main.py:13749)
- _select_stocktake_items (main.py:29228)
- _stocktake_send_announce (main.py:29177)
- api_page_desc (main.py:10313)
- closing_notify_toggle_branch_all (main.py:37396)
- column_defaults_save (main.py:4233)
- cron_check_new_purchase (main.py:19969)
- cron_check_qr_raw_mismatch (main.py:19907)
- cron_closing_reminder (main.py:37548)
- cron_fallback_status (main.py:38587)
- cron_send_eod_alert (main.py:20389)
- cron_send_unsubmitted_reminder (main.py:19755)
- cron_stock_closing_reminder (main.py:11560)
- master_cron_manage_page (main.py:42325)
- master_cron_manage_source_url (main.py:42834)
- master_cron_manage_toggle (main.py:42799)
- master_notification_settings_page (main.py:20748)
- master_teams_webhook_page (main.py:20934)
- master_test_eod_alert (main.py:20197)
- master_toggle_eod_alert (main.py:20274)
- master_toggle_eod_alert_test (main.py:20302)
- master_toggle_purchase_new_teams (main.py:20721)
- master_toggle_qr_raw_mismatch_teams (main.py:20694)

## tbody (1개 함수)

- _stmt_detail_html (main.py:43542)

## td (2개 함수)

- _closing_cash_html (main.py:32661)
- notice_list_page (main.py:1032)

## teams_custom_channel (5개 함수)

- cron_send_scheduled_messages (main.py:19709)
- master_custom_channel_add (main.py:19580)
- master_custom_channel_broadcast (main.py:19616)
- master_custom_channel_delete (main.py:19600)
- master_custom_channel_page (main.py:19336)

## teams_draft_message (4개 함수)

- master_draft_delete (main.py:21896)
- master_draft_list (main.py:21854)
- master_draft_save (main.py:21868)
- master_teams_webhook_page (main.py:20934)

## teams_scheduled_message (11개 함수)

- cron_send_scheduled_messages (main.py:19709)
- master_branch_schedule_add (main.py:21766)
- master_branch_schedule_delete (main.py:21841)
- master_branch_schedule_edit (main.py:21816)
- master_branch_schedule_list (main.py:21791)
- master_branch_schedule_toggle (main.py:21804)
- master_custom_channel_page (main.py:19336)
- master_schedule_add (main.py:19646)
- master_schedule_delete (main.py:19695)
- master_schedule_toggle (main.py:19680)
- master_teams_webhook_page (main.py:20934)

## teams_send_log (3개 함수)

- master_webhook_send_log_page (main.py:18705)
- send_teams_notification (main.py:5993)
- send_teams_notification_to_url (main.py:5948)

## teams_webhook (3개 함수)

- master_teams_webhook_page (main.py:20934)
- master_teams_webhook_save (main.py:21586)
- send_teams_notification (main.py:5993)

## trusted_devices (11개 함수)

- _my_security_page (main.py:5828)
- _retire_same_named_active_devices (main.py:5599)
- active_device_count (auth/device.py:242)
- create_trusted_device (auth/device.py:189)
- device_counts_by_login (auth/device.py:252)
- get_device_by_token (auth/device.py:213)
- get_session (auth/login.py:362)
- list_devices (auth/device.py:273)
- my_security_revoke (main.py:5914)
- revoke_device (auth/device.py:282)
- touch_device (auth/device.py:230)

## urllib (23개 함수)

- _build_scan_url (main.py:12363)
- _closing_back_url (main.py:32087)
- _closing_branch_compare_html (main.py:33291)
- _origin_host (main.py:288)
- _sc_adjust_cell (main.py:6390)
- api_popose_po_export (main.py:10741)
- closing_cash_book_xlsx (main.py:34948)
- closing_changes_page (main.py:33846)
- closing_guide_file (main.py:35940)
- closing_image_delete (main.py:36362)
- closing_page (main.py:33360)
- master_daily_stocktake_export (main.py:10605)
- master_qr_generate_bulk (main.py:40782)
- master_survey_responses_export (main.py:18537)
- master_vendor_eval_export (main.py:15313)
- purchase_order_preview_export (main.py:40179)
- purchase_order_verify_export (main.py:40752)
- purchase_tracking_status_export (main.py:28143)
- safety_stock_compare_export (main.py:41470)
- safety_stock_compare_page (main.py:41127)
- safety_stock_tracking_export (main.py:25546)
- statement_check_export (main.py:44607)
- stock_closing_status_page (main.py:11624)

## vendor_evaluation_answer (8개 함수)

- eval_criteria_delete (main.py:22117)
- eval_criteria_option_delete (main.py:22180)
- master_vendor_eval_export (main.py:15313)
- master_vendor_eval_page (main.py:15063)
- vendor_eval_edit_page (main.py:14756)
- vendor_eval_edit_submit (main.py:14902)
- vendor_eval_history (main.py:14681)
- vendor_eval_submit (main.py:14610)

## vendor_evaluation_v2 (14개 함수)

- _vendor_eval_completed_target_count (main.py:417)
- master_vendor_eval_delete (main.py:15270)
- master_vendor_eval_delete_all (main.py:15288)
- master_vendor_eval_export (main.py:15313)
- master_vendor_eval_page (main.py:15063)
- master_vendor_eval_request_resubmit (main.py:15253)
- master_vendor_eval_summary (main.py:15377)
- vendor_eval_edit_page (main.py:14756)
- vendor_eval_edit_submit (main.py:14902)
- vendor_eval_history (main.py:14681)
- vendor_eval_page (main.py:14374)
- vendor_eval_reeval_next (main.py:14966)
- vendor_eval_reeval_start (main.py:14737)
- vendor_eval_submit (main.py:14610)

## vendor_master (8개 함수)

- _demo_purchase_rows (main.py:537)
- _process_vendor_master_csv_text (main.py:39030)
- _vendor_eval_target_vendor_count (main.py:410)
- init_db (main.py:2596)
- master_page (main.py:22837)
- vendor_master_add (main.py:15588)
- vendor_master_delete (main.py:15612)
- vendor_master_page (main.py:15492)
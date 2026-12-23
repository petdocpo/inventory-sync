# 테이블별 사용 함수


## accounts (19개 함수)

- _create_device_auto_session (main.py:5482)
- _device_branch_choices (main.py:5373)
- _security_page_html (main.py:22475)
- add_branch (auth/login.py:170)
- authenticate (auth/login.py:282)
- auto_login (main.py:5795)
- delete_branch (auth/login.py:241)
- get_branches (auth/login.py:148)
- get_session (auth/login.py:362)
- init_auth_db (auth/login.py:53)
- master_notice_list (main.py:1210)
- master_security_issue_code (main.py:22639)
- master_stocktake_detail_page (main.py:29347)
- master_stocktake_page (main.py:29238)
- master_stocktake_result_page (main.py:29611)
- master_stocktake_result_resubmit (main.py:29796)
- master_stocktake_save (main.py:29563)
- master_view_as (main.py:22662)
- update_branch_account (auth/login.py:197)

## adjustment_log (5개 함수)

- _apply_hq_targets (main.py:73)
- adjust_delete_all_logs (main.py:14032)
- adjust_delete_logs (main.py:14005)
- adjust_get (main.py:13717)
- adjust_post (main.py:13968)

## auto_login_tokens (2개 함수)

- create_auto_login_token (auth/login.py:435)
- get_auto_login_info (auth/login.py:451)

## calendar (3개 함수)

- _cash_book_collect (main.py:34513)
- closing_cash_book_page (main.py:34694)
- closing_cash_book_xlsx (main.py:34816)

## cand (1개 함수)

- _po_get_unregistered_products (main.py:26840)

## cash_daily_movements (2개 함수)

- _closing_cash_carry (main.py:32410)
- _payment_upsert_cash_movement (main.py:31689)

## class (10개 함수)

- _closing_cash_html (main.py:32529)
- _po_verify_render_section (main.py:40388)
- closing_cash_book_page (main.py:34694)
- master_notice_detail (main.py:1433)
- master_notice_list (main.py:1210)
- notice_list_page (main.py:1032)
- purchase_order_product_settings_page (main.py:25719)
- safety_stock_compare_page (main.py:40995)
- safety_stock_page (main.py:41442)
- safety_stock_tracking_page (main.py:25264)

## closing_cash (5개 함수)

- _cash_book_collect (main.py:34513)
- _closing_cash_carry (main.py:32410)
- _closing_cash_load (main.py:32389)
- closing_cash_save (main.py:34382)
- closing_page (main.py:33228)

## closing_cash_lines (5개 함수)

- _cash_book_collect (main.py:34513)
- _closing_cash_carry (main.py:32410)
- _closing_cash_load (main.py:32389)
- closing_cash_save (main.py:34382)
- closing_page (main.py:33228)

## closing_change_records (1개 함수)

- _capture_closing_change_record (main.py:33691)

## closing_guide_files (4개 함수)

- _closing_guide_bar (main.py:32781)
- closing_guide_file (main.py:35808)
- closing_guide_upload (main.py:35672)
- closing_guide_view (main.py:35726)

## closing_issues (1개 함수)

- closing_save (main.py:34915)

## closing_memos (2개 함수)

- _closing_get_memos (main.py:32355)
- _closing_save_memo (main.py:32362)

## closing_row_orders (2개 함수)

- _closing_row_order (main.py:32079)
- closing_row_order_save (main.py:34227)

## closing_saves (8개 함수)

- _cl_notify_targets (main.py:37015)
- _closing_get_save (main.py:32346)
- _closing_verify_current (main.py:36480)
- _security_page_html (main.py:22475)
- closing_changes_page (main.py:33714)
- closing_page (main.py:33228)
- closing_save (main.py:34915)
- cron_closing_changes_capture (main.py:37369)

## collections (2개 함수)

- _capture_safety_stock_snapshot (main.py:25000)
- _closing_verify_day_diff (main.py:36514)

## cron_failure_log (3개 함수)

- _cron_last_failure (main.py:42173)
- cron_failure_log_page (main.py:42001)
- report_cron_failure (main.py:41963)

## daily_stocktake_drafts (4개 함수)

- api_daily_stocktake_draft_get (main.py:9936)
- api_daily_stocktake_draft_post (main.py:9976)
- daily_stocktake_close (main.py:9752)
- daily_stocktake_save (main.py:9696)

## daily_stocktake_lines (6개 함수)

- _dst_missing_items (main.py:9645)
- _dst_write_counts (main.py:9542)
- daily_stocktake_delete (main.py:10141)
- daily_stocktake_page (main.py:7584)
- init_db (main.py:2465)
- master_daily_stocktake_export (main.py:10473)

## daily_stocktake_saves (10개 함수)

- _dst_get_or_create_save (main.py:9517)
- _dst_write_counts (main.py:9542)
- api_daily_stocktake_status (main.py:9884)
- daily_stocktake_close (main.py:9752)
- daily_stocktake_delete (main.py:10141)
- daily_stocktake_page (main.py:7584)
- daily_stocktake_reopen (main.py:9835)
- init_db (main.py:2465)
- master_daily_stocktake_export (main.py:10473)
- master_daily_stocktake_page (main.py:10289)

## data (17개 함수)

- _closing_branch_compare_html (main.py:33159)
- _closing_receipt_form_html (main.py:33997)
- _closing_verify_compare_html (main.py:33080)
- closing_changes_page (main.py:33714)
- closing_page (main.py:33228)
- closing_payments_page (main.py:36277)
- closing_verify_page (main.py:36589)
- closing_verify_preview (main.py:36644)
- daily_stocktake_page (main.py:7584)
- daily_stocktake_test (main.py:9296)
- master_daily_stocktake_page (main.py:10289)
- purchase_order_preview_page (main.py:25455)
- purchase_order_settings_guide (main.py:26502)
- stock_closing_page (main.py:6288)
- stock_closing_status_page (main.py:11492)
- stock_closing_verify (main.py:6799)
- stock_closing_verify_sample (main.py:7020)

## datetime (96개 함수)

- _auto_safety_daily_stats (main.py:24512)
- _backfill_safety_stock_snapshots (main.py:25139)
- _capture_closing_change_record (main.py:33691)
- _capture_stock_reflect_record (main.py:37330)
- _capture_stock_snapshot_on_input (main.py:31394)
- _cash_book_collect (main.py:34513)
- _cleanup_orphan_inventory (main.py:28284)
- _cleanup_sales_retention (main.py:30330)
- _closing_cash_carry (main.py:32410)
- _closing_cash_html (main.py:32529)
- _compute_purchase_tracking_snapshot (main.py:37682)
- _compute_safety_recommendations (main.py:40738)
- _db_admin_collect_overview (main.py:23207)
- _demo_purchase_rows (main.py:537)
- _dst_validate_common (main.py:9666)
- _eod_alert_candidates (main.py:19935)
- _fallback_sweep_stale (main.py:28672)
- _fetch_and_process_purchase_records_csv (main.py:37886)
- _hours_ago (main.py:42184)
- _hq_today (main.py:68)
- _ingest_http_last_modified_iso (main.py:28437)
- _kst_now (main.py:39928)
- _kst_today (main.py:14235)
- _now (auth/device.py:25)
- _payment_backfill_snapshots (main.py:31902)
- _payment_cleanup_old_records (main.py:31023)
- _payment_freshness (main.py:30906)
- _payment_parse_kst_ts (main.py:31206)
- _payment_parse_s3_lm (main.py:31217)
- _payment_refresh_start_snapshot (main.py:31743)
- _receipt_ocr_backfill (main.py:35365)
- _safety_compare_load (main.py:40844)
- _safety_stock_dormant_sweep (main.py:24454)
- _sales_rolling_dates (main.py:30360)
- _sc_day_flows (main.py:6098)
- _sc_match_flows (main.py:6165)
- _scan_confirm_core (main.py:13211)
- _scan_get_core (main.py:12907)
- _scan_speed_hit (main.py:13400)
- _security_page_html (main.py:22475)

## device_auth_pending (4개 함수)

- consume_pending_login (auth/device.py:323)
- create_pending_login (auth/device.py:295)
- get_pending_login (auth/device.py:311)
- increment_pending_attempt (auth/device.py:330)

## device_registration_codes (2개 함수)

- create_registration_code (auth/device.py:133)
- verify_registration_code (auth/device.py:152)

## email (4개 함수)

- _ingest_http_last_modified_iso (main.py:28437)
- _payment_freshness (main.py:30906)
- _payment_parse_s3_lm (main.py:31217)
- send_email (main.py:41907)

## eod_alert_exclusion (4개 함수)

- _eod_alert_candidates (main.py:19935)
- purchase_order_eod_exception_list (main.py:27638)
- purchase_order_eod_exception_save (main.py:27652)
- purchase_order_product_settings_page (main.py:25719)

## eod_alert_log (2개 함수)

- _eod_alert_candidates (main.py:19935)
- cron_send_eod_alert (main.py:20257)

## eval_criteria (11개 함수)

- eval_criteria_add (main.py:21940)
- eval_criteria_delete (main.py:21985)
- eval_criteria_option_add (main.py:22022)
- eval_criteria_page (main.py:21780)
- eval_criteria_toggle (main.py:22008)
- eval_criteria_update_info (main.py:21964)
- master_vendor_eval_export (main.py:15181)
- master_vendor_eval_page (main.py:14931)
- vendor_eval_edit_page (main.py:14624)
- vendor_eval_history (main.py:14549)
- vendor_eval_page (main.py:14242)

## eval_criteria_option (8개 함수)

- eval_criteria_option_add (main.py:22022)
- eval_criteria_option_delete (main.py:22048)
- eval_criteria_option_edit (main.py:22074)
- eval_criteria_page (main.py:21780)
- vendor_eval_edit_page (main.py:14624)
- vendor_eval_edit_submit (main.py:14770)
- vendor_eval_page (main.py:14242)
- vendor_eval_submit (main.py:14478)

## external_ingest_receipts (6개 함수)

- _external_ingest_status (main.py:28575)
- _record_external_ingest_receipt (main.py:28513)
- cron_check_external_data_freshness (main.py:38392)
- cron_fallback_status (main.py:38455)
- dashboard (main.py:11618)
- master_cron_manage_page (main.py:42193)

## fallback_payloads (10개 함수)

- _fallback_discard (main.py:28657)
- _fallback_peek (main.py:28640)
- _fallback_peek_with_meta (main.py:28626)
- _fallback_put (main.py:28467)
- _fallback_sweep_stale (main.py:28672)
- _fallback_take_with_meta (main.py:28487)
- _payment_live_local_health (main.py:30971)
- cron_fallback_status (main.py:38455)
- init_db (main.py:2465)
- master_cron_manage_page (main.py:42193)

## fastapi (39개 함수)

- _dst_draft_scope (main.py:9916)
- _dst_parse_counts (main.py:9462)
- _dst_parse_locs (main.py:9490)
- _dst_validate_common (main.py:9666)
- _generate_app_icon (main.py:22223)
- api_daily_stocktake_draft_get (main.py:9936)
- api_daily_stocktake_draft_post (main.py:9976)
- api_daily_stocktake_status (main.py:9884)
- api_page_desc (main.py:10181)
- api_presence_heartbeat (main.py:10217)
- api_presence_list (main.py:10262)
- closing_guide_file (main.py:35808)
- closing_guide_official (main.py:35794)
- closing_image (main.py:35639)
- closing_notify_toggle (main.py:37217)
- closing_notify_toggle_branch (main.py:37242)
- closing_notify_toggle_branch_all (main.py:37264)
- closing_reminder_test (main.py:37299)
- daily_stocktake_close (main.py:9752)
- daily_stocktake_delete (main.py:10141)
- daily_stocktake_reopen (main.py:9835)
- daily_stocktake_save (main.py:9696)
- inquiry_photo (main.py:36139)
- pwa_manifest (main.py:22145)
- pwa_service_worker (main.py:22162)
- qr_download (main.py:12337)
- scan_probe (main.py:13632)
- stock_closing_notify_desc (main.py:10967)
- stock_closing_notify_toggle (main.py:10931)
- stock_closing_notify_toggle_branch (main.py:10998)
- stock_closing_notify_toggle_branch_all (main.py:11060)
- stock_closing_reminder_test (main.py:11390)
- stock_closing_request (main.py:11097)
- stock_closing_request_test (main.py:11352)
- stock_closing_save (main.py:7250)
- ui_fonts (main.py:22393)
- ui_mock_preview (main.py:22253)
- ui_preview (main.py:22295)
- ui_v2_css (main.py:22286)

## hq_bonus_log (2개 함수)

- _apply_hq_targets (main.py:73)
- init_db (main.py:2465)

## html (54개 함수)

- _cash_book_rows_html (main.py:34649)
- _cl_notify_panel (main.py:37149)
- _closing_box (main.py:33212)
- _closing_branch_compare_html (main.py:33159)
- _closing_cash_html (main.py:32529)
- _closing_compare_table_html (main.py:32964)
- _closing_guide_bar (main.py:32781)
- _closing_receipt_form_html (main.py:33997)
- _closing_stat_chip (main.py:31975)
- _closing_status_card (main.py:31965)
- _closing_verify_compare_html (main.py:33080)
- _closing_verify_example_html (main.py:36567)
- _device_profile_form_fields (main.py:5441)
- _device_verify_html (main.py:5634)
- _my_security_page (main.py:5696)
- _po_verify_export_form_html (main.py:40460)
- _po_verify_page_html (main.py:40422)
- _po_verify_render_section (main.py:40388)
- _purchase_record_status_badge (main.py:701)
- _security_page_html (main.py:22475)
- adjust_get (main.py:13717)
- closing_cash_book_page (main.py:34694)
- closing_changes_page (main.py:33714)
- closing_guide_view (main.py:35726)
- closing_page (main.py:33228)
- closing_payments_page (main.py:36277)
- closing_receipt_view (main.py:36174)
- closing_verify_page (main.py:36589)
- closing_verify_preview (main.py:36644)
- dashboard (main.py:11618)
- inquiry_page (main.py:35851)
- inventory_page (main.py:11939)
- master_cron_manage_page (main.py:42193)
- master_data_page (main.py:23789)
- master_inquiries_page (main.py:36028)
- master_login_history_page (main.py:18681)
- master_stocktake_result_page (main.py:29611)
- master_survey_responses_page (main.py:17879)
- master_vendor_eval_page (main.py:14931)
- master_webhook_send_log_page (main.py:18573)

## id (3개 함수)

- _stmt_detail_html (main.py:43410)
- master_db_admin_page (main.py:23551)
- purchase_tracking_status_page (main.py:27678)

## if (7개 함수)

- _capture_stock_reflect_record (main.py:37330)
- _ensure_closing_change_records (main.py:33682)
- cron_cleanup_old_data (main.py:820)
- ensure_rollup_tables (rollup_actuals.py:18)
- init_auth_db (auth/login.py:53)
- init_db (main.py:2465)
- init_device_auth_db (auth/device.py:54)

## in (3개 함수)

- _db_admin_build_metric_jobs (main.py:23129)
- _db_admin_collect_overview (main.py:23207)
- cron_cleanup_old_data (main.py:820)

## information_schema (1개 함수)

- _db_admin_collect_overview (main.py:23207)

## input (2개 함수)

- _closing_cash_html (main.py:32529)
- purchase_order_product_settings_page (main.py:25719)

## inquiries (5개 함수)

- inquiry_page (main.py:35851)
- inquiry_photo (main.py:36139)
- inquiry_submit (main.py:35934)
- master_inquiries_page (main.py:36028)
- master_inquiries_read (main.py:36113)

## inquiry_photos (3개 함수)

- inquiry_photo (main.py:36139)
- inquiry_submit (main.py:35934)
- master_inquiries_page (main.py:36028)

## inventory (23개 함수)

- _adjust_quantity_with_conn (main.py:12682)
- _capture_stock_snapshot_on_input (main.py:31394)
- _cleanup_orphan_inventory (main.py:28284)
- _daily_stocktake_items (main.py:7503)
- _dst_base_version (main.py:7481)
- _fetch_and_process_s3_csv (main.py:28687)
- _process_raw_upload (main.py:39211)
- _process_raw_upload_master (main.py:39032)
- _safety_stock_dormant_sweep (main.py:24454)
- _stock_closing_live_items (main.py:5959)
- _take_stock_snapshot (main.py:31438)
- api_qty (main.py:14047)
- cron_check_qr_raw_mismatch (main.py:19775)
- dashboard (main.py:11618)
- inventory_delete_selected (main.py:12105)
- inventory_page (main.py:11939)
- master_data_add (main.py:23960)
- master_data_upload (main.py:24008)
- master_stocktake_detail_page (main.py:29347)
- master_test_qr_raw_mismatch (main.py:20441)
- qr_init_upload (main.py:39727)
- qr_init_upload_ajax (main.py:39659)
- voice_aliases_page (main.py:10056)

## inventory_orphan_cleanup_log (2개 함수)

- _cleanup_orphan_inventory (main.py:28284)
- _log_row (main.py:28368)

## io (5개 함수)

- master_stocktake_result_export (main.py:29855)
- master_survey_target_list_upload (main.py:18195)
- purchase_order_product_master_upload (main.py:27473)
- safety_stock_compare_export (main.py:41338)
- safety_stock_upload (main.py:41805)

## items (22개 함수)

- _adjust_quantity_with_conn (main.py:12682)
- _demo_purchase_rows (main.py:537)
- _do_scan_and_log (main.py:13351)
- _fetch_and_process_s3_csv (main.py:28687)
- _process_raw_upload (main.py:39211)
- _process_raw_upload_master (main.py:39032)
- _scan_get_core (main.py:12907)
- adjust_get (main.py:13717)
- adjust_post (main.py:13968)
- generate_qr_image (main.py:12383)
- is_item_consumable (main.py:181)
- master_data_add (main.py:23960)
- master_data_delete_all (main.py:24095)
- master_data_delete_selected (main.py:24074)
- master_data_page (main.py:23789)
- master_data_upload (main.py:24008)
- master_page (main.py:22705)
- master_qr_generate_bulk (main.py:40650)
- qr_download (main.py:12337)
- qr_page (main.py:12406)
- scan_dup (main.py:13014)
- scan_post (main.py:13671)

## l (1개 함수)

- _sync_item_names_by_code (main.py:28233)

## login_history (2개 함수)

- create_session (auth/login.py:345)
- master_login_history_page (main.py:18681)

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

- master_notice_create (main.py:1409)
- master_notice_delete (main.py:1650)
- master_notice_detail (main.py:1433)
- master_notice_list (main.py:1210)
- master_notice_update (main.py:1625)
- notice_detail_page (main.py:1079)
- notice_list_page (main.py:1032)
- notice_popup_check (main.py:1153)

## notice_popup_dismiss (3개 함수)

- master_notice_delete (main.py:1650)
- notice_popup_check (main.py:1153)
- notice_popup_dismiss (main.py:1181)

## notice_read_log (6개 함수)

- master_notice_delete (main.py:1650)
- master_notice_detail (main.py:1433)
- master_notice_list (main.py:1210)
- notice_detail_page (main.py:1079)
- notice_list_page (main.py:1032)
- notice_mark_read (main.py:1132)

## notification_events (1개 함수)

- send_push_notification (main.py:973)

## on (1개 함수)

- init_db (main.py:2465)

## openpyxl (10개 함수)

- _build_po_verify_excel (main.py:40478)
- _build_purchase_order_excel (main.py:39958)
- _parse_sales_xlsx (main.py:30536)
- master_daily_stocktake_export (main.py:10473)
- master_stocktake_result_export (main.py:29855)
- master_survey_responses_export (main.py:18405)
- master_vendor_eval_export (main.py:15181)
- purchase_tracking_status_export (main.py:28011)
- safety_stock_compare_export (main.py:41338)
- statement_check_export (main.py:44475)

## order_cycle_vendor_rule (4개 함수)

- _compute_purchase_order_candidates (main.py:24555)
- purchase_order_product_settings_page (main.py:25719)
- purchase_order_vendor_rule_delete (main.py:27457)
- purchase_order_vendor_rule_save (main.py:27408)

## order_policy (1개 함수)

- _parse_order_cycle (main.py:27001)

## page_presence (2개 함수)

- api_presence_heartbeat (main.py:10217)
- api_presence_list (main.py:10262)

## payment_day_snapshots (9개 함수)

- _closing_load_all (main.py:32008)
- _payment_available_branch_names (main.py:31895)
- _payment_available_dates (main.py:31888)
- _payment_insert_snapshot (main.py:31703)
- _payment_refresh_start_snapshot (main.py:31743)
- _payment_rows_for_date (main.py:31849)
- _payment_snapshot_row (main.py:31720)
- _security_page_html (main.py:22475)
- cron_backfill_payment_snapshots (main.py:918)

## payment_records (23개 함수)

- _cash_book_collect (main.py:34513)
- _cl_notify_panel (main.py:37149)
- _cl_notify_targets (main.py:37015)
- _closing_cash_carry (main.py:32410)
- _closing_guess_guardians (main.py:32293)
- _closing_load_all (main.py:32008)
- _closing_mslot_groups (main.py:33058)
- _closing_payment_fingerprint (main.py:32116)
- _closing_resolve_branch (main.py:31988)
- _closing_verify_current (main.py:36480)
- _payment_available_branch_names (main.py:31895)
- _payment_available_dates (main.py:31888)
- _payment_backfill_snapshots (main.py:31902)
- _payment_capture_start_snapshot (main.py:31795)
- _payment_cleanup_old_records (main.py:31023)
- _payment_create_final_snapshots (main.py:31810)
- _payment_live_rows (main.py:31661)
- _payment_rows_for_date (main.py:31849)
- _save_payment_rows (main.py:30821)
- closing_changes_page (main.py:33714)
- closing_page (main.py:33228)
- cron_backfill_payment_snapshots (main.py:918)
- master_cron_manage_page (main.py:42193)

## payment_slot_state (1개 함수)

- _save_payment_rows (main.py:30821)

## payment_sync_log (9개 함수)

- _payment_cleanup_old_records (main.py:31023)
- _payment_live_local_health (main.py:30971)
- _payment_log_insert (main.py:30951)
- _payment_prev_success (main.py:30887)
- closing_page (main.py:33228)
- closing_verify_page (main.py:36589)
- cron_check_external_data_freshness (main.py:38392)
- cron_fallback_status (main.py:38455)
- master_cron_manage_page (main.py:42193)

## permission_template (2개 함수)

- get_permission_templates (auth/login.py:492)
- save_permission_template (auth/login.py:513)

## permission_template_item (2개 함수)

- get_template_items (auth/login.py:502)
- save_permission_template (auth/login.py:513)

## pg_stat_user_tables (1개 함수)

- _db_admin_collect_overview (main.py:23207)

## pil (4개 함수)

- _compress_image_for_teams_upload (main.py:21489)
- _generate_app_icon (main.py:22223)
- closing_upload (main.py:35556)
- generate_qr_bytes (main.py:12244)

## product_lead_time (1개 함수)

- _process_lead_time_upload (main.py:37789)

## product_master (31개 함수)

- _cleanup_orphan_inventory (main.py:28284)
- _compute_purchase_order_candidates (main.py:24555)
- _compute_purchase_tracking_snapshot (main.py:37682)
- _compute_safety_recommendations (main.py:40738)
- _daily_stocktake_pm_map (main.py:7428)
- _demo_purchase_rows (main.py:537)
- _eod_alert_candidates (main.py:19935)
- _fetch_and_process_purchase_records_csv (main.py:37886)
- _item_cost_map (rollup_actuals.py:109)
- _po_get_unregistered_products (main.py:26840)
- _po_load_product_info (main.py:39939)
- _po_resolve_item_code (main.py:27573)
- _po_verify_build_context (main.py:40271)
- _process_product_master_csv_text (main.py:38652)
- _process_purchase_records_upload (main.py:37583)
- _set_manual_safety_override (main.py:27017)
- _set_min_safety_qty (main.py:26974)
- _set_order_cycle (main.py:27040)
- _stmt_products (main.py:43136)
- init_db (main.py:2465)
- is_item_consumable (main.py:181)
- purchase_order_product_master_bulk_apply (main.py:27299)
- purchase_order_product_master_bulk_save (main.py:27203)
- purchase_order_product_master_hide (main.py:27361)
- purchase_order_product_master_register_new (main.py:26907)
- purchase_order_product_master_save (main.py:27101)
- purchase_order_product_master_unhide_item (main.py:27384)
- purchase_order_product_master_upload (main.py:27473)
- purchase_order_product_settings_page (main.py:25719)
- purchase_order_settings_guide (main.py:26502)
- purchase_tracking_page (main.py:24107)

## product_voice_alias (2개 함수)

- _voice_alias_map (main.py:9629)
- voice_aliases_save (main.py:10101)

## psycopg2 (1개 함수)

- _capture_safety_stock_snapshot (main.py:25000)

## pull_requests (4개 함수)

- _create_pull_request (main.py:38172)
- cron_pull_request_complete (main.py:38256)
- cron_pull_request_pending (main.py:38225)
- master_pull_request_status (main.py:42613)

## purchase_approvals (2개 함수)

- cron_upload_purchase_approvals (main.py:38283)
- master_purchase_approvals_data (main.py:42638)

## purchase_order_monthly_exception (5개 함수)

- _compute_purchase_order_candidates (main.py:24555)
- purchase_order_monthly_exception_list (main.py:27584)
- purchase_order_monthly_exception_save (main.py:27604)
- purchase_order_product_settings_page (main.py:25719)
- purchase_order_settings_guide (main.py:26502)

## purchase_records (17개 함수)

- _compute_purchase_order_candidates (main.py:24555)
- _compute_purchase_tracking_snapshot (main.py:37682)
- _daily_stocktake_pm_map (main.py:7428)
- _eod_alert_candidates (main.py:19935)
- _fetch_and_process_purchase_records_csv (main.py:37886)
- _po_get_unregistered_products (main.py:26840)
- _process_purchase_records_upload (main.py:37583)
- _safety_stock_dormant_sweep (main.py:24454)
- _stmt_fetch_orders (main.py:43225)
- fetch_new_purchase_records_since (main.py:676)
- fetch_purchase_records (main.py:621)
- init_db (main.py:2465)
- master_cron_manage_page (main.py:42193)
- purchase_tracking_page (main.py:24107)
- purchase_tracking_status_export (main.py:28011)
- purchase_tracking_status_page (main.py:27678)
- recompute_month (rollup_actuals.py:134)

## purchase_tracking_snapshot (4개 함수)

- _compute_purchase_tracking_snapshot (main.py:37682)
- purchase_tracking_history_page (main.py:28124)
- purchase_tracking_status_export (main.py:28011)
- purchase_tracking_status_page (main.py:27678)

## push_notification_settings (4개 함수)

- push_get_settings (main.py:2259)
- push_subscribe (main.py:2204)
- push_update_settings (main.py:2281)
- send_push_notification (main.py:973)

## push_subscriptions (4개 함수)

- push_get_settings (main.py:2259)
- push_subscribe (main.py:2204)
- push_update_settings (main.py:2281)
- send_push_notification (main.py:973)

## pypdf (1개 함수)

- _stmt_parse_pdf (main.py:43058)

## pywebpush (1개 함수)

- send_push_notification (main.py:973)

## qna_answer (7개 함수)

- master_qna_answer (main.py:2176)
- master_qna_delete (main.py:2163)
- master_qna_detail (main.py:2076)
- qna_delete (main.py:2012)
- qna_detail_page (main.py:1829)
- qna_edit_form (main.py:1908)
- qna_edit_submit (main.py:1979)

## qna_post (10개 함수)

- master_qna_answer (main.py:2176)
- master_qna_delete (main.py:2163)
- master_qna_detail (main.py:2076)
- master_qna_list (main.py:2037)
- qna_delete (main.py:2012)
- qna_detail_page (main.py:1829)
- qna_edit_form (main.py:1908)
- qna_edit_submit (main.py:1979)
- qna_list_page (main.py:1668)
- qna_write_submit (main.py:1775)

## qr_init_log (2개 함수)

- qr_init_upload (main.py:39727)
- qr_init_upload_ajax (main.py:39659)

## raw_inventory (22개 함수)

- _capture_stock_snapshot_on_input (main.py:31394)
- _cleanup_orphan_inventory (main.py:28284)
- _eod_alert_candidates (main.py:19935)
- _fetch_and_process_s3_csv (main.py:28687)
- _po_get_unregistered_products (main.py:26840)
- _process_raw_upload (main.py:39211)
- _process_raw_upload_master (main.py:39032)
- _raw_inventory_map_asof (main.py:25097)
- _select_stocktake_items (main.py:29096)
- _sync_item_names_by_code (main.py:28233)
- _take_stock_snapshot (main.py:31438)
- dashboard (main.py:11618)
- fetch_raw_inventory (main.py:5933)
- master_data_add (main.py:23960)
- master_data_upload (main.py:24008)
- master_page (main.py:22705)
- master_stocktake_detail_page (main.py:29347)
- purchase_tracking_status_export (main.py:28011)
- purchase_tracking_status_page (main.py:27678)
- raw_branch_page (main.py:39411)
- raw_upload_clear (main.py:39387)
- raw_upload_page (main.py:25592)

## raw_inventory_history (3개 함수)

- _fetch_and_process_s3_csv (main.py:28687)
- _raw_inventory_map_asof (main.py:25097)
- stock_closing_verify (main.py:6799)

## raw_inventory_sync_state (3개 함수)

- _fetch_and_process_s3_csv (main.py:28687)
- dashboard (main.py:11618)
- init_db (main.py:2465)

## receipt_entries (4개 함수)

- _closing_load_all (main.py:32008)
- _closing_save_receipt_groups (main.py:32833)
- closing_receipt_page (main.py:34040)
- closing_receipt_save (main.py:34088)

## receipt_entry_lines (4개 함수)

- _closing_load_all (main.py:32008)
- _closing_save_receipt_groups (main.py:32833)
- closing_receipt_page (main.py:34040)
- closing_receipt_save (main.py:34088)

## receipt_images (8개 함수)

- _receipt_ocr_backfill (main.py:35365)
- closing_image (main.py:35639)
- closing_image_delete (main.py:36230)
- closing_page (main.py:33228)
- closing_receipt_view (main.py:36174)
- closing_upload (main.py:35556)
- init_db (main.py:2465)
- receipt_ocr_image (main.py:35468)

## receipt_ocr_corrections (1개 함수)

- _closing_save_receipt_groups (main.py:32833)

## receipt_ocr_jobs (7개 함수)

- _receipt_ocr_backfill (main.py:35365)
- _receipt_ocr_enqueue (main.py:35354)
- closing_page (main.py:33228)
- closing_upload (main.py:35556)
- receipt_ocr_claim (main.py:35414)
- receipt_ocr_image (main.py:35468)
- receipt_ocr_result (main.py:35493)

## receipt_ocr_parser (1개 함수)

- _receipt_ocr_clean_payload (main.py:35384)

## receipt_ocr_results (2개 함수)

- _closing_receipt_ocr_prefill (main.py:32911)
- receipt_ocr_result (main.py:35493)

## rollup_actuals (3개 함수)

- _rollup_dirty_quietly (main.py:37469)
- _save_sales_rows (main.py:30159)
- cron_rollup_monthly_actuals (main.py:37530)

## rollup_dirty_month (2개 함수)

- mark_rollup_dirty (rollup_actuals.py:79)
- rollup_months (rollup_actuals.py:215)

## safety_stock (12개 함수)

- _compute_purchase_order_candidates (main.py:24555)
- _compute_safety_recommendations (main.py:40738)
- _eod_alert_candidates (main.py:19935)
- _po_get_unregistered_products (main.py:26840)
- _po_verify_build_context (main.py:40271)
- _safety_stock_dormant_sweep (main.py:24454)
- safety_stock_compare_apply (main.py:41191)
- safety_stock_delete (main.py:41868)
- safety_stock_delete_all (main.py:41889)
- safety_stock_page (main.py:41442)
- safety_stock_save (main.py:41768)
- safety_stock_upload (main.py:41805)

## safety_stock_change_log (1개 함수)

- safety_stock_compare_apply (main.py:41191)

## safety_stock_daily_snapshot (5개 함수)

- _capture_safety_stock_snapshot (main.py:25000)
- _safety_tracking_fetch (main.py:25170)
- _safety_tracking_summary (main.py:25245)
- init_db (main.py:2465)
- safety_stock_tracking_page (main.py:25264)

## safety_stock_dormant (1개 함수)

- _safety_stock_dormant_sweep (main.py:24454)

## sales_excluded_summary (4개 함수)

- _cleanup_sales_retention (main.py:30330)
- _known_excluded_names (main.py:30126)
- _save_sales_excluded (main.py:30136)
- _sync_sales_records (main.py:30230)

## sales_item_alias (2개 함수)

- _sales_alias_map (main.py:30070)
- init_db (main.py:2465)

## sales_records (11개 함수)

- _auto_safety_daily_stats (main.py:24512)
- _cleanup_sales_retention (main.py:30330)
- _compute_safety_recommendations (main.py:40738)
- _eod_alert_candidates (main.py:19935)
- _safety_compare_load (main.py:40844)
- _safety_stock_dormant_sweep (main.py:24454)
- _save_sales_rows (main.py:30159)
- _sc_day_flows (main.py:6098)
- _sync_sales_records (main.py:30230)
- master_cron_manage_page (main.py:42193)
- recompute_month (rollup_actuals.py:134)

## scan_log (14개 함수)

- _do_scan_and_log (main.py:13351)
- _sc_day_flows (main.py:6098)
- _scan_confirm_core (main.py:13211)
- _scan_get_core (main.py:12907)
- _scan_speed_hit (main.py:13400)
- _stock_closing_live_items (main.py:5959)
- _today_scan_out_map (main.py:51)
- dashboard (main.py:11618)
- master_sc_estimate_test (main.py:7086)
- scan_done (main.py:13423)
- scan_log_delete (main.py:22095)
- scan_log_delete_all (main.py:22123)
- scan_log_page (main.py:14069)
- scan_post (main.py:13671)

## scan_pending_confirm (4개 함수)

- _scan_confirm_core (main.py:13211)
- _scan_get_core (main.py:12907)
- init_db (main.py:2465)
- scan_dup (main.py:13014)

## scan_probe_log (1개 함수)

- scan_probe (main.py:13632)

## scan_view_log (2개 함수)

- _scan_log_view (main.py:12786)
- scan_done (main.py:13423)

## sessions (9개 함수)

- _view_as_readonly_guard (main.py:237)
- create_session (auth/login.py:345)
- delete_session (auth/login.py:428)
- get_session (auth/login.py:362)
- init_auth_db (auth/login.py:53)
- master_view_as (main.py:22662)
- master_view_as_exit (main.py:22687)
- my_security_enroll (main.py:5753)
- revoke_device (auth/device.py:282)

## set (34개 함수)

- _apply_hq_targets (main.py:73)
- _capture_safety_stock_snapshot (main.py:25000)
- _compute_purchase_tracking_snapshot (main.py:37682)
- _dst_write_counts (main.py:9542)
- _fetch_and_process_purchase_records_csv (main.py:37886)
- _fetch_and_process_s3_csv (main.py:28687)
- _freshness_should_alert (main.py:38374)
- _payment_upsert_cash_movement (main.py:31689)
- _process_lead_time_upload (main.py:37789)
- _process_product_master_csv_text (main.py:38652)
- _process_purchase_records_upload (main.py:37583)
- _process_raw_upload (main.py:39211)
- _process_raw_upload_master (main.py:39032)
- _process_vendor_master_csv_text (main.py:38898)
- _sales_rolling_set_status (main.py:30371)
- api_daily_stocktake_draft_post (main.py:9976)
- api_presence_heartbeat (main.py:10217)
- closing_cash_save (main.py:34382)
- cron_upload_purchase_approvals (main.py:38283)
- mark_rollup_dirty (rollup_actuals.py:79)
- master_data_add (main.py:23960)
- master_data_upload (main.py:24008)
- master_survey_target_list_upload (main.py:18195)
- notice_popup_dismiss (main.py:1181)
- purchase_order_product_master_save (main.py:27101)
- purchase_order_product_master_upload (main.py:27473)
- qr_init_upload (main.py:39727)
- qr_init_upload_ajax (main.py:39659)
- receipt_ocr_result (main.py:35493)
- safety_stock_compare_apply (main.py:41191)
- safety_stock_save (main.py:41768)
- safety_stock_upload (main.py:41805)
- statement_check_alias_save (main.py:44626)
- upsert_suffix (db.py:81)

## sqlite_master (1개 함수)

- init_db (main.py:2465)

## starlette (1개 함수)

- _ui_v2_html_inject (main.py:338)

## statement_item_map (8개 함수)

- _stmt_alias_rows (main.py:43163)
- _stmt_import_file (main.py:44236)
- statement_check_alias_delete (main.py:44656)
- statement_check_alias_save (main.py:44626)
- statement_check_alias_update (main.py:44192)
- statement_check_aliases_page (main.py:44049)
- statement_check_export (main.py:44475)
- statement_check_save (main.py:44527)

## statement_rows (7개 함수)

- _stmt_compare (main.py:43282)
- _stmt_import_file (main.py:44236)
- statement_check_delete (main.py:44674)
- statement_check_export (main.py:44475)
- statement_check_month_page (main.py:43884)
- statement_check_page (main.py:43863)
- statement_check_save (main.py:44527)

## statement_uploads (8개 함수)

- _stmt_compare (main.py:43282)
- _stmt_detail_html (main.py:43410)
- _stmt_import_file (main.py:44236)
- statement_check_delete (main.py:44674)
- statement_check_export (main.py:44475)
- statement_check_month_page (main.py:43884)
- statement_check_page (main.py:43863)
- statement_check_save (main.py:44527)

## stock_closing_lines (6개 함수)

- _capture_stock_reflect_record (main.py:37330)
- init_db (main.py:2465)
- master_sc_estimate_test (main.py:7086)
- stock_closing_page (main.py:6288)
- stock_closing_save (main.py:7250)
- stock_closing_verify (main.py:6799)

## stock_closing_saves (11개 함수)

- _sc_mismatch_branches (main.py:11209)
- _sc_missing_branches (main.py:11169)
- _take_stock_snapshot (main.py:31438)
- cron_closing_changes_capture (main.py:37369)
- init_db (main.py:2465)
- master_sc_estimate_test (main.py:7086)
- stock_closing_page (main.py:6288)
- stock_closing_request (main.py:11097)
- stock_closing_save (main.py:7250)
- stock_closing_status_page (main.py:11492)
- stock_closing_verify (main.py:6799)

## stock_daily_snapshot (4개 함수)

- _capture_stock_snapshot_on_input (main.py:31394)
- _stock_closing_live_items (main.py:5959)
- _take_stock_snapshot (main.py:31438)
- stock_closing_save (main.py:7250)

## stock_reflect_records (1개 함수)

- _capture_stock_reflect_record (main.py:37330)

## stocktake_excluded_items (1개 함수)

- _select_stocktake_items (main.py:29096)

## stocktake_record (8개 함수)

- master_stocktake_detail_page (main.py:29347)
- master_stocktake_page (main.py:29238)
- master_stocktake_result_delete (main.py:29834)
- master_stocktake_result_export (main.py:29855)
- master_stocktake_result_page (main.py:29611)
- master_stocktake_result_resubmit (main.py:29796)
- master_stocktake_result_update (main.py:29768)
- master_stocktake_save (main.py:29563)

## stocktake_selection (4개 함수)

- _select_stocktake_items (main.py:29096)
- master_stocktake_detail_page (main.py:29347)
- master_stocktake_page (main.py:29238)
- master_stocktake_result_page (main.py:29611)

## style (15개 함수)

- _my_security_page (main.py:5696)
- _security_page_html (main.py:22475)
- _stmt_detail_html (main.py:43410)
- _stmt_list_html (main.py:43749)
- daily_stocktake_guide (main.py:9214)
- daily_stocktake_page (main.py:7584)
- master_cron_manage_page (main.py:42193)
- master_custom_channel_page (main.py:19204)
- master_qna_list (main.py:2037)
- master_stocktake_result_page (main.py:29611)
- purchase_order_new_product_guide (main.py:26392)
- purchase_order_product_settings_page (main.py:25719)
- qna_list_page (main.py:1668)
- statement_check_aliases_page (main.py:44049)
- statement_check_month_page (main.py:43884)

## survey (17개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19696)
- master_survey_answer_key_link (main.py:16828)
- master_survey_create (main.py:16955)
- master_survey_delete (main.py:17037)
- master_survey_duplicate (main.py:17048)
- master_survey_list_page (main.py:16517)
- master_survey_qr (main.py:16851)
- master_survey_questions_page (main.py:17129)
- master_survey_responses_export (main.py:18405)
- master_survey_responses_page (main.py:17879)
- master_survey_toggle (main.py:16992)
- master_survey_update_info (main.py:17005)
- survey_answer_key_page (main.py:16879)
- survey_edit_page (main.py:16241)
- survey_list_page (main.py:15497)
- survey_submit (main.py:16057)
- survey_write_page (main.py:15610)

## survey_answer (7개 함수)

- master_survey_question_delete (main.py:17857)
- master_survey_questions_page (main.py:17129)
- master_survey_responses_export (main.py:18405)
- master_survey_responses_page (main.py:17879)
- survey_edit_page (main.py:16241)
- survey_edit_submit (main.py:16459)
- survey_submit (main.py:16057)

## survey_question (14개 함수)

- master_survey_duplicate (main.py:17048)
- master_survey_list_page (main.py:16517)
- master_survey_question_delete (main.py:17857)
- master_survey_question_reorder (main.py:17752)
- master_survey_question_save (main.py:17676)
- master_survey_question_toggle (main.py:17843)
- master_survey_questions_page (main.py:17129)
- master_survey_responses_export (main.py:18405)
- master_survey_responses_page (main.py:17879)
- survey_answer_key_page (main.py:16879)
- survey_edit_page (main.py:16241)
- survey_edit_submit (main.py:16459)
- survey_submit (main.py:16057)
- survey_write_page (main.py:15610)

## survey_question_option (9개 함수)

- master_survey_duplicate (main.py:17048)
- master_survey_question_save (main.py:17676)
- master_survey_questions_page (main.py:17129)
- master_survey_responses_export (main.py:18405)
- master_survey_responses_page (main.py:17879)
- survey_answer_key_page (main.py:16879)
- survey_edit_page (main.py:16241)
- survey_submit (main.py:16057)
- survey_write_page (main.py:15610)

## survey_response (10개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19696)
- master_survey_list_page (main.py:16517)
- master_survey_responses_delete (main.py:18386)
- master_survey_responses_export (main.py:18405)
- master_survey_responses_page (main.py:17879)
- master_survey_responses_request_resubmit (main.py:18175)
- survey_edit_page (main.py:16241)
- survey_edit_submit (main.py:16459)
- survey_list_page (main.py:15497)
- survey_submit (main.py:16057)

## survey_score_legend (4개 함수)

- master_survey_create (main.py:16955)
- master_survey_duplicate (main.py:17048)
- survey_edit_page (main.py:16241)
- survey_write_page (main.py:15610)

## survey_section (8개 함수)

- master_survey_duplicate (main.py:17048)
- master_survey_question_reorder (main.py:17752)
- master_survey_questions_page (main.py:17129)
- master_survey_section_delete (main.py:17830)
- master_survey_section_save (main.py:17798)
- survey_answer_key_page (main.py:16879)
- survey_edit_page (main.py:16241)
- survey_write_page (main.py:15610)

## survey_target_list (5개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19696)
- master_survey_responses_export (main.py:18405)
- master_survey_responses_page (main.py:17879)
- master_survey_target_list_clear (main.py:18375)
- master_survey_target_list_upload (main.py:18195)

## system_settings (48개 함수)

- _apply_hq_targets (main.py:73)
- _cl_branch_on_set (main.py:36998)
- _cl_setting_on (main.py:36977)
- _cl_setting_set (main.py:36984)
- _compute_purchase_order_candidates (main.py:24555)
- _cron_failure_notifications_enabled (main.py:41949)
- _cron_job_enabled (main.py:42089)
- _cron_source_custom (main.py:42117)
- _freshness_should_alert (main.py:38374)
- _ns_teams_enabled (main.py:20687)
- _pagedesc_fetch (main.py:4197)
- _process_product_master_csv_text (main.py:38652)
- _process_vendor_master_csv_text (main.py:38898)
- _sales_rolling_set_status (main.py:30371)
- _sc_branch_on_set (main.py:10855)
- _sc_setting_on (main.py:10766)
- _sc_setting_text (main.py:10783)
- _scan_probe_enabled (main.py:13617)
- _select_stocktake_items (main.py:29096)
- _stocktake_send_announce (main.py:29045)
- api_page_desc (main.py:10181)
- closing_notify_toggle_branch_all (main.py:37264)
- column_defaults_save (main.py:4102)
- cron_check_new_purchase (main.py:19837)
- cron_check_qr_raw_mismatch (main.py:19775)
- cron_closing_reminder (main.py:37416)
- cron_fallback_status (main.py:38455)
- cron_send_eod_alert (main.py:20257)
- cron_send_unsubmitted_reminder (main.py:19623)
- cron_stock_closing_reminder (main.py:11428)
- master_cron_manage_page (main.py:42193)
- master_cron_manage_source_url (main.py:42702)
- master_cron_manage_toggle (main.py:42667)
- master_notification_settings_page (main.py:20616)
- master_teams_webhook_page (main.py:20802)
- master_test_eod_alert (main.py:20065)
- master_toggle_eod_alert (main.py:20142)
- master_toggle_eod_alert_test (main.py:20170)
- master_toggle_purchase_new_teams (main.py:20589)
- master_toggle_qr_raw_mismatch_teams (main.py:20562)

## tbody (1개 함수)

- _stmt_detail_html (main.py:43410)

## td (2개 함수)

- _closing_cash_html (main.py:32529)
- notice_list_page (main.py:1032)

## teams_custom_channel (5개 함수)

- cron_send_scheduled_messages (main.py:19577)
- master_custom_channel_add (main.py:19448)
- master_custom_channel_broadcast (main.py:19484)
- master_custom_channel_delete (main.py:19468)
- master_custom_channel_page (main.py:19204)

## teams_draft_message (4개 함수)

- master_draft_delete (main.py:21764)
- master_draft_list (main.py:21722)
- master_draft_save (main.py:21736)
- master_teams_webhook_page (main.py:20802)

## teams_scheduled_message (11개 함수)

- cron_send_scheduled_messages (main.py:19577)
- master_branch_schedule_add (main.py:21634)
- master_branch_schedule_delete (main.py:21709)
- master_branch_schedule_edit (main.py:21684)
- master_branch_schedule_list (main.py:21659)
- master_branch_schedule_toggle (main.py:21672)
- master_custom_channel_page (main.py:19204)
- master_schedule_add (main.py:19514)
- master_schedule_delete (main.py:19563)
- master_schedule_toggle (main.py:19548)
- master_teams_webhook_page (main.py:20802)

## teams_send_log (3개 함수)

- master_webhook_send_log_page (main.py:18573)
- send_teams_notification (main.py:5861)
- send_teams_notification_to_url (main.py:5816)

## teams_webhook (3개 함수)

- master_teams_webhook_page (main.py:20802)
- master_teams_webhook_save (main.py:21454)
- send_teams_notification (main.py:5861)

## trusted_devices (11개 함수)

- _my_security_page (main.py:5696)
- _retire_same_named_active_devices (main.py:5467)
- active_device_count (auth/device.py:242)
- create_trusted_device (auth/device.py:189)
- device_counts_by_login (auth/device.py:252)
- get_device_by_token (auth/device.py:213)
- get_session (auth/login.py:362)
- list_devices (auth/device.py:273)
- my_security_revoke (main.py:5782)
- revoke_device (auth/device.py:282)
- touch_device (auth/device.py:230)

## urllib (23개 함수)

- _build_scan_url (main.py:12231)
- _closing_back_url (main.py:31955)
- _closing_branch_compare_html (main.py:33159)
- _origin_host (main.py:288)
- _sc_adjust_cell (main.py:6258)
- api_popose_po_export (main.py:10609)
- closing_cash_book_xlsx (main.py:34816)
- closing_changes_page (main.py:33714)
- closing_guide_file (main.py:35808)
- closing_image_delete (main.py:36230)
- closing_page (main.py:33228)
- master_daily_stocktake_export (main.py:10473)
- master_qr_generate_bulk (main.py:40650)
- master_survey_responses_export (main.py:18405)
- master_vendor_eval_export (main.py:15181)
- purchase_order_preview_export (main.py:40047)
- purchase_order_verify_export (main.py:40620)
- purchase_tracking_status_export (main.py:28011)
- safety_stock_compare_export (main.py:41338)
- safety_stock_compare_page (main.py:40995)
- safety_stock_tracking_export (main.py:25414)
- statement_check_export (main.py:44475)
- stock_closing_status_page (main.py:11492)

## vendor_evaluation_answer (8개 함수)

- eval_criteria_delete (main.py:21985)
- eval_criteria_option_delete (main.py:22048)
- master_vendor_eval_export (main.py:15181)
- master_vendor_eval_page (main.py:14931)
- vendor_eval_edit_page (main.py:14624)
- vendor_eval_edit_submit (main.py:14770)
- vendor_eval_history (main.py:14549)
- vendor_eval_submit (main.py:14478)

## vendor_evaluation_v2 (14개 함수)

- _vendor_eval_completed_target_count (main.py:417)
- master_vendor_eval_delete (main.py:15138)
- master_vendor_eval_delete_all (main.py:15156)
- master_vendor_eval_export (main.py:15181)
- master_vendor_eval_page (main.py:14931)
- master_vendor_eval_request_resubmit (main.py:15121)
- master_vendor_eval_summary (main.py:15245)
- vendor_eval_edit_page (main.py:14624)
- vendor_eval_edit_submit (main.py:14770)
- vendor_eval_history (main.py:14549)
- vendor_eval_page (main.py:14242)
- vendor_eval_reeval_next (main.py:14834)
- vendor_eval_reeval_start (main.py:14605)
- vendor_eval_submit (main.py:14478)

## vendor_master (8개 함수)

- _demo_purchase_rows (main.py:537)
- _process_vendor_master_csv_text (main.py:38898)
- _vendor_eval_target_vendor_count (main.py:410)
- init_db (main.py:2465)
- master_page (main.py:22705)
- vendor_master_add (main.py:15456)
- vendor_master_delete (main.py:15480)
- vendor_master_page (main.py:15360)
# 테이블별 사용 함수


## accounts (19개 함수)

- _create_device_auto_session (main.py:5364)
- _device_branch_choices (main.py:5255)
- _security_page_html (main.py:22053)
- add_branch (auth/login.py:170)
- authenticate (auth/login.py:282)
- auto_login (main.py:5687)
- delete_branch (auth/login.py:241)
- get_branches (auth/login.py:148)
- get_session (auth/login.py:359)
- init_auth_db (auth/login.py:53)
- master_notice_list (main.py:1209)
- master_security_issue_code (main.py:22217)
- master_stocktake_detail_page (main.py:28663)
- master_stocktake_page (main.py:28554)
- master_stocktake_result_page (main.py:28927)
- master_stocktake_result_resubmit (main.py:29112)
- master_stocktake_save (main.py:28879)
- master_view_as (main.py:22240)
- update_branch_account (auth/login.py:197)

## adjustment_log (5개 함수)

- _apply_hq_targets (main.py:73)
- adjust_delete_all_logs (main.py:13610)
- adjust_delete_logs (main.py:13583)
- adjust_get (main.py:13295)
- adjust_post (main.py:13546)

## auto_login_tokens (2개 함수)

- create_auto_login_token (auth/login.py:422)
- get_auto_login_info (auth/login.py:438)

## calendar (3개 함수)

- _cash_book_collect (main.py:33764)
- closing_cash_book_page (main.py:33945)
- closing_cash_book_xlsx (main.py:34067)

## cand (1개 함수)

- _po_get_unregistered_products (main.py:26387)

## cash_daily_movements (2개 함수)

- _closing_cash_carry (main.py:31661)
- _payment_upsert_cash_movement (main.py:30940)

## class (10개 함수)

- _closing_cash_html (main.py:31780)
- _po_verify_render_section (main.py:39593)
- closing_cash_book_page (main.py:33945)
- master_notice_detail (main.py:1432)
- master_notice_list (main.py:1209)
- notice_list_page (main.py:1031)
- purchase_order_product_settings_page (main.py:25267)
- safety_stock_compare_page (main.py:40200)
- safety_stock_page (main.py:40647)
- safety_stock_tracking_page (main.py:24812)

## closing_cash (5개 함수)

- _cash_book_collect (main.py:33764)
- _closing_cash_carry (main.py:31661)
- _closing_cash_load (main.py:31640)
- closing_cash_save (main.py:33633)
- closing_page (main.py:32479)

## closing_cash_lines (5개 함수)

- _cash_book_collect (main.py:33764)
- _closing_cash_carry (main.py:31661)
- _closing_cash_load (main.py:31640)
- closing_cash_save (main.py:33633)
- closing_page (main.py:32479)

## closing_change_records (1개 함수)

- _capture_closing_change_record (main.py:32942)

## closing_guide_files (4개 함수)

- _closing_guide_bar (main.py:32032)
- closing_guide_file (main.py:35059)
- closing_guide_upload (main.py:34923)
- closing_guide_view (main.py:34977)

## closing_issues (1개 함수)

- closing_save (main.py:34166)

## closing_memos (2개 함수)

- _closing_get_memos (main.py:31606)
- _closing_save_memo (main.py:31613)

## closing_row_orders (2개 함수)

- _closing_row_order (main.py:31330)
- closing_row_order_save (main.py:33478)

## closing_saves (8개 함수)

- _cl_notify_targets (main.py:36266)
- _closing_get_save (main.py:31597)
- _closing_verify_current (main.py:35731)
- _security_page_html (main.py:22053)
- closing_changes_page (main.py:32965)
- closing_page (main.py:32479)
- closing_save (main.py:34166)
- cron_closing_changes_capture (main.py:36620)

## collections (2개 함수)

- _capture_safety_stock_snapshot (main.py:24548)
- _closing_verify_day_diff (main.py:35765)

## cron_failure_log (3개 함수)

- _cron_last_failure (main.py:41376)
- cron_failure_log_page (main.py:41204)
- report_cron_failure (main.py:41166)

## daily_stocktake_drafts (2개 함수)

- api_daily_stocktake_draft_get (main.py:9613)
- api_daily_stocktake_draft_post (main.py:9653)

## daily_stocktake_lines (6개 함수)

- _dst_missing_items (main.py:9335)
- _dst_write_counts (main.py:9255)
- daily_stocktake_delete (main.py:9733)
- daily_stocktake_page (main.py:7476)
- init_db (main.py:2464)
- master_daily_stocktake_export (main.py:10062)

## daily_stocktake_saves (10개 함수)

- _dst_get_or_create_save (main.py:9230)
- _dst_write_counts (main.py:9255)
- api_daily_stocktake_status (main.py:9561)
- daily_stocktake_close (main.py:9435)
- daily_stocktake_delete (main.py:9733)
- daily_stocktake_page (main.py:7476)
- daily_stocktake_reopen (main.py:9512)
- init_db (main.py:2464)
- master_daily_stocktake_export (main.py:10062)
- master_daily_stocktake_page (main.py:9881)

## data (17개 함수)

- _closing_branch_compare_html (main.py:32410)
- _closing_receipt_form_html (main.py:33248)
- _closing_verify_compare_html (main.py:32331)
- closing_changes_page (main.py:32965)
- closing_page (main.py:32479)
- closing_payments_page (main.py:35528)
- closing_verify_page (main.py:35840)
- closing_verify_preview (main.py:35895)
- daily_stocktake_page (main.py:7476)
- daily_stocktake_test (main.py:9009)
- master_daily_stocktake_page (main.py:9881)
- purchase_order_preview_page (main.py:25003)
- purchase_order_settings_guide (main.py:26050)
- stock_closing_page (main.py:6180)
- stock_closing_status_page (main.py:11081)
- stock_closing_verify (main.py:6691)
- stock_closing_verify_sample (main.py:6912)

## datetime (94개 함수)

- _auto_safety_daily_stats (main.py:24074)
- _backfill_safety_stock_snapshots (main.py:24687)
- _capture_closing_change_record (main.py:32942)
- _capture_stock_reflect_record (main.py:36581)
- _capture_stock_snapshot_on_input (main.py:30645)
- _cash_book_collect (main.py:33764)
- _cleanup_orphan_inventory (main.py:27831)
- _cleanup_sales_retention (main.py:29606)
- _closing_cash_carry (main.py:31661)
- _closing_cash_html (main.py:31780)
- _compute_purchase_tracking_snapshot (main.py:36933)
- _compute_safety_recommendations (main.py:39943)
- _db_admin_collect_overview (main.py:22785)
- _demo_purchase_rows (main.py:537)
- _dst_validate_common (main.py:9356)
- _eod_alert_candidates (main.py:19513)
- _fallback_sweep_stale (main.py:28046)
- _fetch_and_process_purchase_records_csv (main.py:37137)
- _hours_ago (main.py:41387)
- _hq_today (main.py:68)
- _kst_now (main.py:39133)
- _kst_today (main.py:13813)
- _now (auth/device.py:25)
- _payment_backfill_snapshots (main.py:31153)
- _payment_cleanup_old_records (main.py:30274)
- _payment_freshness (main.py:30157)
- _payment_parse_kst_ts (main.py:30457)
- _payment_parse_s3_lm (main.py:30468)
- _payment_refresh_start_snapshot (main.py:30994)
- _receipt_ocr_backfill (main.py:34616)
- _safety_compare_load (main.py:40049)
- _safety_stock_dormant_sweep (main.py:24016)
- _sales_rolling_dates (main.py:29636)
- _sc_day_flows (main.py:5990)
- _sc_match_flows (main.py:6057)
- _scan_confirm_core (main.py:12789)
- _scan_get_core (main.py:12485)
- _scan_speed_hit (main.py:12978)
- _security_page_html (main.py:22053)
- _select_stocktake_items (main.py:28412)

## device_auth_pending (4개 함수)

- consume_pending_login (auth/device.py:320)
- create_pending_login (auth/device.py:292)
- get_pending_login (auth/device.py:308)
- increment_pending_attempt (auth/device.py:327)

## device_registration_codes (2개 함수)

- create_registration_code (auth/device.py:133)
- verify_registration_code (auth/device.py:152)

## email (3개 함수)

- _payment_freshness (main.py:30157)
- _payment_parse_s3_lm (main.py:30468)
- send_email (main.py:41110)

## eod_alert_exclusion (4개 함수)

- _eod_alert_candidates (main.py:19513)
- purchase_order_eod_exception_list (main.py:27185)
- purchase_order_eod_exception_save (main.py:27199)
- purchase_order_product_settings_page (main.py:25267)

## eod_alert_log (2개 함수)

- _eod_alert_candidates (main.py:19513)
- cron_send_eod_alert (main.py:19835)

## eval_criteria (11개 함수)

- eval_criteria_add (main.py:21518)
- eval_criteria_delete (main.py:21563)
- eval_criteria_option_add (main.py:21600)
- eval_criteria_page (main.py:21358)
- eval_criteria_toggle (main.py:21586)
- eval_criteria_update_info (main.py:21542)
- master_vendor_eval_export (main.py:14759)
- master_vendor_eval_page (main.py:14509)
- vendor_eval_edit_page (main.py:14202)
- vendor_eval_history (main.py:14127)
- vendor_eval_page (main.py:13820)

## eval_criteria_option (8개 함수)

- eval_criteria_option_add (main.py:21600)
- eval_criteria_option_delete (main.py:21626)
- eval_criteria_option_edit (main.py:21652)
- eval_criteria_page (main.py:21358)
- vendor_eval_edit_page (main.py:14202)
- vendor_eval_edit_submit (main.py:14348)
- vendor_eval_page (main.py:13820)
- vendor_eval_submit (main.py:14056)

## fallback_payloads (8개 함수)

- _fallback_discard (main.py:28031)
- _fallback_peek (main.py:28014)
- _fallback_put (main.py:27980)
- _fallback_sweep_stale (main.py:28046)
- _fallback_take (main.py:27995)
- _payment_live_local_health (main.py:30222)
- cron_fallback_status (main.py:37666)
- master_cron_manage_page (main.py:41396)

## fastapi (39개 함수)

- _dst_draft_scope (main.py:9593)
- _dst_parse_counts (main.py:9175)
- _dst_parse_locs (main.py:9203)
- _dst_validate_common (main.py:9356)
- _generate_app_icon (main.py:21801)
- api_daily_stocktake_draft_get (main.py:9613)
- api_daily_stocktake_draft_post (main.py:9653)
- api_daily_stocktake_status (main.py:9561)
- api_page_desc (main.py:9773)
- api_presence_heartbeat (main.py:9809)
- api_presence_list (main.py:9854)
- closing_guide_file (main.py:35059)
- closing_guide_official (main.py:35045)
- closing_image (main.py:34890)
- closing_notify_toggle (main.py:36468)
- closing_notify_toggle_branch (main.py:36493)
- closing_notify_toggle_branch_all (main.py:36515)
- closing_reminder_test (main.py:36550)
- daily_stocktake_close (main.py:9435)
- daily_stocktake_delete (main.py:9733)
- daily_stocktake_reopen (main.py:9512)
- daily_stocktake_save (main.py:9386)
- inquiry_photo (main.py:35390)
- pwa_manifest (main.py:21723)
- pwa_service_worker (main.py:21740)
- qr_download (main.py:11915)
- scan_probe (main.py:13210)
- stock_closing_notify_desc (main.py:10556)
- stock_closing_notify_toggle (main.py:10520)
- stock_closing_notify_toggle_branch (main.py:10587)
- stock_closing_notify_toggle_branch_all (main.py:10649)
- stock_closing_reminder_test (main.py:10979)
- stock_closing_request (main.py:10686)
- stock_closing_request_test (main.py:10941)
- stock_closing_save (main.py:7142)
- ui_fonts (main.py:21971)
- ui_mock_preview (main.py:21831)
- ui_preview (main.py:21873)
- ui_v2_css (main.py:21864)

## hq_bonus_log (2개 함수)

- _apply_hq_targets (main.py:73)
- init_db (main.py:2464)

## html (54개 함수)

- _cash_book_rows_html (main.py:33900)
- _cl_notify_panel (main.py:36400)
- _closing_box (main.py:32463)
- _closing_branch_compare_html (main.py:32410)
- _closing_cash_html (main.py:31780)
- _closing_compare_table_html (main.py:32215)
- _closing_guide_bar (main.py:32032)
- _closing_receipt_form_html (main.py:33248)
- _closing_stat_chip (main.py:31226)
- _closing_status_card (main.py:31216)
- _closing_verify_compare_html (main.py:32331)
- _closing_verify_example_html (main.py:35818)
- _device_profile_form_fields (main.py:5323)
- _device_verify_html (main.py:5526)
- _my_security_page (main.py:5588)
- _po_verify_export_form_html (main.py:39665)
- _po_verify_page_html (main.py:39627)
- _po_verify_render_section (main.py:39593)
- _purchase_record_status_badge (main.py:701)
- _security_page_html (main.py:22053)
- adjust_get (main.py:13295)
- closing_cash_book_page (main.py:33945)
- closing_changes_page (main.py:32965)
- closing_guide_view (main.py:34977)
- closing_page (main.py:32479)
- closing_payments_page (main.py:35528)
- closing_receipt_view (main.py:35425)
- closing_verify_page (main.py:35840)
- closing_verify_preview (main.py:35895)
- dashboard (main.py:11207)
- inquiry_page (main.py:35102)
- inventory_page (main.py:11517)
- master_cron_manage_page (main.py:41396)
- master_data_page (main.py:23367)
- master_inquiries_page (main.py:35279)
- master_login_history_page (main.py:18259)
- master_stocktake_result_page (main.py:28927)
- master_survey_responses_page (main.py:17457)
- master_vendor_eval_page (main.py:14509)
- master_webhook_send_log_page (main.py:18151)

## id (3개 함수)

- _stmt_detail_html (main.py:42581)
- master_db_admin_page (main.py:23129)
- purchase_tracking_status_page (main.py:27225)

## if (7개 함수)

- _capture_stock_reflect_record (main.py:36581)
- _ensure_closing_change_records (main.py:32933)
- cron_cleanup_old_data (main.py:820)
- ensure_rollup_tables (rollup_actuals.py:18)
- init_auth_db (auth/login.py:53)
- init_db (main.py:2464)
- init_device_auth_db (auth/device.py:54)

## in (3개 함수)

- _db_admin_build_metric_jobs (main.py:22707)
- _db_admin_collect_overview (main.py:22785)
- cron_cleanup_old_data (main.py:820)

## information_schema (1개 함수)

- _db_admin_collect_overview (main.py:22785)

## input (2개 함수)

- _closing_cash_html (main.py:31780)
- purchase_order_product_settings_page (main.py:25267)

## inquiries (5개 함수)

- inquiry_page (main.py:35102)
- inquiry_photo (main.py:35390)
- inquiry_submit (main.py:35185)
- master_inquiries_page (main.py:35279)
- master_inquiries_read (main.py:35364)

## inquiry_photos (3개 함수)

- inquiry_photo (main.py:35390)
- inquiry_submit (main.py:35185)
- master_inquiries_page (main.py:35279)

## inventory (22개 함수)

- _adjust_quantity_with_conn (main.py:12260)
- _capture_stock_snapshot_on_input (main.py:30645)
- _cleanup_orphan_inventory (main.py:27831)
- _daily_stocktake_items (main.py:7395)
- _dst_base_version (main.py:7373)
- _fetch_and_process_s3_csv (main.py:28061)
- _process_raw_upload (main.py:38416)
- _process_raw_upload_master (main.py:38237)
- _safety_stock_dormant_sweep (main.py:24016)
- _stock_closing_live_items (main.py:5851)
- _take_stock_snapshot (main.py:30689)
- api_qty (main.py:13625)
- cron_check_qr_raw_mismatch (main.py:19353)
- dashboard (main.py:11207)
- inventory_delete_selected (main.py:11683)
- inventory_page (main.py:11517)
- master_data_add (main.py:23538)
- master_data_upload (main.py:23586)
- master_stocktake_detail_page (main.py:28663)
- master_test_qr_raw_mismatch (main.py:20019)
- qr_init_upload (main.py:38932)
- qr_init_upload_ajax (main.py:38864)

## inventory_orphan_cleanup_log (2개 함수)

- _cleanup_orphan_inventory (main.py:27831)
- _log_row (main.py:27915)

## io (5개 함수)

- master_stocktake_result_export (main.py:29171)
- master_survey_target_list_upload (main.py:17773)
- purchase_order_product_master_upload (main.py:27020)
- safety_stock_compare_export (main.py:40543)
- safety_stock_upload (main.py:41008)

## items (22개 함수)

- _adjust_quantity_with_conn (main.py:12260)
- _demo_purchase_rows (main.py:537)
- _do_scan_and_log (main.py:12929)
- _fetch_and_process_s3_csv (main.py:28061)
- _process_raw_upload (main.py:38416)
- _process_raw_upload_master (main.py:38237)
- _scan_get_core (main.py:12485)
- adjust_get (main.py:13295)
- adjust_post (main.py:13546)
- generate_qr_image (main.py:11961)
- is_item_consumable (main.py:181)
- master_data_add (main.py:23538)
- master_data_delete_all (main.py:23673)
- master_data_delete_selected (main.py:23652)
- master_data_page (main.py:23367)
- master_data_upload (main.py:23586)
- master_page (main.py:22283)
- master_qr_generate_bulk (main.py:39855)
- qr_download (main.py:11915)
- qr_page (main.py:11984)
- scan_dup (main.py:12592)
- scan_post (main.py:13249)

## l (1개 함수)

- _sync_item_names_by_code (main.py:27780)

## login_history (2개 함수)

- create_session (auth/login.py:342)
- master_login_history_page (main.py:18259)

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

- master_notice_create (main.py:1408)
- master_notice_delete (main.py:1649)
- master_notice_detail (main.py:1432)
- master_notice_list (main.py:1209)
- master_notice_update (main.py:1624)
- notice_detail_page (main.py:1078)
- notice_list_page (main.py:1031)
- notice_popup_check (main.py:1152)

## notice_popup_dismiss (3개 함수)

- master_notice_delete (main.py:1649)
- notice_popup_check (main.py:1152)
- notice_popup_dismiss (main.py:1180)

## notice_read_log (6개 함수)

- master_notice_delete (main.py:1649)
- master_notice_detail (main.py:1432)
- master_notice_list (main.py:1209)
- notice_detail_page (main.py:1078)
- notice_list_page (main.py:1031)
- notice_mark_read (main.py:1131)

## notification_events (1개 함수)

- send_push_notification (main.py:972)

## on (1개 함수)

- init_db (main.py:2464)

## openpyxl (10개 함수)

- _build_po_verify_excel (main.py:39683)
- _build_purchase_order_excel (main.py:39163)
- _parse_sales_xlsx (main.py:29791)
- master_daily_stocktake_export (main.py:10062)
- master_stocktake_result_export (main.py:29171)
- master_survey_responses_export (main.py:17983)
- master_vendor_eval_export (main.py:14759)
- purchase_tracking_status_export (main.py:27558)
- safety_stock_compare_export (main.py:40543)
- statement_check_export (main.py:43646)

## order_cycle_vendor_rule (4개 함수)

- _compute_purchase_order_candidates (main.py:24117)
- purchase_order_product_settings_page (main.py:25267)
- purchase_order_vendor_rule_delete (main.py:27004)
- purchase_order_vendor_rule_save (main.py:26955)

## order_policy (1개 함수)

- _parse_order_cycle (main.py:26548)

## page_presence (2개 함수)

- api_presence_heartbeat (main.py:9809)
- api_presence_list (main.py:9854)

## payment_day_snapshots (9개 함수)

- _closing_load_all (main.py:31259)
- _payment_available_branch_names (main.py:31146)
- _payment_available_dates (main.py:31139)
- _payment_insert_snapshot (main.py:30954)
- _payment_refresh_start_snapshot (main.py:30994)
- _payment_rows_for_date (main.py:31100)
- _payment_snapshot_row (main.py:30971)
- _security_page_html (main.py:22053)
- cron_backfill_payment_snapshots (main.py:917)

## payment_records (23개 함수)

- _cash_book_collect (main.py:33764)
- _cl_notify_panel (main.py:36400)
- _cl_notify_targets (main.py:36266)
- _closing_cash_carry (main.py:31661)
- _closing_guess_guardians (main.py:31544)
- _closing_load_all (main.py:31259)
- _closing_mslot_groups (main.py:32309)
- _closing_payment_fingerprint (main.py:31367)
- _closing_resolve_branch (main.py:31239)
- _closing_verify_current (main.py:35731)
- _payment_available_branch_names (main.py:31146)
- _payment_available_dates (main.py:31139)
- _payment_backfill_snapshots (main.py:31153)
- _payment_capture_start_snapshot (main.py:31046)
- _payment_cleanup_old_records (main.py:30274)
- _payment_create_final_snapshots (main.py:31061)
- _payment_live_rows (main.py:30912)
- _payment_rows_for_date (main.py:31100)
- _save_payment_rows (main.py:30072)
- closing_changes_page (main.py:32965)
- closing_page (main.py:32479)
- cron_backfill_payment_snapshots (main.py:917)
- master_cron_manage_page (main.py:41396)

## payment_slot_state (1개 함수)

- _save_payment_rows (main.py:30072)

## payment_sync_log (9개 함수)

- _payment_cleanup_old_records (main.py:30274)
- _payment_live_local_health (main.py:30222)
- _payment_log_insert (main.py:30202)
- _payment_prev_success (main.py:30138)
- closing_page (main.py:32479)
- closing_verify_page (main.py:35840)
- cron_check_external_data_freshness (main.py:37610)
- cron_fallback_status (main.py:37666)
- master_cron_manage_page (main.py:41396)

## permission_template (2개 함수)

- get_permission_templates (auth/login.py:479)
- save_permission_template (auth/login.py:500)

## permission_template_item (2개 함수)

- get_template_items (auth/login.py:489)
- save_permission_template (auth/login.py:500)

## pg_stat_user_tables (1개 함수)

- _db_admin_collect_overview (main.py:22785)

## pil (4개 함수)

- _compress_image_for_teams_upload (main.py:21067)
- _generate_app_icon (main.py:21801)
- closing_upload (main.py:34807)
- generate_qr_bytes (main.py:11822)

## product_lead_time (1개 함수)

- _process_lead_time_upload (main.py:37040)

## product_master (31개 함수)

- _cleanup_orphan_inventory (main.py:27831)
- _compute_purchase_order_candidates (main.py:24117)
- _compute_purchase_tracking_snapshot (main.py:36933)
- _compute_safety_recommendations (main.py:39943)
- _daily_stocktake_pm_map (main.py:7320)
- _demo_purchase_rows (main.py:537)
- _eod_alert_candidates (main.py:19513)
- _fetch_and_process_purchase_records_csv (main.py:37137)
- _item_cost_map (rollup_actuals.py:109)
- _po_get_unregistered_products (main.py:26387)
- _po_load_product_info (main.py:39144)
- _po_resolve_item_code (main.py:27120)
- _po_verify_build_context (main.py:39476)
- _process_product_master_csv_text (main.py:37857)
- _process_purchase_records_upload (main.py:36834)
- _set_manual_safety_override (main.py:26564)
- _set_min_safety_qty (main.py:26521)
- _set_order_cycle (main.py:26587)
- _stmt_products (main.py:42307)
- init_db (main.py:2464)
- is_item_consumable (main.py:181)
- purchase_order_product_master_bulk_apply (main.py:26846)
- purchase_order_product_master_bulk_save (main.py:26750)
- purchase_order_product_master_hide (main.py:26908)
- purchase_order_product_master_register_new (main.py:26454)
- purchase_order_product_master_save (main.py:26648)
- purchase_order_product_master_unhide_item (main.py:26931)
- purchase_order_product_master_upload (main.py:27020)
- purchase_order_product_settings_page (main.py:25267)
- purchase_order_settings_guide (main.py:26050)
- purchase_tracking_page (main.py:23685)

## psycopg2 (1개 함수)

- _capture_safety_stock_snapshot (main.py:24548)

## pull_requests (4개 함수)

- _create_pull_request (main.py:37390)
- cron_pull_request_complete (main.py:37474)
- cron_pull_request_pending (main.py:37443)
- master_pull_request_status (main.py:41784)

## purchase_approvals (2개 함수)

- cron_upload_purchase_approvals (main.py:37501)
- master_purchase_approvals_data (main.py:41809)

## purchase_order_monthly_exception (5개 함수)

- _compute_purchase_order_candidates (main.py:24117)
- purchase_order_monthly_exception_list (main.py:27131)
- purchase_order_monthly_exception_save (main.py:27151)
- purchase_order_product_settings_page (main.py:25267)
- purchase_order_settings_guide (main.py:26050)

## purchase_records (19개 함수)

- _compute_purchase_order_candidates (main.py:24117)
- _compute_purchase_tracking_snapshot (main.py:36933)
- _daily_stocktake_pm_map (main.py:7320)
- _eod_alert_candidates (main.py:19513)
- _fetch_and_process_purchase_records_csv (main.py:37137)
- _po_get_unregistered_products (main.py:26387)
- _process_purchase_records_upload (main.py:36834)
- _safety_stock_dormant_sweep (main.py:24016)
- _stmt_fetch_orders (main.py:42396)
- cron_check_external_data_freshness (main.py:37610)
- cron_fallback_status (main.py:37666)
- fetch_new_purchase_records_since (main.py:676)
- fetch_purchase_records (main.py:621)
- init_db (main.py:2464)
- master_cron_manage_page (main.py:41396)
- purchase_tracking_page (main.py:23685)
- purchase_tracking_status_export (main.py:27558)
- purchase_tracking_status_page (main.py:27225)
- recompute_month (rollup_actuals.py:134)

## purchase_tracking_snapshot (4개 함수)

- _compute_purchase_tracking_snapshot (main.py:36933)
- purchase_tracking_history_page (main.py:27671)
- purchase_tracking_status_export (main.py:27558)
- purchase_tracking_status_page (main.py:27225)

## push_notification_settings (4개 함수)

- push_get_settings (main.py:2258)
- push_subscribe (main.py:2203)
- push_update_settings (main.py:2280)
- send_push_notification (main.py:972)

## push_subscriptions (4개 함수)

- push_get_settings (main.py:2258)
- push_subscribe (main.py:2203)
- push_update_settings (main.py:2280)
- send_push_notification (main.py:972)

## pypdf (1개 함수)

- _stmt_parse_pdf (main.py:42229)

## pywebpush (1개 함수)

- send_push_notification (main.py:972)

## qna_answer (7개 함수)

- master_qna_answer (main.py:2175)
- master_qna_delete (main.py:2162)
- master_qna_detail (main.py:2075)
- qna_delete (main.py:2011)
- qna_detail_page (main.py:1828)
- qna_edit_form (main.py:1907)
- qna_edit_submit (main.py:1978)

## qna_post (10개 함수)

- master_qna_answer (main.py:2175)
- master_qna_delete (main.py:2162)
- master_qna_detail (main.py:2075)
- master_qna_list (main.py:2036)
- qna_delete (main.py:2011)
- qna_detail_page (main.py:1828)
- qna_edit_form (main.py:1907)
- qna_edit_submit (main.py:1978)
- qna_list_page (main.py:1667)
- qna_write_submit (main.py:1774)

## qr_init_log (2개 함수)

- qr_init_upload (main.py:38932)
- qr_init_upload_ajax (main.py:38864)

## raw_inventory (25개 함수)

- _capture_stock_snapshot_on_input (main.py:30645)
- _cleanup_orphan_inventory (main.py:27831)
- _eod_alert_candidates (main.py:19513)
- _fetch_and_process_s3_csv (main.py:28061)
- _po_get_unregistered_products (main.py:26387)
- _process_raw_upload (main.py:38416)
- _process_raw_upload_master (main.py:38237)
- _raw_inventory_map_asof (main.py:24645)
- _select_stocktake_items (main.py:28412)
- _sync_item_names_by_code (main.py:27780)
- _take_stock_snapshot (main.py:30689)
- cron_check_external_data_freshness (main.py:37610)
- cron_fallback_status (main.py:37666)
- dashboard (main.py:11207)
- fetch_raw_inventory (main.py:5825)
- master_cron_manage_page (main.py:41396)
- master_data_add (main.py:23538)
- master_data_upload (main.py:23586)
- master_page (main.py:22283)
- master_stocktake_detail_page (main.py:28663)
- purchase_tracking_status_export (main.py:27558)
- purchase_tracking_status_page (main.py:27225)
- raw_branch_page (main.py:38616)
- raw_upload_clear (main.py:38592)
- raw_upload_page (main.py:25140)

## raw_inventory_history (3개 함수)

- _fetch_and_process_s3_csv (main.py:28061)
- _raw_inventory_map_asof (main.py:24645)
- stock_closing_verify (main.py:6691)

## raw_inventory_sync_state (5개 함수)

- _fetch_and_process_s3_csv (main.py:28061)
- cron_check_external_data_freshness (main.py:37610)
- cron_fallback_status (main.py:37666)
- dashboard (main.py:11207)
- master_cron_manage_page (main.py:41396)

## receipt_entries (4개 함수)

- _closing_load_all (main.py:31259)
- _closing_save_receipt_groups (main.py:32084)
- closing_receipt_page (main.py:33291)
- closing_receipt_save (main.py:33339)

## receipt_entry_lines (4개 함수)

- _closing_load_all (main.py:31259)
- _closing_save_receipt_groups (main.py:32084)
- closing_receipt_page (main.py:33291)
- closing_receipt_save (main.py:33339)

## receipt_images (8개 함수)

- _receipt_ocr_backfill (main.py:34616)
- closing_image (main.py:34890)
- closing_image_delete (main.py:35481)
- closing_page (main.py:32479)
- closing_receipt_view (main.py:35425)
- closing_upload (main.py:34807)
- init_db (main.py:2464)
- receipt_ocr_image (main.py:34719)

## receipt_ocr_corrections (1개 함수)

- _closing_save_receipt_groups (main.py:32084)

## receipt_ocr_jobs (7개 함수)

- _receipt_ocr_backfill (main.py:34616)
- _receipt_ocr_enqueue (main.py:34605)
- closing_page (main.py:32479)
- closing_upload (main.py:34807)
- receipt_ocr_claim (main.py:34665)
- receipt_ocr_image (main.py:34719)
- receipt_ocr_result (main.py:34744)

## receipt_ocr_parser (1개 함수)

- _receipt_ocr_clean_payload (main.py:34635)

## receipt_ocr_results (2개 함수)

- _closing_receipt_ocr_prefill (main.py:32162)
- receipt_ocr_result (main.py:34744)

## rollup_actuals (3개 함수)

- _rollup_dirty_quietly (main.py:36720)
- _save_sales_rows (main.py:29463)
- cron_rollup_monthly_actuals (main.py:36781)

## rollup_dirty_month (2개 함수)

- mark_rollup_dirty (rollup_actuals.py:79)
- rollup_months (rollup_actuals.py:215)

## safety_stock (12개 함수)

- _compute_purchase_order_candidates (main.py:24117)
- _compute_safety_recommendations (main.py:39943)
- _eod_alert_candidates (main.py:19513)
- _po_get_unregistered_products (main.py:26387)
- _po_verify_build_context (main.py:39476)
- _safety_stock_dormant_sweep (main.py:24016)
- safety_stock_compare_apply (main.py:40396)
- safety_stock_delete (main.py:41071)
- safety_stock_delete_all (main.py:41092)
- safety_stock_page (main.py:40647)
- safety_stock_save (main.py:40971)
- safety_stock_upload (main.py:41008)

## safety_stock_change_log (1개 함수)

- safety_stock_compare_apply (main.py:40396)

## safety_stock_daily_snapshot (5개 함수)

- _capture_safety_stock_snapshot (main.py:24548)
- _safety_tracking_fetch (main.py:24718)
- _safety_tracking_summary (main.py:24793)
- init_db (main.py:2464)
- safety_stock_tracking_page (main.py:24812)

## safety_stock_dormant (1개 함수)

- _safety_stock_dormant_sweep (main.py:24016)

## sales_excluded_summary (4개 함수)

- _cleanup_sales_retention (main.py:29606)
- _known_excluded_names (main.py:29430)
- _save_sales_excluded (main.py:29440)
- _sync_sales_records (main.py:29534)

## sales_item_alias (2개 함수)

- _sales_alias_map (main.py:29374)
- init_db (main.py:2464)

## sales_records (13개 함수)

- _auto_safety_daily_stats (main.py:24074)
- _cleanup_sales_retention (main.py:29606)
- _compute_safety_recommendations (main.py:39943)
- _eod_alert_candidates (main.py:19513)
- _safety_compare_load (main.py:40049)
- _safety_stock_dormant_sweep (main.py:24016)
- _save_sales_rows (main.py:29463)
- _sc_day_flows (main.py:5990)
- _sync_sales_records (main.py:29534)
- cron_check_external_data_freshness (main.py:37610)
- cron_fallback_status (main.py:37666)
- master_cron_manage_page (main.py:41396)
- recompute_month (rollup_actuals.py:134)

## scan_log (14개 함수)

- _do_scan_and_log (main.py:12929)
- _sc_day_flows (main.py:5990)
- _scan_confirm_core (main.py:12789)
- _scan_get_core (main.py:12485)
- _scan_speed_hit (main.py:12978)
- _stock_closing_live_items (main.py:5851)
- _today_scan_out_map (main.py:51)
- dashboard (main.py:11207)
- master_sc_estimate_test (main.py:6978)
- scan_done (main.py:13001)
- scan_log_delete (main.py:21673)
- scan_log_delete_all (main.py:21701)
- scan_log_page (main.py:13647)
- scan_post (main.py:13249)

## scan_pending_confirm (4개 함수)

- _scan_confirm_core (main.py:12789)
- _scan_get_core (main.py:12485)
- init_db (main.py:2464)
- scan_dup (main.py:12592)

## scan_probe_log (1개 함수)

- scan_probe (main.py:13210)

## scan_view_log (2개 함수)

- _scan_log_view (main.py:12364)
- scan_done (main.py:13001)

## sessions (9개 함수)

- _view_as_readonly_guard (main.py:237)
- create_session (auth/login.py:342)
- delete_session (auth/login.py:415)
- get_session (auth/login.py:359)
- init_auth_db (auth/login.py:53)
- master_view_as (main.py:22240)
- master_view_as_exit (main.py:22265)
- my_security_enroll (main.py:5645)
- revoke_device (auth/device.py:279)

## set (34개 함수)

- _apply_hq_targets (main.py:73)
- _capture_safety_stock_snapshot (main.py:24548)
- _compute_purchase_tracking_snapshot (main.py:36933)
- _dst_write_counts (main.py:9255)
- _fetch_and_process_purchase_records_csv (main.py:37137)
- _fetch_and_process_s3_csv (main.py:28061)
- _freshness_should_alert (main.py:37592)
- _payment_upsert_cash_movement (main.py:30940)
- _process_lead_time_upload (main.py:37040)
- _process_product_master_csv_text (main.py:37857)
- _process_purchase_records_upload (main.py:36834)
- _process_raw_upload (main.py:38416)
- _process_raw_upload_master (main.py:38237)
- _process_vendor_master_csv_text (main.py:38103)
- _sales_rolling_set_status (main.py:29647)
- api_daily_stocktake_draft_post (main.py:9653)
- api_presence_heartbeat (main.py:9809)
- closing_cash_save (main.py:33633)
- cron_upload_purchase_approvals (main.py:37501)
- mark_rollup_dirty (rollup_actuals.py:79)
- master_data_add (main.py:23538)
- master_data_upload (main.py:23586)
- master_survey_target_list_upload (main.py:17773)
- notice_popup_dismiss (main.py:1180)
- purchase_order_product_master_save (main.py:26648)
- purchase_order_product_master_upload (main.py:27020)
- qr_init_upload (main.py:38932)
- qr_init_upload_ajax (main.py:38864)
- receipt_ocr_result (main.py:34744)
- safety_stock_compare_apply (main.py:40396)
- safety_stock_save (main.py:40971)
- safety_stock_upload (main.py:41008)
- statement_check_alias_save (main.py:43797)
- upsert_suffix (db.py:81)

## sqlite_master (1개 함수)

- init_db (main.py:2464)

## starlette (1개 함수)

- _ui_v2_html_inject (main.py:338)

## statement_item_map (8개 함수)

- _stmt_alias_rows (main.py:42334)
- _stmt_import_file (main.py:43407)
- statement_check_alias_delete (main.py:43827)
- statement_check_alias_save (main.py:43797)
- statement_check_alias_update (main.py:43363)
- statement_check_aliases_page (main.py:43220)
- statement_check_export (main.py:43646)
- statement_check_save (main.py:43698)

## statement_rows (7개 함수)

- _stmt_compare (main.py:42453)
- _stmt_import_file (main.py:43407)
- statement_check_delete (main.py:43845)
- statement_check_export (main.py:43646)
- statement_check_month_page (main.py:43055)
- statement_check_page (main.py:43034)
- statement_check_save (main.py:43698)

## statement_uploads (8개 함수)

- _stmt_compare (main.py:42453)
- _stmt_detail_html (main.py:42581)
- _stmt_import_file (main.py:43407)
- statement_check_delete (main.py:43845)
- statement_check_export (main.py:43646)
- statement_check_month_page (main.py:43055)
- statement_check_page (main.py:43034)
- statement_check_save (main.py:43698)

## stock_closing_lines (6개 함수)

- _capture_stock_reflect_record (main.py:36581)
- init_db (main.py:2464)
- master_sc_estimate_test (main.py:6978)
- stock_closing_page (main.py:6180)
- stock_closing_save (main.py:7142)
- stock_closing_verify (main.py:6691)

## stock_closing_saves (11개 함수)

- _sc_mismatch_branches (main.py:10798)
- _sc_missing_branches (main.py:10758)
- _take_stock_snapshot (main.py:30689)
- cron_closing_changes_capture (main.py:36620)
- init_db (main.py:2464)
- master_sc_estimate_test (main.py:6978)
- stock_closing_page (main.py:6180)
- stock_closing_request (main.py:10686)
- stock_closing_save (main.py:7142)
- stock_closing_status_page (main.py:11081)
- stock_closing_verify (main.py:6691)

## stock_daily_snapshot (4개 함수)

- _capture_stock_snapshot_on_input (main.py:30645)
- _stock_closing_live_items (main.py:5851)
- _take_stock_snapshot (main.py:30689)
- stock_closing_save (main.py:7142)

## stock_reflect_records (1개 함수)

- _capture_stock_reflect_record (main.py:36581)

## stocktake_excluded_items (1개 함수)

- _select_stocktake_items (main.py:28412)

## stocktake_record (8개 함수)

- master_stocktake_detail_page (main.py:28663)
- master_stocktake_page (main.py:28554)
- master_stocktake_result_delete (main.py:29150)
- master_stocktake_result_export (main.py:29171)
- master_stocktake_result_page (main.py:28927)
- master_stocktake_result_resubmit (main.py:29112)
- master_stocktake_result_update (main.py:29084)
- master_stocktake_save (main.py:28879)

## stocktake_selection (4개 함수)

- _select_stocktake_items (main.py:28412)
- master_stocktake_detail_page (main.py:28663)
- master_stocktake_page (main.py:28554)
- master_stocktake_result_page (main.py:28927)

## style (15개 함수)

- _my_security_page (main.py:5588)
- _security_page_html (main.py:22053)
- _stmt_detail_html (main.py:42581)
- _stmt_list_html (main.py:42920)
- daily_stocktake_guide (main.py:8927)
- daily_stocktake_page (main.py:7476)
- master_cron_manage_page (main.py:41396)
- master_custom_channel_page (main.py:18782)
- master_qna_list (main.py:2036)
- master_stocktake_result_page (main.py:28927)
- purchase_order_new_product_guide (main.py:25940)
- purchase_order_product_settings_page (main.py:25267)
- qna_list_page (main.py:1667)
- statement_check_aliases_page (main.py:43220)
- statement_check_month_page (main.py:43055)

## survey (17개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19274)
- master_survey_answer_key_link (main.py:16406)
- master_survey_create (main.py:16533)
- master_survey_delete (main.py:16615)
- master_survey_duplicate (main.py:16626)
- master_survey_list_page (main.py:16095)
- master_survey_qr (main.py:16429)
- master_survey_questions_page (main.py:16707)
- master_survey_responses_export (main.py:17983)
- master_survey_responses_page (main.py:17457)
- master_survey_toggle (main.py:16570)
- master_survey_update_info (main.py:16583)
- survey_answer_key_page (main.py:16457)
- survey_edit_page (main.py:15819)
- survey_list_page (main.py:15075)
- survey_submit (main.py:15635)
- survey_write_page (main.py:15188)

## survey_answer (7개 함수)

- master_survey_question_delete (main.py:17435)
- master_survey_questions_page (main.py:16707)
- master_survey_responses_export (main.py:17983)
- master_survey_responses_page (main.py:17457)
- survey_edit_page (main.py:15819)
- survey_edit_submit (main.py:16037)
- survey_submit (main.py:15635)

## survey_question (14개 함수)

- master_survey_duplicate (main.py:16626)
- master_survey_list_page (main.py:16095)
- master_survey_question_delete (main.py:17435)
- master_survey_question_reorder (main.py:17330)
- master_survey_question_save (main.py:17254)
- master_survey_question_toggle (main.py:17421)
- master_survey_questions_page (main.py:16707)
- master_survey_responses_export (main.py:17983)
- master_survey_responses_page (main.py:17457)
- survey_answer_key_page (main.py:16457)
- survey_edit_page (main.py:15819)
- survey_edit_submit (main.py:16037)
- survey_submit (main.py:15635)
- survey_write_page (main.py:15188)

## survey_question_option (9개 함수)

- master_survey_duplicate (main.py:16626)
- master_survey_question_save (main.py:17254)
- master_survey_questions_page (main.py:16707)
- master_survey_responses_export (main.py:17983)
- master_survey_responses_page (main.py:17457)
- survey_answer_key_page (main.py:16457)
- survey_edit_page (main.py:15819)
- survey_submit (main.py:15635)
- survey_write_page (main.py:15188)

## survey_response (10개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19274)
- master_survey_list_page (main.py:16095)
- master_survey_responses_delete (main.py:17964)
- master_survey_responses_export (main.py:17983)
- master_survey_responses_page (main.py:17457)
- master_survey_responses_request_resubmit (main.py:17753)
- survey_edit_page (main.py:15819)
- survey_edit_submit (main.py:16037)
- survey_list_page (main.py:15075)
- survey_submit (main.py:15635)

## survey_score_legend (4개 함수)

- master_survey_create (main.py:16533)
- master_survey_duplicate (main.py:16626)
- survey_edit_page (main.py:15819)
- survey_write_page (main.py:15188)

## survey_section (8개 함수)

- master_survey_duplicate (main.py:16626)
- master_survey_question_reorder (main.py:17330)
- master_survey_questions_page (main.py:16707)
- master_survey_section_delete (main.py:17408)
- master_survey_section_save (main.py:17376)
- survey_answer_key_page (main.py:16457)
- survey_edit_page (main.py:15819)
- survey_write_page (main.py:15188)

## survey_target_list (5개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19274)
- master_survey_responses_export (main.py:17983)
- master_survey_responses_page (main.py:17457)
- master_survey_target_list_clear (main.py:17953)
- master_survey_target_list_upload (main.py:17773)

## system_settings (48개 함수)

- _apply_hq_targets (main.py:73)
- _cl_branch_on_set (main.py:36249)
- _cl_setting_on (main.py:36228)
- _cl_setting_set (main.py:36235)
- _compute_purchase_order_candidates (main.py:24117)
- _cron_failure_notifications_enabled (main.py:41152)
- _cron_job_enabled (main.py:41292)
- _cron_source_custom (main.py:41320)
- _freshness_should_alert (main.py:37592)
- _ns_teams_enabled (main.py:20265)
- _pagedesc_fetch (main.py:4105)
- _process_product_master_csv_text (main.py:37857)
- _process_vendor_master_csv_text (main.py:38103)
- _sales_rolling_set_status (main.py:29647)
- _sc_branch_on_set (main.py:10444)
- _sc_setting_on (main.py:10355)
- _sc_setting_text (main.py:10372)
- _scan_probe_enabled (main.py:13195)
- _select_stocktake_items (main.py:28412)
- _stocktake_send_announce (main.py:28361)
- api_page_desc (main.py:9773)
- closing_notify_toggle_branch_all (main.py:36515)
- column_defaults_save (main.py:4010)
- cron_check_new_purchase (main.py:19415)
- cron_check_qr_raw_mismatch (main.py:19353)
- cron_closing_reminder (main.py:36667)
- cron_fallback_status (main.py:37666)
- cron_send_eod_alert (main.py:19835)
- cron_send_unsubmitted_reminder (main.py:19201)
- cron_stock_closing_reminder (main.py:11017)
- master_cron_manage_page (main.py:41396)
- master_cron_manage_source_url (main.py:41873)
- master_cron_manage_toggle (main.py:41838)
- master_notification_settings_page (main.py:20194)
- master_teams_webhook_page (main.py:20380)
- master_test_eod_alert (main.py:19643)
- master_toggle_eod_alert (main.py:19720)
- master_toggle_eod_alert_test (main.py:19748)
- master_toggle_purchase_new_teams (main.py:20167)
- master_toggle_qr_raw_mismatch_teams (main.py:20140)

## tbody (1개 함수)

- _stmt_detail_html (main.py:42581)

## td (2개 함수)

- _closing_cash_html (main.py:31780)
- notice_list_page (main.py:1031)

## teams_custom_channel (5개 함수)

- cron_send_scheduled_messages (main.py:19155)
- master_custom_channel_add (main.py:19026)
- master_custom_channel_broadcast (main.py:19062)
- master_custom_channel_delete (main.py:19046)
- master_custom_channel_page (main.py:18782)

## teams_draft_message (4개 함수)

- master_draft_delete (main.py:21342)
- master_draft_list (main.py:21300)
- master_draft_save (main.py:21314)
- master_teams_webhook_page (main.py:20380)

## teams_scheduled_message (11개 함수)

- cron_send_scheduled_messages (main.py:19155)
- master_branch_schedule_add (main.py:21212)
- master_branch_schedule_delete (main.py:21287)
- master_branch_schedule_edit (main.py:21262)
- master_branch_schedule_list (main.py:21237)
- master_branch_schedule_toggle (main.py:21250)
- master_custom_channel_page (main.py:18782)
- master_schedule_add (main.py:19092)
- master_schedule_delete (main.py:19141)
- master_schedule_toggle (main.py:19126)
- master_teams_webhook_page (main.py:20380)

## teams_send_log (3개 함수)

- master_webhook_send_log_page (main.py:18151)
- send_teams_notification (main.py:5753)
- send_teams_notification_to_url (main.py:5708)

## teams_webhook (3개 함수)

- master_teams_webhook_page (main.py:20380)
- master_teams_webhook_save (main.py:21032)
- send_teams_notification (main.py:5753)

## trusted_devices (11개 함수)

- _my_security_page (main.py:5588)
- _retire_same_named_active_devices (main.py:5349)
- active_device_count (auth/device.py:239)
- create_trusted_device (auth/device.py:186)
- device_counts_by_login (auth/device.py:249)
- get_device_by_token (auth/device.py:210)
- get_session (auth/login.py:359)
- list_devices (auth/device.py:270)
- my_security_revoke (main.py:5674)
- revoke_device (auth/device.py:279)
- touch_device (auth/device.py:227)

## urllib (23개 함수)

- _build_scan_url (main.py:11809)
- _closing_back_url (main.py:31206)
- _closing_branch_compare_html (main.py:32410)
- _origin_host (main.py:288)
- _sc_adjust_cell (main.py:6150)
- api_popose_po_export (main.py:10198)
- closing_cash_book_xlsx (main.py:34067)
- closing_changes_page (main.py:32965)
- closing_guide_file (main.py:35059)
- closing_image_delete (main.py:35481)
- closing_page (main.py:32479)
- master_daily_stocktake_export (main.py:10062)
- master_qr_generate_bulk (main.py:39855)
- master_survey_responses_export (main.py:17983)
- master_vendor_eval_export (main.py:14759)
- purchase_order_preview_export (main.py:39252)
- purchase_order_verify_export (main.py:39825)
- purchase_tracking_status_export (main.py:27558)
- safety_stock_compare_export (main.py:40543)
- safety_stock_compare_page (main.py:40200)
- safety_stock_tracking_export (main.py:24962)
- statement_check_export (main.py:43646)
- stock_closing_status_page (main.py:11081)

## vendor_evaluation_answer (8개 함수)

- eval_criteria_delete (main.py:21563)
- eval_criteria_option_delete (main.py:21626)
- master_vendor_eval_export (main.py:14759)
- master_vendor_eval_page (main.py:14509)
- vendor_eval_edit_page (main.py:14202)
- vendor_eval_edit_submit (main.py:14348)
- vendor_eval_history (main.py:14127)
- vendor_eval_submit (main.py:14056)

## vendor_evaluation_v2 (14개 함수)

- _vendor_eval_completed_target_count (main.py:417)
- master_vendor_eval_delete (main.py:14716)
- master_vendor_eval_delete_all (main.py:14734)
- master_vendor_eval_export (main.py:14759)
- master_vendor_eval_page (main.py:14509)
- master_vendor_eval_request_resubmit (main.py:14699)
- master_vendor_eval_summary (main.py:14823)
- vendor_eval_edit_page (main.py:14202)
- vendor_eval_edit_submit (main.py:14348)
- vendor_eval_history (main.py:14127)
- vendor_eval_page (main.py:13820)
- vendor_eval_reeval_next (main.py:14412)
- vendor_eval_reeval_start (main.py:14183)
- vendor_eval_submit (main.py:14056)

## vendor_master (8개 함수)

- _demo_purchase_rows (main.py:537)
- _process_vendor_master_csv_text (main.py:38103)
- _vendor_eval_target_vendor_count (main.py:410)
- init_db (main.py:2464)
- master_page (main.py:22283)
- vendor_master_add (main.py:15034)
- vendor_master_delete (main.py:15058)
- vendor_master_page (main.py:14938)
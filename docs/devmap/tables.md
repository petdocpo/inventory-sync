# 테이블별 사용 함수


## accounts (19개 함수)

- _create_device_auto_session (main.py:5420)
- _device_branch_choices (main.py:5311)
- _security_page_html (main.py:22144)
- add_branch (auth/login.py:170)
- authenticate (auth/login.py:282)
- auto_login (main.py:5743)
- delete_branch (auth/login.py:241)
- get_branches (auth/login.py:148)
- get_session (auth/login.py:359)
- init_auth_db (auth/login.py:53)
- master_notice_list (main.py:1209)
- master_security_issue_code (main.py:22308)
- master_stocktake_detail_page (main.py:28754)
- master_stocktake_page (main.py:28645)
- master_stocktake_result_page (main.py:29018)
- master_stocktake_result_resubmit (main.py:29203)
- master_stocktake_save (main.py:28970)
- master_view_as (main.py:22331)
- update_branch_account (auth/login.py:197)

## adjustment_log (5개 함수)

- _apply_hq_targets (main.py:73)
- adjust_delete_all_logs (main.py:13701)
- adjust_delete_logs (main.py:13674)
- adjust_get (main.py:13386)
- adjust_post (main.py:13637)

## auto_login_tokens (2개 함수)

- create_auto_login_token (auth/login.py:422)
- get_auto_login_info (auth/login.py:438)

## calendar (3개 함수)

- _cash_book_collect (main.py:33855)
- closing_cash_book_page (main.py:34036)
- closing_cash_book_xlsx (main.py:34158)

## cand (1개 함수)

- _po_get_unregistered_products (main.py:26478)

## cash_daily_movements (2개 함수)

- _closing_cash_carry (main.py:31752)
- _payment_upsert_cash_movement (main.py:31031)

## class (10개 함수)

- _closing_cash_html (main.py:31871)
- _po_verify_render_section (main.py:39684)
- closing_cash_book_page (main.py:34036)
- master_notice_detail (main.py:1432)
- master_notice_list (main.py:1209)
- notice_list_page (main.py:1031)
- purchase_order_product_settings_page (main.py:25358)
- safety_stock_compare_page (main.py:40291)
- safety_stock_page (main.py:40738)
- safety_stock_tracking_page (main.py:24903)

## closing_cash (5개 함수)

- _cash_book_collect (main.py:33855)
- _closing_cash_carry (main.py:31752)
- _closing_cash_load (main.py:31731)
- closing_cash_save (main.py:33724)
- closing_page (main.py:32570)

## closing_cash_lines (5개 함수)

- _cash_book_collect (main.py:33855)
- _closing_cash_carry (main.py:31752)
- _closing_cash_load (main.py:31731)
- closing_cash_save (main.py:33724)
- closing_page (main.py:32570)

## closing_change_records (1개 함수)

- _capture_closing_change_record (main.py:33033)

## closing_guide_files (4개 함수)

- _closing_guide_bar (main.py:32123)
- closing_guide_file (main.py:35150)
- closing_guide_upload (main.py:35014)
- closing_guide_view (main.py:35068)

## closing_issues (1개 함수)

- closing_save (main.py:34257)

## closing_memos (2개 함수)

- _closing_get_memos (main.py:31697)
- _closing_save_memo (main.py:31704)

## closing_row_orders (2개 함수)

- _closing_row_order (main.py:31421)
- closing_row_order_save (main.py:33569)

## closing_saves (8개 함수)

- _cl_notify_targets (main.py:36357)
- _closing_get_save (main.py:31688)
- _closing_verify_current (main.py:35822)
- _security_page_html (main.py:22144)
- closing_changes_page (main.py:33056)
- closing_page (main.py:32570)
- closing_save (main.py:34257)
- cron_closing_changes_capture (main.py:36711)

## collections (2개 함수)

- _capture_safety_stock_snapshot (main.py:24639)
- _closing_verify_day_diff (main.py:35856)

## cron_failure_log (3개 함수)

- _cron_last_failure (main.py:41467)
- cron_failure_log_page (main.py:41295)
- report_cron_failure (main.py:41257)

## daily_stocktake_drafts (4개 함수)

- api_daily_stocktake_draft_get (main.py:9704)
- api_daily_stocktake_draft_post (main.py:9744)
- daily_stocktake_close (main.py:9520)
- daily_stocktake_save (main.py:9464)

## daily_stocktake_lines (6개 함수)

- _dst_missing_items (main.py:9413)
- _dst_write_counts (main.py:9326)
- daily_stocktake_delete (main.py:9824)
- daily_stocktake_page (main.py:7532)
- init_db (main.py:2464)
- master_daily_stocktake_export (main.py:10153)

## daily_stocktake_saves (10개 함수)

- _dst_get_or_create_save (main.py:9301)
- _dst_write_counts (main.py:9326)
- api_daily_stocktake_status (main.py:9652)
- daily_stocktake_close (main.py:9520)
- daily_stocktake_delete (main.py:9824)
- daily_stocktake_page (main.py:7532)
- daily_stocktake_reopen (main.py:9603)
- init_db (main.py:2464)
- master_daily_stocktake_export (main.py:10153)
- master_daily_stocktake_page (main.py:9972)

## data (17개 함수)

- _closing_branch_compare_html (main.py:32501)
- _closing_receipt_form_html (main.py:33339)
- _closing_verify_compare_html (main.py:32422)
- closing_changes_page (main.py:33056)
- closing_page (main.py:32570)
- closing_payments_page (main.py:35619)
- closing_verify_page (main.py:35931)
- closing_verify_preview (main.py:35986)
- daily_stocktake_page (main.py:7532)
- daily_stocktake_test (main.py:9080)
- master_daily_stocktake_page (main.py:9972)
- purchase_order_preview_page (main.py:25094)
- purchase_order_settings_guide (main.py:26141)
- stock_closing_page (main.py:6236)
- stock_closing_status_page (main.py:11172)
- stock_closing_verify (main.py:6747)
- stock_closing_verify_sample (main.py:6968)

## datetime (94개 함수)

- _auto_safety_daily_stats (main.py:24165)
- _backfill_safety_stock_snapshots (main.py:24778)
- _capture_closing_change_record (main.py:33033)
- _capture_stock_reflect_record (main.py:36672)
- _capture_stock_snapshot_on_input (main.py:30736)
- _cash_book_collect (main.py:33855)
- _cleanup_orphan_inventory (main.py:27922)
- _cleanup_sales_retention (main.py:29697)
- _closing_cash_carry (main.py:31752)
- _closing_cash_html (main.py:31871)
- _compute_purchase_tracking_snapshot (main.py:37024)
- _compute_safety_recommendations (main.py:40034)
- _db_admin_collect_overview (main.py:22876)
- _demo_purchase_rows (main.py:537)
- _dst_validate_common (main.py:9434)
- _eod_alert_candidates (main.py:19604)
- _fallback_sweep_stale (main.py:28137)
- _fetch_and_process_purchase_records_csv (main.py:37228)
- _hours_ago (main.py:41478)
- _hq_today (main.py:68)
- _kst_now (main.py:39224)
- _kst_today (main.py:13904)
- _now (auth/device.py:25)
- _payment_backfill_snapshots (main.py:31244)
- _payment_cleanup_old_records (main.py:30365)
- _payment_freshness (main.py:30248)
- _payment_parse_kst_ts (main.py:30548)
- _payment_parse_s3_lm (main.py:30559)
- _payment_refresh_start_snapshot (main.py:31085)
- _receipt_ocr_backfill (main.py:34707)
- _safety_compare_load (main.py:40140)
- _safety_stock_dormant_sweep (main.py:24107)
- _sales_rolling_dates (main.py:29727)
- _sc_day_flows (main.py:6046)
- _sc_match_flows (main.py:6113)
- _scan_confirm_core (main.py:12880)
- _scan_get_core (main.py:12576)
- _scan_speed_hit (main.py:13069)
- _security_page_html (main.py:22144)
- _select_stocktake_items (main.py:28503)

## device_auth_pending (4개 함수)

- consume_pending_login (auth/device.py:320)
- create_pending_login (auth/device.py:292)
- get_pending_login (auth/device.py:308)
- increment_pending_attempt (auth/device.py:327)

## device_registration_codes (2개 함수)

- create_registration_code (auth/device.py:133)
- verify_registration_code (auth/device.py:152)

## email (3개 함수)

- _payment_freshness (main.py:30248)
- _payment_parse_s3_lm (main.py:30559)
- send_email (main.py:41201)

## eod_alert_exclusion (4개 함수)

- _eod_alert_candidates (main.py:19604)
- purchase_order_eod_exception_list (main.py:27276)
- purchase_order_eod_exception_save (main.py:27290)
- purchase_order_product_settings_page (main.py:25358)

## eod_alert_log (2개 함수)

- _eod_alert_candidates (main.py:19604)
- cron_send_eod_alert (main.py:19926)

## eval_criteria (11개 함수)

- eval_criteria_add (main.py:21609)
- eval_criteria_delete (main.py:21654)
- eval_criteria_option_add (main.py:21691)
- eval_criteria_page (main.py:21449)
- eval_criteria_toggle (main.py:21677)
- eval_criteria_update_info (main.py:21633)
- master_vendor_eval_export (main.py:14850)
- master_vendor_eval_page (main.py:14600)
- vendor_eval_edit_page (main.py:14293)
- vendor_eval_history (main.py:14218)
- vendor_eval_page (main.py:13911)

## eval_criteria_option (8개 함수)

- eval_criteria_option_add (main.py:21691)
- eval_criteria_option_delete (main.py:21717)
- eval_criteria_option_edit (main.py:21743)
- eval_criteria_page (main.py:21449)
- vendor_eval_edit_page (main.py:14293)
- vendor_eval_edit_submit (main.py:14439)
- vendor_eval_page (main.py:13911)
- vendor_eval_submit (main.py:14147)

## fallback_payloads (8개 함수)

- _fallback_discard (main.py:28122)
- _fallback_peek (main.py:28105)
- _fallback_put (main.py:28071)
- _fallback_sweep_stale (main.py:28137)
- _fallback_take (main.py:28086)
- _payment_live_local_health (main.py:30313)
- cron_fallback_status (main.py:37757)
- master_cron_manage_page (main.py:41487)

## fastapi (39개 함수)

- _dst_draft_scope (main.py:9684)
- _dst_parse_counts (main.py:9246)
- _dst_parse_locs (main.py:9274)
- _dst_validate_common (main.py:9434)
- _generate_app_icon (main.py:21892)
- api_daily_stocktake_draft_get (main.py:9704)
- api_daily_stocktake_draft_post (main.py:9744)
- api_daily_stocktake_status (main.py:9652)
- api_page_desc (main.py:9864)
- api_presence_heartbeat (main.py:9900)
- api_presence_list (main.py:9945)
- closing_guide_file (main.py:35150)
- closing_guide_official (main.py:35136)
- closing_image (main.py:34981)
- closing_notify_toggle (main.py:36559)
- closing_notify_toggle_branch (main.py:36584)
- closing_notify_toggle_branch_all (main.py:36606)
- closing_reminder_test (main.py:36641)
- daily_stocktake_close (main.py:9520)
- daily_stocktake_delete (main.py:9824)
- daily_stocktake_reopen (main.py:9603)
- daily_stocktake_save (main.py:9464)
- inquiry_photo (main.py:35481)
- pwa_manifest (main.py:21814)
- pwa_service_worker (main.py:21831)
- qr_download (main.py:12006)
- scan_probe (main.py:13301)
- stock_closing_notify_desc (main.py:10647)
- stock_closing_notify_toggle (main.py:10611)
- stock_closing_notify_toggle_branch (main.py:10678)
- stock_closing_notify_toggle_branch_all (main.py:10740)
- stock_closing_reminder_test (main.py:11070)
- stock_closing_request (main.py:10777)
- stock_closing_request_test (main.py:11032)
- stock_closing_save (main.py:7198)
- ui_fonts (main.py:22062)
- ui_mock_preview (main.py:21922)
- ui_preview (main.py:21964)
- ui_v2_css (main.py:21955)

## hq_bonus_log (2개 함수)

- _apply_hq_targets (main.py:73)
- init_db (main.py:2464)

## html (54개 함수)

- _cash_book_rows_html (main.py:33991)
- _cl_notify_panel (main.py:36491)
- _closing_box (main.py:32554)
- _closing_branch_compare_html (main.py:32501)
- _closing_cash_html (main.py:31871)
- _closing_compare_table_html (main.py:32306)
- _closing_guide_bar (main.py:32123)
- _closing_receipt_form_html (main.py:33339)
- _closing_stat_chip (main.py:31317)
- _closing_status_card (main.py:31307)
- _closing_verify_compare_html (main.py:32422)
- _closing_verify_example_html (main.py:35909)
- _device_profile_form_fields (main.py:5379)
- _device_verify_html (main.py:5582)
- _my_security_page (main.py:5644)
- _po_verify_export_form_html (main.py:39756)
- _po_verify_page_html (main.py:39718)
- _po_verify_render_section (main.py:39684)
- _purchase_record_status_badge (main.py:701)
- _security_page_html (main.py:22144)
- adjust_get (main.py:13386)
- closing_cash_book_page (main.py:34036)
- closing_changes_page (main.py:33056)
- closing_guide_view (main.py:35068)
- closing_page (main.py:32570)
- closing_payments_page (main.py:35619)
- closing_receipt_view (main.py:35516)
- closing_verify_page (main.py:35931)
- closing_verify_preview (main.py:35986)
- dashboard (main.py:11298)
- inquiry_page (main.py:35193)
- inventory_page (main.py:11608)
- master_cron_manage_page (main.py:41487)
- master_data_page (main.py:23458)
- master_inquiries_page (main.py:35370)
- master_login_history_page (main.py:18350)
- master_stocktake_result_page (main.py:29018)
- master_survey_responses_page (main.py:17548)
- master_vendor_eval_page (main.py:14600)
- master_webhook_send_log_page (main.py:18242)

## id (3개 함수)

- _stmt_detail_html (main.py:42672)
- master_db_admin_page (main.py:23220)
- purchase_tracking_status_page (main.py:27316)

## if (7개 함수)

- _capture_stock_reflect_record (main.py:36672)
- _ensure_closing_change_records (main.py:33024)
- cron_cleanup_old_data (main.py:820)
- ensure_rollup_tables (rollup_actuals.py:18)
- init_auth_db (auth/login.py:53)
- init_db (main.py:2464)
- init_device_auth_db (auth/device.py:54)

## in (3개 함수)

- _db_admin_build_metric_jobs (main.py:22798)
- _db_admin_collect_overview (main.py:22876)
- cron_cleanup_old_data (main.py:820)

## information_schema (1개 함수)

- _db_admin_collect_overview (main.py:22876)

## input (2개 함수)

- _closing_cash_html (main.py:31871)
- purchase_order_product_settings_page (main.py:25358)

## inquiries (5개 함수)

- inquiry_page (main.py:35193)
- inquiry_photo (main.py:35481)
- inquiry_submit (main.py:35276)
- master_inquiries_page (main.py:35370)
- master_inquiries_read (main.py:35455)

## inquiry_photos (3개 함수)

- inquiry_photo (main.py:35481)
- inquiry_submit (main.py:35276)
- master_inquiries_page (main.py:35370)

## inventory (22개 함수)

- _adjust_quantity_with_conn (main.py:12351)
- _capture_stock_snapshot_on_input (main.py:30736)
- _cleanup_orphan_inventory (main.py:27922)
- _daily_stocktake_items (main.py:7451)
- _dst_base_version (main.py:7429)
- _fetch_and_process_s3_csv (main.py:28152)
- _process_raw_upload (main.py:38507)
- _process_raw_upload_master (main.py:38328)
- _safety_stock_dormant_sweep (main.py:24107)
- _stock_closing_live_items (main.py:5907)
- _take_stock_snapshot (main.py:30780)
- api_qty (main.py:13716)
- cron_check_qr_raw_mismatch (main.py:19444)
- dashboard (main.py:11298)
- inventory_delete_selected (main.py:11774)
- inventory_page (main.py:11608)
- master_data_add (main.py:23629)
- master_data_upload (main.py:23677)
- master_stocktake_detail_page (main.py:28754)
- master_test_qr_raw_mismatch (main.py:20110)
- qr_init_upload (main.py:39023)
- qr_init_upload_ajax (main.py:38955)

## inventory_orphan_cleanup_log (2개 함수)

- _cleanup_orphan_inventory (main.py:27922)
- _log_row (main.py:28006)

## io (5개 함수)

- master_stocktake_result_export (main.py:29262)
- master_survey_target_list_upload (main.py:17864)
- purchase_order_product_master_upload (main.py:27111)
- safety_stock_compare_export (main.py:40634)
- safety_stock_upload (main.py:41099)

## items (22개 함수)

- _adjust_quantity_with_conn (main.py:12351)
- _demo_purchase_rows (main.py:537)
- _do_scan_and_log (main.py:13020)
- _fetch_and_process_s3_csv (main.py:28152)
- _process_raw_upload (main.py:38507)
- _process_raw_upload_master (main.py:38328)
- _scan_get_core (main.py:12576)
- adjust_get (main.py:13386)
- adjust_post (main.py:13637)
- generate_qr_image (main.py:12052)
- is_item_consumable (main.py:181)
- master_data_add (main.py:23629)
- master_data_delete_all (main.py:23764)
- master_data_delete_selected (main.py:23743)
- master_data_page (main.py:23458)
- master_data_upload (main.py:23677)
- master_page (main.py:22374)
- master_qr_generate_bulk (main.py:39946)
- qr_download (main.py:12006)
- qr_page (main.py:12075)
- scan_dup (main.py:12683)
- scan_post (main.py:13340)

## l (1개 함수)

- _sync_item_names_by_code (main.py:27871)

## login_history (2개 함수)

- create_session (auth/login.py:342)
- master_login_history_page (main.py:18350)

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

- _build_po_verify_excel (main.py:39774)
- _build_purchase_order_excel (main.py:39254)
- _parse_sales_xlsx (main.py:29882)
- master_daily_stocktake_export (main.py:10153)
- master_stocktake_result_export (main.py:29262)
- master_survey_responses_export (main.py:18074)
- master_vendor_eval_export (main.py:14850)
- purchase_tracking_status_export (main.py:27649)
- safety_stock_compare_export (main.py:40634)
- statement_check_export (main.py:43737)

## order_cycle_vendor_rule (4개 함수)

- _compute_purchase_order_candidates (main.py:24208)
- purchase_order_product_settings_page (main.py:25358)
- purchase_order_vendor_rule_delete (main.py:27095)
- purchase_order_vendor_rule_save (main.py:27046)

## order_policy (1개 함수)

- _parse_order_cycle (main.py:26639)

## page_presence (2개 함수)

- api_presence_heartbeat (main.py:9900)
- api_presence_list (main.py:9945)

## payment_day_snapshots (9개 함수)

- _closing_load_all (main.py:31350)
- _payment_available_branch_names (main.py:31237)
- _payment_available_dates (main.py:31230)
- _payment_insert_snapshot (main.py:31045)
- _payment_refresh_start_snapshot (main.py:31085)
- _payment_rows_for_date (main.py:31191)
- _payment_snapshot_row (main.py:31062)
- _security_page_html (main.py:22144)
- cron_backfill_payment_snapshots (main.py:917)

## payment_records (23개 함수)

- _cash_book_collect (main.py:33855)
- _cl_notify_panel (main.py:36491)
- _cl_notify_targets (main.py:36357)
- _closing_cash_carry (main.py:31752)
- _closing_guess_guardians (main.py:31635)
- _closing_load_all (main.py:31350)
- _closing_mslot_groups (main.py:32400)
- _closing_payment_fingerprint (main.py:31458)
- _closing_resolve_branch (main.py:31330)
- _closing_verify_current (main.py:35822)
- _payment_available_branch_names (main.py:31237)
- _payment_available_dates (main.py:31230)
- _payment_backfill_snapshots (main.py:31244)
- _payment_capture_start_snapshot (main.py:31137)
- _payment_cleanup_old_records (main.py:30365)
- _payment_create_final_snapshots (main.py:31152)
- _payment_live_rows (main.py:31003)
- _payment_rows_for_date (main.py:31191)
- _save_payment_rows (main.py:30163)
- closing_changes_page (main.py:33056)
- closing_page (main.py:32570)
- cron_backfill_payment_snapshots (main.py:917)
- master_cron_manage_page (main.py:41487)

## payment_slot_state (1개 함수)

- _save_payment_rows (main.py:30163)

## payment_sync_log (9개 함수)

- _payment_cleanup_old_records (main.py:30365)
- _payment_live_local_health (main.py:30313)
- _payment_log_insert (main.py:30293)
- _payment_prev_success (main.py:30229)
- closing_page (main.py:32570)
- closing_verify_page (main.py:35931)
- cron_check_external_data_freshness (main.py:37701)
- cron_fallback_status (main.py:37757)
- master_cron_manage_page (main.py:41487)

## permission_template (2개 함수)

- get_permission_templates (auth/login.py:479)
- save_permission_template (auth/login.py:500)

## permission_template_item (2개 함수)

- get_template_items (auth/login.py:489)
- save_permission_template (auth/login.py:500)

## pg_stat_user_tables (1개 함수)

- _db_admin_collect_overview (main.py:22876)

## pil (4개 함수)

- _compress_image_for_teams_upload (main.py:21158)
- _generate_app_icon (main.py:21892)
- closing_upload (main.py:34898)
- generate_qr_bytes (main.py:11913)

## product_lead_time (1개 함수)

- _process_lead_time_upload (main.py:37131)

## product_master (31개 함수)

- _cleanup_orphan_inventory (main.py:27922)
- _compute_purchase_order_candidates (main.py:24208)
- _compute_purchase_tracking_snapshot (main.py:37024)
- _compute_safety_recommendations (main.py:40034)
- _daily_stocktake_pm_map (main.py:7376)
- _demo_purchase_rows (main.py:537)
- _eod_alert_candidates (main.py:19604)
- _fetch_and_process_purchase_records_csv (main.py:37228)
- _item_cost_map (rollup_actuals.py:109)
- _po_get_unregistered_products (main.py:26478)
- _po_load_product_info (main.py:39235)
- _po_resolve_item_code (main.py:27211)
- _po_verify_build_context (main.py:39567)
- _process_product_master_csv_text (main.py:37948)
- _process_purchase_records_upload (main.py:36925)
- _set_manual_safety_override (main.py:26655)
- _set_min_safety_qty (main.py:26612)
- _set_order_cycle (main.py:26678)
- _stmt_products (main.py:42398)
- init_db (main.py:2464)
- is_item_consumable (main.py:181)
- purchase_order_product_master_bulk_apply (main.py:26937)
- purchase_order_product_master_bulk_save (main.py:26841)
- purchase_order_product_master_hide (main.py:26999)
- purchase_order_product_master_register_new (main.py:26545)
- purchase_order_product_master_save (main.py:26739)
- purchase_order_product_master_unhide_item (main.py:27022)
- purchase_order_product_master_upload (main.py:27111)
- purchase_order_product_settings_page (main.py:25358)
- purchase_order_settings_guide (main.py:26141)
- purchase_tracking_page (main.py:23776)

## psycopg2 (1개 함수)

- _capture_safety_stock_snapshot (main.py:24639)

## pull_requests (4개 함수)

- _create_pull_request (main.py:37481)
- cron_pull_request_complete (main.py:37565)
- cron_pull_request_pending (main.py:37534)
- master_pull_request_status (main.py:41875)

## purchase_approvals (2개 함수)

- cron_upload_purchase_approvals (main.py:37592)
- master_purchase_approvals_data (main.py:41900)

## purchase_order_monthly_exception (5개 함수)

- _compute_purchase_order_candidates (main.py:24208)
- purchase_order_monthly_exception_list (main.py:27222)
- purchase_order_monthly_exception_save (main.py:27242)
- purchase_order_product_settings_page (main.py:25358)
- purchase_order_settings_guide (main.py:26141)

## purchase_records (19개 함수)

- _compute_purchase_order_candidates (main.py:24208)
- _compute_purchase_tracking_snapshot (main.py:37024)
- _daily_stocktake_pm_map (main.py:7376)
- _eod_alert_candidates (main.py:19604)
- _fetch_and_process_purchase_records_csv (main.py:37228)
- _po_get_unregistered_products (main.py:26478)
- _process_purchase_records_upload (main.py:36925)
- _safety_stock_dormant_sweep (main.py:24107)
- _stmt_fetch_orders (main.py:42487)
- cron_check_external_data_freshness (main.py:37701)
- cron_fallback_status (main.py:37757)
- fetch_new_purchase_records_since (main.py:676)
- fetch_purchase_records (main.py:621)
- init_db (main.py:2464)
- master_cron_manage_page (main.py:41487)
- purchase_tracking_page (main.py:23776)
- purchase_tracking_status_export (main.py:27649)
- purchase_tracking_status_page (main.py:27316)
- recompute_month (rollup_actuals.py:134)

## purchase_tracking_snapshot (4개 함수)

- _compute_purchase_tracking_snapshot (main.py:37024)
- purchase_tracking_history_page (main.py:27762)
- purchase_tracking_status_export (main.py:27649)
- purchase_tracking_status_page (main.py:27316)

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

- _stmt_parse_pdf (main.py:42320)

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

- qr_init_upload (main.py:39023)
- qr_init_upload_ajax (main.py:38955)

## raw_inventory (25개 함수)

- _capture_stock_snapshot_on_input (main.py:30736)
- _cleanup_orphan_inventory (main.py:27922)
- _eod_alert_candidates (main.py:19604)
- _fetch_and_process_s3_csv (main.py:28152)
- _po_get_unregistered_products (main.py:26478)
- _process_raw_upload (main.py:38507)
- _process_raw_upload_master (main.py:38328)
- _raw_inventory_map_asof (main.py:24736)
- _select_stocktake_items (main.py:28503)
- _sync_item_names_by_code (main.py:27871)
- _take_stock_snapshot (main.py:30780)
- cron_check_external_data_freshness (main.py:37701)
- cron_fallback_status (main.py:37757)
- dashboard (main.py:11298)
- fetch_raw_inventory (main.py:5881)
- master_cron_manage_page (main.py:41487)
- master_data_add (main.py:23629)
- master_data_upload (main.py:23677)
- master_page (main.py:22374)
- master_stocktake_detail_page (main.py:28754)
- purchase_tracking_status_export (main.py:27649)
- purchase_tracking_status_page (main.py:27316)
- raw_branch_page (main.py:38707)
- raw_upload_clear (main.py:38683)
- raw_upload_page (main.py:25231)

## raw_inventory_history (3개 함수)

- _fetch_and_process_s3_csv (main.py:28152)
- _raw_inventory_map_asof (main.py:24736)
- stock_closing_verify (main.py:6747)

## raw_inventory_sync_state (5개 함수)

- _fetch_and_process_s3_csv (main.py:28152)
- cron_check_external_data_freshness (main.py:37701)
- cron_fallback_status (main.py:37757)
- dashboard (main.py:11298)
- master_cron_manage_page (main.py:41487)

## receipt_entries (4개 함수)

- _closing_load_all (main.py:31350)
- _closing_save_receipt_groups (main.py:32175)
- closing_receipt_page (main.py:33382)
- closing_receipt_save (main.py:33430)

## receipt_entry_lines (4개 함수)

- _closing_load_all (main.py:31350)
- _closing_save_receipt_groups (main.py:32175)
- closing_receipt_page (main.py:33382)
- closing_receipt_save (main.py:33430)

## receipt_images (8개 함수)

- _receipt_ocr_backfill (main.py:34707)
- closing_image (main.py:34981)
- closing_image_delete (main.py:35572)
- closing_page (main.py:32570)
- closing_receipt_view (main.py:35516)
- closing_upload (main.py:34898)
- init_db (main.py:2464)
- receipt_ocr_image (main.py:34810)

## receipt_ocr_corrections (1개 함수)

- _closing_save_receipt_groups (main.py:32175)

## receipt_ocr_jobs (7개 함수)

- _receipt_ocr_backfill (main.py:34707)
- _receipt_ocr_enqueue (main.py:34696)
- closing_page (main.py:32570)
- closing_upload (main.py:34898)
- receipt_ocr_claim (main.py:34756)
- receipt_ocr_image (main.py:34810)
- receipt_ocr_result (main.py:34835)

## receipt_ocr_parser (1개 함수)

- _receipt_ocr_clean_payload (main.py:34726)

## receipt_ocr_results (2개 함수)

- _closing_receipt_ocr_prefill (main.py:32253)
- receipt_ocr_result (main.py:34835)

## rollup_actuals (3개 함수)

- _rollup_dirty_quietly (main.py:36811)
- _save_sales_rows (main.py:29554)
- cron_rollup_monthly_actuals (main.py:36872)

## rollup_dirty_month (2개 함수)

- mark_rollup_dirty (rollup_actuals.py:79)
- rollup_months (rollup_actuals.py:215)

## safety_stock (12개 함수)

- _compute_purchase_order_candidates (main.py:24208)
- _compute_safety_recommendations (main.py:40034)
- _eod_alert_candidates (main.py:19604)
- _po_get_unregistered_products (main.py:26478)
- _po_verify_build_context (main.py:39567)
- _safety_stock_dormant_sweep (main.py:24107)
- safety_stock_compare_apply (main.py:40487)
- safety_stock_delete (main.py:41162)
- safety_stock_delete_all (main.py:41183)
- safety_stock_page (main.py:40738)
- safety_stock_save (main.py:41062)
- safety_stock_upload (main.py:41099)

## safety_stock_change_log (1개 함수)

- safety_stock_compare_apply (main.py:40487)

## safety_stock_daily_snapshot (5개 함수)

- _capture_safety_stock_snapshot (main.py:24639)
- _safety_tracking_fetch (main.py:24809)
- _safety_tracking_summary (main.py:24884)
- init_db (main.py:2464)
- safety_stock_tracking_page (main.py:24903)

## safety_stock_dormant (1개 함수)

- _safety_stock_dormant_sweep (main.py:24107)

## sales_excluded_summary (4개 함수)

- _cleanup_sales_retention (main.py:29697)
- _known_excluded_names (main.py:29521)
- _save_sales_excluded (main.py:29531)
- _sync_sales_records (main.py:29625)

## sales_item_alias (2개 함수)

- _sales_alias_map (main.py:29465)
- init_db (main.py:2464)

## sales_records (13개 함수)

- _auto_safety_daily_stats (main.py:24165)
- _cleanup_sales_retention (main.py:29697)
- _compute_safety_recommendations (main.py:40034)
- _eod_alert_candidates (main.py:19604)
- _safety_compare_load (main.py:40140)
- _safety_stock_dormant_sweep (main.py:24107)
- _save_sales_rows (main.py:29554)
- _sc_day_flows (main.py:6046)
- _sync_sales_records (main.py:29625)
- cron_check_external_data_freshness (main.py:37701)
- cron_fallback_status (main.py:37757)
- master_cron_manage_page (main.py:41487)
- recompute_month (rollup_actuals.py:134)

## scan_log (14개 함수)

- _do_scan_and_log (main.py:13020)
- _sc_day_flows (main.py:6046)
- _scan_confirm_core (main.py:12880)
- _scan_get_core (main.py:12576)
- _scan_speed_hit (main.py:13069)
- _stock_closing_live_items (main.py:5907)
- _today_scan_out_map (main.py:51)
- dashboard (main.py:11298)
- master_sc_estimate_test (main.py:7034)
- scan_done (main.py:13092)
- scan_log_delete (main.py:21764)
- scan_log_delete_all (main.py:21792)
- scan_log_page (main.py:13738)
- scan_post (main.py:13340)

## scan_pending_confirm (4개 함수)

- _scan_confirm_core (main.py:12880)
- _scan_get_core (main.py:12576)
- init_db (main.py:2464)
- scan_dup (main.py:12683)

## scan_probe_log (1개 함수)

- scan_probe (main.py:13301)

## scan_view_log (2개 함수)

- _scan_log_view (main.py:12455)
- scan_done (main.py:13092)

## sessions (9개 함수)

- _view_as_readonly_guard (main.py:237)
- create_session (auth/login.py:342)
- delete_session (auth/login.py:415)
- get_session (auth/login.py:359)
- init_auth_db (auth/login.py:53)
- master_view_as (main.py:22331)
- master_view_as_exit (main.py:22356)
- my_security_enroll (main.py:5701)
- revoke_device (auth/device.py:279)

## set (34개 함수)

- _apply_hq_targets (main.py:73)
- _capture_safety_stock_snapshot (main.py:24639)
- _compute_purchase_tracking_snapshot (main.py:37024)
- _dst_write_counts (main.py:9326)
- _fetch_and_process_purchase_records_csv (main.py:37228)
- _fetch_and_process_s3_csv (main.py:28152)
- _freshness_should_alert (main.py:37683)
- _payment_upsert_cash_movement (main.py:31031)
- _process_lead_time_upload (main.py:37131)
- _process_product_master_csv_text (main.py:37948)
- _process_purchase_records_upload (main.py:36925)
- _process_raw_upload (main.py:38507)
- _process_raw_upload_master (main.py:38328)
- _process_vendor_master_csv_text (main.py:38194)
- _sales_rolling_set_status (main.py:29738)
- api_daily_stocktake_draft_post (main.py:9744)
- api_presence_heartbeat (main.py:9900)
- closing_cash_save (main.py:33724)
- cron_upload_purchase_approvals (main.py:37592)
- mark_rollup_dirty (rollup_actuals.py:79)
- master_data_add (main.py:23629)
- master_data_upload (main.py:23677)
- master_survey_target_list_upload (main.py:17864)
- notice_popup_dismiss (main.py:1180)
- purchase_order_product_master_save (main.py:26739)
- purchase_order_product_master_upload (main.py:27111)
- qr_init_upload (main.py:39023)
- qr_init_upload_ajax (main.py:38955)
- receipt_ocr_result (main.py:34835)
- safety_stock_compare_apply (main.py:40487)
- safety_stock_save (main.py:41062)
- safety_stock_upload (main.py:41099)
- statement_check_alias_save (main.py:43888)
- upsert_suffix (db.py:81)

## sqlite_master (1개 함수)

- init_db (main.py:2464)

## starlette (1개 함수)

- _ui_v2_html_inject (main.py:338)

## statement_item_map (8개 함수)

- _stmt_alias_rows (main.py:42425)
- _stmt_import_file (main.py:43498)
- statement_check_alias_delete (main.py:43918)
- statement_check_alias_save (main.py:43888)
- statement_check_alias_update (main.py:43454)
- statement_check_aliases_page (main.py:43311)
- statement_check_export (main.py:43737)
- statement_check_save (main.py:43789)

## statement_rows (7개 함수)

- _stmt_compare (main.py:42544)
- _stmt_import_file (main.py:43498)
- statement_check_delete (main.py:43936)
- statement_check_export (main.py:43737)
- statement_check_month_page (main.py:43146)
- statement_check_page (main.py:43125)
- statement_check_save (main.py:43789)

## statement_uploads (8개 함수)

- _stmt_compare (main.py:42544)
- _stmt_detail_html (main.py:42672)
- _stmt_import_file (main.py:43498)
- statement_check_delete (main.py:43936)
- statement_check_export (main.py:43737)
- statement_check_month_page (main.py:43146)
- statement_check_page (main.py:43125)
- statement_check_save (main.py:43789)

## stock_closing_lines (6개 함수)

- _capture_stock_reflect_record (main.py:36672)
- init_db (main.py:2464)
- master_sc_estimate_test (main.py:7034)
- stock_closing_page (main.py:6236)
- stock_closing_save (main.py:7198)
- stock_closing_verify (main.py:6747)

## stock_closing_saves (11개 함수)

- _sc_mismatch_branches (main.py:10889)
- _sc_missing_branches (main.py:10849)
- _take_stock_snapshot (main.py:30780)
- cron_closing_changes_capture (main.py:36711)
- init_db (main.py:2464)
- master_sc_estimate_test (main.py:7034)
- stock_closing_page (main.py:6236)
- stock_closing_request (main.py:10777)
- stock_closing_save (main.py:7198)
- stock_closing_status_page (main.py:11172)
- stock_closing_verify (main.py:6747)

## stock_daily_snapshot (4개 함수)

- _capture_stock_snapshot_on_input (main.py:30736)
- _stock_closing_live_items (main.py:5907)
- _take_stock_snapshot (main.py:30780)
- stock_closing_save (main.py:7198)

## stock_reflect_records (1개 함수)

- _capture_stock_reflect_record (main.py:36672)

## stocktake_excluded_items (1개 함수)

- _select_stocktake_items (main.py:28503)

## stocktake_record (8개 함수)

- master_stocktake_detail_page (main.py:28754)
- master_stocktake_page (main.py:28645)
- master_stocktake_result_delete (main.py:29241)
- master_stocktake_result_export (main.py:29262)
- master_stocktake_result_page (main.py:29018)
- master_stocktake_result_resubmit (main.py:29203)
- master_stocktake_result_update (main.py:29175)
- master_stocktake_save (main.py:28970)

## stocktake_selection (4개 함수)

- _select_stocktake_items (main.py:28503)
- master_stocktake_detail_page (main.py:28754)
- master_stocktake_page (main.py:28645)
- master_stocktake_result_page (main.py:29018)

## style (15개 함수)

- _my_security_page (main.py:5644)
- _security_page_html (main.py:22144)
- _stmt_detail_html (main.py:42672)
- _stmt_list_html (main.py:43011)
- daily_stocktake_guide (main.py:8998)
- daily_stocktake_page (main.py:7532)
- master_cron_manage_page (main.py:41487)
- master_custom_channel_page (main.py:18873)
- master_qna_list (main.py:2036)
- master_stocktake_result_page (main.py:29018)
- purchase_order_new_product_guide (main.py:26031)
- purchase_order_product_settings_page (main.py:25358)
- qna_list_page (main.py:1667)
- statement_check_aliases_page (main.py:43311)
- statement_check_month_page (main.py:43146)

## survey (17개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19365)
- master_survey_answer_key_link (main.py:16497)
- master_survey_create (main.py:16624)
- master_survey_delete (main.py:16706)
- master_survey_duplicate (main.py:16717)
- master_survey_list_page (main.py:16186)
- master_survey_qr (main.py:16520)
- master_survey_questions_page (main.py:16798)
- master_survey_responses_export (main.py:18074)
- master_survey_responses_page (main.py:17548)
- master_survey_toggle (main.py:16661)
- master_survey_update_info (main.py:16674)
- survey_answer_key_page (main.py:16548)
- survey_edit_page (main.py:15910)
- survey_list_page (main.py:15166)
- survey_submit (main.py:15726)
- survey_write_page (main.py:15279)

## survey_answer (7개 함수)

- master_survey_question_delete (main.py:17526)
- master_survey_questions_page (main.py:16798)
- master_survey_responses_export (main.py:18074)
- master_survey_responses_page (main.py:17548)
- survey_edit_page (main.py:15910)
- survey_edit_submit (main.py:16128)
- survey_submit (main.py:15726)

## survey_question (14개 함수)

- master_survey_duplicate (main.py:16717)
- master_survey_list_page (main.py:16186)
- master_survey_question_delete (main.py:17526)
- master_survey_question_reorder (main.py:17421)
- master_survey_question_save (main.py:17345)
- master_survey_question_toggle (main.py:17512)
- master_survey_questions_page (main.py:16798)
- master_survey_responses_export (main.py:18074)
- master_survey_responses_page (main.py:17548)
- survey_answer_key_page (main.py:16548)
- survey_edit_page (main.py:15910)
- survey_edit_submit (main.py:16128)
- survey_submit (main.py:15726)
- survey_write_page (main.py:15279)

## survey_question_option (9개 함수)

- master_survey_duplicate (main.py:16717)
- master_survey_question_save (main.py:17345)
- master_survey_questions_page (main.py:16798)
- master_survey_responses_export (main.py:18074)
- master_survey_responses_page (main.py:17548)
- survey_answer_key_page (main.py:16548)
- survey_edit_page (main.py:15910)
- survey_submit (main.py:15726)
- survey_write_page (main.py:15279)

## survey_response (10개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19365)
- master_survey_list_page (main.py:16186)
- master_survey_responses_delete (main.py:18055)
- master_survey_responses_export (main.py:18074)
- master_survey_responses_page (main.py:17548)
- master_survey_responses_request_resubmit (main.py:17844)
- survey_edit_page (main.py:15910)
- survey_edit_submit (main.py:16128)
- survey_list_page (main.py:15166)
- survey_submit (main.py:15726)

## survey_score_legend (4개 함수)

- master_survey_create (main.py:16624)
- master_survey_duplicate (main.py:16717)
- survey_edit_page (main.py:15910)
- survey_write_page (main.py:15279)

## survey_section (8개 함수)

- master_survey_duplicate (main.py:16717)
- master_survey_question_reorder (main.py:17421)
- master_survey_questions_page (main.py:16798)
- master_survey_section_delete (main.py:17499)
- master_survey_section_save (main.py:17467)
- survey_answer_key_page (main.py:16548)
- survey_edit_page (main.py:15910)
- survey_write_page (main.py:15279)

## survey_target_list (5개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19365)
- master_survey_responses_export (main.py:18074)
- master_survey_responses_page (main.py:17548)
- master_survey_target_list_clear (main.py:18044)
- master_survey_target_list_upload (main.py:17864)

## system_settings (48개 함수)

- _apply_hq_targets (main.py:73)
- _cl_branch_on_set (main.py:36340)
- _cl_setting_on (main.py:36319)
- _cl_setting_set (main.py:36326)
- _compute_purchase_order_candidates (main.py:24208)
- _cron_failure_notifications_enabled (main.py:41243)
- _cron_job_enabled (main.py:41383)
- _cron_source_custom (main.py:41411)
- _freshness_should_alert (main.py:37683)
- _ns_teams_enabled (main.py:20356)
- _pagedesc_fetch (main.py:4135)
- _process_product_master_csv_text (main.py:37948)
- _process_vendor_master_csv_text (main.py:38194)
- _sales_rolling_set_status (main.py:29738)
- _sc_branch_on_set (main.py:10535)
- _sc_setting_on (main.py:10446)
- _sc_setting_text (main.py:10463)
- _scan_probe_enabled (main.py:13286)
- _select_stocktake_items (main.py:28503)
- _stocktake_send_announce (main.py:28452)
- api_page_desc (main.py:9864)
- closing_notify_toggle_branch_all (main.py:36606)
- column_defaults_save (main.py:4040)
- cron_check_new_purchase (main.py:19506)
- cron_check_qr_raw_mismatch (main.py:19444)
- cron_closing_reminder (main.py:36758)
- cron_fallback_status (main.py:37757)
- cron_send_eod_alert (main.py:19926)
- cron_send_unsubmitted_reminder (main.py:19292)
- cron_stock_closing_reminder (main.py:11108)
- master_cron_manage_page (main.py:41487)
- master_cron_manage_source_url (main.py:41964)
- master_cron_manage_toggle (main.py:41929)
- master_notification_settings_page (main.py:20285)
- master_teams_webhook_page (main.py:20471)
- master_test_eod_alert (main.py:19734)
- master_toggle_eod_alert (main.py:19811)
- master_toggle_eod_alert_test (main.py:19839)
- master_toggle_purchase_new_teams (main.py:20258)
- master_toggle_qr_raw_mismatch_teams (main.py:20231)

## tbody (1개 함수)

- _stmt_detail_html (main.py:42672)

## td (2개 함수)

- _closing_cash_html (main.py:31871)
- notice_list_page (main.py:1031)

## teams_custom_channel (5개 함수)

- cron_send_scheduled_messages (main.py:19246)
- master_custom_channel_add (main.py:19117)
- master_custom_channel_broadcast (main.py:19153)
- master_custom_channel_delete (main.py:19137)
- master_custom_channel_page (main.py:18873)

## teams_draft_message (4개 함수)

- master_draft_delete (main.py:21433)
- master_draft_list (main.py:21391)
- master_draft_save (main.py:21405)
- master_teams_webhook_page (main.py:20471)

## teams_scheduled_message (11개 함수)

- cron_send_scheduled_messages (main.py:19246)
- master_branch_schedule_add (main.py:21303)
- master_branch_schedule_delete (main.py:21378)
- master_branch_schedule_edit (main.py:21353)
- master_branch_schedule_list (main.py:21328)
- master_branch_schedule_toggle (main.py:21341)
- master_custom_channel_page (main.py:18873)
- master_schedule_add (main.py:19183)
- master_schedule_delete (main.py:19232)
- master_schedule_toggle (main.py:19217)
- master_teams_webhook_page (main.py:20471)

## teams_send_log (3개 함수)

- master_webhook_send_log_page (main.py:18242)
- send_teams_notification (main.py:5809)
- send_teams_notification_to_url (main.py:5764)

## teams_webhook (3개 함수)

- master_teams_webhook_page (main.py:20471)
- master_teams_webhook_save (main.py:21123)
- send_teams_notification (main.py:5809)

## trusted_devices (11개 함수)

- _my_security_page (main.py:5644)
- _retire_same_named_active_devices (main.py:5405)
- active_device_count (auth/device.py:239)
- create_trusted_device (auth/device.py:186)
- device_counts_by_login (auth/device.py:249)
- get_device_by_token (auth/device.py:210)
- get_session (auth/login.py:359)
- list_devices (auth/device.py:270)
- my_security_revoke (main.py:5730)
- revoke_device (auth/device.py:279)
- touch_device (auth/device.py:227)

## urllib (23개 함수)

- _build_scan_url (main.py:11900)
- _closing_back_url (main.py:31297)
- _closing_branch_compare_html (main.py:32501)
- _origin_host (main.py:288)
- _sc_adjust_cell (main.py:6206)
- api_popose_po_export (main.py:10289)
- closing_cash_book_xlsx (main.py:34158)
- closing_changes_page (main.py:33056)
- closing_guide_file (main.py:35150)
- closing_image_delete (main.py:35572)
- closing_page (main.py:32570)
- master_daily_stocktake_export (main.py:10153)
- master_qr_generate_bulk (main.py:39946)
- master_survey_responses_export (main.py:18074)
- master_vendor_eval_export (main.py:14850)
- purchase_order_preview_export (main.py:39343)
- purchase_order_verify_export (main.py:39916)
- purchase_tracking_status_export (main.py:27649)
- safety_stock_compare_export (main.py:40634)
- safety_stock_compare_page (main.py:40291)
- safety_stock_tracking_export (main.py:25053)
- statement_check_export (main.py:43737)
- stock_closing_status_page (main.py:11172)

## vendor_evaluation_answer (8개 함수)

- eval_criteria_delete (main.py:21654)
- eval_criteria_option_delete (main.py:21717)
- master_vendor_eval_export (main.py:14850)
- master_vendor_eval_page (main.py:14600)
- vendor_eval_edit_page (main.py:14293)
- vendor_eval_edit_submit (main.py:14439)
- vendor_eval_history (main.py:14218)
- vendor_eval_submit (main.py:14147)

## vendor_evaluation_v2 (14개 함수)

- _vendor_eval_completed_target_count (main.py:417)
- master_vendor_eval_delete (main.py:14807)
- master_vendor_eval_delete_all (main.py:14825)
- master_vendor_eval_export (main.py:14850)
- master_vendor_eval_page (main.py:14600)
- master_vendor_eval_request_resubmit (main.py:14790)
- master_vendor_eval_summary (main.py:14914)
- vendor_eval_edit_page (main.py:14293)
- vendor_eval_edit_submit (main.py:14439)
- vendor_eval_history (main.py:14218)
- vendor_eval_page (main.py:13911)
- vendor_eval_reeval_next (main.py:14503)
- vendor_eval_reeval_start (main.py:14274)
- vendor_eval_submit (main.py:14147)

## vendor_master (8개 함수)

- _demo_purchase_rows (main.py:537)
- _process_vendor_master_csv_text (main.py:38194)
- _vendor_eval_target_vendor_count (main.py:410)
- init_db (main.py:2464)
- master_page (main.py:22374)
- vendor_master_add (main.py:15125)
- vendor_master_delete (main.py:15149)
- vendor_master_page (main.py:15029)
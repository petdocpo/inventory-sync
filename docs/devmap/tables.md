# 테이블별 사용 함수


## accounts (19개 함수)

- _create_device_auto_session (main.py:5345)
- _device_branch_choices (main.py:5236)
- _security_page_html (main.py:22023)
- add_branch (auth/login.py:170)
- authenticate (auth/login.py:282)
- auto_login (main.py:5662)
- delete_branch (auth/login.py:241)
- get_branches (auth/login.py:148)
- get_session (auth/login.py:359)
- init_auth_db (auth/login.py:53)
- master_notice_list (main.py:1209)
- master_security_issue_code (main.py:22175)
- master_stocktake_detail_page (main.py:28630)
- master_stocktake_page (main.py:28521)
- master_stocktake_result_page (main.py:28894)
- master_stocktake_result_resubmit (main.py:29079)
- master_stocktake_save (main.py:28846)
- master_view_as (main.py:22198)
- update_branch_account (auth/login.py:197)

## adjustment_log (5개 함수)

- _apply_hq_targets (main.py:73)
- adjust_delete_all_logs (main.py:13585)
- adjust_delete_logs (main.py:13558)
- adjust_get (main.py:13270)
- adjust_post (main.py:13521)

## auto_login_tokens (2개 함수)

- create_auto_login_token (auth/login.py:422)
- get_auto_login_info (auth/login.py:438)

## calendar (3개 함수)

- _cash_book_collect (main.py:33731)
- closing_cash_book_page (main.py:33912)
- closing_cash_book_xlsx (main.py:34034)

## cand (1개 함수)

- _po_get_unregistered_products (main.py:26354)

## cash_daily_movements (2개 함수)

- _closing_cash_carry (main.py:31628)
- _payment_upsert_cash_movement (main.py:30907)

## class (10개 함수)

- _closing_cash_html (main.py:31747)
- _po_verify_render_section (main.py:39560)
- closing_cash_book_page (main.py:33912)
- master_notice_detail (main.py:1432)
- master_notice_list (main.py:1209)
- notice_list_page (main.py:1031)
- purchase_order_product_settings_page (main.py:25234)
- safety_stock_compare_page (main.py:40167)
- safety_stock_page (main.py:40614)
- safety_stock_tracking_page (main.py:24779)

## closing_cash (5개 함수)

- _cash_book_collect (main.py:33731)
- _closing_cash_carry (main.py:31628)
- _closing_cash_load (main.py:31607)
- closing_cash_save (main.py:33600)
- closing_page (main.py:32446)

## closing_cash_lines (5개 함수)

- _cash_book_collect (main.py:33731)
- _closing_cash_carry (main.py:31628)
- _closing_cash_load (main.py:31607)
- closing_cash_save (main.py:33600)
- closing_page (main.py:32446)

## closing_change_records (1개 함수)

- _capture_closing_change_record (main.py:32909)

## closing_guide_files (4개 함수)

- _closing_guide_bar (main.py:31999)
- closing_guide_file (main.py:35026)
- closing_guide_upload (main.py:34890)
- closing_guide_view (main.py:34944)

## closing_issues (1개 함수)

- closing_save (main.py:34133)

## closing_memos (2개 함수)

- _closing_get_memos (main.py:31573)
- _closing_save_memo (main.py:31580)

## closing_row_orders (2개 함수)

- _closing_row_order (main.py:31297)
- closing_row_order_save (main.py:33445)

## closing_saves (8개 함수)

- _cl_notify_targets (main.py:36233)
- _closing_get_save (main.py:31564)
- _closing_verify_current (main.py:35698)
- _security_page_html (main.py:22023)
- closing_changes_page (main.py:32932)
- closing_page (main.py:32446)
- closing_save (main.py:34133)
- cron_closing_changes_capture (main.py:36587)

## collections (2개 함수)

- _capture_safety_stock_snapshot (main.py:24515)
- _closing_verify_day_diff (main.py:35732)

## cron_failure_log (3개 함수)

- _cron_last_failure (main.py:41343)
- cron_failure_log_page (main.py:41171)
- report_cron_failure (main.py:41133)

## daily_stocktake_drafts (2개 함수)

- api_daily_stocktake_draft_get (main.py:9588)
- api_daily_stocktake_draft_post (main.py:9628)

## daily_stocktake_lines (6개 함수)

- _dst_missing_items (main.py:9310)
- _dst_write_counts (main.py:9230)
- daily_stocktake_delete (main.py:9708)
- daily_stocktake_page (main.py:7451)
- init_db (main.py:2464)
- master_daily_stocktake_export (main.py:10037)

## daily_stocktake_saves (10개 함수)

- _dst_get_or_create_save (main.py:9205)
- _dst_write_counts (main.py:9230)
- api_daily_stocktake_status (main.py:9536)
- daily_stocktake_close (main.py:9410)
- daily_stocktake_delete (main.py:9708)
- daily_stocktake_page (main.py:7451)
- daily_stocktake_reopen (main.py:9487)
- init_db (main.py:2464)
- master_daily_stocktake_export (main.py:10037)
- master_daily_stocktake_page (main.py:9856)

## data (17개 함수)

- _closing_branch_compare_html (main.py:32377)
- _closing_receipt_form_html (main.py:33215)
- _closing_verify_compare_html (main.py:32298)
- closing_changes_page (main.py:32932)
- closing_page (main.py:32446)
- closing_payments_page (main.py:35495)
- closing_verify_page (main.py:35807)
- closing_verify_preview (main.py:35862)
- daily_stocktake_page (main.py:7451)
- daily_stocktake_test (main.py:8984)
- master_daily_stocktake_page (main.py:9856)
- purchase_order_preview_page (main.py:24970)
- purchase_order_settings_guide (main.py:26017)
- stock_closing_page (main.py:6155)
- stock_closing_status_page (main.py:11056)
- stock_closing_verify (main.py:6666)
- stock_closing_verify_sample (main.py:6887)

## datetime (94개 함수)

- _auto_safety_daily_stats (main.py:24041)
- _backfill_safety_stock_snapshots (main.py:24654)
- _capture_closing_change_record (main.py:32909)
- _capture_stock_reflect_record (main.py:36548)
- _capture_stock_snapshot_on_input (main.py:30612)
- _cash_book_collect (main.py:33731)
- _cleanup_orphan_inventory (main.py:27798)
- _cleanup_sales_retention (main.py:29573)
- _closing_cash_carry (main.py:31628)
- _closing_cash_html (main.py:31747)
- _compute_purchase_tracking_snapshot (main.py:36900)
- _compute_safety_recommendations (main.py:39910)
- _db_admin_collect_overview (main.py:22752)
- _demo_purchase_rows (main.py:537)
- _dst_validate_common (main.py:9331)
- _eod_alert_candidates (main.py:19483)
- _fallback_sweep_stale (main.py:28013)
- _fetch_and_process_purchase_records_csv (main.py:37104)
- _hours_ago (main.py:41354)
- _hq_today (main.py:68)
- _kst_now (main.py:39100)
- _kst_today (main.py:13788)
- _now (auth/device.py:25)
- _payment_backfill_snapshots (main.py:31120)
- _payment_cleanup_old_records (main.py:30241)
- _payment_freshness (main.py:30124)
- _payment_parse_kst_ts (main.py:30424)
- _payment_parse_s3_lm (main.py:30435)
- _payment_refresh_start_snapshot (main.py:30961)
- _receipt_ocr_backfill (main.py:34583)
- _safety_compare_load (main.py:40016)
- _safety_stock_dormant_sweep (main.py:23983)
- _sales_rolling_dates (main.py:29603)
- _sc_day_flows (main.py:5965)
- _sc_match_flows (main.py:6032)
- _scan_confirm_core (main.py:12764)
- _scan_get_core (main.py:12460)
- _scan_speed_hit (main.py:12953)
- _security_page_html (main.py:22023)
- _select_stocktake_items (main.py:28379)

## device_auth_pending (4개 함수)

- consume_pending_login (auth/device.py:320)
- create_pending_login (auth/device.py:292)
- get_pending_login (auth/device.py:308)
- increment_pending_attempt (auth/device.py:327)

## device_registration_codes (2개 함수)

- create_registration_code (auth/device.py:133)
- verify_registration_code (auth/device.py:152)

## email (3개 함수)

- _payment_freshness (main.py:30124)
- _payment_parse_s3_lm (main.py:30435)
- send_email (main.py:41077)

## eod_alert_exclusion (4개 함수)

- _eod_alert_candidates (main.py:19483)
- purchase_order_eod_exception_list (main.py:27152)
- purchase_order_eod_exception_save (main.py:27166)
- purchase_order_product_settings_page (main.py:25234)

## eod_alert_log (2개 함수)

- _eod_alert_candidates (main.py:19483)
- cron_send_eod_alert (main.py:19805)

## eval_criteria (11개 함수)

- eval_criteria_add (main.py:21488)
- eval_criteria_delete (main.py:21533)
- eval_criteria_option_add (main.py:21570)
- eval_criteria_page (main.py:21328)
- eval_criteria_toggle (main.py:21556)
- eval_criteria_update_info (main.py:21512)
- master_vendor_eval_export (main.py:14734)
- master_vendor_eval_page (main.py:14484)
- vendor_eval_edit_page (main.py:14177)
- vendor_eval_history (main.py:14102)
- vendor_eval_page (main.py:13795)

## eval_criteria_option (8개 함수)

- eval_criteria_option_add (main.py:21570)
- eval_criteria_option_delete (main.py:21596)
- eval_criteria_option_edit (main.py:21622)
- eval_criteria_page (main.py:21328)
- vendor_eval_edit_page (main.py:14177)
- vendor_eval_edit_submit (main.py:14323)
- vendor_eval_page (main.py:13795)
- vendor_eval_submit (main.py:14031)

## fallback_payloads (8개 함수)

- _fallback_discard (main.py:27998)
- _fallback_peek (main.py:27981)
- _fallback_put (main.py:27947)
- _fallback_sweep_stale (main.py:28013)
- _fallback_take (main.py:27962)
- _payment_live_local_health (main.py:30189)
- cron_fallback_status (main.py:37633)
- master_cron_manage_page (main.py:41363)

## fastapi (39개 함수)

- _dst_draft_scope (main.py:9568)
- _dst_parse_counts (main.py:9150)
- _dst_parse_locs (main.py:9178)
- _dst_validate_common (main.py:9331)
- _generate_app_icon (main.py:21771)
- api_daily_stocktake_draft_get (main.py:9588)
- api_daily_stocktake_draft_post (main.py:9628)
- api_daily_stocktake_status (main.py:9536)
- api_page_desc (main.py:9748)
- api_presence_heartbeat (main.py:9784)
- api_presence_list (main.py:9829)
- closing_guide_file (main.py:35026)
- closing_guide_official (main.py:35012)
- closing_image (main.py:34857)
- closing_notify_toggle (main.py:36435)
- closing_notify_toggle_branch (main.py:36460)
- closing_notify_toggle_branch_all (main.py:36482)
- closing_reminder_test (main.py:36517)
- daily_stocktake_close (main.py:9410)
- daily_stocktake_delete (main.py:9708)
- daily_stocktake_reopen (main.py:9487)
- daily_stocktake_save (main.py:9361)
- inquiry_photo (main.py:35357)
- pwa_manifest (main.py:21693)
- pwa_service_worker (main.py:21710)
- qr_download (main.py:11890)
- scan_probe (main.py:13185)
- stock_closing_notify_desc (main.py:10531)
- stock_closing_notify_toggle (main.py:10495)
- stock_closing_notify_toggle_branch (main.py:10562)
- stock_closing_notify_toggle_branch_all (main.py:10624)
- stock_closing_reminder_test (main.py:10954)
- stock_closing_request (main.py:10661)
- stock_closing_request_test (main.py:10916)
- stock_closing_save (main.py:7117)
- ui_fonts (main.py:21941)
- ui_mock_preview (main.py:21801)
- ui_preview (main.py:21843)
- ui_v2_css (main.py:21834)

## hq_bonus_log (2개 함수)

- _apply_hq_targets (main.py:73)
- init_db (main.py:2464)

## html (54개 함수)

- _cash_book_rows_html (main.py:33867)
- _cl_notify_panel (main.py:36367)
- _closing_box (main.py:32430)
- _closing_branch_compare_html (main.py:32377)
- _closing_cash_html (main.py:31747)
- _closing_compare_table_html (main.py:32182)
- _closing_guide_bar (main.py:31999)
- _closing_receipt_form_html (main.py:33215)
- _closing_stat_chip (main.py:31193)
- _closing_status_card (main.py:31183)
- _closing_verify_compare_html (main.py:32298)
- _closing_verify_example_html (main.py:35785)
- _device_profile_form_fields (main.py:5304)
- _device_verify_html (main.py:5507)
- _my_security_page (main.py:5569)
- _po_verify_export_form_html (main.py:39632)
- _po_verify_page_html (main.py:39594)
- _po_verify_render_section (main.py:39560)
- _purchase_record_status_badge (main.py:701)
- _security_page_html (main.py:22023)
- adjust_get (main.py:13270)
- closing_cash_book_page (main.py:33912)
- closing_changes_page (main.py:32932)
- closing_guide_view (main.py:34944)
- closing_page (main.py:32446)
- closing_payments_page (main.py:35495)
- closing_receipt_view (main.py:35392)
- closing_verify_page (main.py:35807)
- closing_verify_preview (main.py:35862)
- dashboard (main.py:11182)
- inquiry_page (main.py:35069)
- inventory_page (main.py:11492)
- master_cron_manage_page (main.py:41363)
- master_data_page (main.py:23334)
- master_inquiries_page (main.py:35246)
- master_login_history_page (main.py:18234)
- master_stocktake_result_page (main.py:28894)
- master_survey_responses_page (main.py:17432)
- master_vendor_eval_page (main.py:14484)
- master_webhook_send_log_page (main.py:18126)

## id (3개 함수)

- _stmt_detail_html (main.py:42548)
- master_db_admin_page (main.py:23096)
- purchase_tracking_status_page (main.py:27192)

## if (7개 함수)

- _capture_stock_reflect_record (main.py:36548)
- _ensure_closing_change_records (main.py:32900)
- cron_cleanup_old_data (main.py:820)
- ensure_rollup_tables (rollup_actuals.py:18)
- init_auth_db (auth/login.py:53)
- init_db (main.py:2464)
- init_device_auth_db (auth/device.py:54)

## in (3개 함수)

- _db_admin_build_metric_jobs (main.py:22674)
- _db_admin_collect_overview (main.py:22752)
- cron_cleanup_old_data (main.py:820)

## information_schema (1개 함수)

- _db_admin_collect_overview (main.py:22752)

## input (2개 함수)

- _closing_cash_html (main.py:31747)
- purchase_order_product_settings_page (main.py:25234)

## inquiries (5개 함수)

- inquiry_page (main.py:35069)
- inquiry_photo (main.py:35357)
- inquiry_submit (main.py:35152)
- master_inquiries_page (main.py:35246)
- master_inquiries_read (main.py:35331)

## inquiry_photos (3개 함수)

- inquiry_photo (main.py:35357)
- inquiry_submit (main.py:35152)
- master_inquiries_page (main.py:35246)

## inventory (22개 함수)

- _adjust_quantity_with_conn (main.py:12235)
- _capture_stock_snapshot_on_input (main.py:30612)
- _cleanup_orphan_inventory (main.py:27798)
- _daily_stocktake_items (main.py:7370)
- _dst_base_version (main.py:7348)
- _fetch_and_process_s3_csv (main.py:28028)
- _process_raw_upload (main.py:38383)
- _process_raw_upload_master (main.py:38204)
- _safety_stock_dormant_sweep (main.py:23983)
- _stock_closing_live_items (main.py:5826)
- _take_stock_snapshot (main.py:30656)
- api_qty (main.py:13600)
- cron_check_qr_raw_mismatch (main.py:19323)
- dashboard (main.py:11182)
- inventory_delete_selected (main.py:11658)
- inventory_page (main.py:11492)
- master_data_add (main.py:23505)
- master_data_upload (main.py:23553)
- master_stocktake_detail_page (main.py:28630)
- master_test_qr_raw_mismatch (main.py:19989)
- qr_init_upload (main.py:38899)
- qr_init_upload_ajax (main.py:38831)

## inventory_orphan_cleanup_log (2개 함수)

- _cleanup_orphan_inventory (main.py:27798)
- _log_row (main.py:27882)

## io (5개 함수)

- master_stocktake_result_export (main.py:29138)
- master_survey_target_list_upload (main.py:17748)
- purchase_order_product_master_upload (main.py:26987)
- safety_stock_compare_export (main.py:40510)
- safety_stock_upload (main.py:40975)

## items (22개 함수)

- _adjust_quantity_with_conn (main.py:12235)
- _demo_purchase_rows (main.py:537)
- _do_scan_and_log (main.py:12904)
- _fetch_and_process_s3_csv (main.py:28028)
- _process_raw_upload (main.py:38383)
- _process_raw_upload_master (main.py:38204)
- _scan_get_core (main.py:12460)
- adjust_get (main.py:13270)
- adjust_post (main.py:13521)
- generate_qr_image (main.py:11936)
- is_item_consumable (main.py:181)
- master_data_add (main.py:23505)
- master_data_delete_all (main.py:23640)
- master_data_delete_selected (main.py:23619)
- master_data_page (main.py:23334)
- master_data_upload (main.py:23553)
- master_page (main.py:22241)
- master_qr_generate_bulk (main.py:39822)
- qr_download (main.py:11890)
- qr_page (main.py:11959)
- scan_dup (main.py:12567)
- scan_post (main.py:13224)

## l (1개 함수)

- _sync_item_names_by_code (main.py:27747)

## login_history (2개 함수)

- create_session (auth/login.py:342)
- master_login_history_page (main.py:18234)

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

- _build_po_verify_excel (main.py:39650)
- _build_purchase_order_excel (main.py:39130)
- _parse_sales_xlsx (main.py:29758)
- master_daily_stocktake_export (main.py:10037)
- master_stocktake_result_export (main.py:29138)
- master_survey_responses_export (main.py:17958)
- master_vendor_eval_export (main.py:14734)
- purchase_tracking_status_export (main.py:27525)
- safety_stock_compare_export (main.py:40510)
- statement_check_export (main.py:43613)

## order_cycle_vendor_rule (4개 함수)

- _compute_purchase_order_candidates (main.py:24084)
- purchase_order_product_settings_page (main.py:25234)
- purchase_order_vendor_rule_delete (main.py:26971)
- purchase_order_vendor_rule_save (main.py:26922)

## order_policy (1개 함수)

- _parse_order_cycle (main.py:26515)

## page_presence (2개 함수)

- api_presence_heartbeat (main.py:9784)
- api_presence_list (main.py:9829)

## payment_day_snapshots (9개 함수)

- _closing_load_all (main.py:31226)
- _payment_available_branch_names (main.py:31113)
- _payment_available_dates (main.py:31106)
- _payment_insert_snapshot (main.py:30921)
- _payment_refresh_start_snapshot (main.py:30961)
- _payment_rows_for_date (main.py:31067)
- _payment_snapshot_row (main.py:30938)
- _security_page_html (main.py:22023)
- cron_backfill_payment_snapshots (main.py:917)

## payment_records (23개 함수)

- _cash_book_collect (main.py:33731)
- _cl_notify_panel (main.py:36367)
- _cl_notify_targets (main.py:36233)
- _closing_cash_carry (main.py:31628)
- _closing_guess_guardians (main.py:31511)
- _closing_load_all (main.py:31226)
- _closing_mslot_groups (main.py:32276)
- _closing_payment_fingerprint (main.py:31334)
- _closing_resolve_branch (main.py:31206)
- _closing_verify_current (main.py:35698)
- _payment_available_branch_names (main.py:31113)
- _payment_available_dates (main.py:31106)
- _payment_backfill_snapshots (main.py:31120)
- _payment_capture_start_snapshot (main.py:31013)
- _payment_cleanup_old_records (main.py:30241)
- _payment_create_final_snapshots (main.py:31028)
- _payment_live_rows (main.py:30879)
- _payment_rows_for_date (main.py:31067)
- _save_payment_rows (main.py:30039)
- closing_changes_page (main.py:32932)
- closing_page (main.py:32446)
- cron_backfill_payment_snapshots (main.py:917)
- master_cron_manage_page (main.py:41363)

## payment_slot_state (1개 함수)

- _save_payment_rows (main.py:30039)

## payment_sync_log (9개 함수)

- _payment_cleanup_old_records (main.py:30241)
- _payment_live_local_health (main.py:30189)
- _payment_log_insert (main.py:30169)
- _payment_prev_success (main.py:30105)
- closing_page (main.py:32446)
- closing_verify_page (main.py:35807)
- cron_check_external_data_freshness (main.py:37577)
- cron_fallback_status (main.py:37633)
- master_cron_manage_page (main.py:41363)

## permission_template (2개 함수)

- get_permission_templates (auth/login.py:479)
- save_permission_template (auth/login.py:500)

## permission_template_item (2개 함수)

- get_template_items (auth/login.py:489)
- save_permission_template (auth/login.py:500)

## pg_stat_user_tables (1개 함수)

- _db_admin_collect_overview (main.py:22752)

## pil (4개 함수)

- _compress_image_for_teams_upload (main.py:21037)
- _generate_app_icon (main.py:21771)
- closing_upload (main.py:34774)
- generate_qr_bytes (main.py:11797)

## product_lead_time (1개 함수)

- _process_lead_time_upload (main.py:37007)

## product_master (31개 함수)

- _cleanup_orphan_inventory (main.py:27798)
- _compute_purchase_order_candidates (main.py:24084)
- _compute_purchase_tracking_snapshot (main.py:36900)
- _compute_safety_recommendations (main.py:39910)
- _daily_stocktake_pm_map (main.py:7295)
- _demo_purchase_rows (main.py:537)
- _eod_alert_candidates (main.py:19483)
- _fetch_and_process_purchase_records_csv (main.py:37104)
- _item_cost_map (rollup_actuals.py:109)
- _po_get_unregistered_products (main.py:26354)
- _po_load_product_info (main.py:39111)
- _po_resolve_item_code (main.py:27087)
- _po_verify_build_context (main.py:39443)
- _process_product_master_csv_text (main.py:37824)
- _process_purchase_records_upload (main.py:36801)
- _set_manual_safety_override (main.py:26531)
- _set_min_safety_qty (main.py:26488)
- _set_order_cycle (main.py:26554)
- _stmt_products (main.py:42274)
- init_db (main.py:2464)
- is_item_consumable (main.py:181)
- purchase_order_product_master_bulk_apply (main.py:26813)
- purchase_order_product_master_bulk_save (main.py:26717)
- purchase_order_product_master_hide (main.py:26875)
- purchase_order_product_master_register_new (main.py:26421)
- purchase_order_product_master_save (main.py:26615)
- purchase_order_product_master_unhide_item (main.py:26898)
- purchase_order_product_master_upload (main.py:26987)
- purchase_order_product_settings_page (main.py:25234)
- purchase_order_settings_guide (main.py:26017)
- purchase_tracking_page (main.py:23652)

## psycopg2 (1개 함수)

- _capture_safety_stock_snapshot (main.py:24515)

## pull_requests (4개 함수)

- _create_pull_request (main.py:37357)
- cron_pull_request_complete (main.py:37441)
- cron_pull_request_pending (main.py:37410)
- master_pull_request_status (main.py:41751)

## purchase_approvals (2개 함수)

- cron_upload_purchase_approvals (main.py:37468)
- master_purchase_approvals_data (main.py:41776)

## purchase_order_monthly_exception (5개 함수)

- _compute_purchase_order_candidates (main.py:24084)
- purchase_order_monthly_exception_list (main.py:27098)
- purchase_order_monthly_exception_save (main.py:27118)
- purchase_order_product_settings_page (main.py:25234)
- purchase_order_settings_guide (main.py:26017)

## purchase_records (19개 함수)

- _compute_purchase_order_candidates (main.py:24084)
- _compute_purchase_tracking_snapshot (main.py:36900)
- _daily_stocktake_pm_map (main.py:7295)
- _eod_alert_candidates (main.py:19483)
- _fetch_and_process_purchase_records_csv (main.py:37104)
- _po_get_unregistered_products (main.py:26354)
- _process_purchase_records_upload (main.py:36801)
- _safety_stock_dormant_sweep (main.py:23983)
- _stmt_fetch_orders (main.py:42363)
- cron_check_external_data_freshness (main.py:37577)
- cron_fallback_status (main.py:37633)
- fetch_new_purchase_records_since (main.py:676)
- fetch_purchase_records (main.py:621)
- init_db (main.py:2464)
- master_cron_manage_page (main.py:41363)
- purchase_tracking_page (main.py:23652)
- purchase_tracking_status_export (main.py:27525)
- purchase_tracking_status_page (main.py:27192)
- recompute_month (rollup_actuals.py:134)

## purchase_tracking_snapshot (4개 함수)

- _compute_purchase_tracking_snapshot (main.py:36900)
- purchase_tracking_history_page (main.py:27638)
- purchase_tracking_status_export (main.py:27525)
- purchase_tracking_status_page (main.py:27192)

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

- _stmt_parse_pdf (main.py:42196)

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

- qr_init_upload (main.py:38899)
- qr_init_upload_ajax (main.py:38831)

## raw_inventory (25개 함수)

- _capture_stock_snapshot_on_input (main.py:30612)
- _cleanup_orphan_inventory (main.py:27798)
- _eod_alert_candidates (main.py:19483)
- _fetch_and_process_s3_csv (main.py:28028)
- _po_get_unregistered_products (main.py:26354)
- _process_raw_upload (main.py:38383)
- _process_raw_upload_master (main.py:38204)
- _raw_inventory_map_asof (main.py:24612)
- _select_stocktake_items (main.py:28379)
- _sync_item_names_by_code (main.py:27747)
- _take_stock_snapshot (main.py:30656)
- cron_check_external_data_freshness (main.py:37577)
- cron_fallback_status (main.py:37633)
- dashboard (main.py:11182)
- fetch_raw_inventory (main.py:5800)
- master_cron_manage_page (main.py:41363)
- master_data_add (main.py:23505)
- master_data_upload (main.py:23553)
- master_page (main.py:22241)
- master_stocktake_detail_page (main.py:28630)
- purchase_tracking_status_export (main.py:27525)
- purchase_tracking_status_page (main.py:27192)
- raw_branch_page (main.py:38583)
- raw_upload_clear (main.py:38559)
- raw_upload_page (main.py:25107)

## raw_inventory_history (3개 함수)

- _fetch_and_process_s3_csv (main.py:28028)
- _raw_inventory_map_asof (main.py:24612)
- stock_closing_verify (main.py:6666)

## raw_inventory_sync_state (5개 함수)

- _fetch_and_process_s3_csv (main.py:28028)
- cron_check_external_data_freshness (main.py:37577)
- cron_fallback_status (main.py:37633)
- dashboard (main.py:11182)
- master_cron_manage_page (main.py:41363)

## receipt_entries (4개 함수)

- _closing_load_all (main.py:31226)
- _closing_save_receipt_groups (main.py:32051)
- closing_receipt_page (main.py:33258)
- closing_receipt_save (main.py:33306)

## receipt_entry_lines (4개 함수)

- _closing_load_all (main.py:31226)
- _closing_save_receipt_groups (main.py:32051)
- closing_receipt_page (main.py:33258)
- closing_receipt_save (main.py:33306)

## receipt_images (8개 함수)

- _receipt_ocr_backfill (main.py:34583)
- closing_image (main.py:34857)
- closing_image_delete (main.py:35448)
- closing_page (main.py:32446)
- closing_receipt_view (main.py:35392)
- closing_upload (main.py:34774)
- init_db (main.py:2464)
- receipt_ocr_image (main.py:34686)

## receipt_ocr_corrections (1개 함수)

- _closing_save_receipt_groups (main.py:32051)

## receipt_ocr_jobs (7개 함수)

- _receipt_ocr_backfill (main.py:34583)
- _receipt_ocr_enqueue (main.py:34572)
- closing_page (main.py:32446)
- closing_upload (main.py:34774)
- receipt_ocr_claim (main.py:34632)
- receipt_ocr_image (main.py:34686)
- receipt_ocr_result (main.py:34711)

## receipt_ocr_parser (1개 함수)

- _receipt_ocr_clean_payload (main.py:34602)

## receipt_ocr_results (2개 함수)

- _closing_receipt_ocr_prefill (main.py:32129)
- receipt_ocr_result (main.py:34711)

## rollup_actuals (3개 함수)

- _rollup_dirty_quietly (main.py:36687)
- _save_sales_rows (main.py:29430)
- cron_rollup_monthly_actuals (main.py:36748)

## rollup_dirty_month (2개 함수)

- mark_rollup_dirty (rollup_actuals.py:79)
- rollup_months (rollup_actuals.py:215)

## safety_stock (12개 함수)

- _compute_purchase_order_candidates (main.py:24084)
- _compute_safety_recommendations (main.py:39910)
- _eod_alert_candidates (main.py:19483)
- _po_get_unregistered_products (main.py:26354)
- _po_verify_build_context (main.py:39443)
- _safety_stock_dormant_sweep (main.py:23983)
- safety_stock_compare_apply (main.py:40363)
- safety_stock_delete (main.py:41038)
- safety_stock_delete_all (main.py:41059)
- safety_stock_page (main.py:40614)
- safety_stock_save (main.py:40938)
- safety_stock_upload (main.py:40975)

## safety_stock_change_log (1개 함수)

- safety_stock_compare_apply (main.py:40363)

## safety_stock_daily_snapshot (5개 함수)

- _capture_safety_stock_snapshot (main.py:24515)
- _safety_tracking_fetch (main.py:24685)
- _safety_tracking_summary (main.py:24760)
- init_db (main.py:2464)
- safety_stock_tracking_page (main.py:24779)

## safety_stock_dormant (1개 함수)

- _safety_stock_dormant_sweep (main.py:23983)

## sales_excluded_summary (4개 함수)

- _cleanup_sales_retention (main.py:29573)
- _known_excluded_names (main.py:29397)
- _save_sales_excluded (main.py:29407)
- _sync_sales_records (main.py:29501)

## sales_item_alias (2개 함수)

- _sales_alias_map (main.py:29341)
- init_db (main.py:2464)

## sales_records (13개 함수)

- _auto_safety_daily_stats (main.py:24041)
- _cleanup_sales_retention (main.py:29573)
- _compute_safety_recommendations (main.py:39910)
- _eod_alert_candidates (main.py:19483)
- _safety_compare_load (main.py:40016)
- _safety_stock_dormant_sweep (main.py:23983)
- _save_sales_rows (main.py:29430)
- _sc_day_flows (main.py:5965)
- _sync_sales_records (main.py:29501)
- cron_check_external_data_freshness (main.py:37577)
- cron_fallback_status (main.py:37633)
- master_cron_manage_page (main.py:41363)
- recompute_month (rollup_actuals.py:134)

## scan_log (14개 함수)

- _do_scan_and_log (main.py:12904)
- _sc_day_flows (main.py:5965)
- _scan_confirm_core (main.py:12764)
- _scan_get_core (main.py:12460)
- _scan_speed_hit (main.py:12953)
- _stock_closing_live_items (main.py:5826)
- _today_scan_out_map (main.py:51)
- dashboard (main.py:11182)
- master_sc_estimate_test (main.py:6953)
- scan_done (main.py:12976)
- scan_log_delete (main.py:21643)
- scan_log_delete_all (main.py:21671)
- scan_log_page (main.py:13622)
- scan_post (main.py:13224)

## scan_pending_confirm (4개 함수)

- _scan_confirm_core (main.py:12764)
- _scan_get_core (main.py:12460)
- init_db (main.py:2464)
- scan_dup (main.py:12567)

## scan_probe_log (1개 함수)

- scan_probe (main.py:13185)

## scan_view_log (2개 함수)

- _scan_log_view (main.py:12339)
- scan_done (main.py:12976)

## sessions (9개 함수)

- _view_as_readonly_guard (main.py:237)
- create_session (auth/login.py:342)
- delete_session (auth/login.py:415)
- get_session (auth/login.py:359)
- init_auth_db (auth/login.py:53)
- master_view_as (main.py:22198)
- master_view_as_exit (main.py:22223)
- my_security_enroll (main.py:5620)
- revoke_device (auth/device.py:279)

## set (34개 함수)

- _apply_hq_targets (main.py:73)
- _capture_safety_stock_snapshot (main.py:24515)
- _compute_purchase_tracking_snapshot (main.py:36900)
- _dst_write_counts (main.py:9230)
- _fetch_and_process_purchase_records_csv (main.py:37104)
- _fetch_and_process_s3_csv (main.py:28028)
- _freshness_should_alert (main.py:37559)
- _payment_upsert_cash_movement (main.py:30907)
- _process_lead_time_upload (main.py:37007)
- _process_product_master_csv_text (main.py:37824)
- _process_purchase_records_upload (main.py:36801)
- _process_raw_upload (main.py:38383)
- _process_raw_upload_master (main.py:38204)
- _process_vendor_master_csv_text (main.py:38070)
- _sales_rolling_set_status (main.py:29614)
- api_daily_stocktake_draft_post (main.py:9628)
- api_presence_heartbeat (main.py:9784)
- closing_cash_save (main.py:33600)
- cron_upload_purchase_approvals (main.py:37468)
- mark_rollup_dirty (rollup_actuals.py:79)
- master_data_add (main.py:23505)
- master_data_upload (main.py:23553)
- master_survey_target_list_upload (main.py:17748)
- notice_popup_dismiss (main.py:1180)
- purchase_order_product_master_save (main.py:26615)
- purchase_order_product_master_upload (main.py:26987)
- qr_init_upload (main.py:38899)
- qr_init_upload_ajax (main.py:38831)
- receipt_ocr_result (main.py:34711)
- safety_stock_compare_apply (main.py:40363)
- safety_stock_save (main.py:40938)
- safety_stock_upload (main.py:40975)
- statement_check_alias_save (main.py:43764)
- upsert_suffix (db.py:81)

## sqlite_master (1개 함수)

- init_db (main.py:2464)

## starlette (1개 함수)

- _ui_v2_html_inject (main.py:338)

## statement_item_map (8개 함수)

- _stmt_alias_rows (main.py:42301)
- _stmt_import_file (main.py:43374)
- statement_check_alias_delete (main.py:43794)
- statement_check_alias_save (main.py:43764)
- statement_check_alias_update (main.py:43330)
- statement_check_aliases_page (main.py:43187)
- statement_check_export (main.py:43613)
- statement_check_save (main.py:43665)

## statement_rows (7개 함수)

- _stmt_compare (main.py:42420)
- _stmt_import_file (main.py:43374)
- statement_check_delete (main.py:43812)
- statement_check_export (main.py:43613)
- statement_check_month_page (main.py:43022)
- statement_check_page (main.py:43001)
- statement_check_save (main.py:43665)

## statement_uploads (8개 함수)

- _stmt_compare (main.py:42420)
- _stmt_detail_html (main.py:42548)
- _stmt_import_file (main.py:43374)
- statement_check_delete (main.py:43812)
- statement_check_export (main.py:43613)
- statement_check_month_page (main.py:43022)
- statement_check_page (main.py:43001)
- statement_check_save (main.py:43665)

## stock_closing_lines (6개 함수)

- _capture_stock_reflect_record (main.py:36548)
- init_db (main.py:2464)
- master_sc_estimate_test (main.py:6953)
- stock_closing_page (main.py:6155)
- stock_closing_save (main.py:7117)
- stock_closing_verify (main.py:6666)

## stock_closing_saves (11개 함수)

- _sc_mismatch_branches (main.py:10773)
- _sc_missing_branches (main.py:10733)
- _take_stock_snapshot (main.py:30656)
- cron_closing_changes_capture (main.py:36587)
- init_db (main.py:2464)
- master_sc_estimate_test (main.py:6953)
- stock_closing_page (main.py:6155)
- stock_closing_request (main.py:10661)
- stock_closing_save (main.py:7117)
- stock_closing_status_page (main.py:11056)
- stock_closing_verify (main.py:6666)

## stock_daily_snapshot (4개 함수)

- _capture_stock_snapshot_on_input (main.py:30612)
- _stock_closing_live_items (main.py:5826)
- _take_stock_snapshot (main.py:30656)
- stock_closing_save (main.py:7117)

## stock_reflect_records (1개 함수)

- _capture_stock_reflect_record (main.py:36548)

## stocktake_excluded_items (1개 함수)

- _select_stocktake_items (main.py:28379)

## stocktake_record (8개 함수)

- master_stocktake_detail_page (main.py:28630)
- master_stocktake_page (main.py:28521)
- master_stocktake_result_delete (main.py:29117)
- master_stocktake_result_export (main.py:29138)
- master_stocktake_result_page (main.py:28894)
- master_stocktake_result_resubmit (main.py:29079)
- master_stocktake_result_update (main.py:29051)
- master_stocktake_save (main.py:28846)

## stocktake_selection (4개 함수)

- _select_stocktake_items (main.py:28379)
- master_stocktake_detail_page (main.py:28630)
- master_stocktake_page (main.py:28521)
- master_stocktake_result_page (main.py:28894)

## style (15개 함수)

- _my_security_page (main.py:5569)
- _security_page_html (main.py:22023)
- _stmt_detail_html (main.py:42548)
- _stmt_list_html (main.py:42887)
- daily_stocktake_guide (main.py:8902)
- daily_stocktake_page (main.py:7451)
- master_cron_manage_page (main.py:41363)
- master_custom_channel_page (main.py:18752)
- master_qna_list (main.py:2036)
- master_stocktake_result_page (main.py:28894)
- purchase_order_new_product_guide (main.py:25907)
- purchase_order_product_settings_page (main.py:25234)
- qna_list_page (main.py:1667)
- statement_check_aliases_page (main.py:43187)
- statement_check_month_page (main.py:43022)

## survey (17개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19244)
- master_survey_answer_key_link (main.py:16381)
- master_survey_create (main.py:16508)
- master_survey_delete (main.py:16590)
- master_survey_duplicate (main.py:16601)
- master_survey_list_page (main.py:16070)
- master_survey_qr (main.py:16404)
- master_survey_questions_page (main.py:16682)
- master_survey_responses_export (main.py:17958)
- master_survey_responses_page (main.py:17432)
- master_survey_toggle (main.py:16545)
- master_survey_update_info (main.py:16558)
- survey_answer_key_page (main.py:16432)
- survey_edit_page (main.py:15794)
- survey_list_page (main.py:15050)
- survey_submit (main.py:15610)
- survey_write_page (main.py:15163)

## survey_answer (7개 함수)

- master_survey_question_delete (main.py:17410)
- master_survey_questions_page (main.py:16682)
- master_survey_responses_export (main.py:17958)
- master_survey_responses_page (main.py:17432)
- survey_edit_page (main.py:15794)
- survey_edit_submit (main.py:16012)
- survey_submit (main.py:15610)

## survey_question (14개 함수)

- master_survey_duplicate (main.py:16601)
- master_survey_list_page (main.py:16070)
- master_survey_question_delete (main.py:17410)
- master_survey_question_reorder (main.py:17305)
- master_survey_question_save (main.py:17229)
- master_survey_question_toggle (main.py:17396)
- master_survey_questions_page (main.py:16682)
- master_survey_responses_export (main.py:17958)
- master_survey_responses_page (main.py:17432)
- survey_answer_key_page (main.py:16432)
- survey_edit_page (main.py:15794)
- survey_edit_submit (main.py:16012)
- survey_submit (main.py:15610)
- survey_write_page (main.py:15163)

## survey_question_option (9개 함수)

- master_survey_duplicate (main.py:16601)
- master_survey_question_save (main.py:17229)
- master_survey_questions_page (main.py:16682)
- master_survey_responses_export (main.py:17958)
- master_survey_responses_page (main.py:17432)
- survey_answer_key_page (main.py:16432)
- survey_edit_page (main.py:15794)
- survey_submit (main.py:15610)
- survey_write_page (main.py:15163)

## survey_response (10개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19244)
- master_survey_list_page (main.py:16070)
- master_survey_responses_delete (main.py:17939)
- master_survey_responses_export (main.py:17958)
- master_survey_responses_page (main.py:17432)
- master_survey_responses_request_resubmit (main.py:17728)
- survey_edit_page (main.py:15794)
- survey_edit_submit (main.py:16012)
- survey_list_page (main.py:15050)
- survey_submit (main.py:15610)

## survey_score_legend (4개 함수)

- master_survey_create (main.py:16508)
- master_survey_duplicate (main.py:16601)
- survey_edit_page (main.py:15794)
- survey_write_page (main.py:15163)

## survey_section (8개 함수)

- master_survey_duplicate (main.py:16601)
- master_survey_question_reorder (main.py:17305)
- master_survey_questions_page (main.py:16682)
- master_survey_section_delete (main.py:17383)
- master_survey_section_save (main.py:17351)
- survey_answer_key_page (main.py:16432)
- survey_edit_page (main.py:15794)
- survey_write_page (main.py:15163)

## survey_target_list (5개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19244)
- master_survey_responses_export (main.py:17958)
- master_survey_responses_page (main.py:17432)
- master_survey_target_list_clear (main.py:17928)
- master_survey_target_list_upload (main.py:17748)

## system_settings (48개 함수)

- _apply_hq_targets (main.py:73)
- _cl_branch_on_set (main.py:36216)
- _cl_setting_on (main.py:36195)
- _cl_setting_set (main.py:36202)
- _compute_purchase_order_candidates (main.py:24084)
- _cron_failure_notifications_enabled (main.py:41119)
- _cron_job_enabled (main.py:41259)
- _cron_source_custom (main.py:41287)
- _freshness_should_alert (main.py:37559)
- _ns_teams_enabled (main.py:20235)
- _pagedesc_fetch (main.py:4091)
- _process_product_master_csv_text (main.py:37824)
- _process_vendor_master_csv_text (main.py:38070)
- _sales_rolling_set_status (main.py:29614)
- _sc_branch_on_set (main.py:10419)
- _sc_setting_on (main.py:10330)
- _sc_setting_text (main.py:10347)
- _scan_probe_enabled (main.py:13170)
- _select_stocktake_items (main.py:28379)
- _stocktake_send_announce (main.py:28328)
- api_page_desc (main.py:9748)
- closing_notify_toggle_branch_all (main.py:36482)
- column_defaults_save (main.py:4004)
- cron_check_new_purchase (main.py:19385)
- cron_check_qr_raw_mismatch (main.py:19323)
- cron_closing_reminder (main.py:36634)
- cron_fallback_status (main.py:37633)
- cron_send_eod_alert (main.py:19805)
- cron_send_unsubmitted_reminder (main.py:19171)
- cron_stock_closing_reminder (main.py:10992)
- master_cron_manage_page (main.py:41363)
- master_cron_manage_source_url (main.py:41840)
- master_cron_manage_toggle (main.py:41805)
- master_notification_settings_page (main.py:20164)
- master_teams_webhook_page (main.py:20350)
- master_test_eod_alert (main.py:19613)
- master_toggle_eod_alert (main.py:19690)
- master_toggle_eod_alert_test (main.py:19718)
- master_toggle_purchase_new_teams (main.py:20137)
- master_toggle_qr_raw_mismatch_teams (main.py:20110)

## tbody (1개 함수)

- _stmt_detail_html (main.py:42548)

## td (2개 함수)

- _closing_cash_html (main.py:31747)
- notice_list_page (main.py:1031)

## teams_custom_channel (5개 함수)

- cron_send_scheduled_messages (main.py:19125)
- master_custom_channel_add (main.py:18996)
- master_custom_channel_broadcast (main.py:19032)
- master_custom_channel_delete (main.py:19016)
- master_custom_channel_page (main.py:18752)

## teams_draft_message (4개 함수)

- master_draft_delete (main.py:21312)
- master_draft_list (main.py:21270)
- master_draft_save (main.py:21284)
- master_teams_webhook_page (main.py:20350)

## teams_scheduled_message (11개 함수)

- cron_send_scheduled_messages (main.py:19125)
- master_branch_schedule_add (main.py:21182)
- master_branch_schedule_delete (main.py:21257)
- master_branch_schedule_edit (main.py:21232)
- master_branch_schedule_list (main.py:21207)
- master_branch_schedule_toggle (main.py:21220)
- master_custom_channel_page (main.py:18752)
- master_schedule_add (main.py:19062)
- master_schedule_delete (main.py:19111)
- master_schedule_toggle (main.py:19096)
- master_teams_webhook_page (main.py:20350)

## teams_send_log (3개 함수)

- master_webhook_send_log_page (main.py:18126)
- send_teams_notification (main.py:5728)
- send_teams_notification_to_url (main.py:5683)

## teams_webhook (3개 함수)

- master_teams_webhook_page (main.py:20350)
- master_teams_webhook_save (main.py:21002)
- send_teams_notification (main.py:5728)

## trusted_devices (11개 함수)

- _my_security_page (main.py:5569)
- _retire_same_named_active_devices (main.py:5330)
- active_device_count (auth/device.py:239)
- create_trusted_device (auth/device.py:186)
- device_counts_by_login (auth/device.py:249)
- get_device_by_token (auth/device.py:210)
- get_session (auth/login.py:359)
- list_devices (auth/device.py:270)
- my_security_revoke (main.py:5649)
- revoke_device (auth/device.py:279)
- touch_device (auth/device.py:227)

## urllib (23개 함수)

- _build_scan_url (main.py:11784)
- _closing_back_url (main.py:31173)
- _closing_branch_compare_html (main.py:32377)
- _origin_host (main.py:288)
- _sc_adjust_cell (main.py:6125)
- api_popose_po_export (main.py:10173)
- closing_cash_book_xlsx (main.py:34034)
- closing_changes_page (main.py:32932)
- closing_guide_file (main.py:35026)
- closing_image_delete (main.py:35448)
- closing_page (main.py:32446)
- master_daily_stocktake_export (main.py:10037)
- master_qr_generate_bulk (main.py:39822)
- master_survey_responses_export (main.py:17958)
- master_vendor_eval_export (main.py:14734)
- purchase_order_preview_export (main.py:39219)
- purchase_order_verify_export (main.py:39792)
- purchase_tracking_status_export (main.py:27525)
- safety_stock_compare_export (main.py:40510)
- safety_stock_compare_page (main.py:40167)
- safety_stock_tracking_export (main.py:24929)
- statement_check_export (main.py:43613)
- stock_closing_status_page (main.py:11056)

## vendor_evaluation_answer (8개 함수)

- eval_criteria_delete (main.py:21533)
- eval_criteria_option_delete (main.py:21596)
- master_vendor_eval_export (main.py:14734)
- master_vendor_eval_page (main.py:14484)
- vendor_eval_edit_page (main.py:14177)
- vendor_eval_edit_submit (main.py:14323)
- vendor_eval_history (main.py:14102)
- vendor_eval_submit (main.py:14031)

## vendor_evaluation_v2 (14개 함수)

- _vendor_eval_completed_target_count (main.py:417)
- master_vendor_eval_delete (main.py:14691)
- master_vendor_eval_delete_all (main.py:14709)
- master_vendor_eval_export (main.py:14734)
- master_vendor_eval_page (main.py:14484)
- master_vendor_eval_request_resubmit (main.py:14674)
- master_vendor_eval_summary (main.py:14798)
- vendor_eval_edit_page (main.py:14177)
- vendor_eval_edit_submit (main.py:14323)
- vendor_eval_history (main.py:14102)
- vendor_eval_page (main.py:13795)
- vendor_eval_reeval_next (main.py:14387)
- vendor_eval_reeval_start (main.py:14158)
- vendor_eval_submit (main.py:14031)

## vendor_master (8개 함수)

- _demo_purchase_rows (main.py:537)
- _process_vendor_master_csv_text (main.py:38070)
- _vendor_eval_target_vendor_count (main.py:410)
- init_db (main.py:2464)
- master_page (main.py:22241)
- vendor_master_add (main.py:15009)
- vendor_master_delete (main.py:15033)
- vendor_master_page (main.py:14913)
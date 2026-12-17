# 테이블별 사용 함수


## accounts (18개 함수)

- _create_device_auto_session (main.py:5168)
- _device_branch_choices (main.py:5059)
- _security_page_html (main.py:21454)
- add_branch (auth/login.py:170)
- authenticate (auth/login.py:282)
- delete_branch (auth/login.py:241)
- get_branches (auth/login.py:148)
- get_session (auth/login.py:359)
- init_auth_db (auth/login.py:53)
- master_notice_list (main.py:1155)
- master_security_issue_code (main.py:21606)
- master_stocktake_detail_page (main.py:28049)
- master_stocktake_page (main.py:27940)
- master_stocktake_result_page (main.py:28313)
- master_stocktake_result_resubmit (main.py:28498)
- master_stocktake_save (main.py:28265)
- master_view_as (main.py:21629)
- update_branch_account (auth/login.py:197)

## adjustment_log (5개 함수)

- _apply_hq_targets (main.py:75)
- adjust_delete_all_logs (main.py:13041)
- adjust_delete_logs (main.py:13014)
- adjust_get (main.py:12726)
- adjust_post (main.py:12977)

## auto_login_tokens (2개 함수)

- create_auto_login_token (auth/login.py:422)
- get_auto_login_info (auth/login.py:434)

## calendar (3개 함수)

- _cash_book_collect (main.py:33148)
- closing_cash_book_page (main.py:33329)
- closing_cash_book_xlsx (main.py:33451)

## cand (1개 함수)

- _po_get_unregistered_products (main.py:25773)

## cash_daily_movements (2개 함수)

- _closing_cash_carry (main.py:31045)
- _payment_upsert_cash_movement (main.py:30324)

## class (10개 함수)

- _closing_cash_html (main.py:31164)
- _po_verify_render_section (main.py:38941)
- closing_cash_book_page (main.py:33329)
- master_notice_detail (main.py:1378)
- master_notice_list (main.py:1155)
- notice_list_page (main.py:977)
- purchase_order_product_settings_page (main.py:24653)
- safety_stock_compare_page (main.py:39546)
- safety_stock_page (main.py:39993)
- safety_stock_tracking_page (main.py:24198)

## closing_cash (5개 함수)

- _cash_book_collect (main.py:33148)
- _closing_cash_carry (main.py:31045)
- _closing_cash_load (main.py:31024)
- closing_cash_save (main.py:33017)
- closing_page (main.py:31863)

## closing_cash_lines (5개 함수)

- _cash_book_collect (main.py:33148)
- _closing_cash_carry (main.py:31045)
- _closing_cash_load (main.py:31024)
- closing_cash_save (main.py:33017)
- closing_page (main.py:31863)

## closing_change_records (1개 함수)

- _capture_closing_change_record (main.py:32326)

## closing_guide_files (4개 함수)

- _closing_guide_bar (main.py:31416)
- closing_guide_file (main.py:34443)
- closing_guide_upload (main.py:34307)
- closing_guide_view (main.py:34361)

## closing_issues (1개 함수)

- closing_save (main.py:33550)

## closing_memos (2개 함수)

- _closing_get_memos (main.py:30990)
- _closing_save_memo (main.py:30997)

## closing_row_orders (2개 함수)

- _closing_row_order (main.py:30714)
- closing_row_order_save (main.py:32862)

## closing_saves (8개 함수)

- _cl_notify_targets (main.py:35650)
- _closing_get_save (main.py:30981)
- _closing_verify_current (main.py:35115)
- _security_page_html (main.py:21454)
- closing_changes_page (main.py:32349)
- closing_page (main.py:31863)
- closing_save (main.py:33550)
- cron_closing_changes_capture (main.py:36004)

## collections (2개 함수)

- _capture_safety_stock_snapshot (main.py:23934)
- _closing_verify_day_diff (main.py:35149)

## cron_failure_log (3개 함수)

- _cron_last_failure (main.py:40722)
- cron_failure_log_page (main.py:40550)
- report_cron_failure (main.py:40512)

## daily_stocktake_drafts (2개 함수)

- api_daily_stocktake_draft_get (main.py:9360)
- api_daily_stocktake_draft_post (main.py:9400)

## daily_stocktake_lines (6개 함수)

- _dst_missing_items (main.py:9082)
- _dst_write_counts (main.py:9002)
- daily_stocktake_delete (main.py:9480)
- daily_stocktake_page (main.py:7240)
- init_db (main.py:2410)
- master_daily_stocktake_export (main.py:9809)

## daily_stocktake_saves (10개 함수)

- _dst_get_or_create_save (main.py:8977)
- _dst_write_counts (main.py:9002)
- api_daily_stocktake_status (main.py:9308)
- daily_stocktake_close (main.py:9182)
- daily_stocktake_delete (main.py:9480)
- daily_stocktake_page (main.py:7240)
- daily_stocktake_reopen (main.py:9259)
- init_db (main.py:2410)
- master_daily_stocktake_export (main.py:9809)
- master_daily_stocktake_page (main.py:9628)

## data (17개 함수)

- _closing_branch_compare_html (main.py:31794)
- _closing_receipt_form_html (main.py:32632)
- _closing_verify_compare_html (main.py:31715)
- closing_changes_page (main.py:32349)
- closing_page (main.py:31863)
- closing_payments_page (main.py:34912)
- closing_verify_page (main.py:35224)
- closing_verify_preview (main.py:35279)
- daily_stocktake_page (main.py:7240)
- daily_stocktake_test (main.py:8756)
- master_daily_stocktake_page (main.py:9628)
- purchase_order_preview_page (main.py:24389)
- purchase_order_settings_guide (main.py:25436)
- stock_closing_page (main.py:5966)
- stock_closing_status_page (main.py:10828)
- stock_closing_verify (main.py:6477)
- stock_closing_verify_sample (main.py:6698)

## datetime (90개 함수)

- _auto_safety_daily_stats (main.py:23460)
- _backfill_safety_stock_snapshots (main.py:24073)
- _capture_closing_change_record (main.py:32326)
- _capture_stock_reflect_record (main.py:35965)
- _capture_stock_snapshot_on_input (main.py:30029)
- _cash_book_collect (main.py:33148)
- _cleanup_orphan_inventory (main.py:27217)
- _cleanup_sales_retention (main.py:28992)
- _closing_cash_carry (main.py:31045)
- _closing_cash_html (main.py:31164)
- _compute_purchase_tracking_snapshot (main.py:36291)
- _compute_safety_recommendations (main.py:39289)
- _db_admin_collect_overview (main.py:22173)
- _demo_purchase_rows (main.py:492)
- _dst_validate_common (main.py:9103)
- _eod_alert_candidates (main.py:18933)
- _fallback_sweep_stale (main.py:27432)
- _fetch_and_process_purchase_records_csv (main.py:36493)
- _hours_ago (main.py:40733)
- _hq_today (main.py:70)
- _kst_now (main.py:38481)
- _kst_today (main.py:13244)
- _now (auth/device.py:25)
- _payment_backfill_snapshots (main.py:30537)
- _payment_cleanup_old_records (main.py:29658)
- _payment_freshness (main.py:29541)
- _payment_parse_kst_ts (main.py:29841)
- _payment_parse_s3_lm (main.py:29852)
- _payment_refresh_start_snapshot (main.py:30378)
- _receipt_ocr_backfill (main.py:34000)
- _safety_compare_load (main.py:39395)
- _safety_stock_dormant_sweep (main.py:23402)
- _sales_rolling_dates (main.py:29022)
- _sc_day_flows (main.py:5776)
- _sc_match_flows (main.py:5843)
- _security_page_html (main.py:21454)
- _select_stocktake_items (main.py:27798)
- _stock_closing_editable_dates (main.py:5630)
- _stock_closing_live_items (main.py:5637)
- _sync_payment_latest (main.py:29862)

## device_auth_pending (4개 함수)

- consume_pending_login (auth/device.py:320)
- create_pending_login (auth/device.py:292)
- get_pending_login (auth/device.py:308)
- increment_pending_attempt (auth/device.py:327)

## device_registration_codes (2개 함수)

- create_registration_code (auth/device.py:133)
- verify_registration_code (auth/device.py:152)

## email (3개 함수)

- _payment_freshness (main.py:29541)
- _payment_parse_s3_lm (main.py:29852)
- send_email (main.py:40456)

## eod_alert_exclusion (4개 함수)

- _eod_alert_candidates (main.py:18933)
- purchase_order_eod_exception_list (main.py:26571)
- purchase_order_eod_exception_save (main.py:26585)
- purchase_order_product_settings_page (main.py:24653)

## eod_alert_log (2개 함수)

- _eod_alert_candidates (main.py:18933)
- cron_send_eod_alert (main.py:19255)

## eval_criteria (11개 함수)

- eval_criteria_add (main.py:20938)
- eval_criteria_delete (main.py:20983)
- eval_criteria_option_add (main.py:21020)
- eval_criteria_page (main.py:20778)
- eval_criteria_toggle (main.py:21006)
- eval_criteria_update_info (main.py:20962)
- master_vendor_eval_export (main.py:14190)
- master_vendor_eval_page (main.py:13940)
- vendor_eval_edit_page (main.py:13633)
- vendor_eval_history (main.py:13558)
- vendor_eval_page (main.py:13251)

## eval_criteria_option (8개 함수)

- eval_criteria_option_add (main.py:21020)
- eval_criteria_option_delete (main.py:21046)
- eval_criteria_option_edit (main.py:21072)
- eval_criteria_page (main.py:20778)
- vendor_eval_edit_page (main.py:13633)
- vendor_eval_edit_submit (main.py:13779)
- vendor_eval_page (main.py:13251)
- vendor_eval_submit (main.py:13487)

## fallback_payloads (8개 함수)

- _fallback_discard (main.py:27417)
- _fallback_peek (main.py:27400)
- _fallback_put (main.py:27366)
- _fallback_sweep_stale (main.py:27432)
- _fallback_take (main.py:27381)
- _payment_live_local_health (main.py:29606)
- cron_fallback_status (main.py:37022)
- master_cron_manage_page (main.py:40742)

## fastapi (39개 함수)

- _dst_draft_scope (main.py:9340)
- _dst_parse_counts (main.py:8922)
- _dst_parse_locs (main.py:8950)
- _dst_validate_common (main.py:9103)
- _generate_app_icon (main.py:21221)
- api_daily_stocktake_draft_get (main.py:9360)
- api_daily_stocktake_draft_post (main.py:9400)
- api_daily_stocktake_status (main.py:9308)
- api_page_desc (main.py:9520)
- api_presence_heartbeat (main.py:9556)
- api_presence_list (main.py:9601)
- closing_guide_file (main.py:34443)
- closing_guide_official (main.py:34429)
- closing_image (main.py:34274)
- closing_notify_toggle (main.py:35852)
- closing_notify_toggle_branch (main.py:35877)
- closing_notify_toggle_branch_all (main.py:35899)
- closing_reminder_test (main.py:35934)
- daily_stocktake_close (main.py:9182)
- daily_stocktake_delete (main.py:9480)
- daily_stocktake_reopen (main.py:9259)
- daily_stocktake_save (main.py:9133)
- inquiry_photo (main.py:34774)
- pwa_manifest (main.py:21143)
- pwa_service_worker (main.py:21160)
- qr_download (main.py:11619)
- scan_probe (main.py:12641)
- stock_closing_notify_desc (main.py:10303)
- stock_closing_notify_toggle (main.py:10267)
- stock_closing_notify_toggle_branch (main.py:10334)
- stock_closing_notify_toggle_branch_all (main.py:10396)
- stock_closing_reminder_test (main.py:10726)
- stock_closing_request (main.py:10433)
- stock_closing_request_test (main.py:10688)
- stock_closing_save (main.py:6928)
- ui_fonts (main.py:21386)
- ui_mock_preview (main.py:21251)
- ui_preview (main.py:21288)
- ui_v2_css (main.py:21279)

## hq_bonus_log (2개 함수)

- _apply_hq_targets (main.py:75)
- init_db (main.py:2410)

## html (54개 함수)

- _cash_book_rows_html (main.py:33284)
- _cl_notify_panel (main.py:35784)
- _closing_box (main.py:31847)
- _closing_branch_compare_html (main.py:31794)
- _closing_cash_html (main.py:31164)
- _closing_compare_table_html (main.py:31599)
- _closing_guide_bar (main.py:31416)
- _closing_receipt_form_html (main.py:32632)
- _closing_stat_chip (main.py:30610)
- _closing_status_card (main.py:30600)
- _closing_verify_compare_html (main.py:31715)
- _closing_verify_example_html (main.py:35202)
- _device_profile_form_fields (main.py:5127)
- _device_verify_html (main.py:5330)
- _my_security_page (main.py:5392)
- _po_verify_export_form_html (main.py:39013)
- _po_verify_page_html (main.py:38975)
- _po_verify_render_section (main.py:38941)
- _purchase_record_status_badge (main.py:656)
- _security_page_html (main.py:21454)
- adjust_get (main.py:12726)
- closing_cash_book_page (main.py:33329)
- closing_changes_page (main.py:32349)
- closing_guide_view (main.py:34361)
- closing_page (main.py:31863)
- closing_payments_page (main.py:34912)
- closing_receipt_view (main.py:34809)
- closing_verify_page (main.py:35224)
- closing_verify_preview (main.py:35279)
- dashboard (main.py:10954)
- inquiry_page (main.py:34486)
- inventory_page (main.py:11264)
- master_cron_manage_page (main.py:40742)
- master_data_page (main.py:22755)
- master_inquiries_page (main.py:34663)
- master_login_history_page (main.py:17690)
- master_stocktake_result_page (main.py:28313)
- master_survey_responses_page (main.py:16888)
- master_vendor_eval_page (main.py:13940)
- master_webhook_send_log_page (main.py:17582)

## id (3개 함수)

- _stmt_detail_html (main.py:41927)
- master_db_admin_page (main.py:22517)
- purchase_tracking_status_page (main.py:26611)

## if (7개 함수)

- _capture_stock_reflect_record (main.py:35965)
- _ensure_closing_change_records (main.py:32317)
- cron_cleanup_old_data (main.py:775)
- ensure_rollup_tables (rollup_actuals.py:18)
- init_auth_db (auth/login.py:53)
- init_db (main.py:2410)
- init_device_auth_db (auth/device.py:54)

## in (3개 함수)

- _db_admin_build_metric_jobs (main.py:22095)
- _db_admin_collect_overview (main.py:22173)
- cron_cleanup_old_data (main.py:775)

## information_schema (1개 함수)

- _db_admin_collect_overview (main.py:22173)

## input (2개 함수)

- _closing_cash_html (main.py:31164)
- purchase_order_product_settings_page (main.py:24653)

## inquiries (5개 함수)

- inquiry_page (main.py:34486)
- inquiry_photo (main.py:34774)
- inquiry_submit (main.py:34569)
- master_inquiries_page (main.py:34663)
- master_inquiries_read (main.py:34748)

## inquiry_photos (3개 함수)

- inquiry_photo (main.py:34774)
- inquiry_submit (main.py:34569)
- master_inquiries_page (main.py:34663)

## inventory (21개 함수)

- _capture_stock_snapshot_on_input (main.py:30029)
- _cleanup_orphan_inventory (main.py:27217)
- _daily_stocktake_items (main.py:7159)
- _fetch_and_process_s3_csv (main.py:27447)
- _process_raw_upload (main.py:37770)
- _process_raw_upload_master (main.py:37593)
- _safety_stock_dormant_sweep (main.py:23402)
- _stock_closing_live_items (main.py:5637)
- _take_stock_snapshot (main.py:30073)
- adjust_quantity (main.py:11964)
- api_qty (main.py:13056)
- cron_check_qr_raw_mismatch (main.py:18773)
- dashboard (main.py:10954)
- inventory_delete_selected (main.py:11430)
- inventory_page (main.py:11264)
- master_data_add (main.py:22926)
- master_data_upload (main.py:22974)
- master_stocktake_detail_page (main.py:28049)
- master_test_qr_raw_mismatch (main.py:19439)
- qr_init_upload (main.py:38282)
- qr_init_upload_ajax (main.py:38216)

## inventory_orphan_cleanup_log (2개 함수)

- _cleanup_orphan_inventory (main.py:27217)
- _log_row (main.py:27301)

## io (5개 함수)

- master_stocktake_result_export (main.py:28557)
- master_survey_target_list_upload (main.py:17204)
- purchase_order_product_master_upload (main.py:26406)
- safety_stock_compare_export (main.py:39889)
- safety_stock_upload (main.py:40354)

## items (22개 함수)

- _demo_purchase_rows (main.py:492)
- _do_scan_and_log (main.py:12401)
- _fetch_and_process_s3_csv (main.py:27447)
- _process_raw_upload (main.py:37770)
- _process_raw_upload_master (main.py:37593)
- _scan_get_core (main.py:12167)
- adjust_get (main.py:12726)
- adjust_post (main.py:12977)
- adjust_quantity (main.py:11964)
- generate_qr_image (main.py:11665)
- is_item_consumable (main.py:183)
- master_data_add (main.py:22926)
- master_data_delete_all (main.py:23059)
- master_data_delete_selected (main.py:23038)
- master_data_page (main.py:22755)
- master_data_upload (main.py:22974)
- master_page (main.py:21672)
- master_qr_generate_bulk (main.py:39201)
- qr_download (main.py:11619)
- qr_page (main.py:11688)
- scan_dup (main.py:12259)
- scan_post (main.py:12680)

## l (1개 함수)

- _sync_item_names_by_code (main.py:27166)

## login_history (2개 함수)

- create_session (auth/login.py:342)
- master_login_history_page (main.py:17690)

## login_security (1개 함수)

- authenticate (auth/login.py:282)

## menu_permission (3개 함수)

- get_menu_permissions (auth/login.py:453)
- has_menu_permission (auth/login.py:440)
- set_menu_permission (auth/login.py:464)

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

- master_notice_create (main.py:1354)
- master_notice_delete (main.py:1595)
- master_notice_detail (main.py:1378)
- master_notice_list (main.py:1155)
- master_notice_update (main.py:1570)
- notice_detail_page (main.py:1024)
- notice_list_page (main.py:977)
- notice_popup_check (main.py:1098)

## notice_popup_dismiss (3개 함수)

- master_notice_delete (main.py:1595)
- notice_popup_check (main.py:1098)
- notice_popup_dismiss (main.py:1126)

## notice_read_log (6개 함수)

- master_notice_delete (main.py:1595)
- master_notice_detail (main.py:1378)
- master_notice_list (main.py:1155)
- notice_detail_page (main.py:1024)
- notice_list_page (main.py:977)
- notice_mark_read (main.py:1077)

## notification_events (1개 함수)

- send_push_notification (main.py:918)

## on (1개 함수)

- init_db (main.py:2410)

## openpyxl (10개 함수)

- _build_po_verify_excel (main.py:39031)
- _build_purchase_order_excel (main.py:38511)
- _parse_sales_xlsx (main.py:29177)
- master_daily_stocktake_export (main.py:9809)
- master_stocktake_result_export (main.py:28557)
- master_survey_responses_export (main.py:17414)
- master_vendor_eval_export (main.py:14190)
- purchase_tracking_status_export (main.py:26944)
- safety_stock_compare_export (main.py:39889)
- statement_check_export (main.py:42978)

## order_cycle_vendor_rule (4개 함수)

- _compute_purchase_order_candidates (main.py:23503)
- purchase_order_product_settings_page (main.py:24653)
- purchase_order_vendor_rule_delete (main.py:26390)
- purchase_order_vendor_rule_save (main.py:26341)

## order_policy (1개 함수)

- _parse_order_cycle (main.py:25934)

## page_presence (2개 함수)

- api_presence_heartbeat (main.py:9556)
- api_presence_list (main.py:9601)

## payment_day_snapshots (9개 함수)

- _closing_load_all (main.py:30643)
- _payment_available_branch_names (main.py:30530)
- _payment_available_dates (main.py:30523)
- _payment_insert_snapshot (main.py:30338)
- _payment_refresh_start_snapshot (main.py:30378)
- _payment_rows_for_date (main.py:30484)
- _payment_snapshot_row (main.py:30355)
- _security_page_html (main.py:21454)
- cron_backfill_payment_snapshots (main.py:863)

## payment_records (23개 함수)

- _cash_book_collect (main.py:33148)
- _cl_notify_panel (main.py:35784)
- _cl_notify_targets (main.py:35650)
- _closing_cash_carry (main.py:31045)
- _closing_guess_guardians (main.py:30928)
- _closing_load_all (main.py:30643)
- _closing_mslot_groups (main.py:31693)
- _closing_payment_fingerprint (main.py:30751)
- _closing_resolve_branch (main.py:30623)
- _closing_verify_current (main.py:35115)
- _payment_available_branch_names (main.py:30530)
- _payment_available_dates (main.py:30523)
- _payment_backfill_snapshots (main.py:30537)
- _payment_capture_start_snapshot (main.py:30430)
- _payment_cleanup_old_records (main.py:29658)
- _payment_create_final_snapshots (main.py:30445)
- _payment_live_rows (main.py:30296)
- _payment_rows_for_date (main.py:30484)
- _save_payment_rows (main.py:29456)
- closing_changes_page (main.py:32349)
- closing_page (main.py:31863)
- cron_backfill_payment_snapshots (main.py:863)
- master_cron_manage_page (main.py:40742)

## payment_slot_state (1개 함수)

- _save_payment_rows (main.py:29456)

## payment_sync_log (9개 함수)

- _payment_cleanup_old_records (main.py:29658)
- _payment_live_local_health (main.py:29606)
- _payment_log_insert (main.py:29586)
- _payment_prev_success (main.py:29522)
- closing_page (main.py:31863)
- closing_verify_page (main.py:35224)
- cron_check_external_data_freshness (main.py:36966)
- cron_fallback_status (main.py:37022)
- master_cron_manage_page (main.py:40742)

## permission_template (2개 함수)

- get_permission_templates (auth/login.py:475)
- save_permission_template (auth/login.py:496)

## permission_template_item (2개 함수)

- get_template_items (auth/login.py:485)
- save_permission_template (auth/login.py:496)

## pg_stat_user_tables (1개 함수)

- _db_admin_collect_overview (main.py:22173)

## pil (4개 함수)

- _compress_image_for_teams_upload (main.py:20487)
- _generate_app_icon (main.py:21221)
- closing_upload (main.py:34191)
- generate_qr_bytes (main.py:11520)

## product_lead_time (1개 함수)

- _process_lead_time_upload (main.py:36398)

## product_master (31개 함수)

- _cleanup_orphan_inventory (main.py:27217)
- _compute_purchase_order_candidates (main.py:23503)
- _compute_purchase_tracking_snapshot (main.py:36291)
- _compute_safety_recommendations (main.py:39289)
- _daily_stocktake_pm_map (main.py:7106)
- _demo_purchase_rows (main.py:492)
- _eod_alert_candidates (main.py:18933)
- _fetch_and_process_purchase_records_csv (main.py:36493)
- _item_cost_map (rollup_actuals.py:109)
- _po_get_unregistered_products (main.py:25773)
- _po_load_product_info (main.py:38492)
- _po_resolve_item_code (main.py:26506)
- _po_verify_build_context (main.py:38824)
- _process_product_master_csv_text (main.py:37213)
- _process_purchase_records_upload (main.py:36194)
- _set_manual_safety_override (main.py:25950)
- _set_min_safety_qty (main.py:25907)
- _set_order_cycle (main.py:25973)
- _stmt_products (main.py:41653)
- init_db (main.py:2410)
- is_item_consumable (main.py:183)
- purchase_order_product_master_bulk_apply (main.py:26232)
- purchase_order_product_master_bulk_save (main.py:26136)
- purchase_order_product_master_hide (main.py:26294)
- purchase_order_product_master_register_new (main.py:25840)
- purchase_order_product_master_save (main.py:26034)
- purchase_order_product_master_unhide_item (main.py:26317)
- purchase_order_product_master_upload (main.py:26406)
- purchase_order_product_settings_page (main.py:24653)
- purchase_order_settings_guide (main.py:25436)
- purchase_tracking_page (main.py:23071)

## psycopg2 (1개 함수)

- _capture_safety_stock_snapshot (main.py:23934)

## pull_requests (4개 함수)

- _create_pull_request (main.py:36746)
- cron_pull_request_complete (main.py:36830)
- cron_pull_request_pending (main.py:36799)
- master_pull_request_status (main.py:41130)

## purchase_approvals (2개 함수)

- cron_upload_purchase_approvals (main.py:36857)
- master_purchase_approvals_data (main.py:41155)

## purchase_order_monthly_exception (5개 함수)

- _compute_purchase_order_candidates (main.py:23503)
- purchase_order_monthly_exception_list (main.py:26517)
- purchase_order_monthly_exception_save (main.py:26537)
- purchase_order_product_settings_page (main.py:24653)
- purchase_order_settings_guide (main.py:25436)

## purchase_records (19개 함수)

- _compute_purchase_order_candidates (main.py:23503)
- _compute_purchase_tracking_snapshot (main.py:36291)
- _daily_stocktake_pm_map (main.py:7106)
- _eod_alert_candidates (main.py:18933)
- _fetch_and_process_purchase_records_csv (main.py:36493)
- _po_get_unregistered_products (main.py:25773)
- _process_purchase_records_upload (main.py:36194)
- _safety_stock_dormant_sweep (main.py:23402)
- _stmt_fetch_orders (main.py:41742)
- cron_check_external_data_freshness (main.py:36966)
- cron_fallback_status (main.py:37022)
- fetch_new_purchase_records_since (main.py:631)
- fetch_purchase_records (main.py:576)
- init_db (main.py:2410)
- master_cron_manage_page (main.py:40742)
- purchase_tracking_page (main.py:23071)
- purchase_tracking_status_export (main.py:26944)
- purchase_tracking_status_page (main.py:26611)
- recompute_month (rollup_actuals.py:134)

## purchase_tracking_snapshot (4개 함수)

- _compute_purchase_tracking_snapshot (main.py:36291)
- purchase_tracking_history_page (main.py:27057)
- purchase_tracking_status_export (main.py:26944)
- purchase_tracking_status_page (main.py:26611)

## push_notification_settings (4개 함수)

- push_get_settings (main.py:2204)
- push_subscribe (main.py:2149)
- push_update_settings (main.py:2226)
- send_push_notification (main.py:918)

## push_subscriptions (4개 함수)

- push_get_settings (main.py:2204)
- push_subscribe (main.py:2149)
- push_update_settings (main.py:2226)
- send_push_notification (main.py:918)

## pypdf (1개 함수)

- _stmt_parse_pdf (main.py:41575)

## pywebpush (1개 함수)

- send_push_notification (main.py:918)

## qna_answer (7개 함수)

- master_qna_answer (main.py:2121)
- master_qna_delete (main.py:2108)
- master_qna_detail (main.py:2021)
- qna_delete (main.py:1957)
- qna_detail_page (main.py:1774)
- qna_edit_form (main.py:1853)
- qna_edit_submit (main.py:1924)

## qna_post (10개 함수)

- master_qna_answer (main.py:2121)
- master_qna_delete (main.py:2108)
- master_qna_detail (main.py:2021)
- master_qna_list (main.py:1982)
- qna_delete (main.py:1957)
- qna_detail_page (main.py:1774)
- qna_edit_form (main.py:1853)
- qna_edit_submit (main.py:1924)
- qna_list_page (main.py:1613)
- qna_write_submit (main.py:1720)

## qr_init_log (2개 함수)

- qr_init_upload (main.py:38282)
- qr_init_upload_ajax (main.py:38216)

## raw_inventory (25개 함수)

- _capture_stock_snapshot_on_input (main.py:30029)
- _cleanup_orphan_inventory (main.py:27217)
- _eod_alert_candidates (main.py:18933)
- _fetch_and_process_s3_csv (main.py:27447)
- _po_get_unregistered_products (main.py:25773)
- _process_raw_upload (main.py:37770)
- _process_raw_upload_master (main.py:37593)
- _raw_inventory_map_asof (main.py:24031)
- _select_stocktake_items (main.py:27798)
- _sync_item_names_by_code (main.py:27166)
- _take_stock_snapshot (main.py:30073)
- cron_check_external_data_freshness (main.py:36966)
- cron_fallback_status (main.py:37022)
- dashboard (main.py:10954)
- fetch_raw_inventory (main.py:5611)
- master_cron_manage_page (main.py:40742)
- master_data_add (main.py:22926)
- master_data_upload (main.py:22974)
- master_page (main.py:21672)
- master_stocktake_detail_page (main.py:28049)
- purchase_tracking_status_export (main.py:26944)
- purchase_tracking_status_page (main.py:26611)
- raw_branch_page (main.py:37968)
- raw_upload_clear (main.py:37944)
- raw_upload_page (main.py:24526)

## raw_inventory_history (3개 함수)

- _fetch_and_process_s3_csv (main.py:27447)
- _raw_inventory_map_asof (main.py:24031)
- stock_closing_verify (main.py:6477)

## raw_inventory_sync_state (5개 함수)

- _fetch_and_process_s3_csv (main.py:27447)
- cron_check_external_data_freshness (main.py:36966)
- cron_fallback_status (main.py:37022)
- dashboard (main.py:10954)
- master_cron_manage_page (main.py:40742)

## receipt_entries (4개 함수)

- _closing_load_all (main.py:30643)
- _closing_save_receipt_groups (main.py:31468)
- closing_receipt_page (main.py:32675)
- closing_receipt_save (main.py:32723)

## receipt_entry_lines (4개 함수)

- _closing_load_all (main.py:30643)
- _closing_save_receipt_groups (main.py:31468)
- closing_receipt_page (main.py:32675)
- closing_receipt_save (main.py:32723)

## receipt_images (8개 함수)

- _receipt_ocr_backfill (main.py:34000)
- closing_image (main.py:34274)
- closing_image_delete (main.py:34865)
- closing_page (main.py:31863)
- closing_receipt_view (main.py:34809)
- closing_upload (main.py:34191)
- init_db (main.py:2410)
- receipt_ocr_image (main.py:34103)

## receipt_ocr_corrections (1개 함수)

- _closing_save_receipt_groups (main.py:31468)

## receipt_ocr_jobs (7개 함수)

- _receipt_ocr_backfill (main.py:34000)
- _receipt_ocr_enqueue (main.py:33989)
- closing_page (main.py:31863)
- closing_upload (main.py:34191)
- receipt_ocr_claim (main.py:34049)
- receipt_ocr_image (main.py:34103)
- receipt_ocr_result (main.py:34128)

## receipt_ocr_parser (1개 함수)

- _receipt_ocr_clean_payload (main.py:34019)

## receipt_ocr_results (2개 함수)

- _closing_receipt_ocr_prefill (main.py:31546)
- receipt_ocr_result (main.py:34128)

## rollup_actuals (3개 함수)

- _save_sales_rows (main.py:28849)
- cron_rollup_monthly_actuals (main.py:36147)
- cron_sync_sales_latest (main.py:36122)

## rollup_dirty_month (2개 함수)

- mark_rollup_dirty (rollup_actuals.py:79)
- rollup_months (rollup_actuals.py:215)

## safety_stock (12개 함수)

- _compute_purchase_order_candidates (main.py:23503)
- _compute_safety_recommendations (main.py:39289)
- _eod_alert_candidates (main.py:18933)
- _po_get_unregistered_products (main.py:25773)
- _po_verify_build_context (main.py:38824)
- _safety_stock_dormant_sweep (main.py:23402)
- safety_stock_compare_apply (main.py:39742)
- safety_stock_delete (main.py:40417)
- safety_stock_delete_all (main.py:40438)
- safety_stock_page (main.py:39993)
- safety_stock_save (main.py:40317)
- safety_stock_upload (main.py:40354)

## safety_stock_change_log (1개 함수)

- safety_stock_compare_apply (main.py:39742)

## safety_stock_daily_snapshot (5개 함수)

- _capture_safety_stock_snapshot (main.py:23934)
- _safety_tracking_fetch (main.py:24104)
- _safety_tracking_summary (main.py:24179)
- init_db (main.py:2410)
- safety_stock_tracking_page (main.py:24198)

## safety_stock_dormant (1개 함수)

- _safety_stock_dormant_sweep (main.py:23402)

## sales_excluded_summary (4개 함수)

- _cleanup_sales_retention (main.py:28992)
- _known_excluded_names (main.py:28816)
- _save_sales_excluded (main.py:28826)
- _sync_sales_records (main.py:28920)

## sales_item_alias (2개 함수)

- _sales_alias_map (main.py:28760)
- init_db (main.py:2410)

## sales_records (13개 함수)

- _auto_safety_daily_stats (main.py:23460)
- _cleanup_sales_retention (main.py:28992)
- _compute_safety_recommendations (main.py:39289)
- _eod_alert_candidates (main.py:18933)
- _safety_compare_load (main.py:39395)
- _safety_stock_dormant_sweep (main.py:23402)
- _save_sales_rows (main.py:28849)
- _sc_day_flows (main.py:5776)
- _sync_sales_records (main.py:28920)
- cron_check_external_data_freshness (main.py:36966)
- cron_fallback_status (main.py:37022)
- master_cron_manage_page (main.py:40742)
- recompute_month (rollup_actuals.py:134)

## scan_log (12개 함수)

- _do_scan_and_log (main.py:12401)
- _sc_day_flows (main.py:5776)
- _scan_get_core (main.py:12167)
- _stock_closing_live_items (main.py:5637)
- _today_scan_out_map (main.py:53)
- dashboard (main.py:10954)
- master_sc_estimate_test (main.py:6764)
- scan_done (main.py:12432)
- scan_log_delete (main.py:21093)
- scan_log_delete_all (main.py:21121)
- scan_log_page (main.py:13078)
- scan_post (main.py:12680)

## scan_pending_confirm (3개 함수)

- _scan_get_core (main.py:12167)
- scan_confirm (main.py:12366)
- scan_dup (main.py:12259)

## scan_probe_log (1개 함수)

- scan_probe (main.py:12641)

## scan_view_log (2개 함수)

- _scan_log_view (main.py:12046)
- scan_done (main.py:12432)

## sessions (9개 함수)

- _view_as_readonly_guard (main.py:229)
- create_session (auth/login.py:342)
- delete_session (auth/login.py:415)
- get_session (auth/login.py:359)
- init_auth_db (auth/login.py:53)
- master_view_as (main.py:21629)
- master_view_as_exit (main.py:21654)
- my_security_enroll (main.py:5443)
- revoke_device (auth/device.py:279)

## set (34개 함수)

- _apply_hq_targets (main.py:75)
- _capture_safety_stock_snapshot (main.py:23934)
- _compute_purchase_tracking_snapshot (main.py:36291)
- _dst_write_counts (main.py:9002)
- _fetch_and_process_purchase_records_csv (main.py:36493)
- _fetch_and_process_s3_csv (main.py:27447)
- _freshness_should_alert (main.py:36948)
- _payment_upsert_cash_movement (main.py:30324)
- _process_lead_time_upload (main.py:36398)
- _process_product_master_csv_text (main.py:37213)
- _process_purchase_records_upload (main.py:36194)
- _process_raw_upload (main.py:37770)
- _process_raw_upload_master (main.py:37593)
- _process_vendor_master_csv_text (main.py:37459)
- _sales_rolling_set_status (main.py:29033)
- api_daily_stocktake_draft_post (main.py:9400)
- api_presence_heartbeat (main.py:9556)
- closing_cash_save (main.py:33017)
- cron_upload_purchase_approvals (main.py:36857)
- mark_rollup_dirty (rollup_actuals.py:79)
- master_data_add (main.py:22926)
- master_data_upload (main.py:22974)
- master_survey_target_list_upload (main.py:17204)
- notice_popup_dismiss (main.py:1126)
- purchase_order_product_master_save (main.py:26034)
- purchase_order_product_master_upload (main.py:26406)
- qr_init_upload (main.py:38282)
- qr_init_upload_ajax (main.py:38216)
- receipt_ocr_result (main.py:34128)
- safety_stock_compare_apply (main.py:39742)
- safety_stock_save (main.py:40317)
- safety_stock_upload (main.py:40354)
- statement_check_alias_save (main.py:43129)
- upsert_suffix (db.py:81)

## sqlite_master (1개 함수)

- init_db (main.py:2410)

## starlette (1개 함수)

- _ui_v2_html_inject (main.py:294)

## statement_item_map (8개 함수)

- _stmt_alias_rows (main.py:41680)
- _stmt_import_file (main.py:42753)
- statement_check_alias_delete (main.py:43159)
- statement_check_alias_save (main.py:43129)
- statement_check_alias_update (main.py:42709)
- statement_check_aliases_page (main.py:42566)
- statement_check_export (main.py:42978)
- statement_check_save (main.py:43030)

## statement_rows (7개 함수)

- _stmt_compare (main.py:41799)
- _stmt_import_file (main.py:42753)
- statement_check_delete (main.py:43177)
- statement_check_export (main.py:42978)
- statement_check_month_page (main.py:42401)
- statement_check_page (main.py:42380)
- statement_check_save (main.py:43030)

## statement_uploads (8개 함수)

- _stmt_compare (main.py:41799)
- _stmt_detail_html (main.py:41927)
- _stmt_import_file (main.py:42753)
- statement_check_delete (main.py:43177)
- statement_check_export (main.py:42978)
- statement_check_month_page (main.py:42401)
- statement_check_page (main.py:42380)
- statement_check_save (main.py:43030)

## stock_closing_lines (6개 함수)

- _capture_stock_reflect_record (main.py:35965)
- init_db (main.py:2410)
- master_sc_estimate_test (main.py:6764)
- stock_closing_page (main.py:5966)
- stock_closing_save (main.py:6928)
- stock_closing_verify (main.py:6477)

## stock_closing_saves (11개 함수)

- _sc_mismatch_branches (main.py:10545)
- _sc_missing_branches (main.py:10505)
- _take_stock_snapshot (main.py:30073)
- cron_closing_changes_capture (main.py:36004)
- init_db (main.py:2410)
- master_sc_estimate_test (main.py:6764)
- stock_closing_page (main.py:5966)
- stock_closing_request (main.py:10433)
- stock_closing_save (main.py:6928)
- stock_closing_status_page (main.py:10828)
- stock_closing_verify (main.py:6477)

## stock_daily_snapshot (4개 함수)

- _capture_stock_snapshot_on_input (main.py:30029)
- _stock_closing_live_items (main.py:5637)
- _take_stock_snapshot (main.py:30073)
- stock_closing_save (main.py:6928)

## stock_reflect_records (1개 함수)

- _capture_stock_reflect_record (main.py:35965)

## stocktake_excluded_items (1개 함수)

- _select_stocktake_items (main.py:27798)

## stocktake_record (8개 함수)

- master_stocktake_detail_page (main.py:28049)
- master_stocktake_page (main.py:27940)
- master_stocktake_result_delete (main.py:28536)
- master_stocktake_result_export (main.py:28557)
- master_stocktake_result_page (main.py:28313)
- master_stocktake_result_resubmit (main.py:28498)
- master_stocktake_result_update (main.py:28470)
- master_stocktake_save (main.py:28265)

## stocktake_selection (4개 함수)

- _select_stocktake_items (main.py:27798)
- master_stocktake_detail_page (main.py:28049)
- master_stocktake_page (main.py:27940)
- master_stocktake_result_page (main.py:28313)

## style (15개 함수)

- _my_security_page (main.py:5392)
- _security_page_html (main.py:21454)
- _stmt_detail_html (main.py:41927)
- _stmt_list_html (main.py:42266)
- daily_stocktake_guide (main.py:8674)
- daily_stocktake_page (main.py:7240)
- master_cron_manage_page (main.py:40742)
- master_custom_channel_page (main.py:18202)
- master_qna_list (main.py:1982)
- master_stocktake_result_page (main.py:28313)
- purchase_order_new_product_guide (main.py:25326)
- purchase_order_product_settings_page (main.py:24653)
- qna_list_page (main.py:1613)
- statement_check_aliases_page (main.py:42566)
- statement_check_month_page (main.py:42401)

## survey (17개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:18694)
- master_survey_answer_key_link (main.py:15837)
- master_survey_create (main.py:15964)
- master_survey_delete (main.py:16046)
- master_survey_duplicate (main.py:16057)
- master_survey_list_page (main.py:15526)
- master_survey_qr (main.py:15860)
- master_survey_questions_page (main.py:16138)
- master_survey_responses_export (main.py:17414)
- master_survey_responses_page (main.py:16888)
- master_survey_toggle (main.py:16001)
- master_survey_update_info (main.py:16014)
- survey_answer_key_page (main.py:15888)
- survey_edit_page (main.py:15250)
- survey_list_page (main.py:14506)
- survey_submit (main.py:15066)
- survey_write_page (main.py:14619)

## survey_answer (7개 함수)

- master_survey_question_delete (main.py:16866)
- master_survey_questions_page (main.py:16138)
- master_survey_responses_export (main.py:17414)
- master_survey_responses_page (main.py:16888)
- survey_edit_page (main.py:15250)
- survey_edit_submit (main.py:15468)
- survey_submit (main.py:15066)

## survey_question (14개 함수)

- master_survey_duplicate (main.py:16057)
- master_survey_list_page (main.py:15526)
- master_survey_question_delete (main.py:16866)
- master_survey_question_reorder (main.py:16761)
- master_survey_question_save (main.py:16685)
- master_survey_question_toggle (main.py:16852)
- master_survey_questions_page (main.py:16138)
- master_survey_responses_export (main.py:17414)
- master_survey_responses_page (main.py:16888)
- survey_answer_key_page (main.py:15888)
- survey_edit_page (main.py:15250)
- survey_edit_submit (main.py:15468)
- survey_submit (main.py:15066)
- survey_write_page (main.py:14619)

## survey_question_option (9개 함수)

- master_survey_duplicate (main.py:16057)
- master_survey_question_save (main.py:16685)
- master_survey_questions_page (main.py:16138)
- master_survey_responses_export (main.py:17414)
- master_survey_responses_page (main.py:16888)
- survey_answer_key_page (main.py:15888)
- survey_edit_page (main.py:15250)
- survey_submit (main.py:15066)
- survey_write_page (main.py:14619)

## survey_response (10개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:18694)
- master_survey_list_page (main.py:15526)
- master_survey_responses_delete (main.py:17395)
- master_survey_responses_export (main.py:17414)
- master_survey_responses_page (main.py:16888)
- master_survey_responses_request_resubmit (main.py:17184)
- survey_edit_page (main.py:15250)
- survey_edit_submit (main.py:15468)
- survey_list_page (main.py:14506)
- survey_submit (main.py:15066)

## survey_score_legend (4개 함수)

- master_survey_create (main.py:15964)
- master_survey_duplicate (main.py:16057)
- survey_edit_page (main.py:15250)
- survey_write_page (main.py:14619)

## survey_section (8개 함수)

- master_survey_duplicate (main.py:16057)
- master_survey_question_reorder (main.py:16761)
- master_survey_questions_page (main.py:16138)
- master_survey_section_delete (main.py:16839)
- master_survey_section_save (main.py:16807)
- survey_answer_key_page (main.py:15888)
- survey_edit_page (main.py:15250)
- survey_write_page (main.py:14619)

## survey_target_list (5개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:18694)
- master_survey_responses_export (main.py:17414)
- master_survey_responses_page (main.py:16888)
- master_survey_target_list_clear (main.py:17384)
- master_survey_target_list_upload (main.py:17204)

## system_settings (48개 함수)

- _apply_hq_targets (main.py:75)
- _cl_branch_on_set (main.py:35633)
- _cl_setting_on (main.py:35612)
- _cl_setting_set (main.py:35619)
- _compute_purchase_order_candidates (main.py:23503)
- _cron_failure_notifications_enabled (main.py:40498)
- _cron_job_enabled (main.py:40638)
- _cron_source_custom (main.py:40666)
- _freshness_should_alert (main.py:36948)
- _ns_teams_enabled (main.py:19685)
- _pagedesc_fetch (main.py:3986)
- _process_product_master_csv_text (main.py:37213)
- _process_vendor_master_csv_text (main.py:37459)
- _sales_rolling_set_status (main.py:29033)
- _sc_branch_on_set (main.py:10191)
- _sc_setting_on (main.py:10102)
- _sc_setting_text (main.py:10119)
- _scan_probe_enabled (main.py:12626)
- _select_stocktake_items (main.py:27798)
- _stocktake_send_announce (main.py:27747)
- api_page_desc (main.py:9520)
- closing_notify_toggle_branch_all (main.py:35899)
- column_defaults_save (main.py:3899)
- cron_check_new_purchase (main.py:18835)
- cron_check_qr_raw_mismatch (main.py:18773)
- cron_closing_reminder (main.py:36051)
- cron_fallback_status (main.py:37022)
- cron_send_eod_alert (main.py:19255)
- cron_send_unsubmitted_reminder (main.py:18621)
- cron_stock_closing_reminder (main.py:10764)
- master_cron_manage_page (main.py:40742)
- master_cron_manage_source_url (main.py:41219)
- master_cron_manage_toggle (main.py:41184)
- master_notification_settings_page (main.py:19614)
- master_teams_webhook_page (main.py:19800)
- master_test_eod_alert (main.py:19063)
- master_toggle_eod_alert (main.py:19140)
- master_toggle_eod_alert_test (main.py:19168)
- master_toggle_purchase_new_teams (main.py:19587)
- master_toggle_qr_raw_mismatch_teams (main.py:19560)

## tbody (1개 함수)

- _stmt_detail_html (main.py:41927)

## td (2개 함수)

- _closing_cash_html (main.py:31164)
- notice_list_page (main.py:977)

## teams_custom_channel (5개 함수)

- cron_send_scheduled_messages (main.py:18575)
- master_custom_channel_add (main.py:18446)
- master_custom_channel_broadcast (main.py:18482)
- master_custom_channel_delete (main.py:18466)
- master_custom_channel_page (main.py:18202)

## teams_draft_message (4개 함수)

- master_draft_delete (main.py:20762)
- master_draft_list (main.py:20720)
- master_draft_save (main.py:20734)
- master_teams_webhook_page (main.py:19800)

## teams_scheduled_message (11개 함수)

- cron_send_scheduled_messages (main.py:18575)
- master_branch_schedule_add (main.py:20632)
- master_branch_schedule_delete (main.py:20707)
- master_branch_schedule_edit (main.py:20682)
- master_branch_schedule_list (main.py:20657)
- master_branch_schedule_toggle (main.py:20670)
- master_custom_channel_page (main.py:18202)
- master_schedule_add (main.py:18512)
- master_schedule_delete (main.py:18561)
- master_schedule_toggle (main.py:18546)
- master_teams_webhook_page (main.py:19800)

## teams_send_log (3개 함수)

- master_webhook_send_log_page (main.py:17582)
- send_teams_notification (main.py:5539)
- send_teams_notification_to_url (main.py:5494)

## teams_webhook (3개 함수)

- master_teams_webhook_page (main.py:19800)
- master_teams_webhook_save (main.py:20452)
- send_teams_notification (main.py:5539)

## trusted_devices (11개 함수)

- _my_security_page (main.py:5392)
- _retire_same_named_active_devices (main.py:5153)
- active_device_count (auth/device.py:239)
- create_trusted_device (auth/device.py:186)
- device_counts_by_login (auth/device.py:249)
- get_device_by_token (auth/device.py:210)
- get_session (auth/login.py:359)
- list_devices (auth/device.py:270)
- my_security_revoke (main.py:5472)
- revoke_device (auth/device.py:279)
- touch_device (auth/device.py:227)

## urllib (21개 함수)

- _closing_back_url (main.py:30590)
- _closing_branch_compare_html (main.py:31794)
- _sc_adjust_cell (main.py:5936)
- api_popose_po_export (main.py:9945)
- closing_cash_book_xlsx (main.py:33451)
- closing_changes_page (main.py:32349)
- closing_guide_file (main.py:34443)
- closing_image_delete (main.py:34865)
- closing_page (main.py:31863)
- master_daily_stocktake_export (main.py:9809)
- master_qr_generate_bulk (main.py:39201)
- master_survey_responses_export (main.py:17414)
- master_vendor_eval_export (main.py:14190)
- purchase_order_preview_export (main.py:38600)
- purchase_order_verify_export (main.py:39171)
- purchase_tracking_status_export (main.py:26944)
- safety_stock_compare_export (main.py:39889)
- safety_stock_compare_page (main.py:39546)
- safety_stock_tracking_export (main.py:24348)
- statement_check_export (main.py:42978)
- stock_closing_status_page (main.py:10828)

## vendor_evaluation_answer (8개 함수)

- eval_criteria_delete (main.py:20983)
- eval_criteria_option_delete (main.py:21046)
- master_vendor_eval_export (main.py:14190)
- master_vendor_eval_page (main.py:13940)
- vendor_eval_edit_page (main.py:13633)
- vendor_eval_edit_submit (main.py:13779)
- vendor_eval_history (main.py:13558)
- vendor_eval_submit (main.py:13487)

## vendor_evaluation_v2 (14개 함수)

- _vendor_eval_completed_target_count (main.py:373)
- master_vendor_eval_delete (main.py:14147)
- master_vendor_eval_delete_all (main.py:14165)
- master_vendor_eval_export (main.py:14190)
- master_vendor_eval_page (main.py:13940)
- master_vendor_eval_request_resubmit (main.py:14130)
- master_vendor_eval_summary (main.py:14254)
- vendor_eval_edit_page (main.py:13633)
- vendor_eval_edit_submit (main.py:13779)
- vendor_eval_history (main.py:13558)
- vendor_eval_page (main.py:13251)
- vendor_eval_reeval_next (main.py:13843)
- vendor_eval_reeval_start (main.py:13614)
- vendor_eval_submit (main.py:13487)

## vendor_master (8개 함수)

- _demo_purchase_rows (main.py:492)
- _process_vendor_master_csv_text (main.py:37459)
- _vendor_eval_target_vendor_count (main.py:366)
- init_db (main.py:2410)
- master_page (main.py:21672)
- vendor_master_add (main.py:14465)
- vendor_master_delete (main.py:14489)
- vendor_master_page (main.py:14369)
# 테이블별 사용 함수


## accounts (18개 함수)

- _create_device_auto_session (main.py:5050)
- _device_branch_choices (main.py:4941)
- _security_page_html (main.py:21273)
- add_branch (auth/login.py:150)
- authenticate (auth/login.py:262)
- delete_branch (auth/login.py:221)
- get_branches (auth/login.py:128)
- get_session (auth/login.py:343)
- init_auth_db (auth/login.py:53)
- master_notice_list (main.py:1137)
- master_security_issue_code (main.py:21425)
- master_stocktake_detail_page (main.py:27792)
- master_stocktake_page (main.py:27683)
- master_stocktake_result_page (main.py:28056)
- master_stocktake_result_resubmit (main.py:28239)
- master_stocktake_save (main.py:28008)
- master_view_as (main.py:21448)
- update_branch_account (auth/login.py:177)

## adjustment_log (5개 함수)

- _apply_hq_targets (main.py:74)
- adjust_delete_all_logs (main.py:12865)
- adjust_delete_logs (main.py:12838)
- adjust_get (main.py:12553)
- adjust_post (main.py:12801)

## auto_login_tokens (2개 함수)

- create_auto_login_token (auth/login.py:406)
- get_auto_login_info (auth/login.py:418)

## calendar (3개 함수)

- _cash_book_collect (main.py:32794)
- closing_cash_book_page (main.py:32975)
- closing_cash_book_xlsx (main.py:33097)

## cand (1개 함수)

- _po_get_unregistered_products (main.py:25584)

## cash_daily_movements (2개 함수)

- _closing_cash_carry (main.py:30786)
- _payment_upsert_cash_movement (main.py:30065)

## class (10개 함수)

- _closing_cash_html (main.py:30905)
- _po_verify_render_section (main.py:38356)
- closing_cash_book_page (main.py:32975)
- master_notice_detail (main.py:1360)
- master_notice_list (main.py:1137)
- notice_list_page (main.py:959)
- purchase_order_product_settings_page (main.py:24466)
- safety_stock_compare_page (main.py:38961)
- safety_stock_page (main.py:39408)
- safety_stock_tracking_page (main.py:24015)

## closing_cash (5개 함수)

- _cash_book_collect (main.py:32794)
- _closing_cash_carry (main.py:30786)
- _closing_cash_load (main.py:30765)
- closing_cash_save (main.py:32663)
- closing_page (main.py:31536)

## closing_cash_lines (5개 함수)

- _cash_book_collect (main.py:32794)
- _closing_cash_carry (main.py:30786)
- _closing_cash_load (main.py:30765)
- closing_cash_save (main.py:32663)
- closing_page (main.py:31536)

## closing_change_records (1개 함수)

- _capture_closing_change_record (main.py:31972)

## closing_guide_files (4개 함수)

- _closing_guide_bar (main.py:31157)
- closing_guide_file (main.py:33870)
- closing_guide_upload (main.py:33734)
- closing_guide_view (main.py:33788)

## closing_issues (1개 함수)

- closing_save (main.py:33196)

## closing_memos (2개 함수)

- _closing_get_memos (main.py:30731)
- _closing_save_memo (main.py:30738)

## closing_row_orders (2개 함수)

- _closing_row_order (main.py:30455)
- closing_row_order_save (main.py:32508)

## closing_saves (8개 함수)

- _cl_notify_targets (main.py:35077)
- _closing_get_save (main.py:30722)
- _closing_verify_current (main.py:34542)
- _security_page_html (main.py:21273)
- closing_changes_page (main.py:31995)
- closing_page (main.py:31536)
- closing_save (main.py:33196)
- cron_closing_changes_capture (main.py:35431)

## collections (2개 함수)

- _capture_safety_stock_snapshot (main.py:23751)
- _closing_verify_day_diff (main.py:34576)

## cron_failure_log (3개 함수)

- _cron_last_failure (main.py:40118)
- cron_failure_log_page (main.py:39946)
- report_cron_failure (main.py:39911)

## daily_stocktake_drafts (2개 함수)

- api_daily_stocktake_draft_get (main.py:9242)
- api_daily_stocktake_draft_post (main.py:9282)

## daily_stocktake_lines (6개 함수)

- _dst_missing_items (main.py:8964)
- _dst_write_counts (main.py:8884)
- daily_stocktake_delete (main.py:9362)
- daily_stocktake_page (main.py:7122)
- init_db (main.py:2392)
- master_daily_stocktake_export (main.py:9691)

## daily_stocktake_saves (10개 함수)

- _dst_get_or_create_save (main.py:8859)
- _dst_write_counts (main.py:8884)
- api_daily_stocktake_status (main.py:9190)
- daily_stocktake_close (main.py:9064)
- daily_stocktake_delete (main.py:9362)
- daily_stocktake_page (main.py:7122)
- daily_stocktake_reopen (main.py:9141)
- init_db (main.py:2392)
- master_daily_stocktake_export (main.py:9691)
- master_daily_stocktake_page (main.py:9510)

## data (17개 함수)

- _closing_branch_compare_html (main.py:31467)
- _closing_receipt_form_html (main.py:32278)
- _closing_verify_compare_html (main.py:31388)
- closing_changes_page (main.py:31995)
- closing_page (main.py:31536)
- closing_payments_page (main.py:34339)
- closing_verify_page (main.py:34651)
- closing_verify_preview (main.py:34706)
- daily_stocktake_page (main.py:7122)
- daily_stocktake_test (main.py:8638)
- master_daily_stocktake_page (main.py:9510)
- purchase_order_preview_page (main.py:24206)
- purchase_order_settings_guide (main.py:25247)
- stock_closing_page (main.py:5848)
- stock_closing_status_page (main.py:10710)
- stock_closing_verify (main.py:6359)
- stock_closing_verify_sample (main.py:6580)

## datetime (88개 함수)

- _auto_safety_daily_stats (main.py:23277)
- _backfill_safety_stock_snapshots (main.py:23890)
- _capture_closing_change_record (main.py:31972)
- _capture_stock_reflect_record (main.py:35392)
- _capture_stock_snapshot_on_input (main.py:29770)
- _cash_book_collect (main.py:32794)
- _cleanup_orphan_inventory (main.py:27026)
- _cleanup_sales_retention (main.py:28733)
- _closing_cash_carry (main.py:30786)
- _closing_cash_html (main.py:30905)
- _compute_purchase_tracking_snapshot (main.py:35718)
- _compute_safety_recommendations (main.py:38704)
- _db_admin_collect_overview (main.py:21992)
- _demo_purchase_rows (main.py:477)
- _dst_validate_common (main.py:8985)
- _eod_alert_candidates (main.py:18757)
- _fallback_sweep_stale (main.py:27241)
- _fetch_and_process_purchase_records_csv (main.py:35920)
- _hours_ago (main.py:40129)
- _hq_today (main.py:69)
- _kst_now (main.py:37896)
- _kst_today (main.py:13068)
- _now (auth/device.py:25)
- _payment_backfill_snapshots (main.py:30278)
- _payment_cleanup_old_records (main.py:29399)
- _payment_freshness (main.py:29282)
- _payment_parse_kst_ts (main.py:29582)
- _payment_parse_s3_lm (main.py:29593)
- _payment_refresh_start_snapshot (main.py:30119)
- _safety_compare_load (main.py:38810)
- _safety_stock_dormant_sweep (main.py:23219)
- _sales_rolling_dates (main.py:28763)
- _sc_day_flows (main.py:5658)
- _sc_match_flows (main.py:5725)
- _security_page_html (main.py:21273)
- _select_stocktake_items (main.py:27541)
- _stock_closing_editable_dates (main.py:5512)
- _stock_closing_live_items (main.py:5519)
- _sync_payment_latest (main.py:29603)
- _sync_payment_records (main.py:29425)

## device_auth_pending (4개 함수)

- consume_pending_login (auth/device.py:320)
- create_pending_login (auth/device.py:292)
- get_pending_login (auth/device.py:308)
- increment_pending_attempt (auth/device.py:327)

## device_registration_codes (2개 함수)

- create_registration_code (auth/device.py:133)
- verify_registration_code (auth/device.py:152)

## email (3개 함수)

- _payment_freshness (main.py:29282)
- _payment_parse_s3_lm (main.py:29593)
- send_email (main.py:39869)

## eod_alert_exclusion (4개 함수)

- _eod_alert_candidates (main.py:18757)
- purchase_order_eod_exception_list (main.py:26382)
- purchase_order_eod_exception_save (main.py:26396)
- purchase_order_product_settings_page (main.py:24466)

## eod_alert_log (2개 함수)

- _eod_alert_candidates (main.py:18757)
- cron_send_eod_alert (main.py:19079)

## eval_criteria (11개 함수)

- eval_criteria_add (main.py:20762)
- eval_criteria_delete (main.py:20807)
- eval_criteria_option_add (main.py:20844)
- eval_criteria_page (main.py:20602)
- eval_criteria_toggle (main.py:20830)
- eval_criteria_update_info (main.py:20786)
- master_vendor_eval_export (main.py:14014)
- master_vendor_eval_page (main.py:13764)
- vendor_eval_edit_page (main.py:13457)
- vendor_eval_history (main.py:13382)
- vendor_eval_page (main.py:13075)

## eval_criteria_option (8개 함수)

- eval_criteria_option_add (main.py:20844)
- eval_criteria_option_delete (main.py:20870)
- eval_criteria_option_edit (main.py:20896)
- eval_criteria_page (main.py:20602)
- vendor_eval_edit_page (main.py:13457)
- vendor_eval_edit_submit (main.py:13603)
- vendor_eval_page (main.py:13075)
- vendor_eval_submit (main.py:13311)

## fallback_payloads (8개 함수)

- _fallback_discard (main.py:27226)
- _fallback_peek (main.py:27209)
- _fallback_put (main.py:27175)
- _fallback_sweep_stale (main.py:27241)
- _fallback_take (main.py:27190)
- _payment_live_local_health (main.py:29347)
- cron_fallback_status (main.py:36444)
- master_cron_manage_page (main.py:40138)

## fastapi (39개 함수)

- _dst_draft_scope (main.py:9222)
- _dst_parse_counts (main.py:8804)
- _dst_parse_locs (main.py:8832)
- _dst_validate_common (main.py:8985)
- _generate_app_icon (main.py:21040)
- api_daily_stocktake_draft_get (main.py:9242)
- api_daily_stocktake_draft_post (main.py:9282)
- api_daily_stocktake_status (main.py:9190)
- api_page_desc (main.py:9402)
- api_presence_heartbeat (main.py:9438)
- api_presence_list (main.py:9483)
- closing_guide_file (main.py:33870)
- closing_guide_official (main.py:33856)
- closing_image (main.py:33701)
- closing_notify_toggle (main.py:35279)
- closing_notify_toggle_branch (main.py:35304)
- closing_notify_toggle_branch_all (main.py:35326)
- closing_reminder_test (main.py:35361)
- daily_stocktake_close (main.py:9064)
- daily_stocktake_delete (main.py:9362)
- daily_stocktake_reopen (main.py:9141)
- daily_stocktake_save (main.py:9015)
- inquiry_photo (main.py:34201)
- pwa_manifest (main.py:20967)
- pwa_service_worker (main.py:20984)
- qr_download (main.py:11486)
- scan_probe (main.py:12468)
- stock_closing_notify_desc (main.py:10185)
- stock_closing_notify_toggle (main.py:10149)
- stock_closing_notify_toggle_branch (main.py:10216)
- stock_closing_notify_toggle_branch_all (main.py:10278)
- stock_closing_reminder_test (main.py:10608)
- stock_closing_request (main.py:10315)
- stock_closing_request_test (main.py:10570)
- stock_closing_save (main.py:6810)
- ui_fonts (main.py:21205)
- ui_mock_preview (main.py:21070)
- ui_preview (main.py:21107)
- ui_v2_css (main.py:21098)

## hq_bonus_log (2개 함수)

- _apply_hq_targets (main.py:74)
- init_db (main.py:2392)

## html (42개 함수)

- _cash_book_rows_html (main.py:32930)
- _cl_notify_panel (main.py:35211)
- _closing_box (main.py:31520)
- _closing_branch_compare_html (main.py:31467)
- _closing_cash_html (main.py:30905)
- _closing_compare_table_html (main.py:31272)
- _closing_guide_bar (main.py:31157)
- _closing_receipt_form_html (main.py:32278)
- _closing_stat_chip (main.py:30351)
- _closing_status_card (main.py:30341)
- _closing_verify_compare_html (main.py:31388)
- _closing_verify_example_html (main.py:34629)
- _device_profile_form_fields (main.py:5009)
- _device_verify_html (main.py:5212)
- _my_security_page (main.py:5274)
- _po_verify_export_form_html (main.py:38428)
- _po_verify_page_html (main.py:38390)
- _po_verify_render_section (main.py:38356)
- _purchase_record_status_badge (main.py:641)
- _security_page_html (main.py:21273)
- closing_cash_book_page (main.py:32975)
- closing_changes_page (main.py:31995)
- closing_guide_view (main.py:33788)
- closing_page (main.py:31536)
- closing_payments_page (main.py:34339)
- closing_receipt_view (main.py:34236)
- closing_verify_page (main.py:34651)
- closing_verify_preview (main.py:34706)
- inquiry_page (main.py:33913)
- master_cron_manage_page (main.py:40138)
- master_inquiries_page (main.py:34090)
- master_login_history_page (main.py:17514)
- master_survey_responses_page (main.py:16712)
- master_vendor_eval_page (main.py:13764)
- master_webhook_send_log_page (main.py:17406)
- purchase_history_page (main.py:2236)
- purchase_order_settings_guide (main.py:25247)
- qna_detail_page (main.py:1756)
- qna_edit_form (main.py:1835)
- qna_list_page (main.py:1595)

## id (3개 함수)

- _stmt_detail_html (main.py:41320)
- master_db_admin_page (main.py:22336)
- purchase_tracking_status_page (main.py:26422)

## if (8개 함수)

- _capture_stock_reflect_record (main.py:35392)
- _ensure_closing_change_records (main.py:31963)
- authenticate (auth/login.py:262)
- cron_cleanup_old_data (main.py:760)
- ensure_rollup_tables (rollup_actuals.py:18)
- init_auth_db (auth/login.py:53)
- init_db (main.py:2392)
- init_device_auth_db (auth/device.py:54)

## in (3개 함수)

- _db_admin_build_metric_jobs (main.py:21914)
- _db_admin_collect_overview (main.py:21992)
- cron_cleanup_old_data (main.py:760)

## information_schema (1개 함수)

- _db_admin_collect_overview (main.py:21992)

## input (2개 함수)

- _closing_cash_html (main.py:30905)
- purchase_order_product_settings_page (main.py:24466)

## inquiries (5개 함수)

- inquiry_page (main.py:33913)
- inquiry_photo (main.py:34201)
- inquiry_submit (main.py:33996)
- master_inquiries_page (main.py:34090)
- master_inquiries_read (main.py:34175)

## inquiry_photos (3개 함수)

- inquiry_photo (main.py:34201)
- inquiry_submit (main.py:33996)
- master_inquiries_page (main.py:34090)

## inventory (21개 함수)

- _capture_stock_snapshot_on_input (main.py:29770)
- _cleanup_orphan_inventory (main.py:27026)
- _daily_stocktake_items (main.py:7041)
- _fetch_and_process_s3_csv (main.py:27256)
- _process_raw_upload (main.py:37187)
- _process_raw_upload_master (main.py:37010)
- _safety_stock_dormant_sweep (main.py:23219)
- _stock_closing_live_items (main.py:5519)
- _take_stock_snapshot (main.py:29814)
- adjust_quantity (main.py:11827)
- api_qty (main.py:12880)
- cron_check_qr_raw_mismatch (main.py:18597)
- dashboard (main.py:10836)
- inventory_delete_selected (main.py:11297)
- inventory_page (main.py:11133)
- master_data_add (main.py:22743)
- master_data_upload (main.py:22791)
- master_stocktake_detail_page (main.py:27792)
- master_test_qr_raw_mismatch (main.py:19263)
- qr_init_upload (main.py:37697)
- qr_init_upload_ajax (main.py:37631)

## inventory_orphan_cleanup_log (2개 함수)

- _cleanup_orphan_inventory (main.py:27026)
- _log_row (main.py:27110)

## io (5개 함수)

- master_stocktake_result_export (main.py:28298)
- master_survey_target_list_upload (main.py:17028)
- purchase_order_product_master_upload (main.py:26217)
- safety_stock_compare_export (main.py:39304)
- safety_stock_upload (main.py:39767)

## items (22개 함수)

- _demo_purchase_rows (main.py:477)
- _do_scan_and_log (main.py:12228)
- _fetch_and_process_s3_csv (main.py:27256)
- _process_raw_upload (main.py:37187)
- _process_raw_upload_master (main.py:37010)
- _scan_get_core (main.py:11994)
- adjust_get (main.py:12553)
- adjust_post (main.py:12801)
- adjust_quantity (main.py:11827)
- generate_qr_image (main.py:11532)
- is_item_consumable (main.py:182)
- master_data_add (main.py:22743)
- master_data_delete_all (main.py:22876)
- master_data_delete_selected (main.py:22855)
- master_data_page (main.py:22574)
- master_data_upload (main.py:22791)
- master_page (main.py:21491)
- master_qr_generate_bulk (main.py:38616)
- qr_download (main.py:11486)
- qr_page (main.py:11555)
- scan_dup (main.py:12086)
- scan_post (main.py:12507)

## l (1개 함수)

- _sync_item_names_by_code (main.py:26975)

## login_history (2개 함수)

- create_session (auth/login.py:326)
- master_login_history_page (main.py:17514)

## login_security (1개 함수)

- authenticate (auth/login.py:262)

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

- master_notice_create (main.py:1336)
- master_notice_delete (main.py:1577)
- master_notice_detail (main.py:1360)
- master_notice_list (main.py:1137)
- master_notice_update (main.py:1552)
- notice_detail_page (main.py:1006)
- notice_list_page (main.py:959)
- notice_popup_check (main.py:1080)

## notice_popup_dismiss (3개 함수)

- master_notice_delete (main.py:1577)
- notice_popup_check (main.py:1080)
- notice_popup_dismiss (main.py:1108)

## notice_read_log (6개 함수)

- master_notice_delete (main.py:1577)
- master_notice_detail (main.py:1360)
- master_notice_list (main.py:1137)
- notice_detail_page (main.py:1006)
- notice_list_page (main.py:959)
- notice_mark_read (main.py:1059)

## notification_events (1개 함수)

- send_push_notification (main.py:900)

## on (1개 함수)

- init_db (main.py:2392)

## openpyxl (10개 함수)

- _build_po_verify_excel (main.py:38446)
- _build_purchase_order_excel (main.py:37926)
- _parse_sales_xlsx (main.py:28918)
- master_daily_stocktake_export (main.py:9691)
- master_stocktake_result_export (main.py:28298)
- master_survey_responses_export (main.py:17238)
- master_vendor_eval_export (main.py:14014)
- purchase_tracking_status_export (main.py:26755)
- safety_stock_compare_export (main.py:39304)
- statement_check_export (main.py:42371)

## order_cycle_vendor_rule (4개 함수)

- _compute_purchase_order_candidates (main.py:23320)
- purchase_order_product_settings_page (main.py:24466)
- purchase_order_vendor_rule_delete (main.py:26201)
- purchase_order_vendor_rule_save (main.py:26152)

## order_policy (1개 함수)

- _parse_order_cycle (main.py:25745)

## page_presence (2개 함수)

- api_presence_heartbeat (main.py:9438)
- api_presence_list (main.py:9483)

## payment_day_snapshots (9개 함수)

- _closing_load_all (main.py:30384)
- _payment_available_branch_names (main.py:30271)
- _payment_available_dates (main.py:30264)
- _payment_insert_snapshot (main.py:30079)
- _payment_refresh_start_snapshot (main.py:30119)
- _payment_rows_for_date (main.py:30225)
- _payment_snapshot_row (main.py:30096)
- _security_page_html (main.py:21273)
- cron_backfill_payment_snapshots (main.py:845)

## payment_records (23개 함수)

- _cash_book_collect (main.py:32794)
- _cl_notify_panel (main.py:35211)
- _cl_notify_targets (main.py:35077)
- _closing_cash_carry (main.py:30786)
- _closing_guess_guardians (main.py:30669)
- _closing_load_all (main.py:30384)
- _closing_mslot_groups (main.py:31366)
- _closing_payment_fingerprint (main.py:30492)
- _closing_resolve_branch (main.py:30364)
- _closing_verify_current (main.py:34542)
- _payment_available_branch_names (main.py:30271)
- _payment_available_dates (main.py:30264)
- _payment_backfill_snapshots (main.py:30278)
- _payment_capture_start_snapshot (main.py:30171)
- _payment_cleanup_old_records (main.py:29399)
- _payment_create_final_snapshots (main.py:30186)
- _payment_live_rows (main.py:30037)
- _payment_rows_for_date (main.py:30225)
- _save_payment_rows (main.py:29197)
- closing_changes_page (main.py:31995)
- closing_page (main.py:31536)
- cron_backfill_payment_snapshots (main.py:845)
- master_cron_manage_page (main.py:40138)

## payment_slot_state (1개 함수)

- _save_payment_rows (main.py:29197)

## payment_sync_log (9개 함수)

- _payment_cleanup_old_records (main.py:29399)
- _payment_live_local_health (main.py:29347)
- _payment_log_insert (main.py:29327)
- _payment_prev_success (main.py:29263)
- closing_page (main.py:31536)
- closing_verify_page (main.py:34651)
- cron_check_external_data_freshness (main.py:36393)
- cron_fallback_status (main.py:36444)
- master_cron_manage_page (main.py:40138)

## permission_template (2개 함수)

- get_permission_templates (auth/login.py:459)
- save_permission_template (auth/login.py:480)

## permission_template_item (2개 함수)

- get_template_items (auth/login.py:469)
- save_permission_template (auth/login.py:480)

## pg_stat_user_tables (1개 함수)

- _db_admin_collect_overview (main.py:21992)

## pil (3개 함수)

- _compress_image_for_teams_upload (main.py:20311)
- _generate_app_icon (main.py:21040)
- generate_qr_bytes (main.py:11387)

## product_lead_time (1개 함수)

- _process_lead_time_upload (main.py:35825)

## product_master (31개 함수)

- _cleanup_orphan_inventory (main.py:27026)
- _compute_purchase_order_candidates (main.py:23320)
- _compute_purchase_tracking_snapshot (main.py:35718)
- _compute_safety_recommendations (main.py:38704)
- _daily_stocktake_pm_map (main.py:6988)
- _demo_purchase_rows (main.py:477)
- _eod_alert_candidates (main.py:18757)
- _fetch_and_process_purchase_records_csv (main.py:35920)
- _item_cost_map (rollup_actuals.py:109)
- _po_get_unregistered_products (main.py:25584)
- _po_load_product_info (main.py:37907)
- _po_resolve_item_code (main.py:26317)
- _po_verify_build_context (main.py:38239)
- _process_product_master_csv_text (main.py:36630)
- _process_purchase_records_upload (main.py:35621)
- _set_manual_safety_override (main.py:25761)
- _set_min_safety_qty (main.py:25718)
- _set_order_cycle (main.py:25784)
- _stmt_products (main.py:41046)
- init_db (main.py:2392)
- is_item_consumable (main.py:182)
- purchase_order_product_master_bulk_apply (main.py:26043)
- purchase_order_product_master_bulk_save (main.py:25947)
- purchase_order_product_master_hide (main.py:26105)
- purchase_order_product_master_register_new (main.py:25651)
- purchase_order_product_master_save (main.py:25845)
- purchase_order_product_master_unhide_item (main.py:26128)
- purchase_order_product_master_upload (main.py:26217)
- purchase_order_product_settings_page (main.py:24466)
- purchase_order_settings_guide (main.py:25247)
- purchase_tracking_page (main.py:22888)

## psycopg2 (1개 함수)

- _capture_safety_stock_snapshot (main.py:23751)

## pull_requests (4개 함수)

- _create_pull_request (main.py:36173)
- cron_pull_request_complete (main.py:36257)
- cron_pull_request_pending (main.py:36226)
- master_pull_request_status (main.py:40523)

## purchase_approvals (2개 함수)

- cron_upload_purchase_approvals (main.py:36284)
- master_purchase_approvals_data (main.py:40548)

## purchase_order_monthly_exception (5개 함수)

- _compute_purchase_order_candidates (main.py:23320)
- purchase_order_monthly_exception_list (main.py:26328)
- purchase_order_monthly_exception_save (main.py:26348)
- purchase_order_product_settings_page (main.py:24466)
- purchase_order_settings_guide (main.py:25247)

## purchase_records (19개 함수)

- _compute_purchase_order_candidates (main.py:23320)
- _compute_purchase_tracking_snapshot (main.py:35718)
- _daily_stocktake_pm_map (main.py:6988)
- _eod_alert_candidates (main.py:18757)
- _fetch_and_process_purchase_records_csv (main.py:35920)
- _po_get_unregistered_products (main.py:25584)
- _process_purchase_records_upload (main.py:35621)
- _safety_stock_dormant_sweep (main.py:23219)
- _stmt_fetch_orders (main.py:41135)
- cron_check_external_data_freshness (main.py:36393)
- cron_fallback_status (main.py:36444)
- fetch_new_purchase_records_since (main.py:616)
- fetch_purchase_records (main.py:561)
- init_db (main.py:2392)
- master_cron_manage_page (main.py:40138)
- purchase_tracking_page (main.py:22888)
- purchase_tracking_status_export (main.py:26755)
- purchase_tracking_status_page (main.py:26422)
- recompute_month (rollup_actuals.py:134)

## purchase_tracking_snapshot (4개 함수)

- _compute_purchase_tracking_snapshot (main.py:35718)
- purchase_tracking_history_page (main.py:26868)
- purchase_tracking_status_export (main.py:26755)
- purchase_tracking_status_page (main.py:26422)

## push_notification_settings (4개 함수)

- push_get_settings (main.py:2186)
- push_subscribe (main.py:2131)
- push_update_settings (main.py:2208)
- send_push_notification (main.py:900)

## push_subscriptions (4개 함수)

- push_get_settings (main.py:2186)
- push_subscribe (main.py:2131)
- push_update_settings (main.py:2208)
- send_push_notification (main.py:900)

## pypdf (1개 함수)

- _stmt_parse_pdf (main.py:40968)

## pywebpush (1개 함수)

- send_push_notification (main.py:900)

## qna_answer (7개 함수)

- master_qna_answer (main.py:2103)
- master_qna_delete (main.py:2090)
- master_qna_detail (main.py:2003)
- qna_delete (main.py:1939)
- qna_detail_page (main.py:1756)
- qna_edit_form (main.py:1835)
- qna_edit_submit (main.py:1906)

## qna_post (10개 함수)

- master_qna_answer (main.py:2103)
- master_qna_delete (main.py:2090)
- master_qna_detail (main.py:2003)
- master_qna_list (main.py:1964)
- qna_delete (main.py:1939)
- qna_detail_page (main.py:1756)
- qna_edit_form (main.py:1835)
- qna_edit_submit (main.py:1906)
- qna_list_page (main.py:1595)
- qna_write_submit (main.py:1702)

## qr_init_log (2개 함수)

- qr_init_upload (main.py:37697)
- qr_init_upload_ajax (main.py:37631)

## raw_inventory (25개 함수)

- _capture_stock_snapshot_on_input (main.py:29770)
- _cleanup_orphan_inventory (main.py:27026)
- _eod_alert_candidates (main.py:18757)
- _fetch_and_process_s3_csv (main.py:27256)
- _po_get_unregistered_products (main.py:25584)
- _process_raw_upload (main.py:37187)
- _process_raw_upload_master (main.py:37010)
- _raw_inventory_map_asof (main.py:23848)
- _select_stocktake_items (main.py:27541)
- _sync_item_names_by_code (main.py:26975)
- _take_stock_snapshot (main.py:29814)
- cron_check_external_data_freshness (main.py:36393)
- cron_fallback_status (main.py:36444)
- dashboard (main.py:10836)
- fetch_raw_inventory (main.py:5493)
- master_cron_manage_page (main.py:40138)
- master_data_add (main.py:22743)
- master_data_upload (main.py:22791)
- master_page (main.py:21491)
- master_stocktake_detail_page (main.py:27792)
- purchase_tracking_status_export (main.py:26755)
- purchase_tracking_status_page (main.py:26422)
- raw_branch_page (main.py:37385)
- raw_upload_clear (main.py:37361)
- raw_upload_page (main.py:24341)

## raw_inventory_history (3개 함수)

- _fetch_and_process_s3_csv (main.py:27256)
- _raw_inventory_map_asof (main.py:23848)
- stock_closing_verify (main.py:6359)

## receipt_entries (4개 함수)

- _closing_load_all (main.py:30384)
- _closing_save_receipt_groups (main.py:31209)
- closing_receipt_page (main.py:32321)
- closing_receipt_save (main.py:32369)

## receipt_entry_lines (4개 함수)

- _closing_load_all (main.py:30384)
- _closing_save_receipt_groups (main.py:31209)
- closing_receipt_page (main.py:32321)
- closing_receipt_save (main.py:32369)

## receipt_images (5개 함수)

- closing_image (main.py:33701)
- closing_image_delete (main.py:34292)
- closing_page (main.py:31536)
- closing_receipt_view (main.py:34236)
- closing_upload (main.py:33636)

## rollup_actuals (3개 함수)

- _save_sales_rows (main.py:28590)
- cron_rollup_monthly_actuals (main.py:35574)
- cron_sync_sales_latest (main.py:35549)

## rollup_dirty_month (2개 함수)

- mark_rollup_dirty (rollup_actuals.py:79)
- rollup_months (rollup_actuals.py:215)

## safety_stock (12개 함수)

- _compute_purchase_order_candidates (main.py:23320)
- _compute_safety_recommendations (main.py:38704)
- _eod_alert_candidates (main.py:18757)
- _po_get_unregistered_products (main.py:25584)
- _po_verify_build_context (main.py:38239)
- _safety_stock_dormant_sweep (main.py:23219)
- safety_stock_compare_apply (main.py:39157)
- safety_stock_delete (main.py:39830)
- safety_stock_delete_all (main.py:39851)
- safety_stock_page (main.py:39408)
- safety_stock_save (main.py:39730)
- safety_stock_upload (main.py:39767)

## safety_stock_change_log (1개 함수)

- safety_stock_compare_apply (main.py:39157)

## safety_stock_daily_snapshot (5개 함수)

- _capture_safety_stock_snapshot (main.py:23751)
- _safety_tracking_fetch (main.py:23921)
- _safety_tracking_summary (main.py:23996)
- init_db (main.py:2392)
- safety_stock_tracking_page (main.py:24015)

## safety_stock_dormant (1개 함수)

- _safety_stock_dormant_sweep (main.py:23219)

## sales_excluded_summary (4개 함수)

- _cleanup_sales_retention (main.py:28733)
- _known_excluded_names (main.py:28557)
- _save_sales_excluded (main.py:28567)
- _sync_sales_records (main.py:28661)

## sales_item_alias (2개 함수)

- _sales_alias_map (main.py:28501)
- init_db (main.py:2392)

## sales_records (13개 함수)

- _auto_safety_daily_stats (main.py:23277)
- _cleanup_sales_retention (main.py:28733)
- _compute_safety_recommendations (main.py:38704)
- _eod_alert_candidates (main.py:18757)
- _safety_compare_load (main.py:38810)
- _safety_stock_dormant_sweep (main.py:23219)
- _save_sales_rows (main.py:28590)
- _sc_day_flows (main.py:5658)
- _sync_sales_records (main.py:28661)
- cron_check_external_data_freshness (main.py:36393)
- cron_fallback_status (main.py:36444)
- master_cron_manage_page (main.py:40138)
- recompute_month (rollup_actuals.py:134)

## scan_log (12개 함수)

- _do_scan_and_log (main.py:12228)
- _sc_day_flows (main.py:5658)
- _scan_get_core (main.py:11994)
- _stock_closing_live_items (main.py:5519)
- _today_scan_out_map (main.py:52)
- dashboard (main.py:10836)
- master_sc_estimate_test (main.py:6646)
- scan_done (main.py:12259)
- scan_log_delete (main.py:20917)
- scan_log_delete_all (main.py:20945)
- scan_log_page (main.py:12902)
- scan_post (main.py:12507)

## scan_pending_confirm (3개 함수)

- _scan_get_core (main.py:11994)
- scan_confirm (main.py:12193)
- scan_dup (main.py:12086)

## scan_probe_log (1개 함수)

- scan_probe (main.py:12468)

## scan_view_log (2개 함수)

- _scan_log_view (main.py:11909)
- scan_done (main.py:12259)

## sessions (9개 함수)

- _view_as_readonly_guard (main.py:228)
- create_session (auth/login.py:326)
- delete_session (auth/login.py:399)
- get_session (auth/login.py:343)
- init_auth_db (auth/login.py:53)
- master_view_as (main.py:21448)
- master_view_as_exit (main.py:21473)
- my_security_enroll (main.py:5325)
- revoke_device (auth/device.py:279)

## set (33개 함수)

- _apply_hq_targets (main.py:74)
- _capture_safety_stock_snapshot (main.py:23751)
- _compute_purchase_tracking_snapshot (main.py:35718)
- _dst_write_counts (main.py:8884)
- _fetch_and_process_purchase_records_csv (main.py:35920)
- _fetch_and_process_s3_csv (main.py:27256)
- _freshness_should_alert (main.py:36375)
- _payment_upsert_cash_movement (main.py:30065)
- _process_lead_time_upload (main.py:35825)
- _process_product_master_csv_text (main.py:36630)
- _process_purchase_records_upload (main.py:35621)
- _process_raw_upload (main.py:37187)
- _process_raw_upload_master (main.py:37010)
- _process_vendor_master_csv_text (main.py:36876)
- _sales_rolling_set_status (main.py:28774)
- api_daily_stocktake_draft_post (main.py:9282)
- api_presence_heartbeat (main.py:9438)
- closing_cash_save (main.py:32663)
- cron_upload_purchase_approvals (main.py:36284)
- mark_rollup_dirty (rollup_actuals.py:79)
- master_data_add (main.py:22743)
- master_data_upload (main.py:22791)
- master_survey_target_list_upload (main.py:17028)
- notice_popup_dismiss (main.py:1108)
- purchase_order_product_master_save (main.py:25845)
- purchase_order_product_master_upload (main.py:26217)
- qr_init_upload (main.py:37697)
- qr_init_upload_ajax (main.py:37631)
- safety_stock_compare_apply (main.py:39157)
- safety_stock_save (main.py:39730)
- safety_stock_upload (main.py:39767)
- statement_check_alias_save (main.py:42522)
- upsert_suffix (db.py:81)

## sqlite_master (1개 함수)

- init_db (main.py:2392)

## starlette (1개 함수)

- _ui_v2_html_inject (main.py:283)

## statement_item_map (8개 함수)

- _stmt_alias_rows (main.py:41073)
- _stmt_import_file (main.py:42146)
- statement_check_alias_delete (main.py:42552)
- statement_check_alias_save (main.py:42522)
- statement_check_alias_update (main.py:42102)
- statement_check_aliases_page (main.py:41959)
- statement_check_export (main.py:42371)
- statement_check_save (main.py:42423)

## statement_rows (7개 함수)

- _stmt_compare (main.py:41192)
- _stmt_import_file (main.py:42146)
- statement_check_delete (main.py:42570)
- statement_check_export (main.py:42371)
- statement_check_month_page (main.py:41794)
- statement_check_page (main.py:41773)
- statement_check_save (main.py:42423)

## statement_uploads (8개 함수)

- _stmt_compare (main.py:41192)
- _stmt_detail_html (main.py:41320)
- _stmt_import_file (main.py:42146)
- statement_check_delete (main.py:42570)
- statement_check_export (main.py:42371)
- statement_check_month_page (main.py:41794)
- statement_check_page (main.py:41773)
- statement_check_save (main.py:42423)

## stock_closing_lines (6개 함수)

- _capture_stock_reflect_record (main.py:35392)
- init_db (main.py:2392)
- master_sc_estimate_test (main.py:6646)
- stock_closing_page (main.py:5848)
- stock_closing_save (main.py:6810)
- stock_closing_verify (main.py:6359)

## stock_closing_saves (11개 함수)

- _sc_mismatch_branches (main.py:10427)
- _sc_missing_branches (main.py:10387)
- _take_stock_snapshot (main.py:29814)
- cron_closing_changes_capture (main.py:35431)
- init_db (main.py:2392)
- master_sc_estimate_test (main.py:6646)
- stock_closing_page (main.py:5848)
- stock_closing_request (main.py:10315)
- stock_closing_save (main.py:6810)
- stock_closing_status_page (main.py:10710)
- stock_closing_verify (main.py:6359)

## stock_daily_snapshot (4개 함수)

- _capture_stock_snapshot_on_input (main.py:29770)
- _stock_closing_live_items (main.py:5519)
- _take_stock_snapshot (main.py:29814)
- stock_closing_save (main.py:6810)

## stock_reflect_records (1개 함수)

- _capture_stock_reflect_record (main.py:35392)

## stocktake_excluded_items (1개 함수)

- _select_stocktake_items (main.py:27541)

## stocktake_record (8개 함수)

- master_stocktake_detail_page (main.py:27792)
- master_stocktake_page (main.py:27683)
- master_stocktake_result_delete (main.py:28277)
- master_stocktake_result_export (main.py:28298)
- master_stocktake_result_page (main.py:28056)
- master_stocktake_result_resubmit (main.py:28239)
- master_stocktake_result_update (main.py:28211)
- master_stocktake_save (main.py:28008)

## stocktake_selection (4개 함수)

- _select_stocktake_items (main.py:27541)
- master_stocktake_detail_page (main.py:27792)
- master_stocktake_page (main.py:27683)
- master_stocktake_result_page (main.py:28056)

## style (15개 함수)

- _my_security_page (main.py:5274)
- _security_page_html (main.py:21273)
- _stmt_detail_html (main.py:41320)
- _stmt_list_html (main.py:41659)
- daily_stocktake_guide (main.py:8556)
- daily_stocktake_page (main.py:7122)
- master_cron_manage_page (main.py:40138)
- master_custom_channel_page (main.py:18026)
- master_qna_list (main.py:1964)
- master_stocktake_result_page (main.py:28056)
- purchase_order_new_product_guide (main.py:25137)
- purchase_order_product_settings_page (main.py:24466)
- qna_list_page (main.py:1595)
- statement_check_aliases_page (main.py:41959)
- statement_check_month_page (main.py:41794)

## survey (17개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:18518)
- master_survey_answer_key_link (main.py:15661)
- master_survey_create (main.py:15788)
- master_survey_delete (main.py:15870)
- master_survey_duplicate (main.py:15881)
- master_survey_list_page (main.py:15350)
- master_survey_qr (main.py:15684)
- master_survey_questions_page (main.py:15962)
- master_survey_responses_export (main.py:17238)
- master_survey_responses_page (main.py:16712)
- master_survey_toggle (main.py:15825)
- master_survey_update_info (main.py:15838)
- survey_answer_key_page (main.py:15712)
- survey_edit_page (main.py:15074)
- survey_list_page (main.py:14330)
- survey_submit (main.py:14890)
- survey_write_page (main.py:14443)

## survey_answer (7개 함수)

- master_survey_question_delete (main.py:16690)
- master_survey_questions_page (main.py:15962)
- master_survey_responses_export (main.py:17238)
- master_survey_responses_page (main.py:16712)
- survey_edit_page (main.py:15074)
- survey_edit_submit (main.py:15292)
- survey_submit (main.py:14890)

## survey_question (14개 함수)

- master_survey_duplicate (main.py:15881)
- master_survey_list_page (main.py:15350)
- master_survey_question_delete (main.py:16690)
- master_survey_question_reorder (main.py:16585)
- master_survey_question_save (main.py:16509)
- master_survey_question_toggle (main.py:16676)
- master_survey_questions_page (main.py:15962)
- master_survey_responses_export (main.py:17238)
- master_survey_responses_page (main.py:16712)
- survey_answer_key_page (main.py:15712)
- survey_edit_page (main.py:15074)
- survey_edit_submit (main.py:15292)
- survey_submit (main.py:14890)
- survey_write_page (main.py:14443)

## survey_question_option (9개 함수)

- master_survey_duplicate (main.py:15881)
- master_survey_question_save (main.py:16509)
- master_survey_questions_page (main.py:15962)
- master_survey_responses_export (main.py:17238)
- master_survey_responses_page (main.py:16712)
- survey_answer_key_page (main.py:15712)
- survey_edit_page (main.py:15074)
- survey_submit (main.py:14890)
- survey_write_page (main.py:14443)

## survey_response (10개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:18518)
- master_survey_list_page (main.py:15350)
- master_survey_responses_delete (main.py:17219)
- master_survey_responses_export (main.py:17238)
- master_survey_responses_page (main.py:16712)
- master_survey_responses_request_resubmit (main.py:17008)
- survey_edit_page (main.py:15074)
- survey_edit_submit (main.py:15292)
- survey_list_page (main.py:14330)
- survey_submit (main.py:14890)

## survey_score_legend (4개 함수)

- master_survey_create (main.py:15788)
- master_survey_duplicate (main.py:15881)
- survey_edit_page (main.py:15074)
- survey_write_page (main.py:14443)

## survey_section (8개 함수)

- master_survey_duplicate (main.py:15881)
- master_survey_question_reorder (main.py:16585)
- master_survey_questions_page (main.py:15962)
- master_survey_section_delete (main.py:16663)
- master_survey_section_save (main.py:16631)
- survey_answer_key_page (main.py:15712)
- survey_edit_page (main.py:15074)
- survey_write_page (main.py:14443)

## survey_target_list (5개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:18518)
- master_survey_responses_export (main.py:17238)
- master_survey_responses_page (main.py:16712)
- master_survey_target_list_clear (main.py:17208)
- master_survey_target_list_upload (main.py:17028)

## system_settings (47개 함수)

- _apply_hq_targets (main.py:74)
- _cl_branch_on_set (main.py:35060)
- _cl_setting_on (main.py:35039)
- _cl_setting_set (main.py:35046)
- _compute_purchase_order_candidates (main.py:23320)
- _cron_job_enabled (main.py:40034)
- _cron_source_custom (main.py:40062)
- _freshness_should_alert (main.py:36375)
- _ns_teams_enabled (main.py:19509)
- _pagedesc_fetch (main.py:3868)
- _process_product_master_csv_text (main.py:36630)
- _process_vendor_master_csv_text (main.py:36876)
- _sales_rolling_set_status (main.py:28774)
- _sc_branch_on_set (main.py:10073)
- _sc_setting_on (main.py:9984)
- _sc_setting_text (main.py:10001)
- _scan_probe_enabled (main.py:12453)
- _select_stocktake_items (main.py:27541)
- _stocktake_send_announce (main.py:27490)
- api_page_desc (main.py:9402)
- closing_notify_toggle_branch_all (main.py:35326)
- column_defaults_save (main.py:3781)
- cron_check_new_purchase (main.py:18659)
- cron_check_qr_raw_mismatch (main.py:18597)
- cron_closing_reminder (main.py:35478)
- cron_fallback_status (main.py:36444)
- cron_send_eod_alert (main.py:19079)
- cron_send_unsubmitted_reminder (main.py:18445)
- cron_stock_closing_reminder (main.py:10646)
- master_cron_manage_page (main.py:40138)
- master_cron_manage_source_url (main.py:40612)
- master_cron_manage_toggle (main.py:40577)
- master_notification_settings_page (main.py:19438)
- master_teams_webhook_page (main.py:19624)
- master_test_eod_alert (main.py:18887)
- master_toggle_eod_alert (main.py:18964)
- master_toggle_eod_alert_test (main.py:18992)
- master_toggle_purchase_new_teams (main.py:19411)
- master_toggle_qr_raw_mismatch_teams (main.py:19384)
- master_toggle_scan_probe (main.py:19021)

## tbody (1개 함수)

- _stmt_detail_html (main.py:41320)

## td (2개 함수)

- _closing_cash_html (main.py:30905)
- notice_list_page (main.py:959)

## teams_custom_channel (5개 함수)

- cron_send_scheduled_messages (main.py:18399)
- master_custom_channel_add (main.py:18270)
- master_custom_channel_broadcast (main.py:18306)
- master_custom_channel_delete (main.py:18290)
- master_custom_channel_page (main.py:18026)

## teams_draft_message (4개 함수)

- master_draft_delete (main.py:20586)
- master_draft_list (main.py:20544)
- master_draft_save (main.py:20558)
- master_teams_webhook_page (main.py:19624)

## teams_scheduled_message (11개 함수)

- cron_send_scheduled_messages (main.py:18399)
- master_branch_schedule_add (main.py:20456)
- master_branch_schedule_delete (main.py:20531)
- master_branch_schedule_edit (main.py:20506)
- master_branch_schedule_list (main.py:20481)
- master_branch_schedule_toggle (main.py:20494)
- master_custom_channel_page (main.py:18026)
- master_schedule_add (main.py:18336)
- master_schedule_delete (main.py:18385)
- master_schedule_toggle (main.py:18370)
- master_teams_webhook_page (main.py:19624)

## teams_send_log (3개 함수)

- master_webhook_send_log_page (main.py:17406)
- send_teams_notification (main.py:5421)
- send_teams_notification_to_url (main.py:5376)

## teams_webhook (3개 함수)

- master_teams_webhook_page (main.py:19624)
- master_teams_webhook_save (main.py:20276)
- send_teams_notification (main.py:5421)

## trusted_devices (11개 함수)

- _my_security_page (main.py:5274)
- _retire_same_named_active_devices (main.py:5035)
- active_device_count (auth/device.py:239)
- create_trusted_device (auth/device.py:186)
- device_counts_by_login (auth/device.py:249)
- get_device_by_token (auth/device.py:210)
- get_session (auth/login.py:343)
- list_devices (auth/device.py:270)
- my_security_revoke (main.py:5354)
- revoke_device (auth/device.py:279)
- touch_device (auth/device.py:227)

## urllib (21개 함수)

- _closing_back_url (main.py:30331)
- _closing_branch_compare_html (main.py:31467)
- _sc_adjust_cell (main.py:5818)
- api_popose_po_export (main.py:9827)
- closing_cash_book_xlsx (main.py:33097)
- closing_changes_page (main.py:31995)
- closing_guide_file (main.py:33870)
- closing_image_delete (main.py:34292)
- closing_page (main.py:31536)
- master_daily_stocktake_export (main.py:9691)
- master_qr_generate_bulk (main.py:38616)
- master_survey_responses_export (main.py:17238)
- master_vendor_eval_export (main.py:14014)
- purchase_order_preview_export (main.py:38015)
- purchase_order_verify_export (main.py:38586)
- purchase_tracking_status_export (main.py:26755)
- safety_stock_compare_export (main.py:39304)
- safety_stock_compare_page (main.py:38961)
- safety_stock_tracking_export (main.py:24165)
- statement_check_export (main.py:42371)
- stock_closing_status_page (main.py:10710)

## vendor_evaluation_answer (8개 함수)

- eval_criteria_delete (main.py:20807)
- eval_criteria_option_delete (main.py:20870)
- master_vendor_eval_export (main.py:14014)
- master_vendor_eval_page (main.py:13764)
- vendor_eval_edit_page (main.py:13457)
- vendor_eval_edit_submit (main.py:13603)
- vendor_eval_history (main.py:13382)
- vendor_eval_submit (main.py:13311)

## vendor_evaluation_v2 (14개 함수)

- _vendor_eval_completed_target_count (main.py:358)
- master_vendor_eval_delete (main.py:13971)
- master_vendor_eval_delete_all (main.py:13989)
- master_vendor_eval_export (main.py:14014)
- master_vendor_eval_page (main.py:13764)
- master_vendor_eval_request_resubmit (main.py:13954)
- master_vendor_eval_summary (main.py:14078)
- vendor_eval_edit_page (main.py:13457)
- vendor_eval_edit_submit (main.py:13603)
- vendor_eval_history (main.py:13382)
- vendor_eval_page (main.py:13075)
- vendor_eval_reeval_next (main.py:13667)
- vendor_eval_reeval_start (main.py:13438)
- vendor_eval_submit (main.py:13311)

## vendor_master (8개 함수)

- _demo_purchase_rows (main.py:477)
- _process_vendor_master_csv_text (main.py:36876)
- _vendor_eval_target_vendor_count (main.py:351)
- init_db (main.py:2392)
- master_page (main.py:21491)
- vendor_master_add (main.py:14289)
- vendor_master_delete (main.py:14313)
- vendor_master_page (main.py:14193)
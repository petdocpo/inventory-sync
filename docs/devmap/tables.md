# 테이블별 사용 함수


## accounts (18개 함수)

- _create_device_auto_session (main.py:5068)
- _device_branch_choices (main.py:4959)
- _security_page_html (main.py:21313)
- add_branch (auth/login.py:154)
- authenticate (auth/login.py:266)
- delete_branch (auth/login.py:225)
- get_branches (auth/login.py:132)
- get_session (auth/login.py:343)
- init_auth_db (auth/login.py:53)
- master_notice_list (main.py:1142)
- master_security_issue_code (main.py:21465)
- master_stocktake_detail_page (main.py:27898)
- master_stocktake_page (main.py:27789)
- master_stocktake_result_page (main.py:28162)
- master_stocktake_result_resubmit (main.py:28347)
- master_stocktake_save (main.py:28114)
- master_view_as (main.py:21488)
- update_branch_account (auth/login.py:181)

## adjustment_log (5개 함수)

- _apply_hq_targets (main.py:75)
- adjust_delete_all_logs (main.py:12905)
- adjust_delete_logs (main.py:12878)
- adjust_get (main.py:12590)
- adjust_post (main.py:12841)

## auto_login_tokens (2개 함수)

- create_auto_login_token (auth/login.py:406)
- get_auto_login_info (auth/login.py:418)

## calendar (3개 함수)

- _cash_book_collect (main.py:32902)
- closing_cash_book_page (main.py:33083)
- closing_cash_book_xlsx (main.py:33205)

## cand (1개 함수)

- _po_get_unregistered_products (main.py:25632)

## cash_daily_movements (2개 함수)

- _closing_cash_carry (main.py:30894)
- _payment_upsert_cash_movement (main.py:30173)

## class (10개 함수)

- _closing_cash_html (main.py:31013)
- _po_verify_render_section (main.py:38476)
- closing_cash_book_page (main.py:33083)
- master_notice_detail (main.py:1365)
- master_notice_list (main.py:1142)
- notice_list_page (main.py:964)
- purchase_order_product_settings_page (main.py:24512)
- safety_stock_compare_page (main.py:39081)
- safety_stock_page (main.py:39528)
- safety_stock_tracking_page (main.py:24057)

## closing_cash (5개 함수)

- _cash_book_collect (main.py:32902)
- _closing_cash_carry (main.py:30894)
- _closing_cash_load (main.py:30873)
- closing_cash_save (main.py:32771)
- closing_page (main.py:31644)

## closing_cash_lines (5개 함수)

- _cash_book_collect (main.py:32902)
- _closing_cash_carry (main.py:30894)
- _closing_cash_load (main.py:30873)
- closing_cash_save (main.py:32771)
- closing_page (main.py:31644)

## closing_change_records (1개 함수)

- _capture_closing_change_record (main.py:32080)

## closing_guide_files (4개 함수)

- _closing_guide_bar (main.py:31265)
- closing_guide_file (main.py:33978)
- closing_guide_upload (main.py:33842)
- closing_guide_view (main.py:33896)

## closing_issues (1개 함수)

- closing_save (main.py:33304)

## closing_memos (2개 함수)

- _closing_get_memos (main.py:30839)
- _closing_save_memo (main.py:30846)

## closing_row_orders (2개 함수)

- _closing_row_order (main.py:30563)
- closing_row_order_save (main.py:32616)

## closing_saves (8개 함수)

- _cl_notify_targets (main.py:35185)
- _closing_get_save (main.py:30830)
- _closing_verify_current (main.py:34650)
- _security_page_html (main.py:21313)
- closing_changes_page (main.py:32103)
- closing_page (main.py:31644)
- closing_save (main.py:33304)
- cron_closing_changes_capture (main.py:35539)

## collections (2개 함수)

- _capture_safety_stock_snapshot (main.py:23793)
- _closing_verify_day_diff (main.py:34684)

## cron_failure_log (3개 함수)

- _cron_last_failure (main.py:40257)
- cron_failure_log_page (main.py:40085)
- report_cron_failure (main.py:40047)

## daily_stocktake_drafts (2개 함수)

- api_daily_stocktake_draft_get (main.py:9260)
- api_daily_stocktake_draft_post (main.py:9300)

## daily_stocktake_lines (6개 함수)

- _dst_missing_items (main.py:8982)
- _dst_write_counts (main.py:8902)
- daily_stocktake_delete (main.py:9380)
- daily_stocktake_page (main.py:7140)
- init_db (main.py:2397)
- master_daily_stocktake_export (main.py:9709)

## daily_stocktake_saves (10개 함수)

- _dst_get_or_create_save (main.py:8877)
- _dst_write_counts (main.py:8902)
- api_daily_stocktake_status (main.py:9208)
- daily_stocktake_close (main.py:9082)
- daily_stocktake_delete (main.py:9380)
- daily_stocktake_page (main.py:7140)
- daily_stocktake_reopen (main.py:9159)
- init_db (main.py:2397)
- master_daily_stocktake_export (main.py:9709)
- master_daily_stocktake_page (main.py:9528)

## data (17개 함수)

- _closing_branch_compare_html (main.py:31575)
- _closing_receipt_form_html (main.py:32386)
- _closing_verify_compare_html (main.py:31496)
- closing_changes_page (main.py:32103)
- closing_page (main.py:31644)
- closing_payments_page (main.py:34447)
- closing_verify_page (main.py:34759)
- closing_verify_preview (main.py:34814)
- daily_stocktake_page (main.py:7140)
- daily_stocktake_test (main.py:8656)
- master_daily_stocktake_page (main.py:9528)
- purchase_order_preview_page (main.py:24248)
- purchase_order_settings_guide (main.py:25295)
- stock_closing_page (main.py:5866)
- stock_closing_status_page (main.py:10728)
- stock_closing_verify (main.py:6377)
- stock_closing_verify_sample (main.py:6598)

## datetime (88개 함수)

- _auto_safety_daily_stats (main.py:23319)
- _backfill_safety_stock_snapshots (main.py:23932)
- _capture_closing_change_record (main.py:32080)
- _capture_stock_reflect_record (main.py:35500)
- _capture_stock_snapshot_on_input (main.py:29878)
- _cash_book_collect (main.py:32902)
- _cleanup_orphan_inventory (main.py:27076)
- _cleanup_sales_retention (main.py:28841)
- _closing_cash_carry (main.py:30894)
- _closing_cash_html (main.py:31013)
- _compute_purchase_tracking_snapshot (main.py:35826)
- _compute_safety_recommendations (main.py:38824)
- _db_admin_collect_overview (main.py:22032)
- _demo_purchase_rows (main.py:482)
- _dst_validate_common (main.py:9003)
- _eod_alert_candidates (main.py:18797)
- _fallback_sweep_stale (main.py:27291)
- _fetch_and_process_purchase_records_csv (main.py:36028)
- _hours_ago (main.py:40268)
- _hq_today (main.py:70)
- _kst_now (main.py:38016)
- _kst_today (main.py:13108)
- _now (auth/device.py:25)
- _payment_backfill_snapshots (main.py:30386)
- _payment_cleanup_old_records (main.py:29507)
- _payment_freshness (main.py:29390)
- _payment_parse_kst_ts (main.py:29690)
- _payment_parse_s3_lm (main.py:29701)
- _payment_refresh_start_snapshot (main.py:30227)
- _safety_compare_load (main.py:38930)
- _safety_stock_dormant_sweep (main.py:23261)
- _sales_rolling_dates (main.py:28871)
- _sc_day_flows (main.py:5676)
- _sc_match_flows (main.py:5743)
- _security_page_html (main.py:21313)
- _select_stocktake_items (main.py:27647)
- _stock_closing_editable_dates (main.py:5530)
- _stock_closing_live_items (main.py:5537)
- _sync_payment_latest (main.py:29711)
- _sync_payment_records (main.py:29533)

## device_auth_pending (4개 함수)

- consume_pending_login (auth/device.py:320)
- create_pending_login (auth/device.py:292)
- get_pending_login (auth/device.py:308)
- increment_pending_attempt (auth/device.py:327)

## device_registration_codes (2개 함수)

- create_registration_code (auth/device.py:133)
- verify_registration_code (auth/device.py:152)

## email (3개 함수)

- _payment_freshness (main.py:29390)
- _payment_parse_s3_lm (main.py:29701)
- send_email (main.py:39991)

## eod_alert_exclusion (4개 함수)

- _eod_alert_candidates (main.py:18797)
- purchase_order_eod_exception_list (main.py:26430)
- purchase_order_eod_exception_save (main.py:26444)
- purchase_order_product_settings_page (main.py:24512)

## eod_alert_log (2개 함수)

- _eod_alert_candidates (main.py:18797)
- cron_send_eod_alert (main.py:19119)

## eval_criteria (11개 함수)

- eval_criteria_add (main.py:20802)
- eval_criteria_delete (main.py:20847)
- eval_criteria_option_add (main.py:20884)
- eval_criteria_page (main.py:20642)
- eval_criteria_toggle (main.py:20870)
- eval_criteria_update_info (main.py:20826)
- master_vendor_eval_export (main.py:14054)
- master_vendor_eval_page (main.py:13804)
- vendor_eval_edit_page (main.py:13497)
- vendor_eval_history (main.py:13422)
- vendor_eval_page (main.py:13115)

## eval_criteria_option (8개 함수)

- eval_criteria_option_add (main.py:20884)
- eval_criteria_option_delete (main.py:20910)
- eval_criteria_option_edit (main.py:20936)
- eval_criteria_page (main.py:20642)
- vendor_eval_edit_page (main.py:13497)
- vendor_eval_edit_submit (main.py:13643)
- vendor_eval_page (main.py:13115)
- vendor_eval_submit (main.py:13351)

## fallback_payloads (8개 함수)

- _fallback_discard (main.py:27276)
- _fallback_peek (main.py:27259)
- _fallback_put (main.py:27225)
- _fallback_sweep_stale (main.py:27291)
- _fallback_take (main.py:27240)
- _payment_live_local_health (main.py:29455)
- cron_fallback_status (main.py:36557)
- master_cron_manage_page (main.py:40277)

## fastapi (39개 함수)

- _dst_draft_scope (main.py:9240)
- _dst_parse_counts (main.py:8822)
- _dst_parse_locs (main.py:8850)
- _dst_validate_common (main.py:9003)
- _generate_app_icon (main.py:21080)
- api_daily_stocktake_draft_get (main.py:9260)
- api_daily_stocktake_draft_post (main.py:9300)
- api_daily_stocktake_status (main.py:9208)
- api_page_desc (main.py:9420)
- api_presence_heartbeat (main.py:9456)
- api_presence_list (main.py:9501)
- closing_guide_file (main.py:33978)
- closing_guide_official (main.py:33964)
- closing_image (main.py:33809)
- closing_notify_toggle (main.py:35387)
- closing_notify_toggle_branch (main.py:35412)
- closing_notify_toggle_branch_all (main.py:35434)
- closing_reminder_test (main.py:35469)
- daily_stocktake_close (main.py:9082)
- daily_stocktake_delete (main.py:9380)
- daily_stocktake_reopen (main.py:9159)
- daily_stocktake_save (main.py:9033)
- inquiry_photo (main.py:34309)
- pwa_manifest (main.py:21007)
- pwa_service_worker (main.py:21024)
- qr_download (main.py:11519)
- scan_probe (main.py:12505)
- stock_closing_notify_desc (main.py:10203)
- stock_closing_notify_toggle (main.py:10167)
- stock_closing_notify_toggle_branch (main.py:10234)
- stock_closing_notify_toggle_branch_all (main.py:10296)
- stock_closing_reminder_test (main.py:10626)
- stock_closing_request (main.py:10333)
- stock_closing_request_test (main.py:10588)
- stock_closing_save (main.py:6828)
- ui_fonts (main.py:21245)
- ui_mock_preview (main.py:21110)
- ui_preview (main.py:21147)
- ui_v2_css (main.py:21138)

## hq_bonus_log (2개 함수)

- _apply_hq_targets (main.py:75)
- init_db (main.py:2397)

## html (54개 함수)

- _cash_book_rows_html (main.py:33038)
- _cl_notify_panel (main.py:35319)
- _closing_box (main.py:31628)
- _closing_branch_compare_html (main.py:31575)
- _closing_cash_html (main.py:31013)
- _closing_compare_table_html (main.py:31380)
- _closing_guide_bar (main.py:31265)
- _closing_receipt_form_html (main.py:32386)
- _closing_stat_chip (main.py:30459)
- _closing_status_card (main.py:30449)
- _closing_verify_compare_html (main.py:31496)
- _closing_verify_example_html (main.py:34737)
- _device_profile_form_fields (main.py:5027)
- _device_verify_html (main.py:5230)
- _my_security_page (main.py:5292)
- _po_verify_export_form_html (main.py:38548)
- _po_verify_page_html (main.py:38510)
- _po_verify_render_section (main.py:38476)
- _purchase_record_status_badge (main.py:646)
- _security_page_html (main.py:21313)
- adjust_get (main.py:12590)
- closing_cash_book_page (main.py:33083)
- closing_changes_page (main.py:32103)
- closing_guide_view (main.py:33896)
- closing_page (main.py:31644)
- closing_payments_page (main.py:34447)
- closing_receipt_view (main.py:34344)
- closing_verify_page (main.py:34759)
- closing_verify_preview (main.py:34814)
- dashboard (main.py:10854)
- inquiry_page (main.py:34021)
- inventory_page (main.py:11164)
- master_cron_manage_page (main.py:40277)
- master_data_page (main.py:22614)
- master_inquiries_page (main.py:34198)
- master_login_history_page (main.py:17554)
- master_stocktake_result_page (main.py:28162)
- master_survey_responses_page (main.py:16752)
- master_vendor_eval_page (main.py:13804)
- master_webhook_send_log_page (main.py:17446)

## id (3개 함수)

- _stmt_detail_html (main.py:41462)
- master_db_admin_page (main.py:22376)
- purchase_tracking_status_page (main.py:26470)

## if (7개 함수)

- _capture_stock_reflect_record (main.py:35500)
- _ensure_closing_change_records (main.py:32071)
- cron_cleanup_old_data (main.py:765)
- ensure_rollup_tables (rollup_actuals.py:18)
- init_auth_db (auth/login.py:53)
- init_db (main.py:2397)
- init_device_auth_db (auth/device.py:54)

## in (3개 함수)

- _db_admin_build_metric_jobs (main.py:21954)
- _db_admin_collect_overview (main.py:22032)
- cron_cleanup_old_data (main.py:765)

## information_schema (1개 함수)

- _db_admin_collect_overview (main.py:22032)

## input (2개 함수)

- _closing_cash_html (main.py:31013)
- purchase_order_product_settings_page (main.py:24512)

## inquiries (5개 함수)

- inquiry_page (main.py:34021)
- inquiry_photo (main.py:34309)
- inquiry_submit (main.py:34104)
- master_inquiries_page (main.py:34198)
- master_inquiries_read (main.py:34283)

## inquiry_photos (3개 함수)

- inquiry_photo (main.py:34309)
- inquiry_submit (main.py:34104)
- master_inquiries_page (main.py:34198)

## inventory (21개 함수)

- _capture_stock_snapshot_on_input (main.py:29878)
- _cleanup_orphan_inventory (main.py:27076)
- _daily_stocktake_items (main.py:7059)
- _fetch_and_process_s3_csv (main.py:27306)
- _process_raw_upload (main.py:37305)
- _process_raw_upload_master (main.py:37128)
- _safety_stock_dormant_sweep (main.py:23261)
- _stock_closing_live_items (main.py:5537)
- _take_stock_snapshot (main.py:29922)
- adjust_quantity (main.py:11864)
- api_qty (main.py:12920)
- cron_check_qr_raw_mismatch (main.py:18637)
- dashboard (main.py:10854)
- inventory_delete_selected (main.py:11330)
- inventory_page (main.py:11164)
- master_data_add (main.py:22785)
- master_data_upload (main.py:22833)
- master_stocktake_detail_page (main.py:27898)
- master_test_qr_raw_mismatch (main.py:19303)
- qr_init_upload (main.py:37817)
- qr_init_upload_ajax (main.py:37751)

## inventory_orphan_cleanup_log (2개 함수)

- _cleanup_orphan_inventory (main.py:27076)
- _log_row (main.py:27160)

## io (5개 함수)

- master_stocktake_result_export (main.py:28406)
- master_survey_target_list_upload (main.py:17068)
- purchase_order_product_master_upload (main.py:26265)
- safety_stock_compare_export (main.py:39424)
- safety_stock_upload (main.py:39889)

## items (22개 함수)

- _demo_purchase_rows (main.py:482)
- _do_scan_and_log (main.py:12265)
- _fetch_and_process_s3_csv (main.py:27306)
- _process_raw_upload (main.py:37305)
- _process_raw_upload_master (main.py:37128)
- _scan_get_core (main.py:12031)
- adjust_get (main.py:12590)
- adjust_post (main.py:12841)
- adjust_quantity (main.py:11864)
- generate_qr_image (main.py:11565)
- is_item_consumable (main.py:183)
- master_data_add (main.py:22785)
- master_data_delete_all (main.py:22918)
- master_data_delete_selected (main.py:22897)
- master_data_page (main.py:22614)
- master_data_upload (main.py:22833)
- master_page (main.py:21531)
- master_qr_generate_bulk (main.py:38736)
- qr_download (main.py:11519)
- qr_page (main.py:11588)
- scan_dup (main.py:12123)
- scan_post (main.py:12544)

## l (1개 함수)

- _sync_item_names_by_code (main.py:27025)

## login_history (2개 함수)

- create_session (auth/login.py:326)
- master_login_history_page (main.py:17554)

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

- master_notice_create (main.py:1341)
- master_notice_delete (main.py:1582)
- master_notice_detail (main.py:1365)
- master_notice_list (main.py:1142)
- master_notice_update (main.py:1557)
- notice_detail_page (main.py:1011)
- notice_list_page (main.py:964)
- notice_popup_check (main.py:1085)

## notice_popup_dismiss (3개 함수)

- master_notice_delete (main.py:1582)
- notice_popup_check (main.py:1085)
- notice_popup_dismiss (main.py:1113)

## notice_read_log (6개 함수)

- master_notice_delete (main.py:1582)
- master_notice_detail (main.py:1365)
- master_notice_list (main.py:1142)
- notice_detail_page (main.py:1011)
- notice_list_page (main.py:964)
- notice_mark_read (main.py:1064)

## notification_events (1개 함수)

- send_push_notification (main.py:905)

## on (1개 함수)

- init_db (main.py:2397)

## openpyxl (10개 함수)

- _build_po_verify_excel (main.py:38566)
- _build_purchase_order_excel (main.py:38046)
- _parse_sales_xlsx (main.py:29026)
- master_daily_stocktake_export (main.py:9709)
- master_stocktake_result_export (main.py:28406)
- master_survey_responses_export (main.py:17278)
- master_vendor_eval_export (main.py:14054)
- purchase_tracking_status_export (main.py:26803)
- safety_stock_compare_export (main.py:39424)
- statement_check_export (main.py:42513)

## order_cycle_vendor_rule (4개 함수)

- _compute_purchase_order_candidates (main.py:23362)
- purchase_order_product_settings_page (main.py:24512)
- purchase_order_vendor_rule_delete (main.py:26249)
- purchase_order_vendor_rule_save (main.py:26200)

## order_policy (1개 함수)

- _parse_order_cycle (main.py:25793)

## page_presence (2개 함수)

- api_presence_heartbeat (main.py:9456)
- api_presence_list (main.py:9501)

## payment_day_snapshots (9개 함수)

- _closing_load_all (main.py:30492)
- _payment_available_branch_names (main.py:30379)
- _payment_available_dates (main.py:30372)
- _payment_insert_snapshot (main.py:30187)
- _payment_refresh_start_snapshot (main.py:30227)
- _payment_rows_for_date (main.py:30333)
- _payment_snapshot_row (main.py:30204)
- _security_page_html (main.py:21313)
- cron_backfill_payment_snapshots (main.py:850)

## payment_records (23개 함수)

- _cash_book_collect (main.py:32902)
- _cl_notify_panel (main.py:35319)
- _cl_notify_targets (main.py:35185)
- _closing_cash_carry (main.py:30894)
- _closing_guess_guardians (main.py:30777)
- _closing_load_all (main.py:30492)
- _closing_mslot_groups (main.py:31474)
- _closing_payment_fingerprint (main.py:30600)
- _closing_resolve_branch (main.py:30472)
- _closing_verify_current (main.py:34650)
- _payment_available_branch_names (main.py:30379)
- _payment_available_dates (main.py:30372)
- _payment_backfill_snapshots (main.py:30386)
- _payment_capture_start_snapshot (main.py:30279)
- _payment_cleanup_old_records (main.py:29507)
- _payment_create_final_snapshots (main.py:30294)
- _payment_live_rows (main.py:30145)
- _payment_rows_for_date (main.py:30333)
- _save_payment_rows (main.py:29305)
- closing_changes_page (main.py:32103)
- closing_page (main.py:31644)
- cron_backfill_payment_snapshots (main.py:850)
- master_cron_manage_page (main.py:40277)

## payment_slot_state (1개 함수)

- _save_payment_rows (main.py:29305)

## payment_sync_log (9개 함수)

- _payment_cleanup_old_records (main.py:29507)
- _payment_live_local_health (main.py:29455)
- _payment_log_insert (main.py:29435)
- _payment_prev_success (main.py:29371)
- closing_page (main.py:31644)
- closing_verify_page (main.py:34759)
- cron_check_external_data_freshness (main.py:36501)
- cron_fallback_status (main.py:36557)
- master_cron_manage_page (main.py:40277)

## permission_template (2개 함수)

- get_permission_templates (auth/login.py:459)
- save_permission_template (auth/login.py:480)

## permission_template_item (2개 함수)

- get_template_items (auth/login.py:469)
- save_permission_template (auth/login.py:480)

## pg_stat_user_tables (1개 함수)

- _db_admin_collect_overview (main.py:22032)

## pil (3개 함수)

- _compress_image_for_teams_upload (main.py:20351)
- _generate_app_icon (main.py:21080)
- generate_qr_bytes (main.py:11420)

## product_lead_time (1개 함수)

- _process_lead_time_upload (main.py:35933)

## product_master (31개 함수)

- _cleanup_orphan_inventory (main.py:27076)
- _compute_purchase_order_candidates (main.py:23362)
- _compute_purchase_tracking_snapshot (main.py:35826)
- _compute_safety_recommendations (main.py:38824)
- _daily_stocktake_pm_map (main.py:7006)
- _demo_purchase_rows (main.py:482)
- _eod_alert_candidates (main.py:18797)
- _fetch_and_process_purchase_records_csv (main.py:36028)
- _item_cost_map (rollup_actuals.py:109)
- _po_get_unregistered_products (main.py:25632)
- _po_load_product_info (main.py:38027)
- _po_resolve_item_code (main.py:26365)
- _po_verify_build_context (main.py:38359)
- _process_product_master_csv_text (main.py:36748)
- _process_purchase_records_upload (main.py:35729)
- _set_manual_safety_override (main.py:25809)
- _set_min_safety_qty (main.py:25766)
- _set_order_cycle (main.py:25832)
- _stmt_products (main.py:41188)
- init_db (main.py:2397)
- is_item_consumable (main.py:183)
- purchase_order_product_master_bulk_apply (main.py:26091)
- purchase_order_product_master_bulk_save (main.py:25995)
- purchase_order_product_master_hide (main.py:26153)
- purchase_order_product_master_register_new (main.py:25699)
- purchase_order_product_master_save (main.py:25893)
- purchase_order_product_master_unhide_item (main.py:26176)
- purchase_order_product_master_upload (main.py:26265)
- purchase_order_product_settings_page (main.py:24512)
- purchase_order_settings_guide (main.py:25295)
- purchase_tracking_page (main.py:22930)

## psycopg2 (1개 함수)

- _capture_safety_stock_snapshot (main.py:23793)

## pull_requests (4개 함수)

- _create_pull_request (main.py:36281)
- cron_pull_request_complete (main.py:36365)
- cron_pull_request_pending (main.py:36334)
- master_pull_request_status (main.py:40665)

## purchase_approvals (2개 함수)

- cron_upload_purchase_approvals (main.py:36392)
- master_purchase_approvals_data (main.py:40690)

## purchase_order_monthly_exception (5개 함수)

- _compute_purchase_order_candidates (main.py:23362)
- purchase_order_monthly_exception_list (main.py:26376)
- purchase_order_monthly_exception_save (main.py:26396)
- purchase_order_product_settings_page (main.py:24512)
- purchase_order_settings_guide (main.py:25295)

## purchase_records (19개 함수)

- _compute_purchase_order_candidates (main.py:23362)
- _compute_purchase_tracking_snapshot (main.py:35826)
- _daily_stocktake_pm_map (main.py:7006)
- _eod_alert_candidates (main.py:18797)
- _fetch_and_process_purchase_records_csv (main.py:36028)
- _po_get_unregistered_products (main.py:25632)
- _process_purchase_records_upload (main.py:35729)
- _safety_stock_dormant_sweep (main.py:23261)
- _stmt_fetch_orders (main.py:41277)
- cron_check_external_data_freshness (main.py:36501)
- cron_fallback_status (main.py:36557)
- fetch_new_purchase_records_since (main.py:621)
- fetch_purchase_records (main.py:566)
- init_db (main.py:2397)
- master_cron_manage_page (main.py:40277)
- purchase_tracking_page (main.py:22930)
- purchase_tracking_status_export (main.py:26803)
- purchase_tracking_status_page (main.py:26470)
- recompute_month (rollup_actuals.py:134)

## purchase_tracking_snapshot (4개 함수)

- _compute_purchase_tracking_snapshot (main.py:35826)
- purchase_tracking_history_page (main.py:26916)
- purchase_tracking_status_export (main.py:26803)
- purchase_tracking_status_page (main.py:26470)

## push_notification_settings (4개 함수)

- push_get_settings (main.py:2191)
- push_subscribe (main.py:2136)
- push_update_settings (main.py:2213)
- send_push_notification (main.py:905)

## push_subscriptions (4개 함수)

- push_get_settings (main.py:2191)
- push_subscribe (main.py:2136)
- push_update_settings (main.py:2213)
- send_push_notification (main.py:905)

## pypdf (1개 함수)

- _stmt_parse_pdf (main.py:41110)

## pywebpush (1개 함수)

- send_push_notification (main.py:905)

## qna_answer (7개 함수)

- master_qna_answer (main.py:2108)
- master_qna_delete (main.py:2095)
- master_qna_detail (main.py:2008)
- qna_delete (main.py:1944)
- qna_detail_page (main.py:1761)
- qna_edit_form (main.py:1840)
- qna_edit_submit (main.py:1911)

## qna_post (10개 함수)

- master_qna_answer (main.py:2108)
- master_qna_delete (main.py:2095)
- master_qna_detail (main.py:2008)
- master_qna_list (main.py:1969)
- qna_delete (main.py:1944)
- qna_detail_page (main.py:1761)
- qna_edit_form (main.py:1840)
- qna_edit_submit (main.py:1911)
- qna_list_page (main.py:1600)
- qna_write_submit (main.py:1707)

## qr_init_log (2개 함수)

- qr_init_upload (main.py:37817)
- qr_init_upload_ajax (main.py:37751)

## raw_inventory (25개 함수)

- _capture_stock_snapshot_on_input (main.py:29878)
- _cleanup_orphan_inventory (main.py:27076)
- _eod_alert_candidates (main.py:18797)
- _fetch_and_process_s3_csv (main.py:27306)
- _po_get_unregistered_products (main.py:25632)
- _process_raw_upload (main.py:37305)
- _process_raw_upload_master (main.py:37128)
- _raw_inventory_map_asof (main.py:23890)
- _select_stocktake_items (main.py:27647)
- _sync_item_names_by_code (main.py:27025)
- _take_stock_snapshot (main.py:29922)
- cron_check_external_data_freshness (main.py:36501)
- cron_fallback_status (main.py:36557)
- dashboard (main.py:10854)
- fetch_raw_inventory (main.py:5511)
- master_cron_manage_page (main.py:40277)
- master_data_add (main.py:22785)
- master_data_upload (main.py:22833)
- master_page (main.py:21531)
- master_stocktake_detail_page (main.py:27898)
- purchase_tracking_status_export (main.py:26803)
- purchase_tracking_status_page (main.py:26470)
- raw_branch_page (main.py:37503)
- raw_upload_clear (main.py:37479)
- raw_upload_page (main.py:24385)

## raw_inventory_history (3개 함수)

- _fetch_and_process_s3_csv (main.py:27306)
- _raw_inventory_map_asof (main.py:23890)
- stock_closing_verify (main.py:6377)

## raw_inventory_sync_state (5개 함수)

- _fetch_and_process_s3_csv (main.py:27306)
- cron_check_external_data_freshness (main.py:36501)
- cron_fallback_status (main.py:36557)
- dashboard (main.py:10854)
- master_cron_manage_page (main.py:40277)

## receipt_entries (4개 함수)

- _closing_load_all (main.py:30492)
- _closing_save_receipt_groups (main.py:31317)
- closing_receipt_page (main.py:32429)
- closing_receipt_save (main.py:32477)

## receipt_entry_lines (4개 함수)

- _closing_load_all (main.py:30492)
- _closing_save_receipt_groups (main.py:31317)
- closing_receipt_page (main.py:32429)
- closing_receipt_save (main.py:32477)

## receipt_images (5개 함수)

- closing_image (main.py:33809)
- closing_image_delete (main.py:34400)
- closing_page (main.py:31644)
- closing_receipt_view (main.py:34344)
- closing_upload (main.py:33744)

## rollup_actuals (3개 함수)

- _save_sales_rows (main.py:28698)
- cron_rollup_monthly_actuals (main.py:35682)
- cron_sync_sales_latest (main.py:35657)

## rollup_dirty_month (2개 함수)

- mark_rollup_dirty (rollup_actuals.py:79)
- rollup_months (rollup_actuals.py:215)

## safety_stock (12개 함수)

- _compute_purchase_order_candidates (main.py:23362)
- _compute_safety_recommendations (main.py:38824)
- _eod_alert_candidates (main.py:18797)
- _po_get_unregistered_products (main.py:25632)
- _po_verify_build_context (main.py:38359)
- _safety_stock_dormant_sweep (main.py:23261)
- safety_stock_compare_apply (main.py:39277)
- safety_stock_delete (main.py:39952)
- safety_stock_delete_all (main.py:39973)
- safety_stock_page (main.py:39528)
- safety_stock_save (main.py:39852)
- safety_stock_upload (main.py:39889)

## safety_stock_change_log (1개 함수)

- safety_stock_compare_apply (main.py:39277)

## safety_stock_daily_snapshot (5개 함수)

- _capture_safety_stock_snapshot (main.py:23793)
- _safety_tracking_fetch (main.py:23963)
- _safety_tracking_summary (main.py:24038)
- init_db (main.py:2397)
- safety_stock_tracking_page (main.py:24057)

## safety_stock_dormant (1개 함수)

- _safety_stock_dormant_sweep (main.py:23261)

## sales_excluded_summary (4개 함수)

- _cleanup_sales_retention (main.py:28841)
- _known_excluded_names (main.py:28665)
- _save_sales_excluded (main.py:28675)
- _sync_sales_records (main.py:28769)

## sales_item_alias (2개 함수)

- _sales_alias_map (main.py:28609)
- init_db (main.py:2397)

## sales_records (13개 함수)

- _auto_safety_daily_stats (main.py:23319)
- _cleanup_sales_retention (main.py:28841)
- _compute_safety_recommendations (main.py:38824)
- _eod_alert_candidates (main.py:18797)
- _safety_compare_load (main.py:38930)
- _safety_stock_dormant_sweep (main.py:23261)
- _save_sales_rows (main.py:28698)
- _sc_day_flows (main.py:5676)
- _sync_sales_records (main.py:28769)
- cron_check_external_data_freshness (main.py:36501)
- cron_fallback_status (main.py:36557)
- master_cron_manage_page (main.py:40277)
- recompute_month (rollup_actuals.py:134)

## scan_log (12개 함수)

- _do_scan_and_log (main.py:12265)
- _sc_day_flows (main.py:5676)
- _scan_get_core (main.py:12031)
- _stock_closing_live_items (main.py:5537)
- _today_scan_out_map (main.py:53)
- dashboard (main.py:10854)
- master_sc_estimate_test (main.py:6664)
- scan_done (main.py:12296)
- scan_log_delete (main.py:20957)
- scan_log_delete_all (main.py:20985)
- scan_log_page (main.py:12942)
- scan_post (main.py:12544)

## scan_pending_confirm (3개 함수)

- _scan_get_core (main.py:12031)
- scan_confirm (main.py:12230)
- scan_dup (main.py:12123)

## scan_probe_log (1개 함수)

- scan_probe (main.py:12505)

## scan_view_log (2개 함수)

- _scan_log_view (main.py:11946)
- scan_done (main.py:12296)

## sessions (9개 함수)

- _view_as_readonly_guard (main.py:229)
- create_session (auth/login.py:326)
- delete_session (auth/login.py:399)
- get_session (auth/login.py:343)
- init_auth_db (auth/login.py:53)
- master_view_as (main.py:21488)
- master_view_as_exit (main.py:21513)
- my_security_enroll (main.py:5343)
- revoke_device (auth/device.py:279)

## set (33개 함수)

- _apply_hq_targets (main.py:75)
- _capture_safety_stock_snapshot (main.py:23793)
- _compute_purchase_tracking_snapshot (main.py:35826)
- _dst_write_counts (main.py:8902)
- _fetch_and_process_purchase_records_csv (main.py:36028)
- _fetch_and_process_s3_csv (main.py:27306)
- _freshness_should_alert (main.py:36483)
- _payment_upsert_cash_movement (main.py:30173)
- _process_lead_time_upload (main.py:35933)
- _process_product_master_csv_text (main.py:36748)
- _process_purchase_records_upload (main.py:35729)
- _process_raw_upload (main.py:37305)
- _process_raw_upload_master (main.py:37128)
- _process_vendor_master_csv_text (main.py:36994)
- _sales_rolling_set_status (main.py:28882)
- api_daily_stocktake_draft_post (main.py:9300)
- api_presence_heartbeat (main.py:9456)
- closing_cash_save (main.py:32771)
- cron_upload_purchase_approvals (main.py:36392)
- mark_rollup_dirty (rollup_actuals.py:79)
- master_data_add (main.py:22785)
- master_data_upload (main.py:22833)
- master_survey_target_list_upload (main.py:17068)
- notice_popup_dismiss (main.py:1113)
- purchase_order_product_master_save (main.py:25893)
- purchase_order_product_master_upload (main.py:26265)
- qr_init_upload (main.py:37817)
- qr_init_upload_ajax (main.py:37751)
- safety_stock_compare_apply (main.py:39277)
- safety_stock_save (main.py:39852)
- safety_stock_upload (main.py:39889)
- statement_check_alias_save (main.py:42664)
- upsert_suffix (db.py:81)

## sqlite_master (1개 함수)

- init_db (main.py:2397)

## starlette (1개 함수)

- _ui_v2_html_inject (main.py:284)

## statement_item_map (8개 함수)

- _stmt_alias_rows (main.py:41215)
- _stmt_import_file (main.py:42288)
- statement_check_alias_delete (main.py:42694)
- statement_check_alias_save (main.py:42664)
- statement_check_alias_update (main.py:42244)
- statement_check_aliases_page (main.py:42101)
- statement_check_export (main.py:42513)
- statement_check_save (main.py:42565)

## statement_rows (7개 함수)

- _stmt_compare (main.py:41334)
- _stmt_import_file (main.py:42288)
- statement_check_delete (main.py:42712)
- statement_check_export (main.py:42513)
- statement_check_month_page (main.py:41936)
- statement_check_page (main.py:41915)
- statement_check_save (main.py:42565)

## statement_uploads (8개 함수)

- _stmt_compare (main.py:41334)
- _stmt_detail_html (main.py:41462)
- _stmt_import_file (main.py:42288)
- statement_check_delete (main.py:42712)
- statement_check_export (main.py:42513)
- statement_check_month_page (main.py:41936)
- statement_check_page (main.py:41915)
- statement_check_save (main.py:42565)

## stock_closing_lines (6개 함수)

- _capture_stock_reflect_record (main.py:35500)
- init_db (main.py:2397)
- master_sc_estimate_test (main.py:6664)
- stock_closing_page (main.py:5866)
- stock_closing_save (main.py:6828)
- stock_closing_verify (main.py:6377)

## stock_closing_saves (11개 함수)

- _sc_mismatch_branches (main.py:10445)
- _sc_missing_branches (main.py:10405)
- _take_stock_snapshot (main.py:29922)
- cron_closing_changes_capture (main.py:35539)
- init_db (main.py:2397)
- master_sc_estimate_test (main.py:6664)
- stock_closing_page (main.py:5866)
- stock_closing_request (main.py:10333)
- stock_closing_save (main.py:6828)
- stock_closing_status_page (main.py:10728)
- stock_closing_verify (main.py:6377)

## stock_daily_snapshot (4개 함수)

- _capture_stock_snapshot_on_input (main.py:29878)
- _stock_closing_live_items (main.py:5537)
- _take_stock_snapshot (main.py:29922)
- stock_closing_save (main.py:6828)

## stock_reflect_records (1개 함수)

- _capture_stock_reflect_record (main.py:35500)

## stocktake_excluded_items (1개 함수)

- _select_stocktake_items (main.py:27647)

## stocktake_record (8개 함수)

- master_stocktake_detail_page (main.py:27898)
- master_stocktake_page (main.py:27789)
- master_stocktake_result_delete (main.py:28385)
- master_stocktake_result_export (main.py:28406)
- master_stocktake_result_page (main.py:28162)
- master_stocktake_result_resubmit (main.py:28347)
- master_stocktake_result_update (main.py:28319)
- master_stocktake_save (main.py:28114)

## stocktake_selection (4개 함수)

- _select_stocktake_items (main.py:27647)
- master_stocktake_detail_page (main.py:27898)
- master_stocktake_page (main.py:27789)
- master_stocktake_result_page (main.py:28162)

## style (15개 함수)

- _my_security_page (main.py:5292)
- _security_page_html (main.py:21313)
- _stmt_detail_html (main.py:41462)
- _stmt_list_html (main.py:41801)
- daily_stocktake_guide (main.py:8574)
- daily_stocktake_page (main.py:7140)
- master_cron_manage_page (main.py:40277)
- master_custom_channel_page (main.py:18066)
- master_qna_list (main.py:1969)
- master_stocktake_result_page (main.py:28162)
- purchase_order_new_product_guide (main.py:25185)
- purchase_order_product_settings_page (main.py:24512)
- qna_list_page (main.py:1600)
- statement_check_aliases_page (main.py:42101)
- statement_check_month_page (main.py:41936)

## survey (17개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:18558)
- master_survey_answer_key_link (main.py:15701)
- master_survey_create (main.py:15828)
- master_survey_delete (main.py:15910)
- master_survey_duplicate (main.py:15921)
- master_survey_list_page (main.py:15390)
- master_survey_qr (main.py:15724)
- master_survey_questions_page (main.py:16002)
- master_survey_responses_export (main.py:17278)
- master_survey_responses_page (main.py:16752)
- master_survey_toggle (main.py:15865)
- master_survey_update_info (main.py:15878)
- survey_answer_key_page (main.py:15752)
- survey_edit_page (main.py:15114)
- survey_list_page (main.py:14370)
- survey_submit (main.py:14930)
- survey_write_page (main.py:14483)

## survey_answer (7개 함수)

- master_survey_question_delete (main.py:16730)
- master_survey_questions_page (main.py:16002)
- master_survey_responses_export (main.py:17278)
- master_survey_responses_page (main.py:16752)
- survey_edit_page (main.py:15114)
- survey_edit_submit (main.py:15332)
- survey_submit (main.py:14930)

## survey_question (14개 함수)

- master_survey_duplicate (main.py:15921)
- master_survey_list_page (main.py:15390)
- master_survey_question_delete (main.py:16730)
- master_survey_question_reorder (main.py:16625)
- master_survey_question_save (main.py:16549)
- master_survey_question_toggle (main.py:16716)
- master_survey_questions_page (main.py:16002)
- master_survey_responses_export (main.py:17278)
- master_survey_responses_page (main.py:16752)
- survey_answer_key_page (main.py:15752)
- survey_edit_page (main.py:15114)
- survey_edit_submit (main.py:15332)
- survey_submit (main.py:14930)
- survey_write_page (main.py:14483)

## survey_question_option (9개 함수)

- master_survey_duplicate (main.py:15921)
- master_survey_question_save (main.py:16549)
- master_survey_questions_page (main.py:16002)
- master_survey_responses_export (main.py:17278)
- master_survey_responses_page (main.py:16752)
- survey_answer_key_page (main.py:15752)
- survey_edit_page (main.py:15114)
- survey_submit (main.py:14930)
- survey_write_page (main.py:14483)

## survey_response (10개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:18558)
- master_survey_list_page (main.py:15390)
- master_survey_responses_delete (main.py:17259)
- master_survey_responses_export (main.py:17278)
- master_survey_responses_page (main.py:16752)
- master_survey_responses_request_resubmit (main.py:17048)
- survey_edit_page (main.py:15114)
- survey_edit_submit (main.py:15332)
- survey_list_page (main.py:14370)
- survey_submit (main.py:14930)

## survey_score_legend (4개 함수)

- master_survey_create (main.py:15828)
- master_survey_duplicate (main.py:15921)
- survey_edit_page (main.py:15114)
- survey_write_page (main.py:14483)

## survey_section (8개 함수)

- master_survey_duplicate (main.py:15921)
- master_survey_question_reorder (main.py:16625)
- master_survey_questions_page (main.py:16002)
- master_survey_section_delete (main.py:16703)
- master_survey_section_save (main.py:16671)
- survey_answer_key_page (main.py:15752)
- survey_edit_page (main.py:15114)
- survey_write_page (main.py:14483)

## survey_target_list (5개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:18558)
- master_survey_responses_export (main.py:17278)
- master_survey_responses_page (main.py:16752)
- master_survey_target_list_clear (main.py:17248)
- master_survey_target_list_upload (main.py:17068)

## system_settings (48개 함수)

- _apply_hq_targets (main.py:75)
- _cl_branch_on_set (main.py:35168)
- _cl_setting_on (main.py:35147)
- _cl_setting_set (main.py:35154)
- _compute_purchase_order_candidates (main.py:23362)
- _cron_failure_notifications_enabled (main.py:40033)
- _cron_job_enabled (main.py:40173)
- _cron_source_custom (main.py:40201)
- _freshness_should_alert (main.py:36483)
- _ns_teams_enabled (main.py:19549)
- _pagedesc_fetch (main.py:3886)
- _process_product_master_csv_text (main.py:36748)
- _process_vendor_master_csv_text (main.py:36994)
- _sales_rolling_set_status (main.py:28882)
- _sc_branch_on_set (main.py:10091)
- _sc_setting_on (main.py:10002)
- _sc_setting_text (main.py:10019)
- _scan_probe_enabled (main.py:12490)
- _select_stocktake_items (main.py:27647)
- _stocktake_send_announce (main.py:27596)
- api_page_desc (main.py:9420)
- closing_notify_toggle_branch_all (main.py:35434)
- column_defaults_save (main.py:3799)
- cron_check_new_purchase (main.py:18699)
- cron_check_qr_raw_mismatch (main.py:18637)
- cron_closing_reminder (main.py:35586)
- cron_fallback_status (main.py:36557)
- cron_send_eod_alert (main.py:19119)
- cron_send_unsubmitted_reminder (main.py:18485)
- cron_stock_closing_reminder (main.py:10664)
- master_cron_manage_page (main.py:40277)
- master_cron_manage_source_url (main.py:40754)
- master_cron_manage_toggle (main.py:40719)
- master_notification_settings_page (main.py:19478)
- master_teams_webhook_page (main.py:19664)
- master_test_eod_alert (main.py:18927)
- master_toggle_eod_alert (main.py:19004)
- master_toggle_eod_alert_test (main.py:19032)
- master_toggle_purchase_new_teams (main.py:19451)
- master_toggle_qr_raw_mismatch_teams (main.py:19424)

## tbody (1개 함수)

- _stmt_detail_html (main.py:41462)

## td (2개 함수)

- _closing_cash_html (main.py:31013)
- notice_list_page (main.py:964)

## teams_custom_channel (5개 함수)

- cron_send_scheduled_messages (main.py:18439)
- master_custom_channel_add (main.py:18310)
- master_custom_channel_broadcast (main.py:18346)
- master_custom_channel_delete (main.py:18330)
- master_custom_channel_page (main.py:18066)

## teams_draft_message (4개 함수)

- master_draft_delete (main.py:20626)
- master_draft_list (main.py:20584)
- master_draft_save (main.py:20598)
- master_teams_webhook_page (main.py:19664)

## teams_scheduled_message (11개 함수)

- cron_send_scheduled_messages (main.py:18439)
- master_branch_schedule_add (main.py:20496)
- master_branch_schedule_delete (main.py:20571)
- master_branch_schedule_edit (main.py:20546)
- master_branch_schedule_list (main.py:20521)
- master_branch_schedule_toggle (main.py:20534)
- master_custom_channel_page (main.py:18066)
- master_schedule_add (main.py:18376)
- master_schedule_delete (main.py:18425)
- master_schedule_toggle (main.py:18410)
- master_teams_webhook_page (main.py:19664)

## teams_send_log (3개 함수)

- master_webhook_send_log_page (main.py:17446)
- send_teams_notification (main.py:5439)
- send_teams_notification_to_url (main.py:5394)

## teams_webhook (3개 함수)

- master_teams_webhook_page (main.py:19664)
- master_teams_webhook_save (main.py:20316)
- send_teams_notification (main.py:5439)

## trusted_devices (11개 함수)

- _my_security_page (main.py:5292)
- _retire_same_named_active_devices (main.py:5053)
- active_device_count (auth/device.py:239)
- create_trusted_device (auth/device.py:186)
- device_counts_by_login (auth/device.py:249)
- get_device_by_token (auth/device.py:210)
- get_session (auth/login.py:343)
- list_devices (auth/device.py:270)
- my_security_revoke (main.py:5372)
- revoke_device (auth/device.py:279)
- touch_device (auth/device.py:227)

## urllib (21개 함수)

- _closing_back_url (main.py:30439)
- _closing_branch_compare_html (main.py:31575)
- _sc_adjust_cell (main.py:5836)
- api_popose_po_export (main.py:9845)
- closing_cash_book_xlsx (main.py:33205)
- closing_changes_page (main.py:32103)
- closing_guide_file (main.py:33978)
- closing_image_delete (main.py:34400)
- closing_page (main.py:31644)
- master_daily_stocktake_export (main.py:9709)
- master_qr_generate_bulk (main.py:38736)
- master_survey_responses_export (main.py:17278)
- master_vendor_eval_export (main.py:14054)
- purchase_order_preview_export (main.py:38135)
- purchase_order_verify_export (main.py:38706)
- purchase_tracking_status_export (main.py:26803)
- safety_stock_compare_export (main.py:39424)
- safety_stock_compare_page (main.py:39081)
- safety_stock_tracking_export (main.py:24207)
- statement_check_export (main.py:42513)
- stock_closing_status_page (main.py:10728)

## vendor_evaluation_answer (8개 함수)

- eval_criteria_delete (main.py:20847)
- eval_criteria_option_delete (main.py:20910)
- master_vendor_eval_export (main.py:14054)
- master_vendor_eval_page (main.py:13804)
- vendor_eval_edit_page (main.py:13497)
- vendor_eval_edit_submit (main.py:13643)
- vendor_eval_history (main.py:13422)
- vendor_eval_submit (main.py:13351)

## vendor_evaluation_v2 (14개 함수)

- _vendor_eval_completed_target_count (main.py:363)
- master_vendor_eval_delete (main.py:14011)
- master_vendor_eval_delete_all (main.py:14029)
- master_vendor_eval_export (main.py:14054)
- master_vendor_eval_page (main.py:13804)
- master_vendor_eval_request_resubmit (main.py:13994)
- master_vendor_eval_summary (main.py:14118)
- vendor_eval_edit_page (main.py:13497)
- vendor_eval_edit_submit (main.py:13643)
- vendor_eval_history (main.py:13422)
- vendor_eval_page (main.py:13115)
- vendor_eval_reeval_next (main.py:13707)
- vendor_eval_reeval_start (main.py:13478)
- vendor_eval_submit (main.py:13351)

## vendor_master (8개 함수)

- _demo_purchase_rows (main.py:482)
- _process_vendor_master_csv_text (main.py:36994)
- _vendor_eval_target_vendor_count (main.py:356)
- init_db (main.py:2397)
- master_page (main.py:21531)
- vendor_master_add (main.py:14329)
- vendor_master_delete (main.py:14353)
- vendor_master_page (main.py:14233)
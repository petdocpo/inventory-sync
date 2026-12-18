# 테이블별 사용 함수


## accounts (19개 함수)

- _create_device_auto_session (main.py:5292)
- _device_branch_choices (main.py:5183)
- _security_page_html (main.py:21970)
- add_branch (auth/login.py:170)
- authenticate (auth/login.py:282)
- auto_login (main.py:5609)
- delete_branch (auth/login.py:241)
- get_branches (auth/login.py:148)
- get_session (auth/login.py:359)
- init_auth_db (auth/login.py:53)
- master_notice_list (main.py:1209)
- master_security_issue_code (main.py:22122)
- master_stocktake_detail_page (main.py:28577)
- master_stocktake_page (main.py:28468)
- master_stocktake_result_page (main.py:28841)
- master_stocktake_result_resubmit (main.py:29026)
- master_stocktake_save (main.py:28793)
- master_view_as (main.py:22145)
- update_branch_account (auth/login.py:197)

## adjustment_log (5개 함수)

- _apply_hq_targets (main.py:73)
- adjust_delete_all_logs (main.py:13532)
- adjust_delete_logs (main.py:13505)
- adjust_get (main.py:13217)
- adjust_post (main.py:13468)

## auto_login_tokens (2개 함수)

- create_auto_login_token (auth/login.py:422)
- get_auto_login_info (auth/login.py:438)

## calendar (3개 함수)

- _cash_book_collect (main.py:33678)
- closing_cash_book_page (main.py:33859)
- closing_cash_book_xlsx (main.py:33981)

## cand (1개 함수)

- _po_get_unregistered_products (main.py:26301)

## cash_daily_movements (2개 함수)

- _closing_cash_carry (main.py:31575)
- _payment_upsert_cash_movement (main.py:30854)

## class (10개 함수)

- _closing_cash_html (main.py:31694)
- _po_verify_render_section (main.py:39507)
- closing_cash_book_page (main.py:33859)
- master_notice_detail (main.py:1432)
- master_notice_list (main.py:1209)
- notice_list_page (main.py:1031)
- purchase_order_product_settings_page (main.py:25181)
- safety_stock_compare_page (main.py:40114)
- safety_stock_page (main.py:40561)
- safety_stock_tracking_page (main.py:24726)

## closing_cash (5개 함수)

- _cash_book_collect (main.py:33678)
- _closing_cash_carry (main.py:31575)
- _closing_cash_load (main.py:31554)
- closing_cash_save (main.py:33547)
- closing_page (main.py:32393)

## closing_cash_lines (5개 함수)

- _cash_book_collect (main.py:33678)
- _closing_cash_carry (main.py:31575)
- _closing_cash_load (main.py:31554)
- closing_cash_save (main.py:33547)
- closing_page (main.py:32393)

## closing_change_records (1개 함수)

- _capture_closing_change_record (main.py:32856)

## closing_guide_files (4개 함수)

- _closing_guide_bar (main.py:31946)
- closing_guide_file (main.py:34973)
- closing_guide_upload (main.py:34837)
- closing_guide_view (main.py:34891)

## closing_issues (1개 함수)

- closing_save (main.py:34080)

## closing_memos (2개 함수)

- _closing_get_memos (main.py:31520)
- _closing_save_memo (main.py:31527)

## closing_row_orders (2개 함수)

- _closing_row_order (main.py:31244)
- closing_row_order_save (main.py:33392)

## closing_saves (8개 함수)

- _cl_notify_targets (main.py:36180)
- _closing_get_save (main.py:31511)
- _closing_verify_current (main.py:35645)
- _security_page_html (main.py:21970)
- closing_changes_page (main.py:32879)
- closing_page (main.py:32393)
- closing_save (main.py:34080)
- cron_closing_changes_capture (main.py:36534)

## collections (2개 함수)

- _capture_safety_stock_snapshot (main.py:24462)
- _closing_verify_day_diff (main.py:35679)

## cron_failure_log (3개 함수)

- _cron_last_failure (main.py:41290)
- cron_failure_log_page (main.py:41118)
- report_cron_failure (main.py:41080)

## daily_stocktake_drafts (2개 함수)

- api_daily_stocktake_draft_get (main.py:9535)
- api_daily_stocktake_draft_post (main.py:9575)

## daily_stocktake_lines (6개 함수)

- _dst_missing_items (main.py:9257)
- _dst_write_counts (main.py:9177)
- daily_stocktake_delete (main.py:9655)
- daily_stocktake_page (main.py:7398)
- init_db (main.py:2464)
- master_daily_stocktake_export (main.py:9984)

## daily_stocktake_saves (10개 함수)

- _dst_get_or_create_save (main.py:9152)
- _dst_write_counts (main.py:9177)
- api_daily_stocktake_status (main.py:9483)
- daily_stocktake_close (main.py:9357)
- daily_stocktake_delete (main.py:9655)
- daily_stocktake_page (main.py:7398)
- daily_stocktake_reopen (main.py:9434)
- init_db (main.py:2464)
- master_daily_stocktake_export (main.py:9984)
- master_daily_stocktake_page (main.py:9803)

## data (17개 함수)

- _closing_branch_compare_html (main.py:32324)
- _closing_receipt_form_html (main.py:33162)
- _closing_verify_compare_html (main.py:32245)
- closing_changes_page (main.py:32879)
- closing_page (main.py:32393)
- closing_payments_page (main.py:35442)
- closing_verify_page (main.py:35754)
- closing_verify_preview (main.py:35809)
- daily_stocktake_page (main.py:7398)
- daily_stocktake_test (main.py:8931)
- master_daily_stocktake_page (main.py:9803)
- purchase_order_preview_page (main.py:24917)
- purchase_order_settings_guide (main.py:25964)
- stock_closing_page (main.py:6102)
- stock_closing_status_page (main.py:11003)
- stock_closing_verify (main.py:6613)
- stock_closing_verify_sample (main.py:6834)

## datetime (94개 함수)

- _auto_safety_daily_stats (main.py:23988)
- _backfill_safety_stock_snapshots (main.py:24601)
- _capture_closing_change_record (main.py:32856)
- _capture_stock_reflect_record (main.py:36495)
- _capture_stock_snapshot_on_input (main.py:30559)
- _cash_book_collect (main.py:33678)
- _cleanup_orphan_inventory (main.py:27745)
- _cleanup_sales_retention (main.py:29520)
- _closing_cash_carry (main.py:31575)
- _closing_cash_html (main.py:31694)
- _compute_purchase_tracking_snapshot (main.py:36847)
- _compute_safety_recommendations (main.py:39857)
- _db_admin_collect_overview (main.py:22699)
- _demo_purchase_rows (main.py:537)
- _dst_validate_common (main.py:9278)
- _eod_alert_candidates (main.py:19430)
- _fallback_sweep_stale (main.py:27960)
- _fetch_and_process_purchase_records_csv (main.py:37051)
- _hours_ago (main.py:41301)
- _hq_today (main.py:68)
- _kst_now (main.py:39047)
- _kst_today (main.py:13735)
- _now (auth/device.py:25)
- _payment_backfill_snapshots (main.py:31067)
- _payment_cleanup_old_records (main.py:30188)
- _payment_freshness (main.py:30071)
- _payment_parse_kst_ts (main.py:30371)
- _payment_parse_s3_lm (main.py:30382)
- _payment_refresh_start_snapshot (main.py:30908)
- _receipt_ocr_backfill (main.py:34530)
- _safety_compare_load (main.py:39963)
- _safety_stock_dormant_sweep (main.py:23930)
- _sales_rolling_dates (main.py:29550)
- _sc_day_flows (main.py:5912)
- _sc_match_flows (main.py:5979)
- _scan_confirm_core (main.py:12711)
- _scan_get_core (main.py:12407)
- _scan_speed_hit (main.py:12900)
- _security_page_html (main.py:21970)
- _select_stocktake_items (main.py:28326)

## device_auth_pending (4개 함수)

- consume_pending_login (auth/device.py:320)
- create_pending_login (auth/device.py:292)
- get_pending_login (auth/device.py:308)
- increment_pending_attempt (auth/device.py:327)

## device_registration_codes (2개 함수)

- create_registration_code (auth/device.py:133)
- verify_registration_code (auth/device.py:152)

## email (3개 함수)

- _payment_freshness (main.py:30071)
- _payment_parse_s3_lm (main.py:30382)
- send_email (main.py:41024)

## eod_alert_exclusion (4개 함수)

- _eod_alert_candidates (main.py:19430)
- purchase_order_eod_exception_list (main.py:27099)
- purchase_order_eod_exception_save (main.py:27113)
- purchase_order_product_settings_page (main.py:25181)

## eod_alert_log (2개 함수)

- _eod_alert_candidates (main.py:19430)
- cron_send_eod_alert (main.py:19752)

## eval_criteria (11개 함수)

- eval_criteria_add (main.py:21435)
- eval_criteria_delete (main.py:21480)
- eval_criteria_option_add (main.py:21517)
- eval_criteria_page (main.py:21275)
- eval_criteria_toggle (main.py:21503)
- eval_criteria_update_info (main.py:21459)
- master_vendor_eval_export (main.py:14681)
- master_vendor_eval_page (main.py:14431)
- vendor_eval_edit_page (main.py:14124)
- vendor_eval_history (main.py:14049)
- vendor_eval_page (main.py:13742)

## eval_criteria_option (8개 함수)

- eval_criteria_option_add (main.py:21517)
- eval_criteria_option_delete (main.py:21543)
- eval_criteria_option_edit (main.py:21569)
- eval_criteria_page (main.py:21275)
- vendor_eval_edit_page (main.py:14124)
- vendor_eval_edit_submit (main.py:14270)
- vendor_eval_page (main.py:13742)
- vendor_eval_submit (main.py:13978)

## fallback_payloads (8개 함수)

- _fallback_discard (main.py:27945)
- _fallback_peek (main.py:27928)
- _fallback_put (main.py:27894)
- _fallback_sweep_stale (main.py:27960)
- _fallback_take (main.py:27909)
- _payment_live_local_health (main.py:30136)
- cron_fallback_status (main.py:37580)
- master_cron_manage_page (main.py:41310)

## fastapi (39개 함수)

- _dst_draft_scope (main.py:9515)
- _dst_parse_counts (main.py:9097)
- _dst_parse_locs (main.py:9125)
- _dst_validate_common (main.py:9278)
- _generate_app_icon (main.py:21718)
- api_daily_stocktake_draft_get (main.py:9535)
- api_daily_stocktake_draft_post (main.py:9575)
- api_daily_stocktake_status (main.py:9483)
- api_page_desc (main.py:9695)
- api_presence_heartbeat (main.py:9731)
- api_presence_list (main.py:9776)
- closing_guide_file (main.py:34973)
- closing_guide_official (main.py:34959)
- closing_image (main.py:34804)
- closing_notify_toggle (main.py:36382)
- closing_notify_toggle_branch (main.py:36407)
- closing_notify_toggle_branch_all (main.py:36429)
- closing_reminder_test (main.py:36464)
- daily_stocktake_close (main.py:9357)
- daily_stocktake_delete (main.py:9655)
- daily_stocktake_reopen (main.py:9434)
- daily_stocktake_save (main.py:9308)
- inquiry_photo (main.py:35304)
- pwa_manifest (main.py:21640)
- pwa_service_worker (main.py:21657)
- qr_download (main.py:11837)
- scan_probe (main.py:13132)
- stock_closing_notify_desc (main.py:10478)
- stock_closing_notify_toggle (main.py:10442)
- stock_closing_notify_toggle_branch (main.py:10509)
- stock_closing_notify_toggle_branch_all (main.py:10571)
- stock_closing_reminder_test (main.py:10901)
- stock_closing_request (main.py:10608)
- stock_closing_request_test (main.py:10863)
- stock_closing_save (main.py:7064)
- ui_fonts (main.py:21888)
- ui_mock_preview (main.py:21748)
- ui_preview (main.py:21790)
- ui_v2_css (main.py:21781)

## hq_bonus_log (2개 함수)

- _apply_hq_targets (main.py:73)
- init_db (main.py:2464)

## html (54개 함수)

- _cash_book_rows_html (main.py:33814)
- _cl_notify_panel (main.py:36314)
- _closing_box (main.py:32377)
- _closing_branch_compare_html (main.py:32324)
- _closing_cash_html (main.py:31694)
- _closing_compare_table_html (main.py:32129)
- _closing_guide_bar (main.py:31946)
- _closing_receipt_form_html (main.py:33162)
- _closing_stat_chip (main.py:31140)
- _closing_status_card (main.py:31130)
- _closing_verify_compare_html (main.py:32245)
- _closing_verify_example_html (main.py:35732)
- _device_profile_form_fields (main.py:5251)
- _device_verify_html (main.py:5454)
- _my_security_page (main.py:5516)
- _po_verify_export_form_html (main.py:39579)
- _po_verify_page_html (main.py:39541)
- _po_verify_render_section (main.py:39507)
- _purchase_record_status_badge (main.py:701)
- _security_page_html (main.py:21970)
- adjust_get (main.py:13217)
- closing_cash_book_page (main.py:33859)
- closing_changes_page (main.py:32879)
- closing_guide_view (main.py:34891)
- closing_page (main.py:32393)
- closing_payments_page (main.py:35442)
- closing_receipt_view (main.py:35339)
- closing_verify_page (main.py:35754)
- closing_verify_preview (main.py:35809)
- dashboard (main.py:11129)
- inquiry_page (main.py:35016)
- inventory_page (main.py:11439)
- master_cron_manage_page (main.py:41310)
- master_data_page (main.py:23281)
- master_inquiries_page (main.py:35193)
- master_login_history_page (main.py:18181)
- master_stocktake_result_page (main.py:28841)
- master_survey_responses_page (main.py:17379)
- master_vendor_eval_page (main.py:14431)
- master_webhook_send_log_page (main.py:18073)

## id (3개 함수)

- _stmt_detail_html (main.py:42495)
- master_db_admin_page (main.py:23043)
- purchase_tracking_status_page (main.py:27139)

## if (7개 함수)

- _capture_stock_reflect_record (main.py:36495)
- _ensure_closing_change_records (main.py:32847)
- cron_cleanup_old_data (main.py:820)
- ensure_rollup_tables (rollup_actuals.py:18)
- init_auth_db (auth/login.py:53)
- init_db (main.py:2464)
- init_device_auth_db (auth/device.py:54)

## in (3개 함수)

- _db_admin_build_metric_jobs (main.py:22621)
- _db_admin_collect_overview (main.py:22699)
- cron_cleanup_old_data (main.py:820)

## information_schema (1개 함수)

- _db_admin_collect_overview (main.py:22699)

## input (2개 함수)

- _closing_cash_html (main.py:31694)
- purchase_order_product_settings_page (main.py:25181)

## inquiries (5개 함수)

- inquiry_page (main.py:35016)
- inquiry_photo (main.py:35304)
- inquiry_submit (main.py:35099)
- master_inquiries_page (main.py:35193)
- master_inquiries_read (main.py:35278)

## inquiry_photos (3개 함수)

- inquiry_photo (main.py:35304)
- inquiry_submit (main.py:35099)
- master_inquiries_page (main.py:35193)

## inventory (22개 함수)

- _adjust_quantity_with_conn (main.py:12182)
- _capture_stock_snapshot_on_input (main.py:30559)
- _cleanup_orphan_inventory (main.py:27745)
- _daily_stocktake_items (main.py:7317)
- _dst_base_version (main.py:7295)
- _fetch_and_process_s3_csv (main.py:27975)
- _process_raw_upload (main.py:38330)
- _process_raw_upload_master (main.py:38151)
- _safety_stock_dormant_sweep (main.py:23930)
- _stock_closing_live_items (main.py:5773)
- _take_stock_snapshot (main.py:30603)
- api_qty (main.py:13547)
- cron_check_qr_raw_mismatch (main.py:19270)
- dashboard (main.py:11129)
- inventory_delete_selected (main.py:11605)
- inventory_page (main.py:11439)
- master_data_add (main.py:23452)
- master_data_upload (main.py:23500)
- master_stocktake_detail_page (main.py:28577)
- master_test_qr_raw_mismatch (main.py:19936)
- qr_init_upload (main.py:38846)
- qr_init_upload_ajax (main.py:38778)

## inventory_orphan_cleanup_log (2개 함수)

- _cleanup_orphan_inventory (main.py:27745)
- _log_row (main.py:27829)

## io (5개 함수)

- master_stocktake_result_export (main.py:29085)
- master_survey_target_list_upload (main.py:17695)
- purchase_order_product_master_upload (main.py:26934)
- safety_stock_compare_export (main.py:40457)
- safety_stock_upload (main.py:40922)

## items (22개 함수)

- _adjust_quantity_with_conn (main.py:12182)
- _demo_purchase_rows (main.py:537)
- _do_scan_and_log (main.py:12851)
- _fetch_and_process_s3_csv (main.py:27975)
- _process_raw_upload (main.py:38330)
- _process_raw_upload_master (main.py:38151)
- _scan_get_core (main.py:12407)
- adjust_get (main.py:13217)
- adjust_post (main.py:13468)
- generate_qr_image (main.py:11883)
- is_item_consumable (main.py:181)
- master_data_add (main.py:23452)
- master_data_delete_all (main.py:23587)
- master_data_delete_selected (main.py:23566)
- master_data_page (main.py:23281)
- master_data_upload (main.py:23500)
- master_page (main.py:22188)
- master_qr_generate_bulk (main.py:39769)
- qr_download (main.py:11837)
- qr_page (main.py:11906)
- scan_dup (main.py:12514)
- scan_post (main.py:13171)

## l (1개 함수)

- _sync_item_names_by_code (main.py:27694)

## login_history (2개 함수)

- create_session (auth/login.py:342)
- master_login_history_page (main.py:18181)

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

- _build_po_verify_excel (main.py:39597)
- _build_purchase_order_excel (main.py:39077)
- _parse_sales_xlsx (main.py:29705)
- master_daily_stocktake_export (main.py:9984)
- master_stocktake_result_export (main.py:29085)
- master_survey_responses_export (main.py:17905)
- master_vendor_eval_export (main.py:14681)
- purchase_tracking_status_export (main.py:27472)
- safety_stock_compare_export (main.py:40457)
- statement_check_export (main.py:43560)

## order_cycle_vendor_rule (4개 함수)

- _compute_purchase_order_candidates (main.py:24031)
- purchase_order_product_settings_page (main.py:25181)
- purchase_order_vendor_rule_delete (main.py:26918)
- purchase_order_vendor_rule_save (main.py:26869)

## order_policy (1개 함수)

- _parse_order_cycle (main.py:26462)

## page_presence (2개 함수)

- api_presence_heartbeat (main.py:9731)
- api_presence_list (main.py:9776)

## payment_day_snapshots (9개 함수)

- _closing_load_all (main.py:31173)
- _payment_available_branch_names (main.py:31060)
- _payment_available_dates (main.py:31053)
- _payment_insert_snapshot (main.py:30868)
- _payment_refresh_start_snapshot (main.py:30908)
- _payment_rows_for_date (main.py:31014)
- _payment_snapshot_row (main.py:30885)
- _security_page_html (main.py:21970)
- cron_backfill_payment_snapshots (main.py:917)

## payment_records (23개 함수)

- _cash_book_collect (main.py:33678)
- _cl_notify_panel (main.py:36314)
- _cl_notify_targets (main.py:36180)
- _closing_cash_carry (main.py:31575)
- _closing_guess_guardians (main.py:31458)
- _closing_load_all (main.py:31173)
- _closing_mslot_groups (main.py:32223)
- _closing_payment_fingerprint (main.py:31281)
- _closing_resolve_branch (main.py:31153)
- _closing_verify_current (main.py:35645)
- _payment_available_branch_names (main.py:31060)
- _payment_available_dates (main.py:31053)
- _payment_backfill_snapshots (main.py:31067)
- _payment_capture_start_snapshot (main.py:30960)
- _payment_cleanup_old_records (main.py:30188)
- _payment_create_final_snapshots (main.py:30975)
- _payment_live_rows (main.py:30826)
- _payment_rows_for_date (main.py:31014)
- _save_payment_rows (main.py:29986)
- closing_changes_page (main.py:32879)
- closing_page (main.py:32393)
- cron_backfill_payment_snapshots (main.py:917)
- master_cron_manage_page (main.py:41310)

## payment_slot_state (1개 함수)

- _save_payment_rows (main.py:29986)

## payment_sync_log (9개 함수)

- _payment_cleanup_old_records (main.py:30188)
- _payment_live_local_health (main.py:30136)
- _payment_log_insert (main.py:30116)
- _payment_prev_success (main.py:30052)
- closing_page (main.py:32393)
- closing_verify_page (main.py:35754)
- cron_check_external_data_freshness (main.py:37524)
- cron_fallback_status (main.py:37580)
- master_cron_manage_page (main.py:41310)

## permission_template (2개 함수)

- get_permission_templates (auth/login.py:479)
- save_permission_template (auth/login.py:500)

## permission_template_item (2개 함수)

- get_template_items (auth/login.py:489)
- save_permission_template (auth/login.py:500)

## pg_stat_user_tables (1개 함수)

- _db_admin_collect_overview (main.py:22699)

## pil (4개 함수)

- _compress_image_for_teams_upload (main.py:20984)
- _generate_app_icon (main.py:21718)
- closing_upload (main.py:34721)
- generate_qr_bytes (main.py:11744)

## product_lead_time (1개 함수)

- _process_lead_time_upload (main.py:36954)

## product_master (31개 함수)

- _cleanup_orphan_inventory (main.py:27745)
- _compute_purchase_order_candidates (main.py:24031)
- _compute_purchase_tracking_snapshot (main.py:36847)
- _compute_safety_recommendations (main.py:39857)
- _daily_stocktake_pm_map (main.py:7242)
- _demo_purchase_rows (main.py:537)
- _eod_alert_candidates (main.py:19430)
- _fetch_and_process_purchase_records_csv (main.py:37051)
- _item_cost_map (rollup_actuals.py:109)
- _po_get_unregistered_products (main.py:26301)
- _po_load_product_info (main.py:39058)
- _po_resolve_item_code (main.py:27034)
- _po_verify_build_context (main.py:39390)
- _process_product_master_csv_text (main.py:37771)
- _process_purchase_records_upload (main.py:36748)
- _set_manual_safety_override (main.py:26478)
- _set_min_safety_qty (main.py:26435)
- _set_order_cycle (main.py:26501)
- _stmt_products (main.py:42221)
- init_db (main.py:2464)
- is_item_consumable (main.py:181)
- purchase_order_product_master_bulk_apply (main.py:26760)
- purchase_order_product_master_bulk_save (main.py:26664)
- purchase_order_product_master_hide (main.py:26822)
- purchase_order_product_master_register_new (main.py:26368)
- purchase_order_product_master_save (main.py:26562)
- purchase_order_product_master_unhide_item (main.py:26845)
- purchase_order_product_master_upload (main.py:26934)
- purchase_order_product_settings_page (main.py:25181)
- purchase_order_settings_guide (main.py:25964)
- purchase_tracking_page (main.py:23599)

## psycopg2 (1개 함수)

- _capture_safety_stock_snapshot (main.py:24462)

## pull_requests (4개 함수)

- _create_pull_request (main.py:37304)
- cron_pull_request_complete (main.py:37388)
- cron_pull_request_pending (main.py:37357)
- master_pull_request_status (main.py:41698)

## purchase_approvals (2개 함수)

- cron_upload_purchase_approvals (main.py:37415)
- master_purchase_approvals_data (main.py:41723)

## purchase_order_monthly_exception (5개 함수)

- _compute_purchase_order_candidates (main.py:24031)
- purchase_order_monthly_exception_list (main.py:27045)
- purchase_order_monthly_exception_save (main.py:27065)
- purchase_order_product_settings_page (main.py:25181)
- purchase_order_settings_guide (main.py:25964)

## purchase_records (19개 함수)

- _compute_purchase_order_candidates (main.py:24031)
- _compute_purchase_tracking_snapshot (main.py:36847)
- _daily_stocktake_pm_map (main.py:7242)
- _eod_alert_candidates (main.py:19430)
- _fetch_and_process_purchase_records_csv (main.py:37051)
- _po_get_unregistered_products (main.py:26301)
- _process_purchase_records_upload (main.py:36748)
- _safety_stock_dormant_sweep (main.py:23930)
- _stmt_fetch_orders (main.py:42310)
- cron_check_external_data_freshness (main.py:37524)
- cron_fallback_status (main.py:37580)
- fetch_new_purchase_records_since (main.py:676)
- fetch_purchase_records (main.py:621)
- init_db (main.py:2464)
- master_cron_manage_page (main.py:41310)
- purchase_tracking_page (main.py:23599)
- purchase_tracking_status_export (main.py:27472)
- purchase_tracking_status_page (main.py:27139)
- recompute_month (rollup_actuals.py:134)

## purchase_tracking_snapshot (4개 함수)

- _compute_purchase_tracking_snapshot (main.py:36847)
- purchase_tracking_history_page (main.py:27585)
- purchase_tracking_status_export (main.py:27472)
- purchase_tracking_status_page (main.py:27139)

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

- _stmt_parse_pdf (main.py:42143)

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

- qr_init_upload (main.py:38846)
- qr_init_upload_ajax (main.py:38778)

## raw_inventory (25개 함수)

- _capture_stock_snapshot_on_input (main.py:30559)
- _cleanup_orphan_inventory (main.py:27745)
- _eod_alert_candidates (main.py:19430)
- _fetch_and_process_s3_csv (main.py:27975)
- _po_get_unregistered_products (main.py:26301)
- _process_raw_upload (main.py:38330)
- _process_raw_upload_master (main.py:38151)
- _raw_inventory_map_asof (main.py:24559)
- _select_stocktake_items (main.py:28326)
- _sync_item_names_by_code (main.py:27694)
- _take_stock_snapshot (main.py:30603)
- cron_check_external_data_freshness (main.py:37524)
- cron_fallback_status (main.py:37580)
- dashboard (main.py:11129)
- fetch_raw_inventory (main.py:5747)
- master_cron_manage_page (main.py:41310)
- master_data_add (main.py:23452)
- master_data_upload (main.py:23500)
- master_page (main.py:22188)
- master_stocktake_detail_page (main.py:28577)
- purchase_tracking_status_export (main.py:27472)
- purchase_tracking_status_page (main.py:27139)
- raw_branch_page (main.py:38530)
- raw_upload_clear (main.py:38506)
- raw_upload_page (main.py:25054)

## raw_inventory_history (3개 함수)

- _fetch_and_process_s3_csv (main.py:27975)
- _raw_inventory_map_asof (main.py:24559)
- stock_closing_verify (main.py:6613)

## raw_inventory_sync_state (5개 함수)

- _fetch_and_process_s3_csv (main.py:27975)
- cron_check_external_data_freshness (main.py:37524)
- cron_fallback_status (main.py:37580)
- dashboard (main.py:11129)
- master_cron_manage_page (main.py:41310)

## receipt_entries (4개 함수)

- _closing_load_all (main.py:31173)
- _closing_save_receipt_groups (main.py:31998)
- closing_receipt_page (main.py:33205)
- closing_receipt_save (main.py:33253)

## receipt_entry_lines (4개 함수)

- _closing_load_all (main.py:31173)
- _closing_save_receipt_groups (main.py:31998)
- closing_receipt_page (main.py:33205)
- closing_receipt_save (main.py:33253)

## receipt_images (8개 함수)

- _receipt_ocr_backfill (main.py:34530)
- closing_image (main.py:34804)
- closing_image_delete (main.py:35395)
- closing_page (main.py:32393)
- closing_receipt_view (main.py:35339)
- closing_upload (main.py:34721)
- init_db (main.py:2464)
- receipt_ocr_image (main.py:34633)

## receipt_ocr_corrections (1개 함수)

- _closing_save_receipt_groups (main.py:31998)

## receipt_ocr_jobs (7개 함수)

- _receipt_ocr_backfill (main.py:34530)
- _receipt_ocr_enqueue (main.py:34519)
- closing_page (main.py:32393)
- closing_upload (main.py:34721)
- receipt_ocr_claim (main.py:34579)
- receipt_ocr_image (main.py:34633)
- receipt_ocr_result (main.py:34658)

## receipt_ocr_parser (1개 함수)

- _receipt_ocr_clean_payload (main.py:34549)

## receipt_ocr_results (2개 함수)

- _closing_receipt_ocr_prefill (main.py:32076)
- receipt_ocr_result (main.py:34658)

## rollup_actuals (3개 함수)

- _rollup_dirty_quietly (main.py:36634)
- _save_sales_rows (main.py:29377)
- cron_rollup_monthly_actuals (main.py:36695)

## rollup_dirty_month (2개 함수)

- mark_rollup_dirty (rollup_actuals.py:79)
- rollup_months (rollup_actuals.py:215)

## safety_stock (12개 함수)

- _compute_purchase_order_candidates (main.py:24031)
- _compute_safety_recommendations (main.py:39857)
- _eod_alert_candidates (main.py:19430)
- _po_get_unregistered_products (main.py:26301)
- _po_verify_build_context (main.py:39390)
- _safety_stock_dormant_sweep (main.py:23930)
- safety_stock_compare_apply (main.py:40310)
- safety_stock_delete (main.py:40985)
- safety_stock_delete_all (main.py:41006)
- safety_stock_page (main.py:40561)
- safety_stock_save (main.py:40885)
- safety_stock_upload (main.py:40922)

## safety_stock_change_log (1개 함수)

- safety_stock_compare_apply (main.py:40310)

## safety_stock_daily_snapshot (5개 함수)

- _capture_safety_stock_snapshot (main.py:24462)
- _safety_tracking_fetch (main.py:24632)
- _safety_tracking_summary (main.py:24707)
- init_db (main.py:2464)
- safety_stock_tracking_page (main.py:24726)

## safety_stock_dormant (1개 함수)

- _safety_stock_dormant_sweep (main.py:23930)

## sales_excluded_summary (4개 함수)

- _cleanup_sales_retention (main.py:29520)
- _known_excluded_names (main.py:29344)
- _save_sales_excluded (main.py:29354)
- _sync_sales_records (main.py:29448)

## sales_item_alias (2개 함수)

- _sales_alias_map (main.py:29288)
- init_db (main.py:2464)

## sales_records (13개 함수)

- _auto_safety_daily_stats (main.py:23988)
- _cleanup_sales_retention (main.py:29520)
- _compute_safety_recommendations (main.py:39857)
- _eod_alert_candidates (main.py:19430)
- _safety_compare_load (main.py:39963)
- _safety_stock_dormant_sweep (main.py:23930)
- _save_sales_rows (main.py:29377)
- _sc_day_flows (main.py:5912)
- _sync_sales_records (main.py:29448)
- cron_check_external_data_freshness (main.py:37524)
- cron_fallback_status (main.py:37580)
- master_cron_manage_page (main.py:41310)
- recompute_month (rollup_actuals.py:134)

## scan_log (14개 함수)

- _do_scan_and_log (main.py:12851)
- _sc_day_flows (main.py:5912)
- _scan_confirm_core (main.py:12711)
- _scan_get_core (main.py:12407)
- _scan_speed_hit (main.py:12900)
- _stock_closing_live_items (main.py:5773)
- _today_scan_out_map (main.py:51)
- dashboard (main.py:11129)
- master_sc_estimate_test (main.py:6900)
- scan_done (main.py:12923)
- scan_log_delete (main.py:21590)
- scan_log_delete_all (main.py:21618)
- scan_log_page (main.py:13569)
- scan_post (main.py:13171)

## scan_pending_confirm (4개 함수)

- _scan_confirm_core (main.py:12711)
- _scan_get_core (main.py:12407)
- init_db (main.py:2464)
- scan_dup (main.py:12514)

## scan_probe_log (1개 함수)

- scan_probe (main.py:13132)

## scan_view_log (2개 함수)

- _scan_log_view (main.py:12286)
- scan_done (main.py:12923)

## sessions (9개 함수)

- _view_as_readonly_guard (main.py:237)
- create_session (auth/login.py:342)
- delete_session (auth/login.py:415)
- get_session (auth/login.py:359)
- init_auth_db (auth/login.py:53)
- master_view_as (main.py:22145)
- master_view_as_exit (main.py:22170)
- my_security_enroll (main.py:5567)
- revoke_device (auth/device.py:279)

## set (34개 함수)

- _apply_hq_targets (main.py:73)
- _capture_safety_stock_snapshot (main.py:24462)
- _compute_purchase_tracking_snapshot (main.py:36847)
- _dst_write_counts (main.py:9177)
- _fetch_and_process_purchase_records_csv (main.py:37051)
- _fetch_and_process_s3_csv (main.py:27975)
- _freshness_should_alert (main.py:37506)
- _payment_upsert_cash_movement (main.py:30854)
- _process_lead_time_upload (main.py:36954)
- _process_product_master_csv_text (main.py:37771)
- _process_purchase_records_upload (main.py:36748)
- _process_raw_upload (main.py:38330)
- _process_raw_upload_master (main.py:38151)
- _process_vendor_master_csv_text (main.py:38017)
- _sales_rolling_set_status (main.py:29561)
- api_daily_stocktake_draft_post (main.py:9575)
- api_presence_heartbeat (main.py:9731)
- closing_cash_save (main.py:33547)
- cron_upload_purchase_approvals (main.py:37415)
- mark_rollup_dirty (rollup_actuals.py:79)
- master_data_add (main.py:23452)
- master_data_upload (main.py:23500)
- master_survey_target_list_upload (main.py:17695)
- notice_popup_dismiss (main.py:1180)
- purchase_order_product_master_save (main.py:26562)
- purchase_order_product_master_upload (main.py:26934)
- qr_init_upload (main.py:38846)
- qr_init_upload_ajax (main.py:38778)
- receipt_ocr_result (main.py:34658)
- safety_stock_compare_apply (main.py:40310)
- safety_stock_save (main.py:40885)
- safety_stock_upload (main.py:40922)
- statement_check_alias_save (main.py:43711)
- upsert_suffix (db.py:81)

## sqlite_master (1개 함수)

- init_db (main.py:2464)

## starlette (1개 함수)

- _ui_v2_html_inject (main.py:338)

## statement_item_map (8개 함수)

- _stmt_alias_rows (main.py:42248)
- _stmt_import_file (main.py:43321)
- statement_check_alias_delete (main.py:43741)
- statement_check_alias_save (main.py:43711)
- statement_check_alias_update (main.py:43277)
- statement_check_aliases_page (main.py:43134)
- statement_check_export (main.py:43560)
- statement_check_save (main.py:43612)

## statement_rows (7개 함수)

- _stmt_compare (main.py:42367)
- _stmt_import_file (main.py:43321)
- statement_check_delete (main.py:43759)
- statement_check_export (main.py:43560)
- statement_check_month_page (main.py:42969)
- statement_check_page (main.py:42948)
- statement_check_save (main.py:43612)

## statement_uploads (8개 함수)

- _stmt_compare (main.py:42367)
- _stmt_detail_html (main.py:42495)
- _stmt_import_file (main.py:43321)
- statement_check_delete (main.py:43759)
- statement_check_export (main.py:43560)
- statement_check_month_page (main.py:42969)
- statement_check_page (main.py:42948)
- statement_check_save (main.py:43612)

## stock_closing_lines (6개 함수)

- _capture_stock_reflect_record (main.py:36495)
- init_db (main.py:2464)
- master_sc_estimate_test (main.py:6900)
- stock_closing_page (main.py:6102)
- stock_closing_save (main.py:7064)
- stock_closing_verify (main.py:6613)

## stock_closing_saves (11개 함수)

- _sc_mismatch_branches (main.py:10720)
- _sc_missing_branches (main.py:10680)
- _take_stock_snapshot (main.py:30603)
- cron_closing_changes_capture (main.py:36534)
- init_db (main.py:2464)
- master_sc_estimate_test (main.py:6900)
- stock_closing_page (main.py:6102)
- stock_closing_request (main.py:10608)
- stock_closing_save (main.py:7064)
- stock_closing_status_page (main.py:11003)
- stock_closing_verify (main.py:6613)

## stock_daily_snapshot (4개 함수)

- _capture_stock_snapshot_on_input (main.py:30559)
- _stock_closing_live_items (main.py:5773)
- _take_stock_snapshot (main.py:30603)
- stock_closing_save (main.py:7064)

## stock_reflect_records (1개 함수)

- _capture_stock_reflect_record (main.py:36495)

## stocktake_excluded_items (1개 함수)

- _select_stocktake_items (main.py:28326)

## stocktake_record (8개 함수)

- master_stocktake_detail_page (main.py:28577)
- master_stocktake_page (main.py:28468)
- master_stocktake_result_delete (main.py:29064)
- master_stocktake_result_export (main.py:29085)
- master_stocktake_result_page (main.py:28841)
- master_stocktake_result_resubmit (main.py:29026)
- master_stocktake_result_update (main.py:28998)
- master_stocktake_save (main.py:28793)

## stocktake_selection (4개 함수)

- _select_stocktake_items (main.py:28326)
- master_stocktake_detail_page (main.py:28577)
- master_stocktake_page (main.py:28468)
- master_stocktake_result_page (main.py:28841)

## style (15개 함수)

- _my_security_page (main.py:5516)
- _security_page_html (main.py:21970)
- _stmt_detail_html (main.py:42495)
- _stmt_list_html (main.py:42834)
- daily_stocktake_guide (main.py:8849)
- daily_stocktake_page (main.py:7398)
- master_cron_manage_page (main.py:41310)
- master_custom_channel_page (main.py:18699)
- master_qna_list (main.py:2036)
- master_stocktake_result_page (main.py:28841)
- purchase_order_new_product_guide (main.py:25854)
- purchase_order_product_settings_page (main.py:25181)
- qna_list_page (main.py:1667)
- statement_check_aliases_page (main.py:43134)
- statement_check_month_page (main.py:42969)

## survey (17개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19191)
- master_survey_answer_key_link (main.py:16328)
- master_survey_create (main.py:16455)
- master_survey_delete (main.py:16537)
- master_survey_duplicate (main.py:16548)
- master_survey_list_page (main.py:16017)
- master_survey_qr (main.py:16351)
- master_survey_questions_page (main.py:16629)
- master_survey_responses_export (main.py:17905)
- master_survey_responses_page (main.py:17379)
- master_survey_toggle (main.py:16492)
- master_survey_update_info (main.py:16505)
- survey_answer_key_page (main.py:16379)
- survey_edit_page (main.py:15741)
- survey_list_page (main.py:14997)
- survey_submit (main.py:15557)
- survey_write_page (main.py:15110)

## survey_answer (7개 함수)

- master_survey_question_delete (main.py:17357)
- master_survey_questions_page (main.py:16629)
- master_survey_responses_export (main.py:17905)
- master_survey_responses_page (main.py:17379)
- survey_edit_page (main.py:15741)
- survey_edit_submit (main.py:15959)
- survey_submit (main.py:15557)

## survey_question (14개 함수)

- master_survey_duplicate (main.py:16548)
- master_survey_list_page (main.py:16017)
- master_survey_question_delete (main.py:17357)
- master_survey_question_reorder (main.py:17252)
- master_survey_question_save (main.py:17176)
- master_survey_question_toggle (main.py:17343)
- master_survey_questions_page (main.py:16629)
- master_survey_responses_export (main.py:17905)
- master_survey_responses_page (main.py:17379)
- survey_answer_key_page (main.py:16379)
- survey_edit_page (main.py:15741)
- survey_edit_submit (main.py:15959)
- survey_submit (main.py:15557)
- survey_write_page (main.py:15110)

## survey_question_option (9개 함수)

- master_survey_duplicate (main.py:16548)
- master_survey_question_save (main.py:17176)
- master_survey_questions_page (main.py:16629)
- master_survey_responses_export (main.py:17905)
- master_survey_responses_page (main.py:17379)
- survey_answer_key_page (main.py:16379)
- survey_edit_page (main.py:15741)
- survey_submit (main.py:15557)
- survey_write_page (main.py:15110)

## survey_response (10개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19191)
- master_survey_list_page (main.py:16017)
- master_survey_responses_delete (main.py:17886)
- master_survey_responses_export (main.py:17905)
- master_survey_responses_page (main.py:17379)
- master_survey_responses_request_resubmit (main.py:17675)
- survey_edit_page (main.py:15741)
- survey_edit_submit (main.py:15959)
- survey_list_page (main.py:14997)
- survey_submit (main.py:15557)

## survey_score_legend (4개 함수)

- master_survey_create (main.py:16455)
- master_survey_duplicate (main.py:16548)
- survey_edit_page (main.py:15741)
- survey_write_page (main.py:15110)

## survey_section (8개 함수)

- master_survey_duplicate (main.py:16548)
- master_survey_question_reorder (main.py:17252)
- master_survey_questions_page (main.py:16629)
- master_survey_section_delete (main.py:17330)
- master_survey_section_save (main.py:17298)
- survey_answer_key_page (main.py:16379)
- survey_edit_page (main.py:15741)
- survey_write_page (main.py:15110)

## survey_target_list (5개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19191)
- master_survey_responses_export (main.py:17905)
- master_survey_responses_page (main.py:17379)
- master_survey_target_list_clear (main.py:17875)
- master_survey_target_list_upload (main.py:17695)

## system_settings (48개 함수)

- _apply_hq_targets (main.py:73)
- _cl_branch_on_set (main.py:36163)
- _cl_setting_on (main.py:36142)
- _cl_setting_set (main.py:36149)
- _compute_purchase_order_candidates (main.py:24031)
- _cron_failure_notifications_enabled (main.py:41066)
- _cron_job_enabled (main.py:41206)
- _cron_source_custom (main.py:41234)
- _freshness_should_alert (main.py:37506)
- _ns_teams_enabled (main.py:20182)
- _pagedesc_fetch (main.py:4072)
- _process_product_master_csv_text (main.py:37771)
- _process_vendor_master_csv_text (main.py:38017)
- _sales_rolling_set_status (main.py:29561)
- _sc_branch_on_set (main.py:10366)
- _sc_setting_on (main.py:10277)
- _sc_setting_text (main.py:10294)
- _scan_probe_enabled (main.py:13117)
- _select_stocktake_items (main.py:28326)
- _stocktake_send_announce (main.py:28275)
- api_page_desc (main.py:9695)
- closing_notify_toggle_branch_all (main.py:36429)
- column_defaults_save (main.py:3985)
- cron_check_new_purchase (main.py:19332)
- cron_check_qr_raw_mismatch (main.py:19270)
- cron_closing_reminder (main.py:36581)
- cron_fallback_status (main.py:37580)
- cron_send_eod_alert (main.py:19752)
- cron_send_unsubmitted_reminder (main.py:19118)
- cron_stock_closing_reminder (main.py:10939)
- master_cron_manage_page (main.py:41310)
- master_cron_manage_source_url (main.py:41787)
- master_cron_manage_toggle (main.py:41752)
- master_notification_settings_page (main.py:20111)
- master_teams_webhook_page (main.py:20297)
- master_test_eod_alert (main.py:19560)
- master_toggle_eod_alert (main.py:19637)
- master_toggle_eod_alert_test (main.py:19665)
- master_toggle_purchase_new_teams (main.py:20084)
- master_toggle_qr_raw_mismatch_teams (main.py:20057)

## tbody (1개 함수)

- _stmt_detail_html (main.py:42495)

## td (2개 함수)

- _closing_cash_html (main.py:31694)
- notice_list_page (main.py:1031)

## teams_custom_channel (5개 함수)

- cron_send_scheduled_messages (main.py:19072)
- master_custom_channel_add (main.py:18943)
- master_custom_channel_broadcast (main.py:18979)
- master_custom_channel_delete (main.py:18963)
- master_custom_channel_page (main.py:18699)

## teams_draft_message (4개 함수)

- master_draft_delete (main.py:21259)
- master_draft_list (main.py:21217)
- master_draft_save (main.py:21231)
- master_teams_webhook_page (main.py:20297)

## teams_scheduled_message (11개 함수)

- cron_send_scheduled_messages (main.py:19072)
- master_branch_schedule_add (main.py:21129)
- master_branch_schedule_delete (main.py:21204)
- master_branch_schedule_edit (main.py:21179)
- master_branch_schedule_list (main.py:21154)
- master_branch_schedule_toggle (main.py:21167)
- master_custom_channel_page (main.py:18699)
- master_schedule_add (main.py:19009)
- master_schedule_delete (main.py:19058)
- master_schedule_toggle (main.py:19043)
- master_teams_webhook_page (main.py:20297)

## teams_send_log (3개 함수)

- master_webhook_send_log_page (main.py:18073)
- send_teams_notification (main.py:5675)
- send_teams_notification_to_url (main.py:5630)

## teams_webhook (3개 함수)

- master_teams_webhook_page (main.py:20297)
- master_teams_webhook_save (main.py:20949)
- send_teams_notification (main.py:5675)

## trusted_devices (11개 함수)

- _my_security_page (main.py:5516)
- _retire_same_named_active_devices (main.py:5277)
- active_device_count (auth/device.py:239)
- create_trusted_device (auth/device.py:186)
- device_counts_by_login (auth/device.py:249)
- get_device_by_token (auth/device.py:210)
- get_session (auth/login.py:359)
- list_devices (auth/device.py:270)
- my_security_revoke (main.py:5596)
- revoke_device (auth/device.py:279)
- touch_device (auth/device.py:227)

## urllib (23개 함수)

- _build_scan_url (main.py:11731)
- _closing_back_url (main.py:31120)
- _closing_branch_compare_html (main.py:32324)
- _origin_host (main.py:288)
- _sc_adjust_cell (main.py:6072)
- api_popose_po_export (main.py:10120)
- closing_cash_book_xlsx (main.py:33981)
- closing_changes_page (main.py:32879)
- closing_guide_file (main.py:34973)
- closing_image_delete (main.py:35395)
- closing_page (main.py:32393)
- master_daily_stocktake_export (main.py:9984)
- master_qr_generate_bulk (main.py:39769)
- master_survey_responses_export (main.py:17905)
- master_vendor_eval_export (main.py:14681)
- purchase_order_preview_export (main.py:39166)
- purchase_order_verify_export (main.py:39739)
- purchase_tracking_status_export (main.py:27472)
- safety_stock_compare_export (main.py:40457)
- safety_stock_compare_page (main.py:40114)
- safety_stock_tracking_export (main.py:24876)
- statement_check_export (main.py:43560)
- stock_closing_status_page (main.py:11003)

## vendor_evaluation_answer (8개 함수)

- eval_criteria_delete (main.py:21480)
- eval_criteria_option_delete (main.py:21543)
- master_vendor_eval_export (main.py:14681)
- master_vendor_eval_page (main.py:14431)
- vendor_eval_edit_page (main.py:14124)
- vendor_eval_edit_submit (main.py:14270)
- vendor_eval_history (main.py:14049)
- vendor_eval_submit (main.py:13978)

## vendor_evaluation_v2 (14개 함수)

- _vendor_eval_completed_target_count (main.py:417)
- master_vendor_eval_delete (main.py:14638)
- master_vendor_eval_delete_all (main.py:14656)
- master_vendor_eval_export (main.py:14681)
- master_vendor_eval_page (main.py:14431)
- master_vendor_eval_request_resubmit (main.py:14621)
- master_vendor_eval_summary (main.py:14745)
- vendor_eval_edit_page (main.py:14124)
- vendor_eval_edit_submit (main.py:14270)
- vendor_eval_history (main.py:14049)
- vendor_eval_page (main.py:13742)
- vendor_eval_reeval_next (main.py:14334)
- vendor_eval_reeval_start (main.py:14105)
- vendor_eval_submit (main.py:13978)

## vendor_master (8개 함수)

- _demo_purchase_rows (main.py:537)
- _process_vendor_master_csv_text (main.py:38017)
- _vendor_eval_target_vendor_count (main.py:410)
- init_db (main.py:2464)
- master_page (main.py:22188)
- vendor_master_add (main.py:14956)
- vendor_master_delete (main.py:14980)
- vendor_master_page (main.py:14860)
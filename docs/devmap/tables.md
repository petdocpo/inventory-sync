# 테이블별 사용 함수


## accounts (19개 함수)

- _create_device_auto_session (main.py:5292)
- _device_branch_choices (main.py:5183)
- _security_page_html (main.py:21916)
- add_branch (auth/login.py:170)
- authenticate (auth/login.py:282)
- auto_login (main.py:5609)
- delete_branch (auth/login.py:241)
- get_branches (auth/login.py:148)
- get_session (auth/login.py:359)
- init_auth_db (auth/login.py:53)
- master_notice_list (main.py:1209)
- master_security_issue_code (main.py:22068)
- master_stocktake_detail_page (main.py:28523)
- master_stocktake_page (main.py:28414)
- master_stocktake_result_page (main.py:28787)
- master_stocktake_result_resubmit (main.py:28972)
- master_stocktake_save (main.py:28739)
- master_view_as (main.py:22091)
- update_branch_account (auth/login.py:197)

## adjustment_log (5개 함수)

- _apply_hq_targets (main.py:73)
- adjust_delete_all_logs (main.py:13478)
- adjust_delete_logs (main.py:13451)
- adjust_get (main.py:13163)
- adjust_post (main.py:13414)

## auto_login_tokens (2개 함수)

- create_auto_login_token (auth/login.py:422)
- get_auto_login_info (auth/login.py:438)

## calendar (3개 함수)

- _cash_book_collect (main.py:33624)
- closing_cash_book_page (main.py:33805)
- closing_cash_book_xlsx (main.py:33927)

## cand (1개 함수)

- _po_get_unregistered_products (main.py:26247)

## cash_daily_movements (2개 함수)

- _closing_cash_carry (main.py:31521)
- _payment_upsert_cash_movement (main.py:30800)

## class (10개 함수)

- _closing_cash_html (main.py:31640)
- _po_verify_render_section (main.py:39453)
- closing_cash_book_page (main.py:33805)
- master_notice_detail (main.py:1432)
- master_notice_list (main.py:1209)
- notice_list_page (main.py:1031)
- purchase_order_product_settings_page (main.py:25127)
- safety_stock_compare_page (main.py:40060)
- safety_stock_page (main.py:40507)
- safety_stock_tracking_page (main.py:24672)

## closing_cash (5개 함수)

- _cash_book_collect (main.py:33624)
- _closing_cash_carry (main.py:31521)
- _closing_cash_load (main.py:31500)
- closing_cash_save (main.py:33493)
- closing_page (main.py:32339)

## closing_cash_lines (5개 함수)

- _cash_book_collect (main.py:33624)
- _closing_cash_carry (main.py:31521)
- _closing_cash_load (main.py:31500)
- closing_cash_save (main.py:33493)
- closing_page (main.py:32339)

## closing_change_records (1개 함수)

- _capture_closing_change_record (main.py:32802)

## closing_guide_files (4개 함수)

- _closing_guide_bar (main.py:31892)
- closing_guide_file (main.py:34919)
- closing_guide_upload (main.py:34783)
- closing_guide_view (main.py:34837)

## closing_issues (1개 함수)

- closing_save (main.py:34026)

## closing_memos (2개 함수)

- _closing_get_memos (main.py:31466)
- _closing_save_memo (main.py:31473)

## closing_row_orders (2개 함수)

- _closing_row_order (main.py:31190)
- closing_row_order_save (main.py:33338)

## closing_saves (8개 함수)

- _cl_notify_targets (main.py:36126)
- _closing_get_save (main.py:31457)
- _closing_verify_current (main.py:35591)
- _security_page_html (main.py:21916)
- closing_changes_page (main.py:32825)
- closing_page (main.py:32339)
- closing_save (main.py:34026)
- cron_closing_changes_capture (main.py:36480)

## collections (2개 함수)

- _capture_safety_stock_snapshot (main.py:24408)
- _closing_verify_day_diff (main.py:35625)

## cron_failure_log (3개 함수)

- _cron_last_failure (main.py:41236)
- cron_failure_log_page (main.py:41064)
- report_cron_failure (main.py:41026)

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

- _closing_branch_compare_html (main.py:32270)
- _closing_receipt_form_html (main.py:33108)
- _closing_verify_compare_html (main.py:32191)
- closing_changes_page (main.py:32825)
- closing_page (main.py:32339)
- closing_payments_page (main.py:35388)
- closing_verify_page (main.py:35700)
- closing_verify_preview (main.py:35755)
- daily_stocktake_page (main.py:7398)
- daily_stocktake_test (main.py:8931)
- master_daily_stocktake_page (main.py:9803)
- purchase_order_preview_page (main.py:24863)
- purchase_order_settings_guide (main.py:25910)
- stock_closing_page (main.py:6102)
- stock_closing_status_page (main.py:11003)
- stock_closing_verify (main.py:6613)
- stock_closing_verify_sample (main.py:6834)

## datetime (93개 함수)

- _auto_safety_daily_stats (main.py:23934)
- _backfill_safety_stock_snapshots (main.py:24547)
- _capture_closing_change_record (main.py:32802)
- _capture_stock_reflect_record (main.py:36441)
- _capture_stock_snapshot_on_input (main.py:30505)
- _cash_book_collect (main.py:33624)
- _cleanup_orphan_inventory (main.py:27691)
- _cleanup_sales_retention (main.py:29466)
- _closing_cash_carry (main.py:31521)
- _closing_cash_html (main.py:31640)
- _compute_purchase_tracking_snapshot (main.py:36793)
- _compute_safety_recommendations (main.py:39803)
- _db_admin_collect_overview (main.py:22645)
- _demo_purchase_rows (main.py:537)
- _dst_validate_common (main.py:9278)
- _eod_alert_candidates (main.py:19376)
- _fallback_sweep_stale (main.py:27906)
- _fetch_and_process_purchase_records_csv (main.py:36997)
- _hours_ago (main.py:41247)
- _hq_today (main.py:68)
- _kst_now (main.py:38993)
- _kst_today (main.py:13681)
- _now (auth/device.py:25)
- _payment_backfill_snapshots (main.py:31013)
- _payment_cleanup_old_records (main.py:30134)
- _payment_freshness (main.py:30017)
- _payment_parse_kst_ts (main.py:30317)
- _payment_parse_s3_lm (main.py:30328)
- _payment_refresh_start_snapshot (main.py:30854)
- _receipt_ocr_backfill (main.py:34476)
- _safety_compare_load (main.py:39909)
- _safety_stock_dormant_sweep (main.py:23876)
- _sales_rolling_dates (main.py:29496)
- _sc_day_flows (main.py:5912)
- _sc_match_flows (main.py:5979)
- _scan_confirm_core (main.py:12695)
- _scan_get_core (main.py:12407)
- _security_page_html (main.py:21916)
- _select_stocktake_items (main.py:28272)
- _stock_closing_editable_dates (main.py:5766)

## device_auth_pending (4개 함수)

- consume_pending_login (auth/device.py:320)
- create_pending_login (auth/device.py:292)
- get_pending_login (auth/device.py:308)
- increment_pending_attempt (auth/device.py:327)

## device_registration_codes (2개 함수)

- create_registration_code (auth/device.py:133)
- verify_registration_code (auth/device.py:152)

## email (3개 함수)

- _payment_freshness (main.py:30017)
- _payment_parse_s3_lm (main.py:30328)
- send_email (main.py:40970)

## eod_alert_exclusion (4개 함수)

- _eod_alert_candidates (main.py:19376)
- purchase_order_eod_exception_list (main.py:27045)
- purchase_order_eod_exception_save (main.py:27059)
- purchase_order_product_settings_page (main.py:25127)

## eod_alert_log (2개 함수)

- _eod_alert_candidates (main.py:19376)
- cron_send_eod_alert (main.py:19698)

## eval_criteria (11개 함수)

- eval_criteria_add (main.py:21381)
- eval_criteria_delete (main.py:21426)
- eval_criteria_option_add (main.py:21463)
- eval_criteria_page (main.py:21221)
- eval_criteria_toggle (main.py:21449)
- eval_criteria_update_info (main.py:21405)
- master_vendor_eval_export (main.py:14627)
- master_vendor_eval_page (main.py:14377)
- vendor_eval_edit_page (main.py:14070)
- vendor_eval_history (main.py:13995)
- vendor_eval_page (main.py:13688)

## eval_criteria_option (8개 함수)

- eval_criteria_option_add (main.py:21463)
- eval_criteria_option_delete (main.py:21489)
- eval_criteria_option_edit (main.py:21515)
- eval_criteria_page (main.py:21221)
- vendor_eval_edit_page (main.py:14070)
- vendor_eval_edit_submit (main.py:14216)
- vendor_eval_page (main.py:13688)
- vendor_eval_submit (main.py:13924)

## fallback_payloads (8개 함수)

- _fallback_discard (main.py:27891)
- _fallback_peek (main.py:27874)
- _fallback_put (main.py:27840)
- _fallback_sweep_stale (main.py:27906)
- _fallback_take (main.py:27855)
- _payment_live_local_health (main.py:30082)
- cron_fallback_status (main.py:37526)
- master_cron_manage_page (main.py:41256)

## fastapi (39개 함수)

- _dst_draft_scope (main.py:9515)
- _dst_parse_counts (main.py:9097)
- _dst_parse_locs (main.py:9125)
- _dst_validate_common (main.py:9278)
- _generate_app_icon (main.py:21664)
- api_daily_stocktake_draft_get (main.py:9535)
- api_daily_stocktake_draft_post (main.py:9575)
- api_daily_stocktake_status (main.py:9483)
- api_page_desc (main.py:9695)
- api_presence_heartbeat (main.py:9731)
- api_presence_list (main.py:9776)
- closing_guide_file (main.py:34919)
- closing_guide_official (main.py:34905)
- closing_image (main.py:34750)
- closing_notify_toggle (main.py:36328)
- closing_notify_toggle_branch (main.py:36353)
- closing_notify_toggle_branch_all (main.py:36375)
- closing_reminder_test (main.py:36410)
- daily_stocktake_close (main.py:9357)
- daily_stocktake_delete (main.py:9655)
- daily_stocktake_reopen (main.py:9434)
- daily_stocktake_save (main.py:9308)
- inquiry_photo (main.py:35250)
- pwa_manifest (main.py:21586)
- pwa_service_worker (main.py:21603)
- qr_download (main.py:11837)
- scan_probe (main.py:13078)
- stock_closing_notify_desc (main.py:10478)
- stock_closing_notify_toggle (main.py:10442)
- stock_closing_notify_toggle_branch (main.py:10509)
- stock_closing_notify_toggle_branch_all (main.py:10571)
- stock_closing_reminder_test (main.py:10901)
- stock_closing_request (main.py:10608)
- stock_closing_request_test (main.py:10863)
- stock_closing_save (main.py:7064)
- ui_fonts (main.py:21834)
- ui_mock_preview (main.py:21694)
- ui_preview (main.py:21736)
- ui_v2_css (main.py:21727)

## hq_bonus_log (2개 함수)

- _apply_hq_targets (main.py:73)
- init_db (main.py:2464)

## html (54개 함수)

- _cash_book_rows_html (main.py:33760)
- _cl_notify_panel (main.py:36260)
- _closing_box (main.py:32323)
- _closing_branch_compare_html (main.py:32270)
- _closing_cash_html (main.py:31640)
- _closing_compare_table_html (main.py:32075)
- _closing_guide_bar (main.py:31892)
- _closing_receipt_form_html (main.py:33108)
- _closing_stat_chip (main.py:31086)
- _closing_status_card (main.py:31076)
- _closing_verify_compare_html (main.py:32191)
- _closing_verify_example_html (main.py:35678)
- _device_profile_form_fields (main.py:5251)
- _device_verify_html (main.py:5454)
- _my_security_page (main.py:5516)
- _po_verify_export_form_html (main.py:39525)
- _po_verify_page_html (main.py:39487)
- _po_verify_render_section (main.py:39453)
- _purchase_record_status_badge (main.py:701)
- _security_page_html (main.py:21916)
- adjust_get (main.py:13163)
- closing_cash_book_page (main.py:33805)
- closing_changes_page (main.py:32825)
- closing_guide_view (main.py:34837)
- closing_page (main.py:32339)
- closing_payments_page (main.py:35388)
- closing_receipt_view (main.py:35285)
- closing_verify_page (main.py:35700)
- closing_verify_preview (main.py:35755)
- dashboard (main.py:11129)
- inquiry_page (main.py:34962)
- inventory_page (main.py:11439)
- master_cron_manage_page (main.py:41256)
- master_data_page (main.py:23227)
- master_inquiries_page (main.py:35139)
- master_login_history_page (main.py:18127)
- master_stocktake_result_page (main.py:28787)
- master_survey_responses_page (main.py:17325)
- master_vendor_eval_page (main.py:14377)
- master_webhook_send_log_page (main.py:18019)

## id (3개 함수)

- _stmt_detail_html (main.py:42441)
- master_db_admin_page (main.py:22989)
- purchase_tracking_status_page (main.py:27085)

## if (7개 함수)

- _capture_stock_reflect_record (main.py:36441)
- _ensure_closing_change_records (main.py:32793)
- cron_cleanup_old_data (main.py:820)
- ensure_rollup_tables (rollup_actuals.py:18)
- init_auth_db (auth/login.py:53)
- init_db (main.py:2464)
- init_device_auth_db (auth/device.py:54)

## in (3개 함수)

- _db_admin_build_metric_jobs (main.py:22567)
- _db_admin_collect_overview (main.py:22645)
- cron_cleanup_old_data (main.py:820)

## information_schema (1개 함수)

- _db_admin_collect_overview (main.py:22645)

## input (2개 함수)

- _closing_cash_html (main.py:31640)
- purchase_order_product_settings_page (main.py:25127)

## inquiries (5개 함수)

- inquiry_page (main.py:34962)
- inquiry_photo (main.py:35250)
- inquiry_submit (main.py:35045)
- master_inquiries_page (main.py:35139)
- master_inquiries_read (main.py:35224)

## inquiry_photos (3개 함수)

- inquiry_photo (main.py:35250)
- inquiry_submit (main.py:35045)
- master_inquiries_page (main.py:35139)

## inventory (22개 함수)

- _adjust_quantity_with_conn (main.py:12182)
- _capture_stock_snapshot_on_input (main.py:30505)
- _cleanup_orphan_inventory (main.py:27691)
- _daily_stocktake_items (main.py:7317)
- _dst_base_version (main.py:7295)
- _fetch_and_process_s3_csv (main.py:27921)
- _process_raw_upload (main.py:38276)
- _process_raw_upload_master (main.py:38097)
- _safety_stock_dormant_sweep (main.py:23876)
- _stock_closing_live_items (main.py:5773)
- _take_stock_snapshot (main.py:30549)
- api_qty (main.py:13493)
- cron_check_qr_raw_mismatch (main.py:19216)
- dashboard (main.py:11129)
- inventory_delete_selected (main.py:11605)
- inventory_page (main.py:11439)
- master_data_add (main.py:23398)
- master_data_upload (main.py:23446)
- master_stocktake_detail_page (main.py:28523)
- master_test_qr_raw_mismatch (main.py:19882)
- qr_init_upload (main.py:38792)
- qr_init_upload_ajax (main.py:38724)

## inventory_orphan_cleanup_log (2개 함수)

- _cleanup_orphan_inventory (main.py:27691)
- _log_row (main.py:27775)

## io (5개 함수)

- master_stocktake_result_export (main.py:29031)
- master_survey_target_list_upload (main.py:17641)
- purchase_order_product_master_upload (main.py:26880)
- safety_stock_compare_export (main.py:40403)
- safety_stock_upload (main.py:40868)

## items (22개 함수)

- _adjust_quantity_with_conn (main.py:12182)
- _demo_purchase_rows (main.py:537)
- _do_scan_and_log (main.py:12818)
- _fetch_and_process_s3_csv (main.py:27921)
- _process_raw_upload (main.py:38276)
- _process_raw_upload_master (main.py:38097)
- _scan_get_core (main.py:12407)
- adjust_get (main.py:13163)
- adjust_post (main.py:13414)
- generate_qr_image (main.py:11883)
- is_item_consumable (main.py:181)
- master_data_add (main.py:23398)
- master_data_delete_all (main.py:23533)
- master_data_delete_selected (main.py:23512)
- master_data_page (main.py:23227)
- master_data_upload (main.py:23446)
- master_page (main.py:22134)
- master_qr_generate_bulk (main.py:39715)
- qr_download (main.py:11837)
- qr_page (main.py:11906)
- scan_dup (main.py:12511)
- scan_post (main.py:13117)

## l (1개 함수)

- _sync_item_names_by_code (main.py:27640)

## login_history (2개 함수)

- create_session (auth/login.py:342)
- master_login_history_page (main.py:18127)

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

- _build_po_verify_excel (main.py:39543)
- _build_purchase_order_excel (main.py:39023)
- _parse_sales_xlsx (main.py:29651)
- master_daily_stocktake_export (main.py:9984)
- master_stocktake_result_export (main.py:29031)
- master_survey_responses_export (main.py:17851)
- master_vendor_eval_export (main.py:14627)
- purchase_tracking_status_export (main.py:27418)
- safety_stock_compare_export (main.py:40403)
- statement_check_export (main.py:43506)

## order_cycle_vendor_rule (4개 함수)

- _compute_purchase_order_candidates (main.py:23977)
- purchase_order_product_settings_page (main.py:25127)
- purchase_order_vendor_rule_delete (main.py:26864)
- purchase_order_vendor_rule_save (main.py:26815)

## order_policy (1개 함수)

- _parse_order_cycle (main.py:26408)

## page_presence (2개 함수)

- api_presence_heartbeat (main.py:9731)
- api_presence_list (main.py:9776)

## payment_day_snapshots (9개 함수)

- _closing_load_all (main.py:31119)
- _payment_available_branch_names (main.py:31006)
- _payment_available_dates (main.py:30999)
- _payment_insert_snapshot (main.py:30814)
- _payment_refresh_start_snapshot (main.py:30854)
- _payment_rows_for_date (main.py:30960)
- _payment_snapshot_row (main.py:30831)
- _security_page_html (main.py:21916)
- cron_backfill_payment_snapshots (main.py:917)

## payment_records (23개 함수)

- _cash_book_collect (main.py:33624)
- _cl_notify_panel (main.py:36260)
- _cl_notify_targets (main.py:36126)
- _closing_cash_carry (main.py:31521)
- _closing_guess_guardians (main.py:31404)
- _closing_load_all (main.py:31119)
- _closing_mslot_groups (main.py:32169)
- _closing_payment_fingerprint (main.py:31227)
- _closing_resolve_branch (main.py:31099)
- _closing_verify_current (main.py:35591)
- _payment_available_branch_names (main.py:31006)
- _payment_available_dates (main.py:30999)
- _payment_backfill_snapshots (main.py:31013)
- _payment_capture_start_snapshot (main.py:30906)
- _payment_cleanup_old_records (main.py:30134)
- _payment_create_final_snapshots (main.py:30921)
- _payment_live_rows (main.py:30772)
- _payment_rows_for_date (main.py:30960)
- _save_payment_rows (main.py:29932)
- closing_changes_page (main.py:32825)
- closing_page (main.py:32339)
- cron_backfill_payment_snapshots (main.py:917)
- master_cron_manage_page (main.py:41256)

## payment_slot_state (1개 함수)

- _save_payment_rows (main.py:29932)

## payment_sync_log (9개 함수)

- _payment_cleanup_old_records (main.py:30134)
- _payment_live_local_health (main.py:30082)
- _payment_log_insert (main.py:30062)
- _payment_prev_success (main.py:29998)
- closing_page (main.py:32339)
- closing_verify_page (main.py:35700)
- cron_check_external_data_freshness (main.py:37470)
- cron_fallback_status (main.py:37526)
- master_cron_manage_page (main.py:41256)

## permission_template (2개 함수)

- get_permission_templates (auth/login.py:479)
- save_permission_template (auth/login.py:500)

## permission_template_item (2개 함수)

- get_template_items (auth/login.py:489)
- save_permission_template (auth/login.py:500)

## pg_stat_user_tables (1개 함수)

- _db_admin_collect_overview (main.py:22645)

## pil (4개 함수)

- _compress_image_for_teams_upload (main.py:20930)
- _generate_app_icon (main.py:21664)
- closing_upload (main.py:34667)
- generate_qr_bytes (main.py:11744)

## product_lead_time (1개 함수)

- _process_lead_time_upload (main.py:36900)

## product_master (31개 함수)

- _cleanup_orphan_inventory (main.py:27691)
- _compute_purchase_order_candidates (main.py:23977)
- _compute_purchase_tracking_snapshot (main.py:36793)
- _compute_safety_recommendations (main.py:39803)
- _daily_stocktake_pm_map (main.py:7242)
- _demo_purchase_rows (main.py:537)
- _eod_alert_candidates (main.py:19376)
- _fetch_and_process_purchase_records_csv (main.py:36997)
- _item_cost_map (rollup_actuals.py:109)
- _po_get_unregistered_products (main.py:26247)
- _po_load_product_info (main.py:39004)
- _po_resolve_item_code (main.py:26980)
- _po_verify_build_context (main.py:39336)
- _process_product_master_csv_text (main.py:37717)
- _process_purchase_records_upload (main.py:36694)
- _set_manual_safety_override (main.py:26424)
- _set_min_safety_qty (main.py:26381)
- _set_order_cycle (main.py:26447)
- _stmt_products (main.py:42167)
- init_db (main.py:2464)
- is_item_consumable (main.py:181)
- purchase_order_product_master_bulk_apply (main.py:26706)
- purchase_order_product_master_bulk_save (main.py:26610)
- purchase_order_product_master_hide (main.py:26768)
- purchase_order_product_master_register_new (main.py:26314)
- purchase_order_product_master_save (main.py:26508)
- purchase_order_product_master_unhide_item (main.py:26791)
- purchase_order_product_master_upload (main.py:26880)
- purchase_order_product_settings_page (main.py:25127)
- purchase_order_settings_guide (main.py:25910)
- purchase_tracking_page (main.py:23545)

## psycopg2 (1개 함수)

- _capture_safety_stock_snapshot (main.py:24408)

## pull_requests (4개 함수)

- _create_pull_request (main.py:37250)
- cron_pull_request_complete (main.py:37334)
- cron_pull_request_pending (main.py:37303)
- master_pull_request_status (main.py:41644)

## purchase_approvals (2개 함수)

- cron_upload_purchase_approvals (main.py:37361)
- master_purchase_approvals_data (main.py:41669)

## purchase_order_monthly_exception (5개 함수)

- _compute_purchase_order_candidates (main.py:23977)
- purchase_order_monthly_exception_list (main.py:26991)
- purchase_order_monthly_exception_save (main.py:27011)
- purchase_order_product_settings_page (main.py:25127)
- purchase_order_settings_guide (main.py:25910)

## purchase_records (19개 함수)

- _compute_purchase_order_candidates (main.py:23977)
- _compute_purchase_tracking_snapshot (main.py:36793)
- _daily_stocktake_pm_map (main.py:7242)
- _eod_alert_candidates (main.py:19376)
- _fetch_and_process_purchase_records_csv (main.py:36997)
- _po_get_unregistered_products (main.py:26247)
- _process_purchase_records_upload (main.py:36694)
- _safety_stock_dormant_sweep (main.py:23876)
- _stmt_fetch_orders (main.py:42256)
- cron_check_external_data_freshness (main.py:37470)
- cron_fallback_status (main.py:37526)
- fetch_new_purchase_records_since (main.py:676)
- fetch_purchase_records (main.py:621)
- init_db (main.py:2464)
- master_cron_manage_page (main.py:41256)
- purchase_tracking_page (main.py:23545)
- purchase_tracking_status_export (main.py:27418)
- purchase_tracking_status_page (main.py:27085)
- recompute_month (rollup_actuals.py:134)

## purchase_tracking_snapshot (4개 함수)

- _compute_purchase_tracking_snapshot (main.py:36793)
- purchase_tracking_history_page (main.py:27531)
- purchase_tracking_status_export (main.py:27418)
- purchase_tracking_status_page (main.py:27085)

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

- _stmt_parse_pdf (main.py:42089)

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

- qr_init_upload (main.py:38792)
- qr_init_upload_ajax (main.py:38724)

## raw_inventory (25개 함수)

- _capture_stock_snapshot_on_input (main.py:30505)
- _cleanup_orphan_inventory (main.py:27691)
- _eod_alert_candidates (main.py:19376)
- _fetch_and_process_s3_csv (main.py:27921)
- _po_get_unregistered_products (main.py:26247)
- _process_raw_upload (main.py:38276)
- _process_raw_upload_master (main.py:38097)
- _raw_inventory_map_asof (main.py:24505)
- _select_stocktake_items (main.py:28272)
- _sync_item_names_by_code (main.py:27640)
- _take_stock_snapshot (main.py:30549)
- cron_check_external_data_freshness (main.py:37470)
- cron_fallback_status (main.py:37526)
- dashboard (main.py:11129)
- fetch_raw_inventory (main.py:5747)
- master_cron_manage_page (main.py:41256)
- master_data_add (main.py:23398)
- master_data_upload (main.py:23446)
- master_page (main.py:22134)
- master_stocktake_detail_page (main.py:28523)
- purchase_tracking_status_export (main.py:27418)
- purchase_tracking_status_page (main.py:27085)
- raw_branch_page (main.py:38476)
- raw_upload_clear (main.py:38452)
- raw_upload_page (main.py:25000)

## raw_inventory_history (3개 함수)

- _fetch_and_process_s3_csv (main.py:27921)
- _raw_inventory_map_asof (main.py:24505)
- stock_closing_verify (main.py:6613)

## raw_inventory_sync_state (5개 함수)

- _fetch_and_process_s3_csv (main.py:27921)
- cron_check_external_data_freshness (main.py:37470)
- cron_fallback_status (main.py:37526)
- dashboard (main.py:11129)
- master_cron_manage_page (main.py:41256)

## receipt_entries (4개 함수)

- _closing_load_all (main.py:31119)
- _closing_save_receipt_groups (main.py:31944)
- closing_receipt_page (main.py:33151)
- closing_receipt_save (main.py:33199)

## receipt_entry_lines (4개 함수)

- _closing_load_all (main.py:31119)
- _closing_save_receipt_groups (main.py:31944)
- closing_receipt_page (main.py:33151)
- closing_receipt_save (main.py:33199)

## receipt_images (8개 함수)

- _receipt_ocr_backfill (main.py:34476)
- closing_image (main.py:34750)
- closing_image_delete (main.py:35341)
- closing_page (main.py:32339)
- closing_receipt_view (main.py:35285)
- closing_upload (main.py:34667)
- init_db (main.py:2464)
- receipt_ocr_image (main.py:34579)

## receipt_ocr_corrections (1개 함수)

- _closing_save_receipt_groups (main.py:31944)

## receipt_ocr_jobs (7개 함수)

- _receipt_ocr_backfill (main.py:34476)
- _receipt_ocr_enqueue (main.py:34465)
- closing_page (main.py:32339)
- closing_upload (main.py:34667)
- receipt_ocr_claim (main.py:34525)
- receipt_ocr_image (main.py:34579)
- receipt_ocr_result (main.py:34604)

## receipt_ocr_parser (1개 함수)

- _receipt_ocr_clean_payload (main.py:34495)

## receipt_ocr_results (2개 함수)

- _closing_receipt_ocr_prefill (main.py:32022)
- receipt_ocr_result (main.py:34604)

## rollup_actuals (3개 함수)

- _rollup_dirty_quietly (main.py:36580)
- _save_sales_rows (main.py:29323)
- cron_rollup_monthly_actuals (main.py:36641)

## rollup_dirty_month (2개 함수)

- mark_rollup_dirty (rollup_actuals.py:79)
- rollup_months (rollup_actuals.py:215)

## safety_stock (12개 함수)

- _compute_purchase_order_candidates (main.py:23977)
- _compute_safety_recommendations (main.py:39803)
- _eod_alert_candidates (main.py:19376)
- _po_get_unregistered_products (main.py:26247)
- _po_verify_build_context (main.py:39336)
- _safety_stock_dormant_sweep (main.py:23876)
- safety_stock_compare_apply (main.py:40256)
- safety_stock_delete (main.py:40931)
- safety_stock_delete_all (main.py:40952)
- safety_stock_page (main.py:40507)
- safety_stock_save (main.py:40831)
- safety_stock_upload (main.py:40868)

## safety_stock_change_log (1개 함수)

- safety_stock_compare_apply (main.py:40256)

## safety_stock_daily_snapshot (5개 함수)

- _capture_safety_stock_snapshot (main.py:24408)
- _safety_tracking_fetch (main.py:24578)
- _safety_tracking_summary (main.py:24653)
- init_db (main.py:2464)
- safety_stock_tracking_page (main.py:24672)

## safety_stock_dormant (1개 함수)

- _safety_stock_dormant_sweep (main.py:23876)

## sales_excluded_summary (4개 함수)

- _cleanup_sales_retention (main.py:29466)
- _known_excluded_names (main.py:29290)
- _save_sales_excluded (main.py:29300)
- _sync_sales_records (main.py:29394)

## sales_item_alias (2개 함수)

- _sales_alias_map (main.py:29234)
- init_db (main.py:2464)

## sales_records (13개 함수)

- _auto_safety_daily_stats (main.py:23934)
- _cleanup_sales_retention (main.py:29466)
- _compute_safety_recommendations (main.py:39803)
- _eod_alert_candidates (main.py:19376)
- _safety_compare_load (main.py:39909)
- _safety_stock_dormant_sweep (main.py:23876)
- _save_sales_rows (main.py:29323)
- _sc_day_flows (main.py:5912)
- _sync_sales_records (main.py:29394)
- cron_check_external_data_freshness (main.py:37470)
- cron_fallback_status (main.py:37526)
- master_cron_manage_page (main.py:41256)
- recompute_month (rollup_actuals.py:134)

## scan_log (13개 함수)

- _do_scan_and_log (main.py:12818)
- _sc_day_flows (main.py:5912)
- _scan_confirm_core (main.py:12695)
- _scan_get_core (main.py:12407)
- _stock_closing_live_items (main.py:5773)
- _today_scan_out_map (main.py:51)
- dashboard (main.py:11129)
- master_sc_estimate_test (main.py:6900)
- scan_done (main.py:12869)
- scan_log_delete (main.py:21536)
- scan_log_delete_all (main.py:21564)
- scan_log_page (main.py:13515)
- scan_post (main.py:13117)

## scan_pending_confirm (4개 함수)

- _scan_confirm_core (main.py:12695)
- _scan_get_core (main.py:12407)
- init_db (main.py:2464)
- scan_dup (main.py:12511)

## scan_probe_log (1개 함수)

- scan_probe (main.py:13078)

## scan_view_log (2개 함수)

- _scan_log_view (main.py:12286)
- scan_done (main.py:12869)

## sessions (9개 함수)

- _view_as_readonly_guard (main.py:237)
- create_session (auth/login.py:342)
- delete_session (auth/login.py:415)
- get_session (auth/login.py:359)
- init_auth_db (auth/login.py:53)
- master_view_as (main.py:22091)
- master_view_as_exit (main.py:22116)
- my_security_enroll (main.py:5567)
- revoke_device (auth/device.py:279)

## set (34개 함수)

- _apply_hq_targets (main.py:73)
- _capture_safety_stock_snapshot (main.py:24408)
- _compute_purchase_tracking_snapshot (main.py:36793)
- _dst_write_counts (main.py:9177)
- _fetch_and_process_purchase_records_csv (main.py:36997)
- _fetch_and_process_s3_csv (main.py:27921)
- _freshness_should_alert (main.py:37452)
- _payment_upsert_cash_movement (main.py:30800)
- _process_lead_time_upload (main.py:36900)
- _process_product_master_csv_text (main.py:37717)
- _process_purchase_records_upload (main.py:36694)
- _process_raw_upload (main.py:38276)
- _process_raw_upload_master (main.py:38097)
- _process_vendor_master_csv_text (main.py:37963)
- _sales_rolling_set_status (main.py:29507)
- api_daily_stocktake_draft_post (main.py:9575)
- api_presence_heartbeat (main.py:9731)
- closing_cash_save (main.py:33493)
- cron_upload_purchase_approvals (main.py:37361)
- mark_rollup_dirty (rollup_actuals.py:79)
- master_data_add (main.py:23398)
- master_data_upload (main.py:23446)
- master_survey_target_list_upload (main.py:17641)
- notice_popup_dismiss (main.py:1180)
- purchase_order_product_master_save (main.py:26508)
- purchase_order_product_master_upload (main.py:26880)
- qr_init_upload (main.py:38792)
- qr_init_upload_ajax (main.py:38724)
- receipt_ocr_result (main.py:34604)
- safety_stock_compare_apply (main.py:40256)
- safety_stock_save (main.py:40831)
- safety_stock_upload (main.py:40868)
- statement_check_alias_save (main.py:43657)
- upsert_suffix (db.py:81)

## sqlite_master (1개 함수)

- init_db (main.py:2464)

## starlette (1개 함수)

- _ui_v2_html_inject (main.py:338)

## statement_item_map (8개 함수)

- _stmt_alias_rows (main.py:42194)
- _stmt_import_file (main.py:43267)
- statement_check_alias_delete (main.py:43687)
- statement_check_alias_save (main.py:43657)
- statement_check_alias_update (main.py:43223)
- statement_check_aliases_page (main.py:43080)
- statement_check_export (main.py:43506)
- statement_check_save (main.py:43558)

## statement_rows (7개 함수)

- _stmt_compare (main.py:42313)
- _stmt_import_file (main.py:43267)
- statement_check_delete (main.py:43705)
- statement_check_export (main.py:43506)
- statement_check_month_page (main.py:42915)
- statement_check_page (main.py:42894)
- statement_check_save (main.py:43558)

## statement_uploads (8개 함수)

- _stmt_compare (main.py:42313)
- _stmt_detail_html (main.py:42441)
- _stmt_import_file (main.py:43267)
- statement_check_delete (main.py:43705)
- statement_check_export (main.py:43506)
- statement_check_month_page (main.py:42915)
- statement_check_page (main.py:42894)
- statement_check_save (main.py:43558)

## stock_closing_lines (6개 함수)

- _capture_stock_reflect_record (main.py:36441)
- init_db (main.py:2464)
- master_sc_estimate_test (main.py:6900)
- stock_closing_page (main.py:6102)
- stock_closing_save (main.py:7064)
- stock_closing_verify (main.py:6613)

## stock_closing_saves (11개 함수)

- _sc_mismatch_branches (main.py:10720)
- _sc_missing_branches (main.py:10680)
- _take_stock_snapshot (main.py:30549)
- cron_closing_changes_capture (main.py:36480)
- init_db (main.py:2464)
- master_sc_estimate_test (main.py:6900)
- stock_closing_page (main.py:6102)
- stock_closing_request (main.py:10608)
- stock_closing_save (main.py:7064)
- stock_closing_status_page (main.py:11003)
- stock_closing_verify (main.py:6613)

## stock_daily_snapshot (4개 함수)

- _capture_stock_snapshot_on_input (main.py:30505)
- _stock_closing_live_items (main.py:5773)
- _take_stock_snapshot (main.py:30549)
- stock_closing_save (main.py:7064)

## stock_reflect_records (1개 함수)

- _capture_stock_reflect_record (main.py:36441)

## stocktake_excluded_items (1개 함수)

- _select_stocktake_items (main.py:28272)

## stocktake_record (8개 함수)

- master_stocktake_detail_page (main.py:28523)
- master_stocktake_page (main.py:28414)
- master_stocktake_result_delete (main.py:29010)
- master_stocktake_result_export (main.py:29031)
- master_stocktake_result_page (main.py:28787)
- master_stocktake_result_resubmit (main.py:28972)
- master_stocktake_result_update (main.py:28944)
- master_stocktake_save (main.py:28739)

## stocktake_selection (4개 함수)

- _select_stocktake_items (main.py:28272)
- master_stocktake_detail_page (main.py:28523)
- master_stocktake_page (main.py:28414)
- master_stocktake_result_page (main.py:28787)

## style (15개 함수)

- _my_security_page (main.py:5516)
- _security_page_html (main.py:21916)
- _stmt_detail_html (main.py:42441)
- _stmt_list_html (main.py:42780)
- daily_stocktake_guide (main.py:8849)
- daily_stocktake_page (main.py:7398)
- master_cron_manage_page (main.py:41256)
- master_custom_channel_page (main.py:18645)
- master_qna_list (main.py:2036)
- master_stocktake_result_page (main.py:28787)
- purchase_order_new_product_guide (main.py:25800)
- purchase_order_product_settings_page (main.py:25127)
- qna_list_page (main.py:1667)
- statement_check_aliases_page (main.py:43080)
- statement_check_month_page (main.py:42915)

## survey (17개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19137)
- master_survey_answer_key_link (main.py:16274)
- master_survey_create (main.py:16401)
- master_survey_delete (main.py:16483)
- master_survey_duplicate (main.py:16494)
- master_survey_list_page (main.py:15963)
- master_survey_qr (main.py:16297)
- master_survey_questions_page (main.py:16575)
- master_survey_responses_export (main.py:17851)
- master_survey_responses_page (main.py:17325)
- master_survey_toggle (main.py:16438)
- master_survey_update_info (main.py:16451)
- survey_answer_key_page (main.py:16325)
- survey_edit_page (main.py:15687)
- survey_list_page (main.py:14943)
- survey_submit (main.py:15503)
- survey_write_page (main.py:15056)

## survey_answer (7개 함수)

- master_survey_question_delete (main.py:17303)
- master_survey_questions_page (main.py:16575)
- master_survey_responses_export (main.py:17851)
- master_survey_responses_page (main.py:17325)
- survey_edit_page (main.py:15687)
- survey_edit_submit (main.py:15905)
- survey_submit (main.py:15503)

## survey_question (14개 함수)

- master_survey_duplicate (main.py:16494)
- master_survey_list_page (main.py:15963)
- master_survey_question_delete (main.py:17303)
- master_survey_question_reorder (main.py:17198)
- master_survey_question_save (main.py:17122)
- master_survey_question_toggle (main.py:17289)
- master_survey_questions_page (main.py:16575)
- master_survey_responses_export (main.py:17851)
- master_survey_responses_page (main.py:17325)
- survey_answer_key_page (main.py:16325)
- survey_edit_page (main.py:15687)
- survey_edit_submit (main.py:15905)
- survey_submit (main.py:15503)
- survey_write_page (main.py:15056)

## survey_question_option (9개 함수)

- master_survey_duplicate (main.py:16494)
- master_survey_question_save (main.py:17122)
- master_survey_questions_page (main.py:16575)
- master_survey_responses_export (main.py:17851)
- master_survey_responses_page (main.py:17325)
- survey_answer_key_page (main.py:16325)
- survey_edit_page (main.py:15687)
- survey_submit (main.py:15503)
- survey_write_page (main.py:15056)

## survey_response (10개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19137)
- master_survey_list_page (main.py:15963)
- master_survey_responses_delete (main.py:17832)
- master_survey_responses_export (main.py:17851)
- master_survey_responses_page (main.py:17325)
- master_survey_responses_request_resubmit (main.py:17621)
- survey_edit_page (main.py:15687)
- survey_edit_submit (main.py:15905)
- survey_list_page (main.py:14943)
- survey_submit (main.py:15503)

## survey_score_legend (4개 함수)

- master_survey_create (main.py:16401)
- master_survey_duplicate (main.py:16494)
- survey_edit_page (main.py:15687)
- survey_write_page (main.py:15056)

## survey_section (8개 함수)

- master_survey_duplicate (main.py:16494)
- master_survey_question_reorder (main.py:17198)
- master_survey_questions_page (main.py:16575)
- master_survey_section_delete (main.py:17276)
- master_survey_section_save (main.py:17244)
- survey_answer_key_page (main.py:16325)
- survey_edit_page (main.py:15687)
- survey_write_page (main.py:15056)

## survey_target_list (5개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19137)
- master_survey_responses_export (main.py:17851)
- master_survey_responses_page (main.py:17325)
- master_survey_target_list_clear (main.py:17821)
- master_survey_target_list_upload (main.py:17641)

## system_settings (48개 함수)

- _apply_hq_targets (main.py:73)
- _cl_branch_on_set (main.py:36109)
- _cl_setting_on (main.py:36088)
- _cl_setting_set (main.py:36095)
- _compute_purchase_order_candidates (main.py:23977)
- _cron_failure_notifications_enabled (main.py:41012)
- _cron_job_enabled (main.py:41152)
- _cron_source_custom (main.py:41180)
- _freshness_should_alert (main.py:37452)
- _ns_teams_enabled (main.py:20128)
- _pagedesc_fetch (main.py:4072)
- _process_product_master_csv_text (main.py:37717)
- _process_vendor_master_csv_text (main.py:37963)
- _sales_rolling_set_status (main.py:29507)
- _sc_branch_on_set (main.py:10366)
- _sc_setting_on (main.py:10277)
- _sc_setting_text (main.py:10294)
- _scan_probe_enabled (main.py:13063)
- _select_stocktake_items (main.py:28272)
- _stocktake_send_announce (main.py:28221)
- api_page_desc (main.py:9695)
- closing_notify_toggle_branch_all (main.py:36375)
- column_defaults_save (main.py:3985)
- cron_check_new_purchase (main.py:19278)
- cron_check_qr_raw_mismatch (main.py:19216)
- cron_closing_reminder (main.py:36527)
- cron_fallback_status (main.py:37526)
- cron_send_eod_alert (main.py:19698)
- cron_send_unsubmitted_reminder (main.py:19064)
- cron_stock_closing_reminder (main.py:10939)
- master_cron_manage_page (main.py:41256)
- master_cron_manage_source_url (main.py:41733)
- master_cron_manage_toggle (main.py:41698)
- master_notification_settings_page (main.py:20057)
- master_teams_webhook_page (main.py:20243)
- master_test_eod_alert (main.py:19506)
- master_toggle_eod_alert (main.py:19583)
- master_toggle_eod_alert_test (main.py:19611)
- master_toggle_purchase_new_teams (main.py:20030)
- master_toggle_qr_raw_mismatch_teams (main.py:20003)

## tbody (1개 함수)

- _stmt_detail_html (main.py:42441)

## td (2개 함수)

- _closing_cash_html (main.py:31640)
- notice_list_page (main.py:1031)

## teams_custom_channel (5개 함수)

- cron_send_scheduled_messages (main.py:19018)
- master_custom_channel_add (main.py:18889)
- master_custom_channel_broadcast (main.py:18925)
- master_custom_channel_delete (main.py:18909)
- master_custom_channel_page (main.py:18645)

## teams_draft_message (4개 함수)

- master_draft_delete (main.py:21205)
- master_draft_list (main.py:21163)
- master_draft_save (main.py:21177)
- master_teams_webhook_page (main.py:20243)

## teams_scheduled_message (11개 함수)

- cron_send_scheduled_messages (main.py:19018)
- master_branch_schedule_add (main.py:21075)
- master_branch_schedule_delete (main.py:21150)
- master_branch_schedule_edit (main.py:21125)
- master_branch_schedule_list (main.py:21100)
- master_branch_schedule_toggle (main.py:21113)
- master_custom_channel_page (main.py:18645)
- master_schedule_add (main.py:18955)
- master_schedule_delete (main.py:19004)
- master_schedule_toggle (main.py:18989)
- master_teams_webhook_page (main.py:20243)

## teams_send_log (3개 함수)

- master_webhook_send_log_page (main.py:18019)
- send_teams_notification (main.py:5675)
- send_teams_notification_to_url (main.py:5630)

## teams_webhook (3개 함수)

- master_teams_webhook_page (main.py:20243)
- master_teams_webhook_save (main.py:20895)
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
- _closing_back_url (main.py:31066)
- _closing_branch_compare_html (main.py:32270)
- _origin_host (main.py:288)
- _sc_adjust_cell (main.py:6072)
- api_popose_po_export (main.py:10120)
- closing_cash_book_xlsx (main.py:33927)
- closing_changes_page (main.py:32825)
- closing_guide_file (main.py:34919)
- closing_image_delete (main.py:35341)
- closing_page (main.py:32339)
- master_daily_stocktake_export (main.py:9984)
- master_qr_generate_bulk (main.py:39715)
- master_survey_responses_export (main.py:17851)
- master_vendor_eval_export (main.py:14627)
- purchase_order_preview_export (main.py:39112)
- purchase_order_verify_export (main.py:39685)
- purchase_tracking_status_export (main.py:27418)
- safety_stock_compare_export (main.py:40403)
- safety_stock_compare_page (main.py:40060)
- safety_stock_tracking_export (main.py:24822)
- statement_check_export (main.py:43506)
- stock_closing_status_page (main.py:11003)

## vendor_evaluation_answer (8개 함수)

- eval_criteria_delete (main.py:21426)
- eval_criteria_option_delete (main.py:21489)
- master_vendor_eval_export (main.py:14627)
- master_vendor_eval_page (main.py:14377)
- vendor_eval_edit_page (main.py:14070)
- vendor_eval_edit_submit (main.py:14216)
- vendor_eval_history (main.py:13995)
- vendor_eval_submit (main.py:13924)

## vendor_evaluation_v2 (14개 함수)

- _vendor_eval_completed_target_count (main.py:417)
- master_vendor_eval_delete (main.py:14584)
- master_vendor_eval_delete_all (main.py:14602)
- master_vendor_eval_export (main.py:14627)
- master_vendor_eval_page (main.py:14377)
- master_vendor_eval_request_resubmit (main.py:14567)
- master_vendor_eval_summary (main.py:14691)
- vendor_eval_edit_page (main.py:14070)
- vendor_eval_edit_submit (main.py:14216)
- vendor_eval_history (main.py:13995)
- vendor_eval_page (main.py:13688)
- vendor_eval_reeval_next (main.py:14280)
- vendor_eval_reeval_start (main.py:14051)
- vendor_eval_submit (main.py:13924)

## vendor_master (8개 함수)

- _demo_purchase_rows (main.py:537)
- _process_vendor_master_csv_text (main.py:37963)
- _vendor_eval_target_vendor_count (main.py:410)
- init_db (main.py:2464)
- master_page (main.py:22134)
- vendor_master_add (main.py:14902)
- vendor_master_delete (main.py:14926)
- vendor_master_page (main.py:14806)
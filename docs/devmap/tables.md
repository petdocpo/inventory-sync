# 테이블별 사용 함수


## accounts (19개 함수)

- _create_device_auto_session (main.py:5215)
- _device_branch_choices (main.py:5106)
- _security_page_html (main.py:21575)
- add_branch (auth/login.py:170)
- authenticate (auth/login.py:282)
- auto_login (main.py:5532)
- delete_branch (auth/login.py:241)
- get_branches (auth/login.py:148)
- get_session (auth/login.py:359)
- init_auth_db (auth/login.py:53)
- master_notice_list (main.py:1164)
- master_security_issue_code (main.py:21727)
- master_stocktake_detail_page (main.py:28177)
- master_stocktake_page (main.py:28068)
- master_stocktake_result_page (main.py:28441)
- master_stocktake_result_resubmit (main.py:28626)
- master_stocktake_save (main.py:28393)
- master_view_as (main.py:21750)
- update_branch_account (auth/login.py:197)

## adjustment_log (5개 함수)

- _apply_hq_targets (main.py:73)
- adjust_delete_all_logs (main.py:13143)
- adjust_delete_logs (main.py:13116)
- adjust_get (main.py:12828)
- adjust_post (main.py:13079)

## auto_login_tokens (2개 함수)

- create_auto_login_token (auth/login.py:422)
- get_auto_login_info (auth/login.py:438)

## calendar (3개 함수)

- _cash_book_collect (main.py:33276)
- closing_cash_book_page (main.py:33457)
- closing_cash_book_xlsx (main.py:33579)

## cand (1개 함수)

- _po_get_unregistered_products (main.py:25901)

## cash_daily_movements (2개 함수)

- _closing_cash_carry (main.py:31173)
- _payment_upsert_cash_movement (main.py:30452)

## class (10개 함수)

- _closing_cash_html (main.py:31292)
- _po_verify_render_section (main.py:39093)
- closing_cash_book_page (main.py:33457)
- master_notice_detail (main.py:1387)
- master_notice_list (main.py:1164)
- notice_list_page (main.py:986)
- purchase_order_product_settings_page (main.py:24781)
- safety_stock_compare_page (main.py:39698)
- safety_stock_page (main.py:40145)
- safety_stock_tracking_page (main.py:24326)

## closing_cash (5개 함수)

- _cash_book_collect (main.py:33276)
- _closing_cash_carry (main.py:31173)
- _closing_cash_load (main.py:31152)
- closing_cash_save (main.py:33145)
- closing_page (main.py:31991)

## closing_cash_lines (5개 함수)

- _cash_book_collect (main.py:33276)
- _closing_cash_carry (main.py:31173)
- _closing_cash_load (main.py:31152)
- closing_cash_save (main.py:33145)
- closing_page (main.py:31991)

## closing_change_records (1개 함수)

- _capture_closing_change_record (main.py:32454)

## closing_guide_files (4개 함수)

- _closing_guide_bar (main.py:31544)
- closing_guide_file (main.py:34571)
- closing_guide_upload (main.py:34435)
- closing_guide_view (main.py:34489)

## closing_issues (1개 함수)

- closing_save (main.py:33678)

## closing_memos (2개 함수)

- _closing_get_memos (main.py:31118)
- _closing_save_memo (main.py:31125)

## closing_row_orders (2개 함수)

- _closing_row_order (main.py:30842)
- closing_row_order_save (main.py:32990)

## closing_saves (8개 함수)

- _cl_notify_targets (main.py:35778)
- _closing_get_save (main.py:31109)
- _closing_verify_current (main.py:35243)
- _security_page_html (main.py:21575)
- closing_changes_page (main.py:32477)
- closing_page (main.py:31991)
- closing_save (main.py:33678)
- cron_closing_changes_capture (main.py:36132)

## collections (2개 함수)

- _capture_safety_stock_snapshot (main.py:24062)
- _closing_verify_day_diff (main.py:35277)

## cron_failure_log (3개 함수)

- _cron_last_failure (main.py:40874)
- cron_failure_log_page (main.py:40702)
- report_cron_failure (main.py:40664)

## daily_stocktake_drafts (2개 함수)

- api_daily_stocktake_draft_get (main.py:9455)
- api_daily_stocktake_draft_post (main.py:9495)

## daily_stocktake_lines (6개 함수)

- _dst_missing_items (main.py:9177)
- _dst_write_counts (main.py:9097)
- daily_stocktake_delete (main.py:9575)
- daily_stocktake_page (main.py:7321)
- init_db (main.py:2419)
- master_daily_stocktake_export (main.py:9904)

## daily_stocktake_saves (10개 함수)

- _dst_get_or_create_save (main.py:9072)
- _dst_write_counts (main.py:9097)
- api_daily_stocktake_status (main.py:9403)
- daily_stocktake_close (main.py:9277)
- daily_stocktake_delete (main.py:9575)
- daily_stocktake_page (main.py:7321)
- daily_stocktake_reopen (main.py:9354)
- init_db (main.py:2419)
- master_daily_stocktake_export (main.py:9904)
- master_daily_stocktake_page (main.py:9723)

## data (17개 함수)

- _closing_branch_compare_html (main.py:31922)
- _closing_receipt_form_html (main.py:32760)
- _closing_verify_compare_html (main.py:31843)
- closing_changes_page (main.py:32477)
- closing_page (main.py:31991)
- closing_payments_page (main.py:35040)
- closing_verify_page (main.py:35352)
- closing_verify_preview (main.py:35407)
- daily_stocktake_page (main.py:7321)
- daily_stocktake_test (main.py:8851)
- master_daily_stocktake_page (main.py:9723)
- purchase_order_preview_page (main.py:24517)
- purchase_order_settings_guide (main.py:25564)
- stock_closing_page (main.py:6025)
- stock_closing_status_page (main.py:10923)
- stock_closing_verify (main.py:6536)
- stock_closing_verify_sample (main.py:6757)

## datetime (90개 함수)

- _auto_safety_daily_stats (main.py:23588)
- _backfill_safety_stock_snapshots (main.py:24201)
- _capture_closing_change_record (main.py:32454)
- _capture_stock_reflect_record (main.py:36093)
- _capture_stock_snapshot_on_input (main.py:30157)
- _cash_book_collect (main.py:33276)
- _cleanup_orphan_inventory (main.py:27345)
- _cleanup_sales_retention (main.py:29120)
- _closing_cash_carry (main.py:31173)
- _closing_cash_html (main.py:31292)
- _compute_purchase_tracking_snapshot (main.py:36443)
- _compute_safety_recommendations (main.py:39441)
- _db_admin_collect_overview (main.py:22301)
- _demo_purchase_rows (main.py:493)
- _dst_validate_common (main.py:9198)
- _eod_alert_candidates (main.py:19035)
- _fallback_sweep_stale (main.py:27560)
- _fetch_and_process_purchase_records_csv (main.py:36645)
- _hours_ago (main.py:40885)
- _hq_today (main.py:68)
- _kst_now (main.py:38633)
- _kst_today (main.py:13346)
- _now (auth/device.py:25)
- _payment_backfill_snapshots (main.py:30665)
- _payment_cleanup_old_records (main.py:29786)
- _payment_freshness (main.py:29669)
- _payment_parse_kst_ts (main.py:29969)
- _payment_parse_s3_lm (main.py:29980)
- _payment_refresh_start_snapshot (main.py:30506)
- _receipt_ocr_backfill (main.py:34128)
- _safety_compare_load (main.py:39547)
- _safety_stock_dormant_sweep (main.py:23530)
- _sales_rolling_dates (main.py:29150)
- _sc_day_flows (main.py:5835)
- _sc_match_flows (main.py:5902)
- _security_page_html (main.py:21575)
- _select_stocktake_items (main.py:27926)
- _stock_closing_editable_dates (main.py:5689)
- _stock_closing_live_items (main.py:5696)
- _sync_payment_latest (main.py:29990)

## device_auth_pending (4개 함수)

- consume_pending_login (auth/device.py:320)
- create_pending_login (auth/device.py:292)
- get_pending_login (auth/device.py:308)
- increment_pending_attempt (auth/device.py:327)

## device_registration_codes (2개 함수)

- create_registration_code (auth/device.py:133)
- verify_registration_code (auth/device.py:152)

## email (3개 함수)

- _payment_freshness (main.py:29669)
- _payment_parse_s3_lm (main.py:29980)
- send_email (main.py:40608)

## eod_alert_exclusion (4개 함수)

- _eod_alert_candidates (main.py:19035)
- purchase_order_eod_exception_list (main.py:26699)
- purchase_order_eod_exception_save (main.py:26713)
- purchase_order_product_settings_page (main.py:24781)

## eod_alert_log (2개 함수)

- _eod_alert_candidates (main.py:19035)
- cron_send_eod_alert (main.py:19357)

## eval_criteria (11개 함수)

- eval_criteria_add (main.py:21040)
- eval_criteria_delete (main.py:21085)
- eval_criteria_option_add (main.py:21122)
- eval_criteria_page (main.py:20880)
- eval_criteria_toggle (main.py:21108)
- eval_criteria_update_info (main.py:21064)
- master_vendor_eval_export (main.py:14292)
- master_vendor_eval_page (main.py:14042)
- vendor_eval_edit_page (main.py:13735)
- vendor_eval_history (main.py:13660)
- vendor_eval_page (main.py:13353)

## eval_criteria_option (8개 함수)

- eval_criteria_option_add (main.py:21122)
- eval_criteria_option_delete (main.py:21148)
- eval_criteria_option_edit (main.py:21174)
- eval_criteria_page (main.py:20880)
- vendor_eval_edit_page (main.py:13735)
- vendor_eval_edit_submit (main.py:13881)
- vendor_eval_page (main.py:13353)
- vendor_eval_submit (main.py:13589)

## fallback_payloads (8개 함수)

- _fallback_discard (main.py:27545)
- _fallback_peek (main.py:27528)
- _fallback_put (main.py:27494)
- _fallback_sweep_stale (main.py:27560)
- _fallback_take (main.py:27509)
- _payment_live_local_health (main.py:29734)
- cron_fallback_status (main.py:37174)
- master_cron_manage_page (main.py:40894)

## fastapi (39개 함수)

- _dst_draft_scope (main.py:9435)
- _dst_parse_counts (main.py:9017)
- _dst_parse_locs (main.py:9045)
- _dst_validate_common (main.py:9198)
- _generate_app_icon (main.py:21323)
- api_daily_stocktake_draft_get (main.py:9455)
- api_daily_stocktake_draft_post (main.py:9495)
- api_daily_stocktake_status (main.py:9403)
- api_page_desc (main.py:9615)
- api_presence_heartbeat (main.py:9651)
- api_presence_list (main.py:9696)
- closing_guide_file (main.py:34571)
- closing_guide_official (main.py:34557)
- closing_image (main.py:34402)
- closing_notify_toggle (main.py:35980)
- closing_notify_toggle_branch (main.py:36005)
- closing_notify_toggle_branch_all (main.py:36027)
- closing_reminder_test (main.py:36062)
- daily_stocktake_close (main.py:9277)
- daily_stocktake_delete (main.py:9575)
- daily_stocktake_reopen (main.py:9354)
- daily_stocktake_save (main.py:9228)
- inquiry_photo (main.py:34902)
- pwa_manifest (main.py:21245)
- pwa_service_worker (main.py:21262)
- qr_download (main.py:11721)
- scan_probe (main.py:12743)
- stock_closing_notify_desc (main.py:10398)
- stock_closing_notify_toggle (main.py:10362)
- stock_closing_notify_toggle_branch (main.py:10429)
- stock_closing_notify_toggle_branch_all (main.py:10491)
- stock_closing_reminder_test (main.py:10821)
- stock_closing_request (main.py:10528)
- stock_closing_request_test (main.py:10783)
- stock_closing_save (main.py:6987)
- ui_fonts (main.py:21493)
- ui_mock_preview (main.py:21353)
- ui_preview (main.py:21395)
- ui_v2_css (main.py:21386)

## hq_bonus_log (2개 함수)

- _apply_hq_targets (main.py:73)
- init_db (main.py:2419)

## html (54개 함수)

- _cash_book_rows_html (main.py:33412)
- _cl_notify_panel (main.py:35912)
- _closing_box (main.py:31975)
- _closing_branch_compare_html (main.py:31922)
- _closing_cash_html (main.py:31292)
- _closing_compare_table_html (main.py:31727)
- _closing_guide_bar (main.py:31544)
- _closing_receipt_form_html (main.py:32760)
- _closing_stat_chip (main.py:30738)
- _closing_status_card (main.py:30728)
- _closing_verify_compare_html (main.py:31843)
- _closing_verify_example_html (main.py:35330)
- _device_profile_form_fields (main.py:5174)
- _device_verify_html (main.py:5377)
- _my_security_page (main.py:5439)
- _po_verify_export_form_html (main.py:39165)
- _po_verify_page_html (main.py:39127)
- _po_verify_render_section (main.py:39093)
- _purchase_record_status_badge (main.py:657)
- _security_page_html (main.py:21575)
- adjust_get (main.py:12828)
- closing_cash_book_page (main.py:33457)
- closing_changes_page (main.py:32477)
- closing_guide_view (main.py:34489)
- closing_page (main.py:31991)
- closing_payments_page (main.py:35040)
- closing_receipt_view (main.py:34937)
- closing_verify_page (main.py:35352)
- closing_verify_preview (main.py:35407)
- dashboard (main.py:11049)
- inquiry_page (main.py:34614)
- inventory_page (main.py:11359)
- master_cron_manage_page (main.py:40894)
- master_data_page (main.py:22883)
- master_inquiries_page (main.py:34791)
- master_login_history_page (main.py:17792)
- master_stocktake_result_page (main.py:28441)
- master_survey_responses_page (main.py:16990)
- master_vendor_eval_page (main.py:14042)
- master_webhook_send_log_page (main.py:17684)

## id (3개 함수)

- _stmt_detail_html (main.py:42079)
- master_db_admin_page (main.py:22645)
- purchase_tracking_status_page (main.py:26739)

## if (7개 함수)

- _capture_stock_reflect_record (main.py:36093)
- _ensure_closing_change_records (main.py:32445)
- cron_cleanup_old_data (main.py:776)
- ensure_rollup_tables (rollup_actuals.py:18)
- init_auth_db (auth/login.py:53)
- init_db (main.py:2419)
- init_device_auth_db (auth/device.py:54)

## in (3개 함수)

- _db_admin_build_metric_jobs (main.py:22223)
- _db_admin_collect_overview (main.py:22301)
- cron_cleanup_old_data (main.py:776)

## information_schema (1개 함수)

- _db_admin_collect_overview (main.py:22301)

## input (2개 함수)

- _closing_cash_html (main.py:31292)
- purchase_order_product_settings_page (main.py:24781)

## inquiries (5개 함수)

- inquiry_page (main.py:34614)
- inquiry_photo (main.py:34902)
- inquiry_submit (main.py:34697)
- master_inquiries_page (main.py:34791)
- master_inquiries_read (main.py:34876)

## inquiry_photos (3개 함수)

- inquiry_photo (main.py:34902)
- inquiry_submit (main.py:34697)
- master_inquiries_page (main.py:34791)

## inventory (22개 함수)

- _capture_stock_snapshot_on_input (main.py:30157)
- _cleanup_orphan_inventory (main.py:27345)
- _daily_stocktake_items (main.py:7240)
- _dst_base_version (main.py:7218)
- _fetch_and_process_s3_csv (main.py:27575)
- _process_raw_upload (main.py:37922)
- _process_raw_upload_master (main.py:37745)
- _safety_stock_dormant_sweep (main.py:23530)
- _stock_closing_live_items (main.py:5696)
- _take_stock_snapshot (main.py:30201)
- adjust_quantity (main.py:12066)
- api_qty (main.py:13158)
- cron_check_qr_raw_mismatch (main.py:18875)
- dashboard (main.py:11049)
- inventory_delete_selected (main.py:11525)
- inventory_page (main.py:11359)
- master_data_add (main.py:23054)
- master_data_upload (main.py:23102)
- master_stocktake_detail_page (main.py:28177)
- master_test_qr_raw_mismatch (main.py:19541)
- qr_init_upload (main.py:38434)
- qr_init_upload_ajax (main.py:38368)

## inventory_orphan_cleanup_log (2개 함수)

- _cleanup_orphan_inventory (main.py:27345)
- _log_row (main.py:27429)

## io (5개 함수)

- master_stocktake_result_export (main.py:28685)
- master_survey_target_list_upload (main.py:17306)
- purchase_order_product_master_upload (main.py:26534)
- safety_stock_compare_export (main.py:40041)
- safety_stock_upload (main.py:40506)

## items (22개 함수)

- _demo_purchase_rows (main.py:493)
- _do_scan_and_log (main.py:12503)
- _fetch_and_process_s3_csv (main.py:27575)
- _process_raw_upload (main.py:37922)
- _process_raw_upload_master (main.py:37745)
- _scan_get_core (main.py:12269)
- adjust_get (main.py:12828)
- adjust_post (main.py:13079)
- adjust_quantity (main.py:12066)
- generate_qr_image (main.py:11767)
- is_item_consumable (main.py:181)
- master_data_add (main.py:23054)
- master_data_delete_all (main.py:23187)
- master_data_delete_selected (main.py:23166)
- master_data_page (main.py:22883)
- master_data_upload (main.py:23102)
- master_page (main.py:21793)
- master_qr_generate_bulk (main.py:39353)
- qr_download (main.py:11721)
- qr_page (main.py:11790)
- scan_dup (main.py:12361)
- scan_post (main.py:12782)

## l (1개 함수)

- _sync_item_names_by_code (main.py:27294)

## login_history (2개 함수)

- create_session (auth/login.py:342)
- master_login_history_page (main.py:17792)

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

- master_notice_create (main.py:1363)
- master_notice_delete (main.py:1604)
- master_notice_detail (main.py:1387)
- master_notice_list (main.py:1164)
- master_notice_update (main.py:1579)
- notice_detail_page (main.py:1033)
- notice_list_page (main.py:986)
- notice_popup_check (main.py:1107)

## notice_popup_dismiss (3개 함수)

- master_notice_delete (main.py:1604)
- notice_popup_check (main.py:1107)
- notice_popup_dismiss (main.py:1135)

## notice_read_log (6개 함수)

- master_notice_delete (main.py:1604)
- master_notice_detail (main.py:1387)
- master_notice_list (main.py:1164)
- notice_detail_page (main.py:1033)
- notice_list_page (main.py:986)
- notice_mark_read (main.py:1086)

## notification_events (1개 함수)

- send_push_notification (main.py:927)

## on (1개 함수)

- init_db (main.py:2419)

## openpyxl (10개 함수)

- _build_po_verify_excel (main.py:39183)
- _build_purchase_order_excel (main.py:38663)
- _parse_sales_xlsx (main.py:29305)
- master_daily_stocktake_export (main.py:9904)
- master_stocktake_result_export (main.py:28685)
- master_survey_responses_export (main.py:17516)
- master_vendor_eval_export (main.py:14292)
- purchase_tracking_status_export (main.py:27072)
- safety_stock_compare_export (main.py:40041)
- statement_check_export (main.py:43130)

## order_cycle_vendor_rule (4개 함수)

- _compute_purchase_order_candidates (main.py:23631)
- purchase_order_product_settings_page (main.py:24781)
- purchase_order_vendor_rule_delete (main.py:26518)
- purchase_order_vendor_rule_save (main.py:26469)

## order_policy (1개 함수)

- _parse_order_cycle (main.py:26062)

## page_presence (2개 함수)

- api_presence_heartbeat (main.py:9651)
- api_presence_list (main.py:9696)

## payment_day_snapshots (9개 함수)

- _closing_load_all (main.py:30771)
- _payment_available_branch_names (main.py:30658)
- _payment_available_dates (main.py:30651)
- _payment_insert_snapshot (main.py:30466)
- _payment_refresh_start_snapshot (main.py:30506)
- _payment_rows_for_date (main.py:30612)
- _payment_snapshot_row (main.py:30483)
- _security_page_html (main.py:21575)
- cron_backfill_payment_snapshots (main.py:872)

## payment_records (23개 함수)

- _cash_book_collect (main.py:33276)
- _cl_notify_panel (main.py:35912)
- _cl_notify_targets (main.py:35778)
- _closing_cash_carry (main.py:31173)
- _closing_guess_guardians (main.py:31056)
- _closing_load_all (main.py:30771)
- _closing_mslot_groups (main.py:31821)
- _closing_payment_fingerprint (main.py:30879)
- _closing_resolve_branch (main.py:30751)
- _closing_verify_current (main.py:35243)
- _payment_available_branch_names (main.py:30658)
- _payment_available_dates (main.py:30651)
- _payment_backfill_snapshots (main.py:30665)
- _payment_capture_start_snapshot (main.py:30558)
- _payment_cleanup_old_records (main.py:29786)
- _payment_create_final_snapshots (main.py:30573)
- _payment_live_rows (main.py:30424)
- _payment_rows_for_date (main.py:30612)
- _save_payment_rows (main.py:29584)
- closing_changes_page (main.py:32477)
- closing_page (main.py:31991)
- cron_backfill_payment_snapshots (main.py:872)
- master_cron_manage_page (main.py:40894)

## payment_slot_state (1개 함수)

- _save_payment_rows (main.py:29584)

## payment_sync_log (9개 함수)

- _payment_cleanup_old_records (main.py:29786)
- _payment_live_local_health (main.py:29734)
- _payment_log_insert (main.py:29714)
- _payment_prev_success (main.py:29650)
- closing_page (main.py:31991)
- closing_verify_page (main.py:35352)
- cron_check_external_data_freshness (main.py:37118)
- cron_fallback_status (main.py:37174)
- master_cron_manage_page (main.py:40894)

## permission_template (2개 함수)

- get_permission_templates (auth/login.py:479)
- save_permission_template (auth/login.py:500)

## permission_template_item (2개 함수)

- get_template_items (auth/login.py:489)
- save_permission_template (auth/login.py:500)

## pg_stat_user_tables (1개 함수)

- _db_admin_collect_overview (main.py:22301)

## pil (4개 함수)

- _compress_image_for_teams_upload (main.py:20589)
- _generate_app_icon (main.py:21323)
- closing_upload (main.py:34319)
- generate_qr_bytes (main.py:11628)

## product_lead_time (1개 함수)

- _process_lead_time_upload (main.py:36550)

## product_master (31개 함수)

- _cleanup_orphan_inventory (main.py:27345)
- _compute_purchase_order_candidates (main.py:23631)
- _compute_purchase_tracking_snapshot (main.py:36443)
- _compute_safety_recommendations (main.py:39441)
- _daily_stocktake_pm_map (main.py:7165)
- _demo_purchase_rows (main.py:493)
- _eod_alert_candidates (main.py:19035)
- _fetch_and_process_purchase_records_csv (main.py:36645)
- _item_cost_map (rollup_actuals.py:109)
- _po_get_unregistered_products (main.py:25901)
- _po_load_product_info (main.py:38644)
- _po_resolve_item_code (main.py:26634)
- _po_verify_build_context (main.py:38976)
- _process_product_master_csv_text (main.py:37365)
- _process_purchase_records_upload (main.py:36346)
- _set_manual_safety_override (main.py:26078)
- _set_min_safety_qty (main.py:26035)
- _set_order_cycle (main.py:26101)
- _stmt_products (main.py:41805)
- init_db (main.py:2419)
- is_item_consumable (main.py:181)
- purchase_order_product_master_bulk_apply (main.py:26360)
- purchase_order_product_master_bulk_save (main.py:26264)
- purchase_order_product_master_hide (main.py:26422)
- purchase_order_product_master_register_new (main.py:25968)
- purchase_order_product_master_save (main.py:26162)
- purchase_order_product_master_unhide_item (main.py:26445)
- purchase_order_product_master_upload (main.py:26534)
- purchase_order_product_settings_page (main.py:24781)
- purchase_order_settings_guide (main.py:25564)
- purchase_tracking_page (main.py:23199)

## psycopg2 (1개 함수)

- _capture_safety_stock_snapshot (main.py:24062)

## pull_requests (4개 함수)

- _create_pull_request (main.py:36898)
- cron_pull_request_complete (main.py:36982)
- cron_pull_request_pending (main.py:36951)
- master_pull_request_status (main.py:41282)

## purchase_approvals (2개 함수)

- cron_upload_purchase_approvals (main.py:37009)
- master_purchase_approvals_data (main.py:41307)

## purchase_order_monthly_exception (5개 함수)

- _compute_purchase_order_candidates (main.py:23631)
- purchase_order_monthly_exception_list (main.py:26645)
- purchase_order_monthly_exception_save (main.py:26665)
- purchase_order_product_settings_page (main.py:24781)
- purchase_order_settings_guide (main.py:25564)

## purchase_records (19개 함수)

- _compute_purchase_order_candidates (main.py:23631)
- _compute_purchase_tracking_snapshot (main.py:36443)
- _daily_stocktake_pm_map (main.py:7165)
- _eod_alert_candidates (main.py:19035)
- _fetch_and_process_purchase_records_csv (main.py:36645)
- _po_get_unregistered_products (main.py:25901)
- _process_purchase_records_upload (main.py:36346)
- _safety_stock_dormant_sweep (main.py:23530)
- _stmt_fetch_orders (main.py:41894)
- cron_check_external_data_freshness (main.py:37118)
- cron_fallback_status (main.py:37174)
- fetch_new_purchase_records_since (main.py:632)
- fetch_purchase_records (main.py:577)
- init_db (main.py:2419)
- master_cron_manage_page (main.py:40894)
- purchase_tracking_page (main.py:23199)
- purchase_tracking_status_export (main.py:27072)
- purchase_tracking_status_page (main.py:26739)
- recompute_month (rollup_actuals.py:134)

## purchase_tracking_snapshot (4개 함수)

- _compute_purchase_tracking_snapshot (main.py:36443)
- purchase_tracking_history_page (main.py:27185)
- purchase_tracking_status_export (main.py:27072)
- purchase_tracking_status_page (main.py:26739)

## push_notification_settings (4개 함수)

- push_get_settings (main.py:2213)
- push_subscribe (main.py:2158)
- push_update_settings (main.py:2235)
- send_push_notification (main.py:927)

## push_subscriptions (4개 함수)

- push_get_settings (main.py:2213)
- push_subscribe (main.py:2158)
- push_update_settings (main.py:2235)
- send_push_notification (main.py:927)

## pypdf (1개 함수)

- _stmt_parse_pdf (main.py:41727)

## pywebpush (1개 함수)

- send_push_notification (main.py:927)

## qna_answer (7개 함수)

- master_qna_answer (main.py:2130)
- master_qna_delete (main.py:2117)
- master_qna_detail (main.py:2030)
- qna_delete (main.py:1966)
- qna_detail_page (main.py:1783)
- qna_edit_form (main.py:1862)
- qna_edit_submit (main.py:1933)

## qna_post (10개 함수)

- master_qna_answer (main.py:2130)
- master_qna_delete (main.py:2117)
- master_qna_detail (main.py:2030)
- master_qna_list (main.py:1991)
- qna_delete (main.py:1966)
- qna_detail_page (main.py:1783)
- qna_edit_form (main.py:1862)
- qna_edit_submit (main.py:1933)
- qna_list_page (main.py:1622)
- qna_write_submit (main.py:1729)

## qr_init_log (2개 함수)

- qr_init_upload (main.py:38434)
- qr_init_upload_ajax (main.py:38368)

## raw_inventory (25개 함수)

- _capture_stock_snapshot_on_input (main.py:30157)
- _cleanup_orphan_inventory (main.py:27345)
- _eod_alert_candidates (main.py:19035)
- _fetch_and_process_s3_csv (main.py:27575)
- _po_get_unregistered_products (main.py:25901)
- _process_raw_upload (main.py:37922)
- _process_raw_upload_master (main.py:37745)
- _raw_inventory_map_asof (main.py:24159)
- _select_stocktake_items (main.py:27926)
- _sync_item_names_by_code (main.py:27294)
- _take_stock_snapshot (main.py:30201)
- cron_check_external_data_freshness (main.py:37118)
- cron_fallback_status (main.py:37174)
- dashboard (main.py:11049)
- fetch_raw_inventory (main.py:5670)
- master_cron_manage_page (main.py:40894)
- master_data_add (main.py:23054)
- master_data_upload (main.py:23102)
- master_page (main.py:21793)
- master_stocktake_detail_page (main.py:28177)
- purchase_tracking_status_export (main.py:27072)
- purchase_tracking_status_page (main.py:26739)
- raw_branch_page (main.py:38120)
- raw_upload_clear (main.py:38096)
- raw_upload_page (main.py:24654)

## raw_inventory_history (3개 함수)

- _fetch_and_process_s3_csv (main.py:27575)
- _raw_inventory_map_asof (main.py:24159)
- stock_closing_verify (main.py:6536)

## raw_inventory_sync_state (5개 함수)

- _fetch_and_process_s3_csv (main.py:27575)
- cron_check_external_data_freshness (main.py:37118)
- cron_fallback_status (main.py:37174)
- dashboard (main.py:11049)
- master_cron_manage_page (main.py:40894)

## receipt_entries (4개 함수)

- _closing_load_all (main.py:30771)
- _closing_save_receipt_groups (main.py:31596)
- closing_receipt_page (main.py:32803)
- closing_receipt_save (main.py:32851)

## receipt_entry_lines (4개 함수)

- _closing_load_all (main.py:30771)
- _closing_save_receipt_groups (main.py:31596)
- closing_receipt_page (main.py:32803)
- closing_receipt_save (main.py:32851)

## receipt_images (8개 함수)

- _receipt_ocr_backfill (main.py:34128)
- closing_image (main.py:34402)
- closing_image_delete (main.py:34993)
- closing_page (main.py:31991)
- closing_receipt_view (main.py:34937)
- closing_upload (main.py:34319)
- init_db (main.py:2419)
- receipt_ocr_image (main.py:34231)

## receipt_ocr_corrections (1개 함수)

- _closing_save_receipt_groups (main.py:31596)

## receipt_ocr_jobs (7개 함수)

- _receipt_ocr_backfill (main.py:34128)
- _receipt_ocr_enqueue (main.py:34117)
- closing_page (main.py:31991)
- closing_upload (main.py:34319)
- receipt_ocr_claim (main.py:34177)
- receipt_ocr_image (main.py:34231)
- receipt_ocr_result (main.py:34256)

## receipt_ocr_parser (1개 함수)

- _receipt_ocr_clean_payload (main.py:34147)

## receipt_ocr_results (2개 함수)

- _closing_receipt_ocr_prefill (main.py:31674)
- receipt_ocr_result (main.py:34256)

## rollup_actuals (3개 함수)

- _rollup_dirty_quietly (main.py:36232)
- _save_sales_rows (main.py:28977)
- cron_rollup_monthly_actuals (main.py:36293)

## rollup_dirty_month (2개 함수)

- mark_rollup_dirty (rollup_actuals.py:79)
- rollup_months (rollup_actuals.py:215)

## safety_stock (12개 함수)

- _compute_purchase_order_candidates (main.py:23631)
- _compute_safety_recommendations (main.py:39441)
- _eod_alert_candidates (main.py:19035)
- _po_get_unregistered_products (main.py:25901)
- _po_verify_build_context (main.py:38976)
- _safety_stock_dormant_sweep (main.py:23530)
- safety_stock_compare_apply (main.py:39894)
- safety_stock_delete (main.py:40569)
- safety_stock_delete_all (main.py:40590)
- safety_stock_page (main.py:40145)
- safety_stock_save (main.py:40469)
- safety_stock_upload (main.py:40506)

## safety_stock_change_log (1개 함수)

- safety_stock_compare_apply (main.py:39894)

## safety_stock_daily_snapshot (5개 함수)

- _capture_safety_stock_snapshot (main.py:24062)
- _safety_tracking_fetch (main.py:24232)
- _safety_tracking_summary (main.py:24307)
- init_db (main.py:2419)
- safety_stock_tracking_page (main.py:24326)

## safety_stock_dormant (1개 함수)

- _safety_stock_dormant_sweep (main.py:23530)

## sales_excluded_summary (4개 함수)

- _cleanup_sales_retention (main.py:29120)
- _known_excluded_names (main.py:28944)
- _save_sales_excluded (main.py:28954)
- _sync_sales_records (main.py:29048)

## sales_item_alias (2개 함수)

- _sales_alias_map (main.py:28888)
- init_db (main.py:2419)

## sales_records (13개 함수)

- _auto_safety_daily_stats (main.py:23588)
- _cleanup_sales_retention (main.py:29120)
- _compute_safety_recommendations (main.py:39441)
- _eod_alert_candidates (main.py:19035)
- _safety_compare_load (main.py:39547)
- _safety_stock_dormant_sweep (main.py:23530)
- _save_sales_rows (main.py:28977)
- _sc_day_flows (main.py:5835)
- _sync_sales_records (main.py:29048)
- cron_check_external_data_freshness (main.py:37118)
- cron_fallback_status (main.py:37174)
- master_cron_manage_page (main.py:40894)
- recompute_month (rollup_actuals.py:134)

## scan_log (12개 함수)

- _do_scan_and_log (main.py:12503)
- _sc_day_flows (main.py:5835)
- _scan_get_core (main.py:12269)
- _stock_closing_live_items (main.py:5696)
- _today_scan_out_map (main.py:51)
- dashboard (main.py:11049)
- master_sc_estimate_test (main.py:6823)
- scan_done (main.py:12534)
- scan_log_delete (main.py:21195)
- scan_log_delete_all (main.py:21223)
- scan_log_page (main.py:13180)
- scan_post (main.py:12782)

## scan_pending_confirm (3개 함수)

- _scan_get_core (main.py:12269)
- scan_confirm (main.py:12468)
- scan_dup (main.py:12361)

## scan_probe_log (1개 함수)

- scan_probe (main.py:12743)

## scan_view_log (2개 함수)

- _scan_log_view (main.py:12148)
- scan_done (main.py:12534)

## sessions (9개 함수)

- _view_as_readonly_guard (main.py:227)
- create_session (auth/login.py:342)
- delete_session (auth/login.py:415)
- get_session (auth/login.py:359)
- init_auth_db (auth/login.py:53)
- master_view_as (main.py:21750)
- master_view_as_exit (main.py:21775)
- my_security_enroll (main.py:5490)
- revoke_device (auth/device.py:279)

## set (34개 함수)

- _apply_hq_targets (main.py:73)
- _capture_safety_stock_snapshot (main.py:24062)
- _compute_purchase_tracking_snapshot (main.py:36443)
- _dst_write_counts (main.py:9097)
- _fetch_and_process_purchase_records_csv (main.py:36645)
- _fetch_and_process_s3_csv (main.py:27575)
- _freshness_should_alert (main.py:37100)
- _payment_upsert_cash_movement (main.py:30452)
- _process_lead_time_upload (main.py:36550)
- _process_product_master_csv_text (main.py:37365)
- _process_purchase_records_upload (main.py:36346)
- _process_raw_upload (main.py:37922)
- _process_raw_upload_master (main.py:37745)
- _process_vendor_master_csv_text (main.py:37611)
- _sales_rolling_set_status (main.py:29161)
- api_daily_stocktake_draft_post (main.py:9495)
- api_presence_heartbeat (main.py:9651)
- closing_cash_save (main.py:33145)
- cron_upload_purchase_approvals (main.py:37009)
- mark_rollup_dirty (rollup_actuals.py:79)
- master_data_add (main.py:23054)
- master_data_upload (main.py:23102)
- master_survey_target_list_upload (main.py:17306)
- notice_popup_dismiss (main.py:1135)
- purchase_order_product_master_save (main.py:26162)
- purchase_order_product_master_upload (main.py:26534)
- qr_init_upload (main.py:38434)
- qr_init_upload_ajax (main.py:38368)
- receipt_ocr_result (main.py:34256)
- safety_stock_compare_apply (main.py:39894)
- safety_stock_save (main.py:40469)
- safety_stock_upload (main.py:40506)
- statement_check_alias_save (main.py:43281)
- upsert_suffix (db.py:81)

## sqlite_master (1개 함수)

- init_db (main.py:2419)

## starlette (1개 함수)

- _ui_v2_html_inject (main.py:294)

## statement_item_map (8개 함수)

- _stmt_alias_rows (main.py:41832)
- _stmt_import_file (main.py:42905)
- statement_check_alias_delete (main.py:43311)
- statement_check_alias_save (main.py:43281)
- statement_check_alias_update (main.py:42861)
- statement_check_aliases_page (main.py:42718)
- statement_check_export (main.py:43130)
- statement_check_save (main.py:43182)

## statement_rows (7개 함수)

- _stmt_compare (main.py:41951)
- _stmt_import_file (main.py:42905)
- statement_check_delete (main.py:43329)
- statement_check_export (main.py:43130)
- statement_check_month_page (main.py:42553)
- statement_check_page (main.py:42532)
- statement_check_save (main.py:43182)

## statement_uploads (8개 함수)

- _stmt_compare (main.py:41951)
- _stmt_detail_html (main.py:42079)
- _stmt_import_file (main.py:42905)
- statement_check_delete (main.py:43329)
- statement_check_export (main.py:43130)
- statement_check_month_page (main.py:42553)
- statement_check_page (main.py:42532)
- statement_check_save (main.py:43182)

## stock_closing_lines (6개 함수)

- _capture_stock_reflect_record (main.py:36093)
- init_db (main.py:2419)
- master_sc_estimate_test (main.py:6823)
- stock_closing_page (main.py:6025)
- stock_closing_save (main.py:6987)
- stock_closing_verify (main.py:6536)

## stock_closing_saves (11개 함수)

- _sc_mismatch_branches (main.py:10640)
- _sc_missing_branches (main.py:10600)
- _take_stock_snapshot (main.py:30201)
- cron_closing_changes_capture (main.py:36132)
- init_db (main.py:2419)
- master_sc_estimate_test (main.py:6823)
- stock_closing_page (main.py:6025)
- stock_closing_request (main.py:10528)
- stock_closing_save (main.py:6987)
- stock_closing_status_page (main.py:10923)
- stock_closing_verify (main.py:6536)

## stock_daily_snapshot (4개 함수)

- _capture_stock_snapshot_on_input (main.py:30157)
- _stock_closing_live_items (main.py:5696)
- _take_stock_snapshot (main.py:30201)
- stock_closing_save (main.py:6987)

## stock_reflect_records (1개 함수)

- _capture_stock_reflect_record (main.py:36093)

## stocktake_excluded_items (1개 함수)

- _select_stocktake_items (main.py:27926)

## stocktake_record (8개 함수)

- master_stocktake_detail_page (main.py:28177)
- master_stocktake_page (main.py:28068)
- master_stocktake_result_delete (main.py:28664)
- master_stocktake_result_export (main.py:28685)
- master_stocktake_result_page (main.py:28441)
- master_stocktake_result_resubmit (main.py:28626)
- master_stocktake_result_update (main.py:28598)
- master_stocktake_save (main.py:28393)

## stocktake_selection (4개 함수)

- _select_stocktake_items (main.py:27926)
- master_stocktake_detail_page (main.py:28177)
- master_stocktake_page (main.py:28068)
- master_stocktake_result_page (main.py:28441)

## style (15개 함수)

- _my_security_page (main.py:5439)
- _security_page_html (main.py:21575)
- _stmt_detail_html (main.py:42079)
- _stmt_list_html (main.py:42418)
- daily_stocktake_guide (main.py:8769)
- daily_stocktake_page (main.py:7321)
- master_cron_manage_page (main.py:40894)
- master_custom_channel_page (main.py:18304)
- master_qna_list (main.py:1991)
- master_stocktake_result_page (main.py:28441)
- purchase_order_new_product_guide (main.py:25454)
- purchase_order_product_settings_page (main.py:24781)
- qna_list_page (main.py:1622)
- statement_check_aliases_page (main.py:42718)
- statement_check_month_page (main.py:42553)

## survey (17개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:18796)
- master_survey_answer_key_link (main.py:15939)
- master_survey_create (main.py:16066)
- master_survey_delete (main.py:16148)
- master_survey_duplicate (main.py:16159)
- master_survey_list_page (main.py:15628)
- master_survey_qr (main.py:15962)
- master_survey_questions_page (main.py:16240)
- master_survey_responses_export (main.py:17516)
- master_survey_responses_page (main.py:16990)
- master_survey_toggle (main.py:16103)
- master_survey_update_info (main.py:16116)
- survey_answer_key_page (main.py:15990)
- survey_edit_page (main.py:15352)
- survey_list_page (main.py:14608)
- survey_submit (main.py:15168)
- survey_write_page (main.py:14721)

## survey_answer (7개 함수)

- master_survey_question_delete (main.py:16968)
- master_survey_questions_page (main.py:16240)
- master_survey_responses_export (main.py:17516)
- master_survey_responses_page (main.py:16990)
- survey_edit_page (main.py:15352)
- survey_edit_submit (main.py:15570)
- survey_submit (main.py:15168)

## survey_question (14개 함수)

- master_survey_duplicate (main.py:16159)
- master_survey_list_page (main.py:15628)
- master_survey_question_delete (main.py:16968)
- master_survey_question_reorder (main.py:16863)
- master_survey_question_save (main.py:16787)
- master_survey_question_toggle (main.py:16954)
- master_survey_questions_page (main.py:16240)
- master_survey_responses_export (main.py:17516)
- master_survey_responses_page (main.py:16990)
- survey_answer_key_page (main.py:15990)
- survey_edit_page (main.py:15352)
- survey_edit_submit (main.py:15570)
- survey_submit (main.py:15168)
- survey_write_page (main.py:14721)

## survey_question_option (9개 함수)

- master_survey_duplicate (main.py:16159)
- master_survey_question_save (main.py:16787)
- master_survey_questions_page (main.py:16240)
- master_survey_responses_export (main.py:17516)
- master_survey_responses_page (main.py:16990)
- survey_answer_key_page (main.py:15990)
- survey_edit_page (main.py:15352)
- survey_submit (main.py:15168)
- survey_write_page (main.py:14721)

## survey_response (10개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:18796)
- master_survey_list_page (main.py:15628)
- master_survey_responses_delete (main.py:17497)
- master_survey_responses_export (main.py:17516)
- master_survey_responses_page (main.py:16990)
- master_survey_responses_request_resubmit (main.py:17286)
- survey_edit_page (main.py:15352)
- survey_edit_submit (main.py:15570)
- survey_list_page (main.py:14608)
- survey_submit (main.py:15168)

## survey_score_legend (4개 함수)

- master_survey_create (main.py:16066)
- master_survey_duplicate (main.py:16159)
- survey_edit_page (main.py:15352)
- survey_write_page (main.py:14721)

## survey_section (8개 함수)

- master_survey_duplicate (main.py:16159)
- master_survey_question_reorder (main.py:16863)
- master_survey_questions_page (main.py:16240)
- master_survey_section_delete (main.py:16941)
- master_survey_section_save (main.py:16909)
- survey_answer_key_page (main.py:15990)
- survey_edit_page (main.py:15352)
- survey_write_page (main.py:14721)

## survey_target_list (5개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:18796)
- master_survey_responses_export (main.py:17516)
- master_survey_responses_page (main.py:16990)
- master_survey_target_list_clear (main.py:17486)
- master_survey_target_list_upload (main.py:17306)

## system_settings (48개 함수)

- _apply_hq_targets (main.py:73)
- _cl_branch_on_set (main.py:35761)
- _cl_setting_on (main.py:35740)
- _cl_setting_set (main.py:35747)
- _compute_purchase_order_candidates (main.py:23631)
- _cron_failure_notifications_enabled (main.py:40650)
- _cron_job_enabled (main.py:40790)
- _cron_source_custom (main.py:40818)
- _freshness_should_alert (main.py:37100)
- _ns_teams_enabled (main.py:19787)
- _pagedesc_fetch (main.py:3995)
- _process_product_master_csv_text (main.py:37365)
- _process_vendor_master_csv_text (main.py:37611)
- _sales_rolling_set_status (main.py:29161)
- _sc_branch_on_set (main.py:10286)
- _sc_setting_on (main.py:10197)
- _sc_setting_text (main.py:10214)
- _scan_probe_enabled (main.py:12728)
- _select_stocktake_items (main.py:27926)
- _stocktake_send_announce (main.py:27875)
- api_page_desc (main.py:9615)
- closing_notify_toggle_branch_all (main.py:36027)
- column_defaults_save (main.py:3908)
- cron_check_new_purchase (main.py:18937)
- cron_check_qr_raw_mismatch (main.py:18875)
- cron_closing_reminder (main.py:36179)
- cron_fallback_status (main.py:37174)
- cron_send_eod_alert (main.py:19357)
- cron_send_unsubmitted_reminder (main.py:18723)
- cron_stock_closing_reminder (main.py:10859)
- master_cron_manage_page (main.py:40894)
- master_cron_manage_source_url (main.py:41371)
- master_cron_manage_toggle (main.py:41336)
- master_notification_settings_page (main.py:19716)
- master_teams_webhook_page (main.py:19902)
- master_test_eod_alert (main.py:19165)
- master_toggle_eod_alert (main.py:19242)
- master_toggle_eod_alert_test (main.py:19270)
- master_toggle_purchase_new_teams (main.py:19689)
- master_toggle_qr_raw_mismatch_teams (main.py:19662)

## tbody (1개 함수)

- _stmt_detail_html (main.py:42079)

## td (2개 함수)

- _closing_cash_html (main.py:31292)
- notice_list_page (main.py:986)

## teams_custom_channel (5개 함수)

- cron_send_scheduled_messages (main.py:18677)
- master_custom_channel_add (main.py:18548)
- master_custom_channel_broadcast (main.py:18584)
- master_custom_channel_delete (main.py:18568)
- master_custom_channel_page (main.py:18304)

## teams_draft_message (4개 함수)

- master_draft_delete (main.py:20864)
- master_draft_list (main.py:20822)
- master_draft_save (main.py:20836)
- master_teams_webhook_page (main.py:19902)

## teams_scheduled_message (11개 함수)

- cron_send_scheduled_messages (main.py:18677)
- master_branch_schedule_add (main.py:20734)
- master_branch_schedule_delete (main.py:20809)
- master_branch_schedule_edit (main.py:20784)
- master_branch_schedule_list (main.py:20759)
- master_branch_schedule_toggle (main.py:20772)
- master_custom_channel_page (main.py:18304)
- master_schedule_add (main.py:18614)
- master_schedule_delete (main.py:18663)
- master_schedule_toggle (main.py:18648)
- master_teams_webhook_page (main.py:19902)

## teams_send_log (3개 함수)

- master_webhook_send_log_page (main.py:17684)
- send_teams_notification (main.py:5598)
- send_teams_notification_to_url (main.py:5553)

## teams_webhook (3개 함수)

- master_teams_webhook_page (main.py:19902)
- master_teams_webhook_save (main.py:20554)
- send_teams_notification (main.py:5598)

## trusted_devices (11개 함수)

- _my_security_page (main.py:5439)
- _retire_same_named_active_devices (main.py:5200)
- active_device_count (auth/device.py:239)
- create_trusted_device (auth/device.py:186)
- device_counts_by_login (auth/device.py:249)
- get_device_by_token (auth/device.py:210)
- get_session (auth/login.py:359)
- list_devices (auth/device.py:270)
- my_security_revoke (main.py:5519)
- revoke_device (auth/device.py:279)
- touch_device (auth/device.py:227)

## urllib (22개 함수)

- _build_scan_url (main.py:11615)
- _closing_back_url (main.py:30718)
- _closing_branch_compare_html (main.py:31922)
- _sc_adjust_cell (main.py:5995)
- api_popose_po_export (main.py:10040)
- closing_cash_book_xlsx (main.py:33579)
- closing_changes_page (main.py:32477)
- closing_guide_file (main.py:34571)
- closing_image_delete (main.py:34993)
- closing_page (main.py:31991)
- master_daily_stocktake_export (main.py:9904)
- master_qr_generate_bulk (main.py:39353)
- master_survey_responses_export (main.py:17516)
- master_vendor_eval_export (main.py:14292)
- purchase_order_preview_export (main.py:38752)
- purchase_order_verify_export (main.py:39323)
- purchase_tracking_status_export (main.py:27072)
- safety_stock_compare_export (main.py:40041)
- safety_stock_compare_page (main.py:39698)
- safety_stock_tracking_export (main.py:24476)
- statement_check_export (main.py:43130)
- stock_closing_status_page (main.py:10923)

## vendor_evaluation_answer (8개 함수)

- eval_criteria_delete (main.py:21085)
- eval_criteria_option_delete (main.py:21148)
- master_vendor_eval_export (main.py:14292)
- master_vendor_eval_page (main.py:14042)
- vendor_eval_edit_page (main.py:13735)
- vendor_eval_edit_submit (main.py:13881)
- vendor_eval_history (main.py:13660)
- vendor_eval_submit (main.py:13589)

## vendor_evaluation_v2 (14개 함수)

- _vendor_eval_completed_target_count (main.py:373)
- master_vendor_eval_delete (main.py:14249)
- master_vendor_eval_delete_all (main.py:14267)
- master_vendor_eval_export (main.py:14292)
- master_vendor_eval_page (main.py:14042)
- master_vendor_eval_request_resubmit (main.py:14232)
- master_vendor_eval_summary (main.py:14356)
- vendor_eval_edit_page (main.py:13735)
- vendor_eval_edit_submit (main.py:13881)
- vendor_eval_history (main.py:13660)
- vendor_eval_page (main.py:13353)
- vendor_eval_reeval_next (main.py:13945)
- vendor_eval_reeval_start (main.py:13716)
- vendor_eval_submit (main.py:13589)

## vendor_master (8개 함수)

- _demo_purchase_rows (main.py:493)
- _process_vendor_master_csv_text (main.py:37611)
- _vendor_eval_target_vendor_count (main.py:366)
- init_db (main.py:2419)
- master_page (main.py:21793)
- vendor_master_add (main.py:14567)
- vendor_master_delete (main.py:14591)
- vendor_master_page (main.py:14471)
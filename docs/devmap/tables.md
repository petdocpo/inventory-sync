# 테이블별 사용 함수


## accounts (19개 함수)

- _create_device_auto_session (main.py:5429)
- _device_branch_choices (main.py:5320)
- _security_page_html (main.py:22418)
- add_branch (auth/login.py:170)
- authenticate (auth/login.py:282)
- auto_login (main.py:5752)
- delete_branch (auth/login.py:241)
- get_branches (auth/login.py:148)
- get_session (auth/login.py:359)
- init_auth_db (auth/login.py:53)
- master_notice_list (main.py:1209)
- master_security_issue_code (main.py:22582)
- master_stocktake_detail_page (main.py:29028)
- master_stocktake_page (main.py:28919)
- master_stocktake_result_page (main.py:29292)
- master_stocktake_result_resubmit (main.py:29477)
- master_stocktake_save (main.py:29244)
- master_view_as (main.py:22605)
- update_branch_account (auth/login.py:197)

## adjustment_log (5개 함수)

- _apply_hq_targets (main.py:73)
- adjust_delete_all_logs (main.py:13975)
- adjust_delete_logs (main.py:13948)
- adjust_get (main.py:13660)
- adjust_post (main.py:13911)

## auto_login_tokens (2개 함수)

- create_auto_login_token (auth/login.py:432)
- get_auto_login_info (auth/login.py:448)

## calendar (3개 함수)

- _cash_book_collect (main.py:34129)
- closing_cash_book_page (main.py:34310)
- closing_cash_book_xlsx (main.py:34432)

## cand (1개 함수)

- _po_get_unregistered_products (main.py:26752)

## cash_daily_movements (2개 함수)

- _closing_cash_carry (main.py:32026)
- _payment_upsert_cash_movement (main.py:31305)

## class (10개 함수)

- _closing_cash_html (main.py:32145)
- _po_verify_render_section (main.py:39958)
- closing_cash_book_page (main.py:34310)
- master_notice_detail (main.py:1432)
- master_notice_list (main.py:1209)
- notice_list_page (main.py:1031)
- purchase_order_product_settings_page (main.py:25632)
- safety_stock_compare_page (main.py:40565)
- safety_stock_page (main.py:41012)
- safety_stock_tracking_page (main.py:25177)

## closing_cash (5개 함수)

- _cash_book_collect (main.py:34129)
- _closing_cash_carry (main.py:32026)
- _closing_cash_load (main.py:32005)
- closing_cash_save (main.py:33998)
- closing_page (main.py:32844)

## closing_cash_lines (5개 함수)

- _cash_book_collect (main.py:34129)
- _closing_cash_carry (main.py:32026)
- _closing_cash_load (main.py:32005)
- closing_cash_save (main.py:33998)
- closing_page (main.py:32844)

## closing_change_records (1개 함수)

- _capture_closing_change_record (main.py:33307)

## closing_guide_files (4개 함수)

- _closing_guide_bar (main.py:32397)
- closing_guide_file (main.py:35424)
- closing_guide_upload (main.py:35288)
- closing_guide_view (main.py:35342)

## closing_issues (1개 함수)

- closing_save (main.py:34531)

## closing_memos (2개 함수)

- _closing_get_memos (main.py:31971)
- _closing_save_memo (main.py:31978)

## closing_row_orders (2개 함수)

- _closing_row_order (main.py:31695)
- closing_row_order_save (main.py:33843)

## closing_saves (8개 함수)

- _cl_notify_targets (main.py:36631)
- _closing_get_save (main.py:31962)
- _closing_verify_current (main.py:36096)
- _security_page_html (main.py:22418)
- closing_changes_page (main.py:33330)
- closing_page (main.py:32844)
- closing_save (main.py:34531)
- cron_closing_changes_capture (main.py:36985)

## collections (2개 함수)

- _capture_safety_stock_snapshot (main.py:24913)
- _closing_verify_day_diff (main.py:36130)

## cron_failure_log (3개 함수)

- _cron_last_failure (main.py:41741)
- cron_failure_log_page (main.py:41569)
- report_cron_failure (main.py:41531)

## daily_stocktake_drafts (4개 함수)

- api_daily_stocktake_draft_get (main.py:9893)
- api_daily_stocktake_draft_post (main.py:9933)
- daily_stocktake_close (main.py:9709)
- daily_stocktake_save (main.py:9653)

## daily_stocktake_lines (6개 함수)

- _dst_missing_items (main.py:9602)
- _dst_write_counts (main.py:9499)
- daily_stocktake_delete (main.py:10098)
- daily_stocktake_page (main.py:7541)
- init_db (main.py:2464)
- master_daily_stocktake_export (main.py:10427)

## daily_stocktake_saves (10개 함수)

- _dst_get_or_create_save (main.py:9474)
- _dst_write_counts (main.py:9499)
- api_daily_stocktake_status (main.py:9841)
- daily_stocktake_close (main.py:9709)
- daily_stocktake_delete (main.py:10098)
- daily_stocktake_page (main.py:7541)
- daily_stocktake_reopen (main.py:9792)
- init_db (main.py:2464)
- master_daily_stocktake_export (main.py:10427)
- master_daily_stocktake_page (main.py:10246)

## data (17개 함수)

- _closing_branch_compare_html (main.py:32775)
- _closing_receipt_form_html (main.py:33613)
- _closing_verify_compare_html (main.py:32696)
- closing_changes_page (main.py:33330)
- closing_page (main.py:32844)
- closing_payments_page (main.py:35893)
- closing_verify_page (main.py:36205)
- closing_verify_preview (main.py:36260)
- daily_stocktake_page (main.py:7541)
- daily_stocktake_test (main.py:9253)
- master_daily_stocktake_page (main.py:10246)
- purchase_order_preview_page (main.py:25368)
- purchase_order_settings_guide (main.py:26415)
- stock_closing_page (main.py:6245)
- stock_closing_status_page (main.py:11446)
- stock_closing_verify (main.py:6756)
- stock_closing_verify_sample (main.py:6977)

## datetime (95개 함수)

- _auto_safety_daily_stats (main.py:24439)
- _backfill_safety_stock_snapshots (main.py:25052)
- _capture_closing_change_record (main.py:33307)
- _capture_stock_reflect_record (main.py:36946)
- _capture_stock_snapshot_on_input (main.py:31010)
- _cash_book_collect (main.py:34129)
- _cleanup_orphan_inventory (main.py:28196)
- _cleanup_sales_retention (main.py:29971)
- _closing_cash_carry (main.py:32026)
- _closing_cash_html (main.py:32145)
- _compute_purchase_tracking_snapshot (main.py:37298)
- _compute_safety_recommendations (main.py:40308)
- _db_admin_collect_overview (main.py:23150)
- _demo_purchase_rows (main.py:537)
- _dst_validate_common (main.py:9623)
- _eod_alert_candidates (main.py:19878)
- _fallback_sweep_stale (main.py:28411)
- _fetch_and_process_purchase_records_csv (main.py:37502)
- _hours_ago (main.py:41752)
- _hq_today (main.py:68)
- _kst_now (main.py:39498)
- _kst_today (main.py:14178)
- _now (auth/device.py:25)
- _payment_backfill_snapshots (main.py:31518)
- _payment_cleanup_old_records (main.py:30639)
- _payment_freshness (main.py:30522)
- _payment_parse_kst_ts (main.py:30822)
- _payment_parse_s3_lm (main.py:30833)
- _payment_refresh_start_snapshot (main.py:31359)
- _receipt_ocr_backfill (main.py:34981)
- _safety_compare_load (main.py:40414)
- _safety_stock_dormant_sweep (main.py:24381)
- _sales_rolling_dates (main.py:30001)
- _sc_day_flows (main.py:6055)
- _sc_match_flows (main.py:6122)
- _scan_confirm_core (main.py:13154)
- _scan_get_core (main.py:12850)
- _scan_speed_hit (main.py:13343)
- _security_page_html (main.py:22418)
- _select_stocktake_items (main.py:28777)

## device_auth_pending (4개 함수)

- consume_pending_login (auth/device.py:320)
- create_pending_login (auth/device.py:292)
- get_pending_login (auth/device.py:308)
- increment_pending_attempt (auth/device.py:327)

## device_registration_codes (2개 함수)

- create_registration_code (auth/device.py:133)
- verify_registration_code (auth/device.py:152)

## email (3개 함수)

- _payment_freshness (main.py:30522)
- _payment_parse_s3_lm (main.py:30833)
- send_email (main.py:41475)

## eod_alert_exclusion (4개 함수)

- _eod_alert_candidates (main.py:19878)
- purchase_order_eod_exception_list (main.py:27550)
- purchase_order_eod_exception_save (main.py:27564)
- purchase_order_product_settings_page (main.py:25632)

## eod_alert_log (2개 함수)

- _eod_alert_candidates (main.py:19878)
- cron_send_eod_alert (main.py:20200)

## eval_criteria (11개 함수)

- eval_criteria_add (main.py:21883)
- eval_criteria_delete (main.py:21928)
- eval_criteria_option_add (main.py:21965)
- eval_criteria_page (main.py:21723)
- eval_criteria_toggle (main.py:21951)
- eval_criteria_update_info (main.py:21907)
- master_vendor_eval_export (main.py:15124)
- master_vendor_eval_page (main.py:14874)
- vendor_eval_edit_page (main.py:14567)
- vendor_eval_history (main.py:14492)
- vendor_eval_page (main.py:14185)

## eval_criteria_option (8개 함수)

- eval_criteria_option_add (main.py:21965)
- eval_criteria_option_delete (main.py:21991)
- eval_criteria_option_edit (main.py:22017)
- eval_criteria_page (main.py:21723)
- vendor_eval_edit_page (main.py:14567)
- vendor_eval_edit_submit (main.py:14713)
- vendor_eval_page (main.py:14185)
- vendor_eval_submit (main.py:14421)

## fallback_payloads (8개 함수)

- _fallback_discard (main.py:28396)
- _fallback_peek (main.py:28379)
- _fallback_put (main.py:28345)
- _fallback_sweep_stale (main.py:28411)
- _fallback_take (main.py:28360)
- _payment_live_local_health (main.py:30587)
- cron_fallback_status (main.py:38031)
- master_cron_manage_page (main.py:41761)

## fastapi (39개 함수)

- _dst_draft_scope (main.py:9873)
- _dst_parse_counts (main.py:9419)
- _dst_parse_locs (main.py:9447)
- _dst_validate_common (main.py:9623)
- _generate_app_icon (main.py:22166)
- api_daily_stocktake_draft_get (main.py:9893)
- api_daily_stocktake_draft_post (main.py:9933)
- api_daily_stocktake_status (main.py:9841)
- api_page_desc (main.py:10138)
- api_presence_heartbeat (main.py:10174)
- api_presence_list (main.py:10219)
- closing_guide_file (main.py:35424)
- closing_guide_official (main.py:35410)
- closing_image (main.py:35255)
- closing_notify_toggle (main.py:36833)
- closing_notify_toggle_branch (main.py:36858)
- closing_notify_toggle_branch_all (main.py:36880)
- closing_reminder_test (main.py:36915)
- daily_stocktake_close (main.py:9709)
- daily_stocktake_delete (main.py:10098)
- daily_stocktake_reopen (main.py:9792)
- daily_stocktake_save (main.py:9653)
- inquiry_photo (main.py:35755)
- pwa_manifest (main.py:22088)
- pwa_service_worker (main.py:22105)
- qr_download (main.py:12280)
- scan_probe (main.py:13575)
- stock_closing_notify_desc (main.py:10921)
- stock_closing_notify_toggle (main.py:10885)
- stock_closing_notify_toggle_branch (main.py:10952)
- stock_closing_notify_toggle_branch_all (main.py:11014)
- stock_closing_reminder_test (main.py:11344)
- stock_closing_request (main.py:11051)
- stock_closing_request_test (main.py:11306)
- stock_closing_save (main.py:7207)
- ui_fonts (main.py:22336)
- ui_mock_preview (main.py:22196)
- ui_preview (main.py:22238)
- ui_v2_css (main.py:22229)

## hq_bonus_log (2개 함수)

- _apply_hq_targets (main.py:73)
- init_db (main.py:2464)

## html (54개 함수)

- _cash_book_rows_html (main.py:34265)
- _cl_notify_panel (main.py:36765)
- _closing_box (main.py:32828)
- _closing_branch_compare_html (main.py:32775)
- _closing_cash_html (main.py:32145)
- _closing_compare_table_html (main.py:32580)
- _closing_guide_bar (main.py:32397)
- _closing_receipt_form_html (main.py:33613)
- _closing_stat_chip (main.py:31591)
- _closing_status_card (main.py:31581)
- _closing_verify_compare_html (main.py:32696)
- _closing_verify_example_html (main.py:36183)
- _device_profile_form_fields (main.py:5388)
- _device_verify_html (main.py:5591)
- _my_security_page (main.py:5653)
- _po_verify_export_form_html (main.py:40030)
- _po_verify_page_html (main.py:39992)
- _po_verify_render_section (main.py:39958)
- _purchase_record_status_badge (main.py:701)
- _security_page_html (main.py:22418)
- adjust_get (main.py:13660)
- closing_cash_book_page (main.py:34310)
- closing_changes_page (main.py:33330)
- closing_guide_view (main.py:35342)
- closing_page (main.py:32844)
- closing_payments_page (main.py:35893)
- closing_receipt_view (main.py:35790)
- closing_verify_page (main.py:36205)
- closing_verify_preview (main.py:36260)
- dashboard (main.py:11572)
- inquiry_page (main.py:35467)
- inventory_page (main.py:11882)
- master_cron_manage_page (main.py:41761)
- master_data_page (main.py:23732)
- master_inquiries_page (main.py:35644)
- master_login_history_page (main.py:18624)
- master_stocktake_result_page (main.py:29292)
- master_survey_responses_page (main.py:17822)
- master_vendor_eval_page (main.py:14874)
- master_webhook_send_log_page (main.py:18516)

## id (3개 함수)

- _stmt_detail_html (main.py:42946)
- master_db_admin_page (main.py:23494)
- purchase_tracking_status_page (main.py:27590)

## if (7개 함수)

- _capture_stock_reflect_record (main.py:36946)
- _ensure_closing_change_records (main.py:33298)
- cron_cleanup_old_data (main.py:820)
- ensure_rollup_tables (rollup_actuals.py:18)
- init_auth_db (auth/login.py:53)
- init_db (main.py:2464)
- init_device_auth_db (auth/device.py:54)

## in (3개 함수)

- _db_admin_build_metric_jobs (main.py:23072)
- _db_admin_collect_overview (main.py:23150)
- cron_cleanup_old_data (main.py:820)

## information_schema (1개 함수)

- _db_admin_collect_overview (main.py:23150)

## input (2개 함수)

- _closing_cash_html (main.py:32145)
- purchase_order_product_settings_page (main.py:25632)

## inquiries (5개 함수)

- inquiry_page (main.py:35467)
- inquiry_photo (main.py:35755)
- inquiry_submit (main.py:35550)
- master_inquiries_page (main.py:35644)
- master_inquiries_read (main.py:35729)

## inquiry_photos (3개 함수)

- inquiry_photo (main.py:35755)
- inquiry_submit (main.py:35550)
- master_inquiries_page (main.py:35644)

## inventory (23개 함수)

- _adjust_quantity_with_conn (main.py:12625)
- _capture_stock_snapshot_on_input (main.py:31010)
- _cleanup_orphan_inventory (main.py:28196)
- _daily_stocktake_items (main.py:7460)
- _dst_base_version (main.py:7438)
- _fetch_and_process_s3_csv (main.py:28426)
- _process_raw_upload (main.py:38781)
- _process_raw_upload_master (main.py:38602)
- _safety_stock_dormant_sweep (main.py:24381)
- _stock_closing_live_items (main.py:5916)
- _take_stock_snapshot (main.py:31054)
- api_qty (main.py:13990)
- cron_check_qr_raw_mismatch (main.py:19718)
- dashboard (main.py:11572)
- inventory_delete_selected (main.py:12048)
- inventory_page (main.py:11882)
- master_data_add (main.py:23903)
- master_data_upload (main.py:23951)
- master_stocktake_detail_page (main.py:29028)
- master_test_qr_raw_mismatch (main.py:20384)
- qr_init_upload (main.py:39297)
- qr_init_upload_ajax (main.py:39229)
- voice_aliases_page (main.py:10013)

## inventory_orphan_cleanup_log (2개 함수)

- _cleanup_orphan_inventory (main.py:28196)
- _log_row (main.py:28280)

## io (5개 함수)

- master_stocktake_result_export (main.py:29536)
- master_survey_target_list_upload (main.py:18138)
- purchase_order_product_master_upload (main.py:27385)
- safety_stock_compare_export (main.py:40908)
- safety_stock_upload (main.py:41373)

## items (22개 함수)

- _adjust_quantity_with_conn (main.py:12625)
- _demo_purchase_rows (main.py:537)
- _do_scan_and_log (main.py:13294)
- _fetch_and_process_s3_csv (main.py:28426)
- _process_raw_upload (main.py:38781)
- _process_raw_upload_master (main.py:38602)
- _scan_get_core (main.py:12850)
- adjust_get (main.py:13660)
- adjust_post (main.py:13911)
- generate_qr_image (main.py:12326)
- is_item_consumable (main.py:181)
- master_data_add (main.py:23903)
- master_data_delete_all (main.py:24038)
- master_data_delete_selected (main.py:24017)
- master_data_page (main.py:23732)
- master_data_upload (main.py:23951)
- master_page (main.py:22648)
- master_qr_generate_bulk (main.py:40220)
- qr_download (main.py:12280)
- qr_page (main.py:12349)
- scan_dup (main.py:12957)
- scan_post (main.py:13614)

## l (1개 함수)

- _sync_item_names_by_code (main.py:28145)

## login_history (2개 함수)

- create_session (auth/login.py:342)
- master_login_history_page (main.py:18624)

## login_security (1개 함수)

- authenticate (auth/login.py:282)

## menu_permission (3개 함수)

- get_menu_permissions (auth/login.py:467)
- has_menu_permission (auth/login.py:454)
- set_menu_permission (auth/login.py:478)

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

- _build_po_verify_excel (main.py:40048)
- _build_purchase_order_excel (main.py:39528)
- _parse_sales_xlsx (main.py:30156)
- master_daily_stocktake_export (main.py:10427)
- master_stocktake_result_export (main.py:29536)
- master_survey_responses_export (main.py:18348)
- master_vendor_eval_export (main.py:15124)
- purchase_tracking_status_export (main.py:27923)
- safety_stock_compare_export (main.py:40908)
- statement_check_export (main.py:44011)

## order_cycle_vendor_rule (4개 함수)

- _compute_purchase_order_candidates (main.py:24482)
- purchase_order_product_settings_page (main.py:25632)
- purchase_order_vendor_rule_delete (main.py:27369)
- purchase_order_vendor_rule_save (main.py:27320)

## order_policy (1개 함수)

- _parse_order_cycle (main.py:26913)

## page_presence (2개 함수)

- api_presence_heartbeat (main.py:10174)
- api_presence_list (main.py:10219)

## payment_day_snapshots (9개 함수)

- _closing_load_all (main.py:31624)
- _payment_available_branch_names (main.py:31511)
- _payment_available_dates (main.py:31504)
- _payment_insert_snapshot (main.py:31319)
- _payment_refresh_start_snapshot (main.py:31359)
- _payment_rows_for_date (main.py:31465)
- _payment_snapshot_row (main.py:31336)
- _security_page_html (main.py:22418)
- cron_backfill_payment_snapshots (main.py:917)

## payment_records (23개 함수)

- _cash_book_collect (main.py:34129)
- _cl_notify_panel (main.py:36765)
- _cl_notify_targets (main.py:36631)
- _closing_cash_carry (main.py:32026)
- _closing_guess_guardians (main.py:31909)
- _closing_load_all (main.py:31624)
- _closing_mslot_groups (main.py:32674)
- _closing_payment_fingerprint (main.py:31732)
- _closing_resolve_branch (main.py:31604)
- _closing_verify_current (main.py:36096)
- _payment_available_branch_names (main.py:31511)
- _payment_available_dates (main.py:31504)
- _payment_backfill_snapshots (main.py:31518)
- _payment_capture_start_snapshot (main.py:31411)
- _payment_cleanup_old_records (main.py:30639)
- _payment_create_final_snapshots (main.py:31426)
- _payment_live_rows (main.py:31277)
- _payment_rows_for_date (main.py:31465)
- _save_payment_rows (main.py:30437)
- closing_changes_page (main.py:33330)
- closing_page (main.py:32844)
- cron_backfill_payment_snapshots (main.py:917)
- master_cron_manage_page (main.py:41761)

## payment_slot_state (1개 함수)

- _save_payment_rows (main.py:30437)

## payment_sync_log (9개 함수)

- _payment_cleanup_old_records (main.py:30639)
- _payment_live_local_health (main.py:30587)
- _payment_log_insert (main.py:30567)
- _payment_prev_success (main.py:30503)
- closing_page (main.py:32844)
- closing_verify_page (main.py:36205)
- cron_check_external_data_freshness (main.py:37975)
- cron_fallback_status (main.py:38031)
- master_cron_manage_page (main.py:41761)

## permission_template (2개 함수)

- get_permission_templates (auth/login.py:489)
- save_permission_template (auth/login.py:510)

## permission_template_item (2개 함수)

- get_template_items (auth/login.py:499)
- save_permission_template (auth/login.py:510)

## pg_stat_user_tables (1개 함수)

- _db_admin_collect_overview (main.py:23150)

## pil (4개 함수)

- _compress_image_for_teams_upload (main.py:21432)
- _generate_app_icon (main.py:22166)
- closing_upload (main.py:35172)
- generate_qr_bytes (main.py:12187)

## product_lead_time (1개 함수)

- _process_lead_time_upload (main.py:37405)

## product_master (31개 함수)

- _cleanup_orphan_inventory (main.py:28196)
- _compute_purchase_order_candidates (main.py:24482)
- _compute_purchase_tracking_snapshot (main.py:37298)
- _compute_safety_recommendations (main.py:40308)
- _daily_stocktake_pm_map (main.py:7385)
- _demo_purchase_rows (main.py:537)
- _eod_alert_candidates (main.py:19878)
- _fetch_and_process_purchase_records_csv (main.py:37502)
- _item_cost_map (rollup_actuals.py:109)
- _po_get_unregistered_products (main.py:26752)
- _po_load_product_info (main.py:39509)
- _po_resolve_item_code (main.py:27485)
- _po_verify_build_context (main.py:39841)
- _process_product_master_csv_text (main.py:38222)
- _process_purchase_records_upload (main.py:37199)
- _set_manual_safety_override (main.py:26929)
- _set_min_safety_qty (main.py:26886)
- _set_order_cycle (main.py:26952)
- _stmt_products (main.py:42672)
- init_db (main.py:2464)
- is_item_consumable (main.py:181)
- purchase_order_product_master_bulk_apply (main.py:27211)
- purchase_order_product_master_bulk_save (main.py:27115)
- purchase_order_product_master_hide (main.py:27273)
- purchase_order_product_master_register_new (main.py:26819)
- purchase_order_product_master_save (main.py:27013)
- purchase_order_product_master_unhide_item (main.py:27296)
- purchase_order_product_master_upload (main.py:27385)
- purchase_order_product_settings_page (main.py:25632)
- purchase_order_settings_guide (main.py:26415)
- purchase_tracking_page (main.py:24050)

## product_voice_alias (2개 함수)

- _voice_alias_map (main.py:9586)
- voice_aliases_save (main.py:10058)

## psycopg2 (1개 함수)

- _capture_safety_stock_snapshot (main.py:24913)

## pull_requests (4개 함수)

- _create_pull_request (main.py:37755)
- cron_pull_request_complete (main.py:37839)
- cron_pull_request_pending (main.py:37808)
- master_pull_request_status (main.py:42149)

## purchase_approvals (2개 함수)

- cron_upload_purchase_approvals (main.py:37866)
- master_purchase_approvals_data (main.py:42174)

## purchase_order_monthly_exception (5개 함수)

- _compute_purchase_order_candidates (main.py:24482)
- purchase_order_monthly_exception_list (main.py:27496)
- purchase_order_monthly_exception_save (main.py:27516)
- purchase_order_product_settings_page (main.py:25632)
- purchase_order_settings_guide (main.py:26415)

## purchase_records (19개 함수)

- _compute_purchase_order_candidates (main.py:24482)
- _compute_purchase_tracking_snapshot (main.py:37298)
- _daily_stocktake_pm_map (main.py:7385)
- _eod_alert_candidates (main.py:19878)
- _fetch_and_process_purchase_records_csv (main.py:37502)
- _po_get_unregistered_products (main.py:26752)
- _process_purchase_records_upload (main.py:37199)
- _safety_stock_dormant_sweep (main.py:24381)
- _stmt_fetch_orders (main.py:42761)
- cron_check_external_data_freshness (main.py:37975)
- cron_fallback_status (main.py:38031)
- fetch_new_purchase_records_since (main.py:676)
- fetch_purchase_records (main.py:621)
- init_db (main.py:2464)
- master_cron_manage_page (main.py:41761)
- purchase_tracking_page (main.py:24050)
- purchase_tracking_status_export (main.py:27923)
- purchase_tracking_status_page (main.py:27590)
- recompute_month (rollup_actuals.py:134)

## purchase_tracking_snapshot (4개 함수)

- _compute_purchase_tracking_snapshot (main.py:37298)
- purchase_tracking_history_page (main.py:28036)
- purchase_tracking_status_export (main.py:27923)
- purchase_tracking_status_page (main.py:27590)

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

- _stmt_parse_pdf (main.py:42594)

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

- qr_init_upload (main.py:39297)
- qr_init_upload_ajax (main.py:39229)

## raw_inventory (25개 함수)

- _capture_stock_snapshot_on_input (main.py:31010)
- _cleanup_orphan_inventory (main.py:28196)
- _eod_alert_candidates (main.py:19878)
- _fetch_and_process_s3_csv (main.py:28426)
- _po_get_unregistered_products (main.py:26752)
- _process_raw_upload (main.py:38781)
- _process_raw_upload_master (main.py:38602)
- _raw_inventory_map_asof (main.py:25010)
- _select_stocktake_items (main.py:28777)
- _sync_item_names_by_code (main.py:28145)
- _take_stock_snapshot (main.py:31054)
- cron_check_external_data_freshness (main.py:37975)
- cron_fallback_status (main.py:38031)
- dashboard (main.py:11572)
- fetch_raw_inventory (main.py:5890)
- master_cron_manage_page (main.py:41761)
- master_data_add (main.py:23903)
- master_data_upload (main.py:23951)
- master_page (main.py:22648)
- master_stocktake_detail_page (main.py:29028)
- purchase_tracking_status_export (main.py:27923)
- purchase_tracking_status_page (main.py:27590)
- raw_branch_page (main.py:38981)
- raw_upload_clear (main.py:38957)
- raw_upload_page (main.py:25505)

## raw_inventory_history (3개 함수)

- _fetch_and_process_s3_csv (main.py:28426)
- _raw_inventory_map_asof (main.py:25010)
- stock_closing_verify (main.py:6756)

## raw_inventory_sync_state (5개 함수)

- _fetch_and_process_s3_csv (main.py:28426)
- cron_check_external_data_freshness (main.py:37975)
- cron_fallback_status (main.py:38031)
- dashboard (main.py:11572)
- master_cron_manage_page (main.py:41761)

## receipt_entries (4개 함수)

- _closing_load_all (main.py:31624)
- _closing_save_receipt_groups (main.py:32449)
- closing_receipt_page (main.py:33656)
- closing_receipt_save (main.py:33704)

## receipt_entry_lines (4개 함수)

- _closing_load_all (main.py:31624)
- _closing_save_receipt_groups (main.py:32449)
- closing_receipt_page (main.py:33656)
- closing_receipt_save (main.py:33704)

## receipt_images (8개 함수)

- _receipt_ocr_backfill (main.py:34981)
- closing_image (main.py:35255)
- closing_image_delete (main.py:35846)
- closing_page (main.py:32844)
- closing_receipt_view (main.py:35790)
- closing_upload (main.py:35172)
- init_db (main.py:2464)
- receipt_ocr_image (main.py:35084)

## receipt_ocr_corrections (1개 함수)

- _closing_save_receipt_groups (main.py:32449)

## receipt_ocr_jobs (7개 함수)

- _receipt_ocr_backfill (main.py:34981)
- _receipt_ocr_enqueue (main.py:34970)
- closing_page (main.py:32844)
- closing_upload (main.py:35172)
- receipt_ocr_claim (main.py:35030)
- receipt_ocr_image (main.py:35084)
- receipt_ocr_result (main.py:35109)

## receipt_ocr_parser (1개 함수)

- _receipt_ocr_clean_payload (main.py:35000)

## receipt_ocr_results (2개 함수)

- _closing_receipt_ocr_prefill (main.py:32527)
- receipt_ocr_result (main.py:35109)

## rollup_actuals (3개 함수)

- _rollup_dirty_quietly (main.py:37085)
- _save_sales_rows (main.py:29828)
- cron_rollup_monthly_actuals (main.py:37146)

## rollup_dirty_month (2개 함수)

- mark_rollup_dirty (rollup_actuals.py:79)
- rollup_months (rollup_actuals.py:215)

## safety_stock (12개 함수)

- _compute_purchase_order_candidates (main.py:24482)
- _compute_safety_recommendations (main.py:40308)
- _eod_alert_candidates (main.py:19878)
- _po_get_unregistered_products (main.py:26752)
- _po_verify_build_context (main.py:39841)
- _safety_stock_dormant_sweep (main.py:24381)
- safety_stock_compare_apply (main.py:40761)
- safety_stock_delete (main.py:41436)
- safety_stock_delete_all (main.py:41457)
- safety_stock_page (main.py:41012)
- safety_stock_save (main.py:41336)
- safety_stock_upload (main.py:41373)

## safety_stock_change_log (1개 함수)

- safety_stock_compare_apply (main.py:40761)

## safety_stock_daily_snapshot (5개 함수)

- _capture_safety_stock_snapshot (main.py:24913)
- _safety_tracking_fetch (main.py:25083)
- _safety_tracking_summary (main.py:25158)
- init_db (main.py:2464)
- safety_stock_tracking_page (main.py:25177)

## safety_stock_dormant (1개 함수)

- _safety_stock_dormant_sweep (main.py:24381)

## sales_excluded_summary (4개 함수)

- _cleanup_sales_retention (main.py:29971)
- _known_excluded_names (main.py:29795)
- _save_sales_excluded (main.py:29805)
- _sync_sales_records (main.py:29899)

## sales_item_alias (2개 함수)

- _sales_alias_map (main.py:29739)
- init_db (main.py:2464)

## sales_records (13개 함수)

- _auto_safety_daily_stats (main.py:24439)
- _cleanup_sales_retention (main.py:29971)
- _compute_safety_recommendations (main.py:40308)
- _eod_alert_candidates (main.py:19878)
- _safety_compare_load (main.py:40414)
- _safety_stock_dormant_sweep (main.py:24381)
- _save_sales_rows (main.py:29828)
- _sc_day_flows (main.py:6055)
- _sync_sales_records (main.py:29899)
- cron_check_external_data_freshness (main.py:37975)
- cron_fallback_status (main.py:38031)
- master_cron_manage_page (main.py:41761)
- recompute_month (rollup_actuals.py:134)

## scan_log (14개 함수)

- _do_scan_and_log (main.py:13294)
- _sc_day_flows (main.py:6055)
- _scan_confirm_core (main.py:13154)
- _scan_get_core (main.py:12850)
- _scan_speed_hit (main.py:13343)
- _stock_closing_live_items (main.py:5916)
- _today_scan_out_map (main.py:51)
- dashboard (main.py:11572)
- master_sc_estimate_test (main.py:7043)
- scan_done (main.py:13366)
- scan_log_delete (main.py:22038)
- scan_log_delete_all (main.py:22066)
- scan_log_page (main.py:14012)
- scan_post (main.py:13614)

## scan_pending_confirm (4개 함수)

- _scan_confirm_core (main.py:13154)
- _scan_get_core (main.py:12850)
- init_db (main.py:2464)
- scan_dup (main.py:12957)

## scan_probe_log (1개 함수)

- scan_probe (main.py:13575)

## scan_view_log (2개 함수)

- _scan_log_view (main.py:12729)
- scan_done (main.py:13366)

## sessions (9개 함수)

- _view_as_readonly_guard (main.py:237)
- create_session (auth/login.py:342)
- delete_session (auth/login.py:425)
- get_session (auth/login.py:359)
- init_auth_db (auth/login.py:53)
- master_view_as (main.py:22605)
- master_view_as_exit (main.py:22630)
- my_security_enroll (main.py:5710)
- revoke_device (auth/device.py:279)

## set (34개 함수)

- _apply_hq_targets (main.py:73)
- _capture_safety_stock_snapshot (main.py:24913)
- _compute_purchase_tracking_snapshot (main.py:37298)
- _dst_write_counts (main.py:9499)
- _fetch_and_process_purchase_records_csv (main.py:37502)
- _fetch_and_process_s3_csv (main.py:28426)
- _freshness_should_alert (main.py:37957)
- _payment_upsert_cash_movement (main.py:31305)
- _process_lead_time_upload (main.py:37405)
- _process_product_master_csv_text (main.py:38222)
- _process_purchase_records_upload (main.py:37199)
- _process_raw_upload (main.py:38781)
- _process_raw_upload_master (main.py:38602)
- _process_vendor_master_csv_text (main.py:38468)
- _sales_rolling_set_status (main.py:30012)
- api_daily_stocktake_draft_post (main.py:9933)
- api_presence_heartbeat (main.py:10174)
- closing_cash_save (main.py:33998)
- cron_upload_purchase_approvals (main.py:37866)
- mark_rollup_dirty (rollup_actuals.py:79)
- master_data_add (main.py:23903)
- master_data_upload (main.py:23951)
- master_survey_target_list_upload (main.py:18138)
- notice_popup_dismiss (main.py:1180)
- purchase_order_product_master_save (main.py:27013)
- purchase_order_product_master_upload (main.py:27385)
- qr_init_upload (main.py:39297)
- qr_init_upload_ajax (main.py:39229)
- receipt_ocr_result (main.py:35109)
- safety_stock_compare_apply (main.py:40761)
- safety_stock_save (main.py:41336)
- safety_stock_upload (main.py:41373)
- statement_check_alias_save (main.py:44162)
- upsert_suffix (db.py:81)

## sqlite_master (1개 함수)

- init_db (main.py:2464)

## starlette (1개 함수)

- _ui_v2_html_inject (main.py:338)

## statement_item_map (8개 함수)

- _stmt_alias_rows (main.py:42699)
- _stmt_import_file (main.py:43772)
- statement_check_alias_delete (main.py:44192)
- statement_check_alias_save (main.py:44162)
- statement_check_alias_update (main.py:43728)
- statement_check_aliases_page (main.py:43585)
- statement_check_export (main.py:44011)
- statement_check_save (main.py:44063)

## statement_rows (7개 함수)

- _stmt_compare (main.py:42818)
- _stmt_import_file (main.py:43772)
- statement_check_delete (main.py:44210)
- statement_check_export (main.py:44011)
- statement_check_month_page (main.py:43420)
- statement_check_page (main.py:43399)
- statement_check_save (main.py:44063)

## statement_uploads (8개 함수)

- _stmt_compare (main.py:42818)
- _stmt_detail_html (main.py:42946)
- _stmt_import_file (main.py:43772)
- statement_check_delete (main.py:44210)
- statement_check_export (main.py:44011)
- statement_check_month_page (main.py:43420)
- statement_check_page (main.py:43399)
- statement_check_save (main.py:44063)

## stock_closing_lines (6개 함수)

- _capture_stock_reflect_record (main.py:36946)
- init_db (main.py:2464)
- master_sc_estimate_test (main.py:7043)
- stock_closing_page (main.py:6245)
- stock_closing_save (main.py:7207)
- stock_closing_verify (main.py:6756)

## stock_closing_saves (11개 함수)

- _sc_mismatch_branches (main.py:11163)
- _sc_missing_branches (main.py:11123)
- _take_stock_snapshot (main.py:31054)
- cron_closing_changes_capture (main.py:36985)
- init_db (main.py:2464)
- master_sc_estimate_test (main.py:7043)
- stock_closing_page (main.py:6245)
- stock_closing_request (main.py:11051)
- stock_closing_save (main.py:7207)
- stock_closing_status_page (main.py:11446)
- stock_closing_verify (main.py:6756)

## stock_daily_snapshot (4개 함수)

- _capture_stock_snapshot_on_input (main.py:31010)
- _stock_closing_live_items (main.py:5916)
- _take_stock_snapshot (main.py:31054)
- stock_closing_save (main.py:7207)

## stock_reflect_records (1개 함수)

- _capture_stock_reflect_record (main.py:36946)

## stocktake_excluded_items (1개 함수)

- _select_stocktake_items (main.py:28777)

## stocktake_record (8개 함수)

- master_stocktake_detail_page (main.py:29028)
- master_stocktake_page (main.py:28919)
- master_stocktake_result_delete (main.py:29515)
- master_stocktake_result_export (main.py:29536)
- master_stocktake_result_page (main.py:29292)
- master_stocktake_result_resubmit (main.py:29477)
- master_stocktake_result_update (main.py:29449)
- master_stocktake_save (main.py:29244)

## stocktake_selection (4개 함수)

- _select_stocktake_items (main.py:28777)
- master_stocktake_detail_page (main.py:29028)
- master_stocktake_page (main.py:28919)
- master_stocktake_result_page (main.py:29292)

## style (15개 함수)

- _my_security_page (main.py:5653)
- _security_page_html (main.py:22418)
- _stmt_detail_html (main.py:42946)
- _stmt_list_html (main.py:43285)
- daily_stocktake_guide (main.py:9171)
- daily_stocktake_page (main.py:7541)
- master_cron_manage_page (main.py:41761)
- master_custom_channel_page (main.py:19147)
- master_qna_list (main.py:2036)
- master_stocktake_result_page (main.py:29292)
- purchase_order_new_product_guide (main.py:26305)
- purchase_order_product_settings_page (main.py:25632)
- qna_list_page (main.py:1667)
- statement_check_aliases_page (main.py:43585)
- statement_check_month_page (main.py:43420)

## survey (17개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19639)
- master_survey_answer_key_link (main.py:16771)
- master_survey_create (main.py:16898)
- master_survey_delete (main.py:16980)
- master_survey_duplicate (main.py:16991)
- master_survey_list_page (main.py:16460)
- master_survey_qr (main.py:16794)
- master_survey_questions_page (main.py:17072)
- master_survey_responses_export (main.py:18348)
- master_survey_responses_page (main.py:17822)
- master_survey_toggle (main.py:16935)
- master_survey_update_info (main.py:16948)
- survey_answer_key_page (main.py:16822)
- survey_edit_page (main.py:16184)
- survey_list_page (main.py:15440)
- survey_submit (main.py:16000)
- survey_write_page (main.py:15553)

## survey_answer (7개 함수)

- master_survey_question_delete (main.py:17800)
- master_survey_questions_page (main.py:17072)
- master_survey_responses_export (main.py:18348)
- master_survey_responses_page (main.py:17822)
- survey_edit_page (main.py:16184)
- survey_edit_submit (main.py:16402)
- survey_submit (main.py:16000)

## survey_question (14개 함수)

- master_survey_duplicate (main.py:16991)
- master_survey_list_page (main.py:16460)
- master_survey_question_delete (main.py:17800)
- master_survey_question_reorder (main.py:17695)
- master_survey_question_save (main.py:17619)
- master_survey_question_toggle (main.py:17786)
- master_survey_questions_page (main.py:17072)
- master_survey_responses_export (main.py:18348)
- master_survey_responses_page (main.py:17822)
- survey_answer_key_page (main.py:16822)
- survey_edit_page (main.py:16184)
- survey_edit_submit (main.py:16402)
- survey_submit (main.py:16000)
- survey_write_page (main.py:15553)

## survey_question_option (9개 함수)

- master_survey_duplicate (main.py:16991)
- master_survey_question_save (main.py:17619)
- master_survey_questions_page (main.py:17072)
- master_survey_responses_export (main.py:18348)
- master_survey_responses_page (main.py:17822)
- survey_answer_key_page (main.py:16822)
- survey_edit_page (main.py:16184)
- survey_submit (main.py:16000)
- survey_write_page (main.py:15553)

## survey_response (10개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19639)
- master_survey_list_page (main.py:16460)
- master_survey_responses_delete (main.py:18329)
- master_survey_responses_export (main.py:18348)
- master_survey_responses_page (main.py:17822)
- master_survey_responses_request_resubmit (main.py:18118)
- survey_edit_page (main.py:16184)
- survey_edit_submit (main.py:16402)
- survey_list_page (main.py:15440)
- survey_submit (main.py:16000)

## survey_score_legend (4개 함수)

- master_survey_create (main.py:16898)
- master_survey_duplicate (main.py:16991)
- survey_edit_page (main.py:16184)
- survey_write_page (main.py:15553)

## survey_section (8개 함수)

- master_survey_duplicate (main.py:16991)
- master_survey_question_reorder (main.py:17695)
- master_survey_questions_page (main.py:17072)
- master_survey_section_delete (main.py:17773)
- master_survey_section_save (main.py:17741)
- survey_answer_key_page (main.py:16822)
- survey_edit_page (main.py:16184)
- survey_write_page (main.py:15553)

## survey_target_list (5개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19639)
- master_survey_responses_export (main.py:18348)
- master_survey_responses_page (main.py:17822)
- master_survey_target_list_clear (main.py:18318)
- master_survey_target_list_upload (main.py:18138)

## system_settings (48개 함수)

- _apply_hq_targets (main.py:73)
- _cl_branch_on_set (main.py:36614)
- _cl_setting_on (main.py:36593)
- _cl_setting_set (main.py:36600)
- _compute_purchase_order_candidates (main.py:24482)
- _cron_failure_notifications_enabled (main.py:41517)
- _cron_job_enabled (main.py:41657)
- _cron_source_custom (main.py:41685)
- _freshness_should_alert (main.py:37957)
- _ns_teams_enabled (main.py:20630)
- _pagedesc_fetch (main.py:4144)
- _process_product_master_csv_text (main.py:38222)
- _process_vendor_master_csv_text (main.py:38468)
- _sales_rolling_set_status (main.py:30012)
- _sc_branch_on_set (main.py:10809)
- _sc_setting_on (main.py:10720)
- _sc_setting_text (main.py:10737)
- _scan_probe_enabled (main.py:13560)
- _select_stocktake_items (main.py:28777)
- _stocktake_send_announce (main.py:28726)
- api_page_desc (main.py:10138)
- closing_notify_toggle_branch_all (main.py:36880)
- column_defaults_save (main.py:4049)
- cron_check_new_purchase (main.py:19780)
- cron_check_qr_raw_mismatch (main.py:19718)
- cron_closing_reminder (main.py:37032)
- cron_fallback_status (main.py:38031)
- cron_send_eod_alert (main.py:20200)
- cron_send_unsubmitted_reminder (main.py:19566)
- cron_stock_closing_reminder (main.py:11382)
- master_cron_manage_page (main.py:41761)
- master_cron_manage_source_url (main.py:42238)
- master_cron_manage_toggle (main.py:42203)
- master_notification_settings_page (main.py:20559)
- master_teams_webhook_page (main.py:20745)
- master_test_eod_alert (main.py:20008)
- master_toggle_eod_alert (main.py:20085)
- master_toggle_eod_alert_test (main.py:20113)
- master_toggle_purchase_new_teams (main.py:20532)
- master_toggle_qr_raw_mismatch_teams (main.py:20505)

## tbody (1개 함수)

- _stmt_detail_html (main.py:42946)

## td (2개 함수)

- _closing_cash_html (main.py:32145)
- notice_list_page (main.py:1031)

## teams_custom_channel (5개 함수)

- cron_send_scheduled_messages (main.py:19520)
- master_custom_channel_add (main.py:19391)
- master_custom_channel_broadcast (main.py:19427)
- master_custom_channel_delete (main.py:19411)
- master_custom_channel_page (main.py:19147)

## teams_draft_message (4개 함수)

- master_draft_delete (main.py:21707)
- master_draft_list (main.py:21665)
- master_draft_save (main.py:21679)
- master_teams_webhook_page (main.py:20745)

## teams_scheduled_message (11개 함수)

- cron_send_scheduled_messages (main.py:19520)
- master_branch_schedule_add (main.py:21577)
- master_branch_schedule_delete (main.py:21652)
- master_branch_schedule_edit (main.py:21627)
- master_branch_schedule_list (main.py:21602)
- master_branch_schedule_toggle (main.py:21615)
- master_custom_channel_page (main.py:19147)
- master_schedule_add (main.py:19457)
- master_schedule_delete (main.py:19506)
- master_schedule_toggle (main.py:19491)
- master_teams_webhook_page (main.py:20745)

## teams_send_log (3개 함수)

- master_webhook_send_log_page (main.py:18516)
- send_teams_notification (main.py:5818)
- send_teams_notification_to_url (main.py:5773)

## teams_webhook (3개 함수)

- master_teams_webhook_page (main.py:20745)
- master_teams_webhook_save (main.py:21397)
- send_teams_notification (main.py:5818)

## trusted_devices (11개 함수)

- _my_security_page (main.py:5653)
- _retire_same_named_active_devices (main.py:5414)
- active_device_count (auth/device.py:239)
- create_trusted_device (auth/device.py:186)
- device_counts_by_login (auth/device.py:249)
- get_device_by_token (auth/device.py:210)
- get_session (auth/login.py:359)
- list_devices (auth/device.py:270)
- my_security_revoke (main.py:5739)
- revoke_device (auth/device.py:279)
- touch_device (auth/device.py:227)

## urllib (23개 함수)

- _build_scan_url (main.py:12174)
- _closing_back_url (main.py:31571)
- _closing_branch_compare_html (main.py:32775)
- _origin_host (main.py:288)
- _sc_adjust_cell (main.py:6215)
- api_popose_po_export (main.py:10563)
- closing_cash_book_xlsx (main.py:34432)
- closing_changes_page (main.py:33330)
- closing_guide_file (main.py:35424)
- closing_image_delete (main.py:35846)
- closing_page (main.py:32844)
- master_daily_stocktake_export (main.py:10427)
- master_qr_generate_bulk (main.py:40220)
- master_survey_responses_export (main.py:18348)
- master_vendor_eval_export (main.py:15124)
- purchase_order_preview_export (main.py:39617)
- purchase_order_verify_export (main.py:40190)
- purchase_tracking_status_export (main.py:27923)
- safety_stock_compare_export (main.py:40908)
- safety_stock_compare_page (main.py:40565)
- safety_stock_tracking_export (main.py:25327)
- statement_check_export (main.py:44011)
- stock_closing_status_page (main.py:11446)

## vendor_evaluation_answer (8개 함수)

- eval_criteria_delete (main.py:21928)
- eval_criteria_option_delete (main.py:21991)
- master_vendor_eval_export (main.py:15124)
- master_vendor_eval_page (main.py:14874)
- vendor_eval_edit_page (main.py:14567)
- vendor_eval_edit_submit (main.py:14713)
- vendor_eval_history (main.py:14492)
- vendor_eval_submit (main.py:14421)

## vendor_evaluation_v2 (14개 함수)

- _vendor_eval_completed_target_count (main.py:417)
- master_vendor_eval_delete (main.py:15081)
- master_vendor_eval_delete_all (main.py:15099)
- master_vendor_eval_export (main.py:15124)
- master_vendor_eval_page (main.py:14874)
- master_vendor_eval_request_resubmit (main.py:15064)
- master_vendor_eval_summary (main.py:15188)
- vendor_eval_edit_page (main.py:14567)
- vendor_eval_edit_submit (main.py:14713)
- vendor_eval_history (main.py:14492)
- vendor_eval_page (main.py:14185)
- vendor_eval_reeval_next (main.py:14777)
- vendor_eval_reeval_start (main.py:14548)
- vendor_eval_submit (main.py:14421)

## vendor_master (8개 함수)

- _demo_purchase_rows (main.py:537)
- _process_vendor_master_csv_text (main.py:38468)
- _vendor_eval_target_vendor_count (main.py:410)
- init_db (main.py:2464)
- master_page (main.py:22648)
- vendor_master_add (main.py:15399)
- vendor_master_delete (main.py:15423)
- vendor_master_page (main.py:15303)
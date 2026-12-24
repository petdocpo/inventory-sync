# 테이블별 사용 함수


## accounts (20개 함수)

- _create_device_auto_session (main.py:5604)
- _device_branch_choices (main.py:5495)
- _safety_stock_page_response (main.py:1234)
- _security_page_html (main.py:22716)
- add_branch (auth/login.py:170)
- authenticate (auth/login.py:282)
- auto_login (main.py:5917)
- delete_branch (auth/login.py:241)
- get_branches (auth/login.py:148)
- get_session (auth/login.py:362)
- init_auth_db (auth/login.py:53)
- master_notice_list (main.py:1331)
- master_security_issue_code (main.py:22880)
- master_stocktake_detail_page (main.py:29588)
- master_stocktake_page (main.py:29479)
- master_stocktake_result_page (main.py:29852)
- master_stocktake_result_resubmit (main.py:30037)
- master_stocktake_save (main.py:29804)
- master_view_as (main.py:22903)
- update_branch_account (auth/login.py:197)

## adjustment_log (5개 함수)

- _apply_hq_targets (main.py:73)
- adjust_delete_all_logs (main.py:14178)
- adjust_delete_logs (main.py:14151)
- adjust_get (main.py:13863)
- adjust_post (main.py:14114)

## auto_login_tokens (2개 함수)

- create_auto_login_token (auth/login.py:435)
- get_auto_login_info (auth/login.py:451)

## calendar (3개 함수)

- _cash_book_collect (main.py:34754)
- closing_cash_book_page (main.py:34935)
- closing_cash_book_xlsx (main.py:35057)

## cand (1개 함수)

- _po_get_unregistered_products (main.py:27081)

## cash_daily_movements (2개 함수)

- _closing_cash_carry (main.py:32651)
- _payment_upsert_cash_movement (main.py:31930)

## class (10개 함수)

- _closing_cash_html (main.py:32770)
- _po_verify_render_section (main.py:40629)
- closing_cash_book_page (main.py:34935)
- master_notice_detail (main.py:1554)
- master_notice_list (main.py:1331)
- notice_list_page (main.py:1032)
- purchase_order_product_settings_page (main.py:25960)
- safety_stock_compare_page (main.py:41236)
- safety_stock_page (main.py:41683)
- safety_stock_tracking_page (main.py:25505)

## closing_cash (5개 함수)

- _cash_book_collect (main.py:34754)
- _closing_cash_carry (main.py:32651)
- _closing_cash_load (main.py:32630)
- closing_cash_save (main.py:34623)
- closing_page (main.py:33469)

## closing_cash_lines (5개 함수)

- _cash_book_collect (main.py:34754)
- _closing_cash_carry (main.py:32651)
- _closing_cash_load (main.py:32630)
- closing_cash_save (main.py:34623)
- closing_page (main.py:33469)

## closing_change_records (1개 함수)

- _capture_closing_change_record (main.py:33932)

## closing_guide_files (4개 함수)

- _closing_guide_bar (main.py:33022)
- closing_guide_file (main.py:36049)
- closing_guide_upload (main.py:35913)
- closing_guide_view (main.py:35967)

## closing_issues (1개 함수)

- closing_save (main.py:35156)

## closing_memos (2개 함수)

- _closing_get_memos (main.py:32596)
- _closing_save_memo (main.py:32603)

## closing_row_orders (2개 함수)

- _closing_row_order (main.py:32320)
- closing_row_order_save (main.py:34468)

## closing_saves (8개 함수)

- _cl_notify_targets (main.py:37256)
- _closing_get_save (main.py:32587)
- _closing_verify_current (main.py:36721)
- _security_page_html (main.py:22716)
- closing_changes_page (main.py:33955)
- closing_page (main.py:33469)
- closing_save (main.py:35156)
- cron_closing_changes_capture (main.py:37610)

## collections (2개 함수)

- _capture_safety_stock_snapshot (main.py:25241)
- _closing_verify_day_diff (main.py:36755)

## cron_failure_log (3개 함수)

- _cron_last_failure (main.py:42414)
- cron_failure_log_page (main.py:42242)
- report_cron_failure (main.py:42204)

## daily_stocktake_drafts (4개 함수)

- api_daily_stocktake_draft_get (main.py:10058)
- api_daily_stocktake_draft_post (main.py:10098)
- daily_stocktake_close (main.py:9874)
- daily_stocktake_save (main.py:9818)

## daily_stocktake_lines (6개 함수)

- _dst_missing_items (main.py:9767)
- _dst_write_counts (main.py:9664)
- daily_stocktake_delete (main.py:10263)
- daily_stocktake_page (main.py:7706)
- init_db (main.py:2586)
- master_daily_stocktake_export (main.py:10595)

## daily_stocktake_saves (10개 함수)

- _dst_get_or_create_save (main.py:9639)
- _dst_write_counts (main.py:9664)
- api_daily_stocktake_status (main.py:10006)
- daily_stocktake_close (main.py:9874)
- daily_stocktake_delete (main.py:10263)
- daily_stocktake_page (main.py:7706)
- daily_stocktake_reopen (main.py:9957)
- init_db (main.py:2586)
- master_daily_stocktake_export (main.py:10595)
- master_daily_stocktake_page (main.py:10411)

## data (18개 함수)

- _closing_branch_compare_html (main.py:33400)
- _closing_receipt_form_html (main.py:34238)
- _closing_verify_compare_html (main.py:33321)
- _safety_stock_page_response (main.py:1234)
- closing_changes_page (main.py:33955)
- closing_page (main.py:33469)
- closing_payments_page (main.py:36518)
- closing_verify_page (main.py:36830)
- closing_verify_preview (main.py:36885)
- daily_stocktake_page (main.py:7706)
- daily_stocktake_test (main.py:9418)
- master_daily_stocktake_page (main.py:10411)
- purchase_order_preview_page (main.py:25696)
- purchase_order_settings_guide (main.py:26743)
- stock_closing_page (main.py:6410)
- stock_closing_status_page (main.py:11614)
- stock_closing_verify (main.py:6921)
- stock_closing_verify_sample (main.py:7142)

## datetime (99개 함수)

- _auto_safety_daily_stats (main.py:24753)
- _backfill_safety_stock_snapshots (main.py:25380)
- _capture_closing_change_record (main.py:33932)
- _capture_stock_reflect_record (main.py:37571)
- _capture_stock_snapshot_on_input (main.py:31635)
- _cash_book_collect (main.py:34754)
- _cleanup_orphan_inventory (main.py:28525)
- _cleanup_sales_retention (main.py:30571)
- _closing_cash_carry (main.py:32651)
- _closing_cash_html (main.py:32770)
- _compute_purchase_tracking_snapshot (main.py:37923)
- _compute_safety_recommendations (main.py:40979)
- _db_admin_collect_overview (main.py:23448)
- _demo_purchase_rows (main.py:537)
- _dst_validate_common (main.py:9788)
- _eod_alert_candidates (main.py:20170)
- _fallback_sweep_stale (main.py:28913)
- _fetch_and_process_purchase_records_csv (main.py:38127)
- _hours_ago (main.py:42425)
- _hq_today (main.py:68)
- _ingest_http_last_modified_iso (main.py:28678)
- _kst_now (main.py:40169)
- _kst_today (main.py:14381)
- _now (auth/device.py:25)
- _payment_backfill_snapshots (main.py:32143)
- _payment_cleanup_old_records (main.py:31264)
- _payment_freshness (main.py:31147)
- _payment_parse_kst_ts (main.py:31447)
- _payment_parse_s3_lm (main.py:31458)
- _payment_refresh_start_snapshot (main.py:31984)
- _public_watermark_html (main.py:15643)
- _receipt_ocr_backfill (main.py:35606)
- _safety_compare_load (main.py:41085)
- _safety_stock_dormant_sweep (main.py:24695)
- _sales_rolling_dates (main.py:30601)
- _sc_day_flows (main.py:6220)
- _sc_match_flows (main.py:6287)
- _scan_confirm_core (main.py:13357)
- _scan_get_core (main.py:13048)
- _scan_get_rate_limited (main.py:13023)

## device_auth_pending (4개 함수)

- consume_pending_login (auth/device.py:323)
- create_pending_login (auth/device.py:295)
- get_pending_login (auth/device.py:311)
- increment_pending_attempt (auth/device.py:330)

## device_registration_codes (2개 함수)

- create_registration_code (auth/device.py:133)
- verify_registration_code (auth/device.py:152)

## email (4개 함수)

- _ingest_http_last_modified_iso (main.py:28678)
- _payment_freshness (main.py:31147)
- _payment_parse_s3_lm (main.py:31458)
- send_email (main.py:42148)

## eod_alert_exclusion (4개 함수)

- _eod_alert_candidates (main.py:20170)
- purchase_order_eod_exception_list (main.py:27879)
- purchase_order_eod_exception_save (main.py:27893)
- purchase_order_product_settings_page (main.py:25960)

## eod_alert_log (2개 함수)

- _eod_alert_candidates (main.py:20170)
- cron_send_eod_alert (main.py:20492)

## eval_criteria (11개 함수)

- eval_criteria_add (main.py:22175)
- eval_criteria_delete (main.py:22220)
- eval_criteria_option_add (main.py:22257)
- eval_criteria_page (main.py:22015)
- eval_criteria_toggle (main.py:22243)
- eval_criteria_update_info (main.py:22199)
- master_vendor_eval_export (main.py:15327)
- master_vendor_eval_page (main.py:15077)
- vendor_eval_edit_page (main.py:14770)
- vendor_eval_history (main.py:14695)
- vendor_eval_page (main.py:14388)

## eval_criteria_option (8개 함수)

- eval_criteria_option_add (main.py:22257)
- eval_criteria_option_delete (main.py:22283)
- eval_criteria_option_edit (main.py:22309)
- eval_criteria_page (main.py:22015)
- vendor_eval_edit_page (main.py:14770)
- vendor_eval_edit_submit (main.py:14916)
- vendor_eval_page (main.py:14388)
- vendor_eval_submit (main.py:14624)

## external_ingest_receipts (6개 함수)

- _external_ingest_status (main.py:28816)
- _record_external_ingest_receipt (main.py:28754)
- cron_check_external_data_freshness (main.py:38633)
- cron_fallback_status (main.py:38696)
- dashboard (main.py:11740)
- master_cron_manage_page (main.py:42434)

## fallback_payloads (10개 함수)

- _fallback_discard (main.py:28898)
- _fallback_peek (main.py:28881)
- _fallback_peek_with_meta (main.py:28867)
- _fallback_put (main.py:28708)
- _fallback_sweep_stale (main.py:28913)
- _fallback_take_with_meta (main.py:28728)
- _payment_live_local_health (main.py:31212)
- cron_fallback_status (main.py:38696)
- init_db (main.py:2586)
- master_cron_manage_page (main.py:42434)

## fastapi (39개 함수)

- _dst_draft_scope (main.py:10038)
- _dst_parse_counts (main.py:9584)
- _dst_parse_locs (main.py:9612)
- _dst_validate_common (main.py:9788)
- _generate_app_icon (main.py:22458)
- api_daily_stocktake_draft_get (main.py:10058)
- api_daily_stocktake_draft_post (main.py:10098)
- api_daily_stocktake_status (main.py:10006)
- api_page_desc (main.py:10303)
- api_presence_heartbeat (main.py:10339)
- api_presence_list (main.py:10384)
- closing_guide_file (main.py:36049)
- closing_guide_official (main.py:36035)
- closing_image (main.py:35880)
- closing_notify_toggle (main.py:37458)
- closing_notify_toggle_branch (main.py:37483)
- closing_notify_toggle_branch_all (main.py:37505)
- closing_reminder_test (main.py:37540)
- daily_stocktake_close (main.py:9874)
- daily_stocktake_delete (main.py:10263)
- daily_stocktake_reopen (main.py:9957)
- daily_stocktake_save (main.py:9818)
- inquiry_photo (main.py:36380)
- pwa_manifest (main.py:22380)
- pwa_service_worker (main.py:22397)
- qr_download (main.py:12459)
- scan_probe (main.py:13778)
- stock_closing_notify_desc (main.py:11089)
- stock_closing_notify_toggle (main.py:11053)
- stock_closing_notify_toggle_branch (main.py:11120)
- stock_closing_notify_toggle_branch_all (main.py:11182)
- stock_closing_reminder_test (main.py:11512)
- stock_closing_request (main.py:11219)
- stock_closing_request_test (main.py:11474)
- stock_closing_save (main.py:7372)
- ui_fonts (main.py:22634)
- ui_mock_preview (main.py:22488)
- ui_preview (main.py:22536)
- ui_v2_css (main.py:22527)

## hq_bonus_log (2개 함수)

- _apply_hq_targets (main.py:73)
- init_db (main.py:2586)

## html (55개 함수)

- _cash_book_rows_html (main.py:34890)
- _cl_notify_panel (main.py:37390)
- _closing_box (main.py:33453)
- _closing_branch_compare_html (main.py:33400)
- _closing_cash_html (main.py:32770)
- _closing_compare_table_html (main.py:33205)
- _closing_guide_bar (main.py:33022)
- _closing_receipt_form_html (main.py:34238)
- _closing_stat_chip (main.py:32216)
- _closing_status_card (main.py:32206)
- _closing_verify_compare_html (main.py:33321)
- _closing_verify_example_html (main.py:36808)
- _device_profile_form_fields (main.py:5563)
- _device_verify_html (main.py:5756)
- _my_security_page (main.py:5818)
- _po_verify_export_form_html (main.py:40701)
- _po_verify_page_html (main.py:40663)
- _po_verify_render_section (main.py:40629)
- _purchase_record_status_badge (main.py:701)
- _safety_stock_page_response (main.py:1234)
- _security_page_html (main.py:22716)
- adjust_get (main.py:13863)
- closing_cash_book_page (main.py:34935)
- closing_changes_page (main.py:33955)
- closing_guide_view (main.py:35967)
- closing_page (main.py:33469)
- closing_payments_page (main.py:36518)
- closing_receipt_view (main.py:36415)
- closing_verify_page (main.py:36830)
- closing_verify_preview (main.py:36885)
- dashboard (main.py:11740)
- inquiry_page (main.py:36092)
- inventory_page (main.py:12061)
- master_cron_manage_page (main.py:42434)
- master_data_page (main.py:24030)
- master_inquiries_page (main.py:36269)
- master_login_history_page (main.py:18916)
- master_stocktake_result_page (main.py:29852)
- master_survey_responses_page (main.py:18114)
- master_vendor_eval_page (main.py:15077)

## id (3개 함수)

- _stmt_detail_html (main.py:43651)
- master_db_admin_page (main.py:23792)
- purchase_tracking_status_page (main.py:27919)

## if (7개 함수)

- _capture_stock_reflect_record (main.py:37571)
- _ensure_closing_change_records (main.py:33923)
- cron_cleanup_old_data (main.py:820)
- ensure_rollup_tables (rollup_actuals.py:18)
- init_auth_db (auth/login.py:53)
- init_db (main.py:2586)
- init_device_auth_db (auth/device.py:54)

## in (3개 함수)

- _db_admin_build_metric_jobs (main.py:23370)
- _db_admin_collect_overview (main.py:23448)
- cron_cleanup_old_data (main.py:820)

## information_schema (1개 함수)

- _db_admin_collect_overview (main.py:23448)

## input (2개 함수)

- _closing_cash_html (main.py:32770)
- purchase_order_product_settings_page (main.py:25960)

## inquiries (5개 함수)

- inquiry_page (main.py:36092)
- inquiry_photo (main.py:36380)
- inquiry_submit (main.py:36175)
- master_inquiries_page (main.py:36269)
- master_inquiries_read (main.py:36354)

## inquiry_photos (3개 함수)

- inquiry_photo (main.py:36380)
- inquiry_submit (main.py:36175)
- master_inquiries_page (main.py:36269)

## inventory (23개 함수)

- _adjust_quantity_with_conn (main.py:12804)
- _capture_stock_snapshot_on_input (main.py:31635)
- _cleanup_orphan_inventory (main.py:28525)
- _daily_stocktake_items (main.py:7625)
- _dst_base_version (main.py:7603)
- _fetch_and_process_s3_csv (main.py:28928)
- _process_raw_upload (main.py:39452)
- _process_raw_upload_master (main.py:39273)
- _safety_stock_dormant_sweep (main.py:24695)
- _stock_closing_live_items (main.py:6081)
- _take_stock_snapshot (main.py:31679)
- api_qty (main.py:14193)
- cron_check_qr_raw_mismatch (main.py:20010)
- dashboard (main.py:11740)
- inventory_delete_selected (main.py:12227)
- inventory_page (main.py:12061)
- master_data_add (main.py:24201)
- master_data_upload (main.py:24249)
- master_stocktake_detail_page (main.py:29588)
- master_test_qr_raw_mismatch (main.py:20676)
- qr_init_upload (main.py:39968)
- qr_init_upload_ajax (main.py:39900)
- voice_aliases_page (main.py:10178)

## inventory_orphan_cleanup_log (2개 함수)

- _cleanup_orphan_inventory (main.py:28525)
- _log_row (main.py:28609)

## io (5개 함수)

- master_stocktake_result_export (main.py:30096)
- master_survey_target_list_upload (main.py:18430)
- purchase_order_product_master_upload (main.py:27714)
- safety_stock_compare_export (main.py:41579)
- safety_stock_upload (main.py:42046)

## items (22개 함수)

- _adjust_quantity_with_conn (main.py:12804)
- _demo_purchase_rows (main.py:537)
- _do_scan_and_log (main.py:13497)
- _fetch_and_process_s3_csv (main.py:28928)
- _process_raw_upload (main.py:39452)
- _process_raw_upload_master (main.py:39273)
- _scan_get_core (main.py:13048)
- adjust_get (main.py:13863)
- adjust_post (main.py:14114)
- generate_qr_image (main.py:12505)
- is_item_consumable (main.py:181)
- master_data_add (main.py:24201)
- master_data_delete_all (main.py:24336)
- master_data_delete_selected (main.py:24315)
- master_data_page (main.py:24030)
- master_data_upload (main.py:24249)
- master_page (main.py:22946)
- master_qr_generate_bulk (main.py:40891)
- qr_download (main.py:12459)
- qr_page (main.py:12528)
- scan_dup (main.py:13160)
- scan_post (main.py:13817)

## l (1개 함수)

- _sync_item_names_by_code (main.py:28474)

## login_history (2개 함수)

- create_session (auth/login.py:345)
- master_login_history_page (main.py:18916)

## login_security (1개 함수)

- authenticate (auth/login.py:282)

## menu_permission (3개 함수)

- get_menu_permissions (auth/login.py:470)
- has_menu_permission (auth/login.py:457)
- set_menu_permission (auth/login.py:481)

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

- master_notice_create (main.py:1530)
- master_notice_delete (main.py:1771)
- master_notice_detail (main.py:1554)
- master_notice_list (main.py:1331)
- master_notice_update (main.py:1746)
- notice_detail_page (main.py:1079)
- notice_list_page (main.py:1032)
- notice_popup_check (main.py:1153)

## notice_popup_dismiss (3개 함수)

- master_notice_delete (main.py:1771)
- notice_popup_check (main.py:1153)
- notice_popup_dismiss (main.py:1181)

## notice_read_log (6개 함수)

- master_notice_delete (main.py:1771)
- master_notice_detail (main.py:1554)
- master_notice_list (main.py:1331)
- notice_detail_page (main.py:1079)
- notice_list_page (main.py:1032)
- notice_mark_read (main.py:1132)

## notification_events (1개 함수)

- send_push_notification (main.py:973)

## on (1개 함수)

- init_db (main.py:2586)

## openpyxl (10개 함수)

- _build_po_verify_excel (main.py:40719)
- _build_purchase_order_excel (main.py:40199)
- _parse_sales_xlsx (main.py:30777)
- master_daily_stocktake_export (main.py:10595)
- master_stocktake_result_export (main.py:30096)
- master_survey_responses_export (main.py:18640)
- master_vendor_eval_export (main.py:15327)
- purchase_tracking_status_export (main.py:28252)
- safety_stock_compare_export (main.py:41579)
- statement_check_export (main.py:44716)

## order_cycle_vendor_rule (4개 함수)

- _compute_purchase_order_candidates (main.py:24796)
- purchase_order_product_settings_page (main.py:25960)
- purchase_order_vendor_rule_delete (main.py:27698)
- purchase_order_vendor_rule_save (main.py:27649)

## order_policy (1개 함수)

- _parse_order_cycle (main.py:27242)

## page_presence (2개 함수)

- api_presence_heartbeat (main.py:10339)
- api_presence_list (main.py:10384)

## payment_day_snapshots (9개 함수)

- _closing_load_all (main.py:32249)
- _payment_available_branch_names (main.py:32136)
- _payment_available_dates (main.py:32129)
- _payment_insert_snapshot (main.py:31944)
- _payment_refresh_start_snapshot (main.py:31984)
- _payment_rows_for_date (main.py:32090)
- _payment_snapshot_row (main.py:31961)
- _security_page_html (main.py:22716)
- cron_backfill_payment_snapshots (main.py:918)

## payment_records (23개 함수)

- _cash_book_collect (main.py:34754)
- _cl_notify_panel (main.py:37390)
- _cl_notify_targets (main.py:37256)
- _closing_cash_carry (main.py:32651)
- _closing_guess_guardians (main.py:32534)
- _closing_load_all (main.py:32249)
- _closing_mslot_groups (main.py:33299)
- _closing_payment_fingerprint (main.py:32357)
- _closing_resolve_branch (main.py:32229)
- _closing_verify_current (main.py:36721)
- _payment_available_branch_names (main.py:32136)
- _payment_available_dates (main.py:32129)
- _payment_backfill_snapshots (main.py:32143)
- _payment_capture_start_snapshot (main.py:32036)
- _payment_cleanup_old_records (main.py:31264)
- _payment_create_final_snapshots (main.py:32051)
- _payment_live_rows (main.py:31902)
- _payment_rows_for_date (main.py:32090)
- _save_payment_rows (main.py:31062)
- closing_changes_page (main.py:33955)
- closing_page (main.py:33469)
- cron_backfill_payment_snapshots (main.py:918)
- master_cron_manage_page (main.py:42434)

## payment_slot_state (1개 함수)

- _save_payment_rows (main.py:31062)

## payment_sync_log (9개 함수)

- _payment_cleanup_old_records (main.py:31264)
- _payment_live_local_health (main.py:31212)
- _payment_log_insert (main.py:31192)
- _payment_prev_success (main.py:31128)
- closing_page (main.py:33469)
- closing_verify_page (main.py:36830)
- cron_check_external_data_freshness (main.py:38633)
- cron_fallback_status (main.py:38696)
- master_cron_manage_page (main.py:42434)

## permission_template (2개 함수)

- get_permission_templates (auth/login.py:492)
- save_permission_template (auth/login.py:513)

## permission_template_item (2개 함수)

- get_template_items (auth/login.py:502)
- save_permission_template (auth/login.py:513)

## pg_stat_user_tables (1개 함수)

- _db_admin_collect_overview (main.py:23448)

## pil (4개 함수)

- _compress_image_for_teams_upload (main.py:21724)
- _generate_app_icon (main.py:22458)
- closing_upload (main.py:35797)
- generate_qr_bytes (main.py:12366)

## product_lead_time (1개 함수)

- _process_lead_time_upload (main.py:38030)

## product_master (31개 함수)

- _cleanup_orphan_inventory (main.py:28525)
- _compute_purchase_order_candidates (main.py:24796)
- _compute_purchase_tracking_snapshot (main.py:37923)
- _compute_safety_recommendations (main.py:40979)
- _daily_stocktake_pm_map (main.py:7550)
- _demo_purchase_rows (main.py:537)
- _eod_alert_candidates (main.py:20170)
- _fetch_and_process_purchase_records_csv (main.py:38127)
- _item_cost_map (rollup_actuals.py:109)
- _po_get_unregistered_products (main.py:27081)
- _po_load_product_info (main.py:40180)
- _po_resolve_item_code (main.py:27814)
- _po_verify_build_context (main.py:40512)
- _process_product_master_csv_text (main.py:38893)
- _process_purchase_records_upload (main.py:37824)
- _set_manual_safety_override (main.py:27258)
- _set_min_safety_qty (main.py:27215)
- _set_order_cycle (main.py:27281)
- _stmt_products (main.py:43377)
- init_db (main.py:2586)
- is_item_consumable (main.py:181)
- purchase_order_product_master_bulk_apply (main.py:27540)
- purchase_order_product_master_bulk_save (main.py:27444)
- purchase_order_product_master_hide (main.py:27602)
- purchase_order_product_master_register_new (main.py:27148)
- purchase_order_product_master_save (main.py:27342)
- purchase_order_product_master_unhide_item (main.py:27625)
- purchase_order_product_master_upload (main.py:27714)
- purchase_order_product_settings_page (main.py:25960)
- purchase_order_settings_guide (main.py:26743)
- purchase_tracking_page (main.py:24348)

## product_voice_alias (2개 함수)

- _voice_alias_map (main.py:9751)
- voice_aliases_save (main.py:10223)

## psycopg2 (1개 함수)

- _capture_safety_stock_snapshot (main.py:25241)

## pull_requests (4개 함수)

- _create_pull_request (main.py:38413)
- cron_pull_request_complete (main.py:38497)
- cron_pull_request_pending (main.py:38466)
- master_pull_request_status (main.py:42854)

## purchase_approvals (2개 함수)

- cron_upload_purchase_approvals (main.py:38524)
- master_purchase_approvals_data (main.py:42879)

## purchase_order_monthly_exception (5개 함수)

- _compute_purchase_order_candidates (main.py:24796)
- purchase_order_monthly_exception_list (main.py:27825)
- purchase_order_monthly_exception_save (main.py:27845)
- purchase_order_product_settings_page (main.py:25960)
- purchase_order_settings_guide (main.py:26743)

## purchase_records (17개 함수)

- _compute_purchase_order_candidates (main.py:24796)
- _compute_purchase_tracking_snapshot (main.py:37923)
- _daily_stocktake_pm_map (main.py:7550)
- _eod_alert_candidates (main.py:20170)
- _fetch_and_process_purchase_records_csv (main.py:38127)
- _po_get_unregistered_products (main.py:27081)
- _process_purchase_records_upload (main.py:37824)
- _safety_stock_dormant_sweep (main.py:24695)
- _stmt_fetch_orders (main.py:43466)
- fetch_new_purchase_records_since (main.py:676)
- fetch_purchase_records (main.py:621)
- init_db (main.py:2586)
- master_cron_manage_page (main.py:42434)
- purchase_tracking_page (main.py:24348)
- purchase_tracking_status_export (main.py:28252)
- purchase_tracking_status_page (main.py:27919)
- recompute_month (rollup_actuals.py:134)

## purchase_tracking_snapshot (4개 함수)

- _compute_purchase_tracking_snapshot (main.py:37923)
- purchase_tracking_history_page (main.py:28365)
- purchase_tracking_status_export (main.py:28252)
- purchase_tracking_status_page (main.py:27919)

## push_notification_settings (4개 함수)

- push_get_settings (main.py:2380)
- push_subscribe (main.py:2325)
- push_update_settings (main.py:2402)
- send_push_notification (main.py:973)

## push_subscriptions (4개 함수)

- push_get_settings (main.py:2380)
- push_subscribe (main.py:2325)
- push_update_settings (main.py:2402)
- send_push_notification (main.py:973)

## pypdf (1개 함수)

- _stmt_parse_pdf (main.py:43299)

## pywebpush (1개 함수)

- send_push_notification (main.py:973)

## qna_answer (7개 함수)

- master_qna_answer (main.py:2297)
- master_qna_delete (main.py:2284)
- master_qna_detail (main.py:2197)
- qna_delete (main.py:2133)
- qna_detail_page (main.py:1950)
- qna_edit_form (main.py:2029)
- qna_edit_submit (main.py:2100)

## qna_post (10개 함수)

- master_qna_answer (main.py:2297)
- master_qna_delete (main.py:2284)
- master_qna_detail (main.py:2197)
- master_qna_list (main.py:2158)
- qna_delete (main.py:2133)
- qna_detail_page (main.py:1950)
- qna_edit_form (main.py:2029)
- qna_edit_submit (main.py:2100)
- qna_list_page (main.py:1789)
- qna_write_submit (main.py:1896)

## qr_init_log (2개 함수)

- qr_init_upload (main.py:39968)
- qr_init_upload_ajax (main.py:39900)

## raw_inventory (22개 함수)

- _capture_stock_snapshot_on_input (main.py:31635)
- _cleanup_orphan_inventory (main.py:28525)
- _eod_alert_candidates (main.py:20170)
- _fetch_and_process_s3_csv (main.py:28928)
- _po_get_unregistered_products (main.py:27081)
- _process_raw_upload (main.py:39452)
- _process_raw_upload_master (main.py:39273)
- _raw_inventory_map_asof (main.py:25338)
- _select_stocktake_items (main.py:29337)
- _sync_item_names_by_code (main.py:28474)
- _take_stock_snapshot (main.py:31679)
- dashboard (main.py:11740)
- fetch_raw_inventory (main.py:6055)
- master_data_add (main.py:24201)
- master_data_upload (main.py:24249)
- master_page (main.py:22946)
- master_stocktake_detail_page (main.py:29588)
- purchase_tracking_status_export (main.py:28252)
- purchase_tracking_status_page (main.py:27919)
- raw_branch_page (main.py:39652)
- raw_upload_clear (main.py:39628)
- raw_upload_page (main.py:25833)

## raw_inventory_history (3개 함수)

- _fetch_and_process_s3_csv (main.py:28928)
- _raw_inventory_map_asof (main.py:25338)
- stock_closing_verify (main.py:6921)

## raw_inventory_sync_state (3개 함수)

- _fetch_and_process_s3_csv (main.py:28928)
- dashboard (main.py:11740)
- init_db (main.py:2586)

## receipt_entries (4개 함수)

- _closing_load_all (main.py:32249)
- _closing_save_receipt_groups (main.py:33074)
- closing_receipt_page (main.py:34281)
- closing_receipt_save (main.py:34329)

## receipt_entry_lines (4개 함수)

- _closing_load_all (main.py:32249)
- _closing_save_receipt_groups (main.py:33074)
- closing_receipt_page (main.py:34281)
- closing_receipt_save (main.py:34329)

## receipt_images (8개 함수)

- _receipt_ocr_backfill (main.py:35606)
- closing_image (main.py:35880)
- closing_image_delete (main.py:36471)
- closing_page (main.py:33469)
- closing_receipt_view (main.py:36415)
- closing_upload (main.py:35797)
- init_db (main.py:2586)
- receipt_ocr_image (main.py:35709)

## receipt_ocr_corrections (1개 함수)

- _closing_save_receipt_groups (main.py:33074)

## receipt_ocr_jobs (7개 함수)

- _receipt_ocr_backfill (main.py:35606)
- _receipt_ocr_enqueue (main.py:35595)
- closing_page (main.py:33469)
- closing_upload (main.py:35797)
- receipt_ocr_claim (main.py:35655)
- receipt_ocr_image (main.py:35709)
- receipt_ocr_result (main.py:35734)

## receipt_ocr_parser (1개 함수)

- _receipt_ocr_clean_payload (main.py:35625)

## receipt_ocr_results (2개 함수)

- _closing_receipt_ocr_prefill (main.py:33152)
- receipt_ocr_result (main.py:35734)

## rollup_actuals (3개 함수)

- _rollup_dirty_quietly (main.py:37710)
- _save_sales_rows (main.py:30400)
- cron_rollup_monthly_actuals (main.py:37771)

## rollup_dirty_month (2개 함수)

- mark_rollup_dirty (rollup_actuals.py:79)
- rollup_months (rollup_actuals.py:215)

## safety_stock (12개 함수)

- _compute_purchase_order_candidates (main.py:24796)
- _compute_safety_recommendations (main.py:40979)
- _eod_alert_candidates (main.py:20170)
- _po_get_unregistered_products (main.py:27081)
- _po_verify_build_context (main.py:40512)
- _safety_stock_dormant_sweep (main.py:24695)
- safety_stock_compare_apply (main.py:41432)
- safety_stock_delete (main.py:42109)
- safety_stock_delete_all (main.py:42130)
- safety_stock_page (main.py:41683)
- safety_stock_save (main.py:42009)
- safety_stock_upload (main.py:42046)

## safety_stock_change_log (1개 함수)

- safety_stock_compare_apply (main.py:41432)

## safety_stock_daily_snapshot (5개 함수)

- _capture_safety_stock_snapshot (main.py:25241)
- _safety_tracking_fetch (main.py:25411)
- _safety_tracking_summary (main.py:25486)
- init_db (main.py:2586)
- safety_stock_tracking_page (main.py:25505)

## safety_stock_dormant (1개 함수)

- _safety_stock_dormant_sweep (main.py:24695)

## sales_excluded_summary (4개 함수)

- _cleanup_sales_retention (main.py:30571)
- _known_excluded_names (main.py:30367)
- _save_sales_excluded (main.py:30377)
- _sync_sales_records (main.py:30471)

## sales_item_alias (2개 함수)

- _sales_alias_map (main.py:30311)
- init_db (main.py:2586)

## sales_records (12개 함수)

- _auto_safety_daily_stats (main.py:24753)
- _branch_safety_rows (main.py:1209)
- _cleanup_sales_retention (main.py:30571)
- _compute_safety_recommendations (main.py:40979)
- _eod_alert_candidates (main.py:20170)
- _safety_compare_load (main.py:41085)
- _safety_stock_dormant_sweep (main.py:24695)
- _save_sales_rows (main.py:30400)
- _sc_day_flows (main.py:6220)
- _sync_sales_records (main.py:30471)
- master_cron_manage_page (main.py:42434)
- recompute_month (rollup_actuals.py:134)

## scan_log (14개 함수)

- _do_scan_and_log (main.py:13497)
- _sc_day_flows (main.py:6220)
- _scan_confirm_core (main.py:13357)
- _scan_get_core (main.py:13048)
- _scan_speed_hit (main.py:13546)
- _stock_closing_live_items (main.py:6081)
- _today_scan_out_map (main.py:51)
- dashboard (main.py:11740)
- master_sc_estimate_test (main.py:7208)
- scan_done (main.py:13569)
- scan_log_delete (main.py:22330)
- scan_log_delete_all (main.py:22358)
- scan_log_page (main.py:14215)
- scan_post (main.py:13817)

## scan_pending_confirm (4개 함수)

- _scan_confirm_core (main.py:13357)
- _scan_get_core (main.py:13048)
- init_db (main.py:2586)
- scan_dup (main.py:13160)

## scan_probe_log (1개 함수)

- scan_probe (main.py:13778)

## scan_view_log (3개 함수)

- _scan_get_rate_limited (main.py:13023)
- _scan_log_view (main.py:12908)
- scan_done (main.py:13569)

## sessions (9개 함수)

- _view_as_readonly_guard (main.py:237)
- create_session (auth/login.py:345)
- delete_session (auth/login.py:428)
- get_session (auth/login.py:362)
- init_auth_db (auth/login.py:53)
- master_view_as (main.py:22903)
- master_view_as_exit (main.py:22928)
- my_security_enroll (main.py:5875)
- revoke_device (auth/device.py:282)

## set (34개 함수)

- _apply_hq_targets (main.py:73)
- _capture_safety_stock_snapshot (main.py:25241)
- _compute_purchase_tracking_snapshot (main.py:37923)
- _dst_write_counts (main.py:9664)
- _fetch_and_process_purchase_records_csv (main.py:38127)
- _fetch_and_process_s3_csv (main.py:28928)
- _freshness_should_alert (main.py:38615)
- _payment_upsert_cash_movement (main.py:31930)
- _process_lead_time_upload (main.py:38030)
- _process_product_master_csv_text (main.py:38893)
- _process_purchase_records_upload (main.py:37824)
- _process_raw_upload (main.py:39452)
- _process_raw_upload_master (main.py:39273)
- _process_vendor_master_csv_text (main.py:39139)
- _sales_rolling_set_status (main.py:30612)
- api_daily_stocktake_draft_post (main.py:10098)
- api_presence_heartbeat (main.py:10339)
- closing_cash_save (main.py:34623)
- cron_upload_purchase_approvals (main.py:38524)
- mark_rollup_dirty (rollup_actuals.py:79)
- master_data_add (main.py:24201)
- master_data_upload (main.py:24249)
- master_survey_target_list_upload (main.py:18430)
- notice_popup_dismiss (main.py:1181)
- purchase_order_product_master_save (main.py:27342)
- purchase_order_product_master_upload (main.py:27714)
- qr_init_upload (main.py:39968)
- qr_init_upload_ajax (main.py:39900)
- receipt_ocr_result (main.py:35734)
- safety_stock_compare_apply (main.py:41432)
- safety_stock_save (main.py:42009)
- safety_stock_upload (main.py:42046)
- statement_check_alias_save (main.py:44867)
- upsert_suffix (db.py:81)

## sqlite_master (1개 함수)

- init_db (main.py:2586)

## starlette (1개 함수)

- _ui_v2_html_inject (main.py:338)

## statement_item_map (8개 함수)

- _stmt_alias_rows (main.py:43404)
- _stmt_import_file (main.py:44477)
- statement_check_alias_delete (main.py:44897)
- statement_check_alias_save (main.py:44867)
- statement_check_alias_update (main.py:44433)
- statement_check_aliases_page (main.py:44290)
- statement_check_export (main.py:44716)
- statement_check_save (main.py:44768)

## statement_rows (7개 함수)

- _stmt_compare (main.py:43523)
- _stmt_import_file (main.py:44477)
- statement_check_delete (main.py:44915)
- statement_check_export (main.py:44716)
- statement_check_month_page (main.py:44125)
- statement_check_page (main.py:44104)
- statement_check_save (main.py:44768)

## statement_uploads (8개 함수)

- _stmt_compare (main.py:43523)
- _stmt_detail_html (main.py:43651)
- _stmt_import_file (main.py:44477)
- statement_check_delete (main.py:44915)
- statement_check_export (main.py:44716)
- statement_check_month_page (main.py:44125)
- statement_check_page (main.py:44104)
- statement_check_save (main.py:44768)

## stock_closing_lines (6개 함수)

- _capture_stock_reflect_record (main.py:37571)
- init_db (main.py:2586)
- master_sc_estimate_test (main.py:7208)
- stock_closing_page (main.py:6410)
- stock_closing_save (main.py:7372)
- stock_closing_verify (main.py:6921)

## stock_closing_saves (11개 함수)

- _sc_mismatch_branches (main.py:11331)
- _sc_missing_branches (main.py:11291)
- _take_stock_snapshot (main.py:31679)
- cron_closing_changes_capture (main.py:37610)
- init_db (main.py:2586)
- master_sc_estimate_test (main.py:7208)
- stock_closing_page (main.py:6410)
- stock_closing_request (main.py:11219)
- stock_closing_save (main.py:7372)
- stock_closing_status_page (main.py:11614)
- stock_closing_verify (main.py:6921)

## stock_daily_snapshot (4개 함수)

- _capture_stock_snapshot_on_input (main.py:31635)
- _stock_closing_live_items (main.py:6081)
- _take_stock_snapshot (main.py:31679)
- stock_closing_save (main.py:7372)

## stock_reflect_records (1개 함수)

- _capture_stock_reflect_record (main.py:37571)

## stocktake_excluded_items (1개 함수)

- _select_stocktake_items (main.py:29337)

## stocktake_record (8개 함수)

- master_stocktake_detail_page (main.py:29588)
- master_stocktake_page (main.py:29479)
- master_stocktake_result_delete (main.py:30075)
- master_stocktake_result_export (main.py:30096)
- master_stocktake_result_page (main.py:29852)
- master_stocktake_result_resubmit (main.py:30037)
- master_stocktake_result_update (main.py:30009)
- master_stocktake_save (main.py:29804)

## stocktake_selection (4개 함수)

- _select_stocktake_items (main.py:29337)
- master_stocktake_detail_page (main.py:29588)
- master_stocktake_page (main.py:29479)
- master_stocktake_result_page (main.py:29852)

## style (15개 함수)

- _my_security_page (main.py:5818)
- _security_page_html (main.py:22716)
- _stmt_detail_html (main.py:43651)
- _stmt_list_html (main.py:43990)
- daily_stocktake_guide (main.py:9336)
- daily_stocktake_page (main.py:7706)
- master_cron_manage_page (main.py:42434)
- master_custom_channel_page (main.py:19439)
- master_qna_list (main.py:2158)
- master_stocktake_result_page (main.py:29852)
- purchase_order_new_product_guide (main.py:26633)
- purchase_order_product_settings_page (main.py:25960)
- qna_list_page (main.py:1789)
- statement_check_aliases_page (main.py:44290)
- statement_check_month_page (main.py:44125)

## survey (20개 함수)

- _survey_public_token (main.py:15661)
- cron_send_survey_unsubmitted_reminder (main.py:19931)
- master_survey_answer_key_link (main.py:17060)
- master_survey_create (main.py:17190)
- master_survey_delete (main.py:17272)
- master_survey_duplicate (main.py:17283)
- master_survey_list_page (main.py:16729)
- master_survey_public_link (main.py:17044)
- master_survey_qr (main.py:17083)
- master_survey_questions_page (main.py:17364)
- master_survey_responses_export (main.py:18640)
- master_survey_responses_page (main.py:18114)
- master_survey_toggle (main.py:17227)
- master_survey_update_info (main.py:17240)
- survey_answer_key_page (main.py:17113)
- survey_edit_page (main.py:16453)
- survey_list_page (main.py:15681)
- survey_public_token_page (main.py:15794)
- survey_submit (main.py:16254)
- survey_write_page (main.py:15804)

## survey_answer (7개 함수)

- master_survey_question_delete (main.py:18092)
- master_survey_questions_page (main.py:17364)
- master_survey_responses_export (main.py:18640)
- master_survey_responses_page (main.py:18114)
- survey_edit_page (main.py:16453)
- survey_edit_submit (main.py:16671)
- survey_submit (main.py:16254)

## survey_question (14개 함수)

- master_survey_duplicate (main.py:17283)
- master_survey_list_page (main.py:16729)
- master_survey_question_delete (main.py:18092)
- master_survey_question_reorder (main.py:17987)
- master_survey_question_save (main.py:17911)
- master_survey_question_toggle (main.py:18078)
- master_survey_questions_page (main.py:17364)
- master_survey_responses_export (main.py:18640)
- master_survey_responses_page (main.py:18114)
- survey_answer_key_page (main.py:17113)
- survey_edit_page (main.py:16453)
- survey_edit_submit (main.py:16671)
- survey_submit (main.py:16254)
- survey_write_page (main.py:15804)

## survey_question_option (9개 함수)

- master_survey_duplicate (main.py:17283)
- master_survey_question_save (main.py:17911)
- master_survey_questions_page (main.py:17364)
- master_survey_responses_export (main.py:18640)
- master_survey_responses_page (main.py:18114)
- survey_answer_key_page (main.py:17113)
- survey_edit_page (main.py:16453)
- survey_submit (main.py:16254)
- survey_write_page (main.py:15804)

## survey_response (10개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19931)
- master_survey_list_page (main.py:16729)
- master_survey_responses_delete (main.py:18621)
- master_survey_responses_export (main.py:18640)
- master_survey_responses_page (main.py:18114)
- master_survey_responses_request_resubmit (main.py:18410)
- survey_edit_page (main.py:16453)
- survey_edit_submit (main.py:16671)
- survey_list_page (main.py:15681)
- survey_submit (main.py:16254)

## survey_score_legend (4개 함수)

- master_survey_create (main.py:17190)
- master_survey_duplicate (main.py:17283)
- survey_edit_page (main.py:16453)
- survey_write_page (main.py:15804)

## survey_section (8개 함수)

- master_survey_duplicate (main.py:17283)
- master_survey_question_reorder (main.py:17987)
- master_survey_questions_page (main.py:17364)
- master_survey_section_delete (main.py:18065)
- master_survey_section_save (main.py:18033)
- survey_answer_key_page (main.py:17113)
- survey_edit_page (main.py:16453)
- survey_write_page (main.py:15804)

## survey_target_list (5개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19931)
- master_survey_responses_export (main.py:18640)
- master_survey_responses_page (main.py:18114)
- master_survey_target_list_clear (main.py:18610)
- master_survey_target_list_upload (main.py:18430)

## system_settings (48개 함수)

- _apply_hq_targets (main.py:73)
- _cl_branch_on_set (main.py:37239)
- _cl_setting_on (main.py:37218)
- _cl_setting_set (main.py:37225)
- _compute_purchase_order_candidates (main.py:24796)
- _cron_failure_notifications_enabled (main.py:42190)
- _cron_job_enabled (main.py:42330)
- _cron_source_custom (main.py:42358)
- _freshness_should_alert (main.py:38615)
- _ns_teams_enabled (main.py:20922)
- _pagedesc_fetch (main.py:4318)
- _process_product_master_csv_text (main.py:38893)
- _process_vendor_master_csv_text (main.py:39139)
- _sales_rolling_set_status (main.py:30612)
- _sc_branch_on_set (main.py:10977)
- _sc_setting_on (main.py:10888)
- _sc_setting_text (main.py:10905)
- _scan_probe_enabled (main.py:13763)
- _select_stocktake_items (main.py:29337)
- _stocktake_send_announce (main.py:29286)
- api_page_desc (main.py:10303)
- closing_notify_toggle_branch_all (main.py:37505)
- column_defaults_save (main.py:4223)
- cron_check_new_purchase (main.py:20072)
- cron_check_qr_raw_mismatch (main.py:20010)
- cron_closing_reminder (main.py:37657)
- cron_fallback_status (main.py:38696)
- cron_send_eod_alert (main.py:20492)
- cron_send_unsubmitted_reminder (main.py:19858)
- cron_stock_closing_reminder (main.py:11550)
- master_cron_manage_page (main.py:42434)
- master_cron_manage_source_url (main.py:42943)
- master_cron_manage_toggle (main.py:42908)
- master_notification_settings_page (main.py:20851)
- master_teams_webhook_page (main.py:21037)
- master_test_eod_alert (main.py:20300)
- master_toggle_eod_alert (main.py:20377)
- master_toggle_eod_alert_test (main.py:20405)
- master_toggle_purchase_new_teams (main.py:20824)
- master_toggle_qr_raw_mismatch_teams (main.py:20797)

## tbody (1개 함수)

- _stmt_detail_html (main.py:43651)

## td (2개 함수)

- _closing_cash_html (main.py:32770)
- notice_list_page (main.py:1032)

## teams_custom_channel (5개 함수)

- cron_send_scheduled_messages (main.py:19812)
- master_custom_channel_add (main.py:19683)
- master_custom_channel_broadcast (main.py:19719)
- master_custom_channel_delete (main.py:19703)
- master_custom_channel_page (main.py:19439)

## teams_draft_message (4개 함수)

- master_draft_delete (main.py:21999)
- master_draft_list (main.py:21957)
- master_draft_save (main.py:21971)
- master_teams_webhook_page (main.py:21037)

## teams_scheduled_message (11개 함수)

- cron_send_scheduled_messages (main.py:19812)
- master_branch_schedule_add (main.py:21869)
- master_branch_schedule_delete (main.py:21944)
- master_branch_schedule_edit (main.py:21919)
- master_branch_schedule_list (main.py:21894)
- master_branch_schedule_toggle (main.py:21907)
- master_custom_channel_page (main.py:19439)
- master_schedule_add (main.py:19749)
- master_schedule_delete (main.py:19798)
- master_schedule_toggle (main.py:19783)
- master_teams_webhook_page (main.py:21037)

## teams_send_log (3개 함수)

- master_webhook_send_log_page (main.py:18808)
- send_teams_notification (main.py:5983)
- send_teams_notification_to_url (main.py:5938)

## teams_webhook (3개 함수)

- master_teams_webhook_page (main.py:21037)
- master_teams_webhook_save (main.py:21689)
- send_teams_notification (main.py:5983)

## trusted_devices (11개 함수)

- _my_security_page (main.py:5818)
- _retire_same_named_active_devices (main.py:5589)
- active_device_count (auth/device.py:242)
- create_trusted_device (auth/device.py:189)
- device_counts_by_login (auth/device.py:252)
- get_device_by_token (auth/device.py:213)
- get_session (auth/login.py:362)
- list_devices (auth/device.py:273)
- my_security_revoke (main.py:5904)
- revoke_device (auth/device.py:282)
- touch_device (auth/device.py:230)

## urllib (23개 함수)

- _build_scan_url (main.py:12353)
- _closing_back_url (main.py:32196)
- _closing_branch_compare_html (main.py:33400)
- _origin_host (main.py:288)
- _sc_adjust_cell (main.py:6380)
- api_popose_po_export (main.py:10731)
- closing_cash_book_xlsx (main.py:35057)
- closing_changes_page (main.py:33955)
- closing_guide_file (main.py:36049)
- closing_image_delete (main.py:36471)
- closing_page (main.py:33469)
- master_daily_stocktake_export (main.py:10595)
- master_qr_generate_bulk (main.py:40891)
- master_survey_responses_export (main.py:18640)
- master_vendor_eval_export (main.py:15327)
- purchase_order_preview_export (main.py:40288)
- purchase_order_verify_export (main.py:40861)
- purchase_tracking_status_export (main.py:28252)
- safety_stock_compare_export (main.py:41579)
- safety_stock_compare_page (main.py:41236)
- safety_stock_tracking_export (main.py:25655)
- statement_check_export (main.py:44716)
- stock_closing_status_page (main.py:11614)

## vendor_evaluation_answer (8개 함수)

- eval_criteria_delete (main.py:22220)
- eval_criteria_option_delete (main.py:22283)
- master_vendor_eval_export (main.py:15327)
- master_vendor_eval_page (main.py:15077)
- vendor_eval_edit_page (main.py:14770)
- vendor_eval_edit_submit (main.py:14916)
- vendor_eval_history (main.py:14695)
- vendor_eval_submit (main.py:14624)

## vendor_evaluation_v2 (14개 함수)

- _vendor_eval_completed_target_count (main.py:417)
- master_vendor_eval_delete (main.py:15284)
- master_vendor_eval_delete_all (main.py:15302)
- master_vendor_eval_export (main.py:15327)
- master_vendor_eval_page (main.py:15077)
- master_vendor_eval_request_resubmit (main.py:15267)
- master_vendor_eval_summary (main.py:15391)
- vendor_eval_edit_page (main.py:14770)
- vendor_eval_edit_submit (main.py:14916)
- vendor_eval_history (main.py:14695)
- vendor_eval_page (main.py:14388)
- vendor_eval_reeval_next (main.py:14980)
- vendor_eval_reeval_start (main.py:14751)
- vendor_eval_submit (main.py:14624)

## vendor_master (8개 함수)

- _demo_purchase_rows (main.py:537)
- _process_vendor_master_csv_text (main.py:39139)
- _vendor_eval_target_vendor_count (main.py:410)
- init_db (main.py:2586)
- master_page (main.py:22946)
- vendor_master_add (main.py:15602)
- vendor_master_delete (main.py:15626)
- vendor_master_page (main.py:15506)
# 테이블별 사용 함수


## accounts (20개 함수)

- _create_device_auto_session (main.py:5604)
- _device_branch_choices (main.py:5495)
- _safety_stock_page_response (main.py:1234)
- _security_page_html (main.py:22640)
- add_branch (auth/login.py:170)
- authenticate (auth/login.py:282)
- auto_login (main.py:5917)
- delete_branch (auth/login.py:241)
- get_branches (auth/login.py:148)
- get_session (auth/login.py:362)
- init_auth_db (auth/login.py:53)
- master_notice_list (main.py:1331)
- master_security_issue_code (main.py:22804)
- master_stocktake_detail_page (main.py:29512)
- master_stocktake_page (main.py:29403)
- master_stocktake_result_page (main.py:29776)
- master_stocktake_result_resubmit (main.py:29961)
- master_stocktake_save (main.py:29728)
- master_view_as (main.py:22827)
- update_branch_account (auth/login.py:197)

## adjustment_log (5개 함수)

- _apply_hq_targets (main.py:73)
- adjust_delete_all_logs (main.py:14154)
- adjust_delete_logs (main.py:14127)
- adjust_get (main.py:13839)
- adjust_post (main.py:14090)

## auto_login_tokens (2개 함수)

- create_auto_login_token (auth/login.py:435)
- get_auto_login_info (auth/login.py:451)

## calendar (3개 함수)

- _cash_book_collect (main.py:34678)
- closing_cash_book_page (main.py:34859)
- closing_cash_book_xlsx (main.py:34981)

## cand (1개 함수)

- _po_get_unregistered_products (main.py:27005)

## cash_daily_movements (2개 함수)

- _closing_cash_carry (main.py:32575)
- _payment_upsert_cash_movement (main.py:31854)

## class (10개 함수)

- _closing_cash_html (main.py:32694)
- _po_verify_render_section (main.py:40553)
- closing_cash_book_page (main.py:34859)
- master_notice_detail (main.py:1554)
- master_notice_list (main.py:1331)
- notice_list_page (main.py:1032)
- purchase_order_product_settings_page (main.py:25884)
- safety_stock_compare_page (main.py:41160)
- safety_stock_page (main.py:41607)
- safety_stock_tracking_page (main.py:25429)

## closing_cash (5개 함수)

- _cash_book_collect (main.py:34678)
- _closing_cash_carry (main.py:32575)
- _closing_cash_load (main.py:32554)
- closing_cash_save (main.py:34547)
- closing_page (main.py:33393)

## closing_cash_lines (5개 함수)

- _cash_book_collect (main.py:34678)
- _closing_cash_carry (main.py:32575)
- _closing_cash_load (main.py:32554)
- closing_cash_save (main.py:34547)
- closing_page (main.py:33393)

## closing_change_records (1개 함수)

- _capture_closing_change_record (main.py:33856)

## closing_guide_files (4개 함수)

- _closing_guide_bar (main.py:32946)
- closing_guide_file (main.py:35973)
- closing_guide_upload (main.py:35837)
- closing_guide_view (main.py:35891)

## closing_issues (1개 함수)

- closing_save (main.py:35080)

## closing_memos (2개 함수)

- _closing_get_memos (main.py:32520)
- _closing_save_memo (main.py:32527)

## closing_row_orders (2개 함수)

- _closing_row_order (main.py:32244)
- closing_row_order_save (main.py:34392)

## closing_saves (8개 함수)

- _cl_notify_targets (main.py:37180)
- _closing_get_save (main.py:32511)
- _closing_verify_current (main.py:36645)
- _security_page_html (main.py:22640)
- closing_changes_page (main.py:33879)
- closing_page (main.py:33393)
- closing_save (main.py:35080)
- cron_closing_changes_capture (main.py:37534)

## collections (2개 함수)

- _capture_safety_stock_snapshot (main.py:25165)
- _closing_verify_day_diff (main.py:36679)

## cron_failure_log (3개 함수)

- _cron_last_failure (main.py:42338)
- cron_failure_log_page (main.py:42166)
- report_cron_failure (main.py:42128)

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

- _closing_branch_compare_html (main.py:33324)
- _closing_receipt_form_html (main.py:34162)
- _closing_verify_compare_html (main.py:33245)
- _safety_stock_page_response (main.py:1234)
- closing_changes_page (main.py:33879)
- closing_page (main.py:33393)
- closing_payments_page (main.py:36442)
- closing_verify_page (main.py:36754)
- closing_verify_preview (main.py:36809)
- daily_stocktake_page (main.py:7706)
- daily_stocktake_test (main.py:9418)
- master_daily_stocktake_page (main.py:10411)
- purchase_order_preview_page (main.py:25620)
- purchase_order_settings_guide (main.py:26667)
- stock_closing_page (main.py:6410)
- stock_closing_status_page (main.py:11614)
- stock_closing_verify (main.py:6921)
- stock_closing_verify_sample (main.py:7142)

## datetime (98개 함수)

- _auto_safety_daily_stats (main.py:24677)
- _backfill_safety_stock_snapshots (main.py:25304)
- _capture_closing_change_record (main.py:33856)
- _capture_stock_reflect_record (main.py:37495)
- _capture_stock_snapshot_on_input (main.py:31559)
- _cash_book_collect (main.py:34678)
- _cleanup_orphan_inventory (main.py:28449)
- _cleanup_sales_retention (main.py:30495)
- _closing_cash_carry (main.py:32575)
- _closing_cash_html (main.py:32694)
- _compute_purchase_tracking_snapshot (main.py:37847)
- _compute_safety_recommendations (main.py:40903)
- _db_admin_collect_overview (main.py:23372)
- _demo_purchase_rows (main.py:537)
- _dst_validate_common (main.py:9788)
- _eod_alert_candidates (main.py:20094)
- _fallback_sweep_stale (main.py:28837)
- _fetch_and_process_purchase_records_csv (main.py:38051)
- _hours_ago (main.py:42349)
- _hq_today (main.py:68)
- _ingest_http_last_modified_iso (main.py:28602)
- _kst_now (main.py:40093)
- _kst_today (main.py:14357)
- _now (auth/device.py:25)
- _payment_backfill_snapshots (main.py:32067)
- _payment_cleanup_old_records (main.py:31188)
- _payment_freshness (main.py:31071)
- _payment_parse_kst_ts (main.py:31371)
- _payment_parse_s3_lm (main.py:31382)
- _payment_refresh_start_snapshot (main.py:31908)
- _public_watermark_html (main.py:15619)
- _receipt_ocr_backfill (main.py:35530)
- _safety_compare_load (main.py:41009)
- _safety_stock_dormant_sweep (main.py:24619)
- _sales_rolling_dates (main.py:30525)
- _sc_day_flows (main.py:6220)
- _sc_match_flows (main.py:6287)
- _scan_confirm_core (main.py:13333)
- _scan_get_core (main.py:13029)
- _scan_speed_hit (main.py:13522)

## device_auth_pending (4개 함수)

- consume_pending_login (auth/device.py:323)
- create_pending_login (auth/device.py:295)
- get_pending_login (auth/device.py:311)
- increment_pending_attempt (auth/device.py:330)

## device_registration_codes (2개 함수)

- create_registration_code (auth/device.py:133)
- verify_registration_code (auth/device.py:152)

## email (4개 함수)

- _ingest_http_last_modified_iso (main.py:28602)
- _payment_freshness (main.py:31071)
- _payment_parse_s3_lm (main.py:31382)
- send_email (main.py:42072)

## eod_alert_exclusion (4개 함수)

- _eod_alert_candidates (main.py:20094)
- purchase_order_eod_exception_list (main.py:27803)
- purchase_order_eod_exception_save (main.py:27817)
- purchase_order_product_settings_page (main.py:25884)

## eod_alert_log (2개 함수)

- _eod_alert_candidates (main.py:20094)
- cron_send_eod_alert (main.py:20416)

## eval_criteria (11개 함수)

- eval_criteria_add (main.py:22099)
- eval_criteria_delete (main.py:22144)
- eval_criteria_option_add (main.py:22181)
- eval_criteria_page (main.py:21939)
- eval_criteria_toggle (main.py:22167)
- eval_criteria_update_info (main.py:22123)
- master_vendor_eval_export (main.py:15303)
- master_vendor_eval_page (main.py:15053)
- vendor_eval_edit_page (main.py:14746)
- vendor_eval_history (main.py:14671)
- vendor_eval_page (main.py:14364)

## eval_criteria_option (8개 함수)

- eval_criteria_option_add (main.py:22181)
- eval_criteria_option_delete (main.py:22207)
- eval_criteria_option_edit (main.py:22233)
- eval_criteria_page (main.py:21939)
- vendor_eval_edit_page (main.py:14746)
- vendor_eval_edit_submit (main.py:14892)
- vendor_eval_page (main.py:14364)
- vendor_eval_submit (main.py:14600)

## external_ingest_receipts (6개 함수)

- _external_ingest_status (main.py:28740)
- _record_external_ingest_receipt (main.py:28678)
- cron_check_external_data_freshness (main.py:38557)
- cron_fallback_status (main.py:38620)
- dashboard (main.py:11740)
- master_cron_manage_page (main.py:42358)

## fallback_payloads (10개 함수)

- _fallback_discard (main.py:28822)
- _fallback_peek (main.py:28805)
- _fallback_peek_with_meta (main.py:28791)
- _fallback_put (main.py:28632)
- _fallback_sweep_stale (main.py:28837)
- _fallback_take_with_meta (main.py:28652)
- _payment_live_local_health (main.py:31136)
- cron_fallback_status (main.py:38620)
- init_db (main.py:2586)
- master_cron_manage_page (main.py:42358)

## fastapi (39개 함수)

- _dst_draft_scope (main.py:10038)
- _dst_parse_counts (main.py:9584)
- _dst_parse_locs (main.py:9612)
- _dst_validate_common (main.py:9788)
- _generate_app_icon (main.py:22382)
- api_daily_stocktake_draft_get (main.py:10058)
- api_daily_stocktake_draft_post (main.py:10098)
- api_daily_stocktake_status (main.py:10006)
- api_page_desc (main.py:10303)
- api_presence_heartbeat (main.py:10339)
- api_presence_list (main.py:10384)
- closing_guide_file (main.py:35973)
- closing_guide_official (main.py:35959)
- closing_image (main.py:35804)
- closing_notify_toggle (main.py:37382)
- closing_notify_toggle_branch (main.py:37407)
- closing_notify_toggle_branch_all (main.py:37429)
- closing_reminder_test (main.py:37464)
- daily_stocktake_close (main.py:9874)
- daily_stocktake_delete (main.py:10263)
- daily_stocktake_reopen (main.py:9957)
- daily_stocktake_save (main.py:9818)
- inquiry_photo (main.py:36304)
- pwa_manifest (main.py:22304)
- pwa_service_worker (main.py:22321)
- qr_download (main.py:12459)
- scan_probe (main.py:13754)
- stock_closing_notify_desc (main.py:11089)
- stock_closing_notify_toggle (main.py:11053)
- stock_closing_notify_toggle_branch (main.py:11120)
- stock_closing_notify_toggle_branch_all (main.py:11182)
- stock_closing_reminder_test (main.py:11512)
- stock_closing_request (main.py:11219)
- stock_closing_request_test (main.py:11474)
- stock_closing_save (main.py:7372)
- ui_fonts (main.py:22558)
- ui_mock_preview (main.py:22412)
- ui_preview (main.py:22460)
- ui_v2_css (main.py:22451)

## hq_bonus_log (2개 함수)

- _apply_hq_targets (main.py:73)
- init_db (main.py:2586)

## html (55개 함수)

- _cash_book_rows_html (main.py:34814)
- _cl_notify_panel (main.py:37314)
- _closing_box (main.py:33377)
- _closing_branch_compare_html (main.py:33324)
- _closing_cash_html (main.py:32694)
- _closing_compare_table_html (main.py:33129)
- _closing_guide_bar (main.py:32946)
- _closing_receipt_form_html (main.py:34162)
- _closing_stat_chip (main.py:32140)
- _closing_status_card (main.py:32130)
- _closing_verify_compare_html (main.py:33245)
- _closing_verify_example_html (main.py:36732)
- _device_profile_form_fields (main.py:5563)
- _device_verify_html (main.py:5756)
- _my_security_page (main.py:5818)
- _po_verify_export_form_html (main.py:40625)
- _po_verify_page_html (main.py:40587)
- _po_verify_render_section (main.py:40553)
- _purchase_record_status_badge (main.py:701)
- _safety_stock_page_response (main.py:1234)
- _security_page_html (main.py:22640)
- adjust_get (main.py:13839)
- closing_cash_book_page (main.py:34859)
- closing_changes_page (main.py:33879)
- closing_guide_view (main.py:35891)
- closing_page (main.py:33393)
- closing_payments_page (main.py:36442)
- closing_receipt_view (main.py:36339)
- closing_verify_page (main.py:36754)
- closing_verify_preview (main.py:36809)
- dashboard (main.py:11740)
- inquiry_page (main.py:36016)
- inventory_page (main.py:12061)
- master_cron_manage_page (main.py:42358)
- master_data_page (main.py:23954)
- master_inquiries_page (main.py:36193)
- master_login_history_page (main.py:18840)
- master_stocktake_result_page (main.py:29776)
- master_survey_responses_page (main.py:18038)
- master_vendor_eval_page (main.py:15053)

## id (3개 함수)

- _stmt_detail_html (main.py:43575)
- master_db_admin_page (main.py:23716)
- purchase_tracking_status_page (main.py:27843)

## if (7개 함수)

- _capture_stock_reflect_record (main.py:37495)
- _ensure_closing_change_records (main.py:33847)
- cron_cleanup_old_data (main.py:820)
- ensure_rollup_tables (rollup_actuals.py:18)
- init_auth_db (auth/login.py:53)
- init_db (main.py:2586)
- init_device_auth_db (auth/device.py:54)

## in (3개 함수)

- _db_admin_build_metric_jobs (main.py:23294)
- _db_admin_collect_overview (main.py:23372)
- cron_cleanup_old_data (main.py:820)

## information_schema (1개 함수)

- _db_admin_collect_overview (main.py:23372)

## input (2개 함수)

- _closing_cash_html (main.py:32694)
- purchase_order_product_settings_page (main.py:25884)

## inquiries (5개 함수)

- inquiry_page (main.py:36016)
- inquiry_photo (main.py:36304)
- inquiry_submit (main.py:36099)
- master_inquiries_page (main.py:36193)
- master_inquiries_read (main.py:36278)

## inquiry_photos (3개 함수)

- inquiry_photo (main.py:36304)
- inquiry_submit (main.py:36099)
- master_inquiries_page (main.py:36193)

## inventory (23개 함수)

- _adjust_quantity_with_conn (main.py:12804)
- _capture_stock_snapshot_on_input (main.py:31559)
- _cleanup_orphan_inventory (main.py:28449)
- _daily_stocktake_items (main.py:7625)
- _dst_base_version (main.py:7603)
- _fetch_and_process_s3_csv (main.py:28852)
- _process_raw_upload (main.py:39376)
- _process_raw_upload_master (main.py:39197)
- _safety_stock_dormant_sweep (main.py:24619)
- _stock_closing_live_items (main.py:6081)
- _take_stock_snapshot (main.py:31603)
- api_qty (main.py:14169)
- cron_check_qr_raw_mismatch (main.py:19934)
- dashboard (main.py:11740)
- inventory_delete_selected (main.py:12227)
- inventory_page (main.py:12061)
- master_data_add (main.py:24125)
- master_data_upload (main.py:24173)
- master_stocktake_detail_page (main.py:29512)
- master_test_qr_raw_mismatch (main.py:20600)
- qr_init_upload (main.py:39892)
- qr_init_upload_ajax (main.py:39824)
- voice_aliases_page (main.py:10178)

## inventory_orphan_cleanup_log (2개 함수)

- _cleanup_orphan_inventory (main.py:28449)
- _log_row (main.py:28533)

## io (5개 함수)

- master_stocktake_result_export (main.py:30020)
- master_survey_target_list_upload (main.py:18354)
- purchase_order_product_master_upload (main.py:27638)
- safety_stock_compare_export (main.py:41503)
- safety_stock_upload (main.py:41970)

## items (22개 함수)

- _adjust_quantity_with_conn (main.py:12804)
- _demo_purchase_rows (main.py:537)
- _do_scan_and_log (main.py:13473)
- _fetch_and_process_s3_csv (main.py:28852)
- _process_raw_upload (main.py:39376)
- _process_raw_upload_master (main.py:39197)
- _scan_get_core (main.py:13029)
- adjust_get (main.py:13839)
- adjust_post (main.py:14090)
- generate_qr_image (main.py:12505)
- is_item_consumable (main.py:181)
- master_data_add (main.py:24125)
- master_data_delete_all (main.py:24260)
- master_data_delete_selected (main.py:24239)
- master_data_page (main.py:23954)
- master_data_upload (main.py:24173)
- master_page (main.py:22870)
- master_qr_generate_bulk (main.py:40815)
- qr_download (main.py:12459)
- qr_page (main.py:12528)
- scan_dup (main.py:13136)
- scan_post (main.py:13793)

## l (1개 함수)

- _sync_item_names_by_code (main.py:28398)

## login_history (2개 함수)

- create_session (auth/login.py:345)
- master_login_history_page (main.py:18840)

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

- _build_po_verify_excel (main.py:40643)
- _build_purchase_order_excel (main.py:40123)
- _parse_sales_xlsx (main.py:30701)
- master_daily_stocktake_export (main.py:10595)
- master_stocktake_result_export (main.py:30020)
- master_survey_responses_export (main.py:18564)
- master_vendor_eval_export (main.py:15303)
- purchase_tracking_status_export (main.py:28176)
- safety_stock_compare_export (main.py:41503)
- statement_check_export (main.py:44640)

## order_cycle_vendor_rule (4개 함수)

- _compute_purchase_order_candidates (main.py:24720)
- purchase_order_product_settings_page (main.py:25884)
- purchase_order_vendor_rule_delete (main.py:27622)
- purchase_order_vendor_rule_save (main.py:27573)

## order_policy (1개 함수)

- _parse_order_cycle (main.py:27166)

## page_presence (2개 함수)

- api_presence_heartbeat (main.py:10339)
- api_presence_list (main.py:10384)

## payment_day_snapshots (9개 함수)

- _closing_load_all (main.py:32173)
- _payment_available_branch_names (main.py:32060)
- _payment_available_dates (main.py:32053)
- _payment_insert_snapshot (main.py:31868)
- _payment_refresh_start_snapshot (main.py:31908)
- _payment_rows_for_date (main.py:32014)
- _payment_snapshot_row (main.py:31885)
- _security_page_html (main.py:22640)
- cron_backfill_payment_snapshots (main.py:918)

## payment_records (23개 함수)

- _cash_book_collect (main.py:34678)
- _cl_notify_panel (main.py:37314)
- _cl_notify_targets (main.py:37180)
- _closing_cash_carry (main.py:32575)
- _closing_guess_guardians (main.py:32458)
- _closing_load_all (main.py:32173)
- _closing_mslot_groups (main.py:33223)
- _closing_payment_fingerprint (main.py:32281)
- _closing_resolve_branch (main.py:32153)
- _closing_verify_current (main.py:36645)
- _payment_available_branch_names (main.py:32060)
- _payment_available_dates (main.py:32053)
- _payment_backfill_snapshots (main.py:32067)
- _payment_capture_start_snapshot (main.py:31960)
- _payment_cleanup_old_records (main.py:31188)
- _payment_create_final_snapshots (main.py:31975)
- _payment_live_rows (main.py:31826)
- _payment_rows_for_date (main.py:32014)
- _save_payment_rows (main.py:30986)
- closing_changes_page (main.py:33879)
- closing_page (main.py:33393)
- cron_backfill_payment_snapshots (main.py:918)
- master_cron_manage_page (main.py:42358)

## payment_slot_state (1개 함수)

- _save_payment_rows (main.py:30986)

## payment_sync_log (9개 함수)

- _payment_cleanup_old_records (main.py:31188)
- _payment_live_local_health (main.py:31136)
- _payment_log_insert (main.py:31116)
- _payment_prev_success (main.py:31052)
- closing_page (main.py:33393)
- closing_verify_page (main.py:36754)
- cron_check_external_data_freshness (main.py:38557)
- cron_fallback_status (main.py:38620)
- master_cron_manage_page (main.py:42358)

## permission_template (2개 함수)

- get_permission_templates (auth/login.py:492)
- save_permission_template (auth/login.py:513)

## permission_template_item (2개 함수)

- get_template_items (auth/login.py:502)
- save_permission_template (auth/login.py:513)

## pg_stat_user_tables (1개 함수)

- _db_admin_collect_overview (main.py:23372)

## pil (4개 함수)

- _compress_image_for_teams_upload (main.py:21648)
- _generate_app_icon (main.py:22382)
- closing_upload (main.py:35721)
- generate_qr_bytes (main.py:12366)

## product_lead_time (1개 함수)

- _process_lead_time_upload (main.py:37954)

## product_master (31개 함수)

- _cleanup_orphan_inventory (main.py:28449)
- _compute_purchase_order_candidates (main.py:24720)
- _compute_purchase_tracking_snapshot (main.py:37847)
- _compute_safety_recommendations (main.py:40903)
- _daily_stocktake_pm_map (main.py:7550)
- _demo_purchase_rows (main.py:537)
- _eod_alert_candidates (main.py:20094)
- _fetch_and_process_purchase_records_csv (main.py:38051)
- _item_cost_map (rollup_actuals.py:109)
- _po_get_unregistered_products (main.py:27005)
- _po_load_product_info (main.py:40104)
- _po_resolve_item_code (main.py:27738)
- _po_verify_build_context (main.py:40436)
- _process_product_master_csv_text (main.py:38817)
- _process_purchase_records_upload (main.py:37748)
- _set_manual_safety_override (main.py:27182)
- _set_min_safety_qty (main.py:27139)
- _set_order_cycle (main.py:27205)
- _stmt_products (main.py:43301)
- init_db (main.py:2586)
- is_item_consumable (main.py:181)
- purchase_order_product_master_bulk_apply (main.py:27464)
- purchase_order_product_master_bulk_save (main.py:27368)
- purchase_order_product_master_hide (main.py:27526)
- purchase_order_product_master_register_new (main.py:27072)
- purchase_order_product_master_save (main.py:27266)
- purchase_order_product_master_unhide_item (main.py:27549)
- purchase_order_product_master_upload (main.py:27638)
- purchase_order_product_settings_page (main.py:25884)
- purchase_order_settings_guide (main.py:26667)
- purchase_tracking_page (main.py:24272)

## product_voice_alias (2개 함수)

- _voice_alias_map (main.py:9751)
- voice_aliases_save (main.py:10223)

## psycopg2 (1개 함수)

- _capture_safety_stock_snapshot (main.py:25165)

## pull_requests (4개 함수)

- _create_pull_request (main.py:38337)
- cron_pull_request_complete (main.py:38421)
- cron_pull_request_pending (main.py:38390)
- master_pull_request_status (main.py:42778)

## purchase_approvals (2개 함수)

- cron_upload_purchase_approvals (main.py:38448)
- master_purchase_approvals_data (main.py:42803)

## purchase_order_monthly_exception (5개 함수)

- _compute_purchase_order_candidates (main.py:24720)
- purchase_order_monthly_exception_list (main.py:27749)
- purchase_order_monthly_exception_save (main.py:27769)
- purchase_order_product_settings_page (main.py:25884)
- purchase_order_settings_guide (main.py:26667)

## purchase_records (17개 함수)

- _compute_purchase_order_candidates (main.py:24720)
- _compute_purchase_tracking_snapshot (main.py:37847)
- _daily_stocktake_pm_map (main.py:7550)
- _eod_alert_candidates (main.py:20094)
- _fetch_and_process_purchase_records_csv (main.py:38051)
- _po_get_unregistered_products (main.py:27005)
- _process_purchase_records_upload (main.py:37748)
- _safety_stock_dormant_sweep (main.py:24619)
- _stmt_fetch_orders (main.py:43390)
- fetch_new_purchase_records_since (main.py:676)
- fetch_purchase_records (main.py:621)
- init_db (main.py:2586)
- master_cron_manage_page (main.py:42358)
- purchase_tracking_page (main.py:24272)
- purchase_tracking_status_export (main.py:28176)
- purchase_tracking_status_page (main.py:27843)
- recompute_month (rollup_actuals.py:134)

## purchase_tracking_snapshot (4개 함수)

- _compute_purchase_tracking_snapshot (main.py:37847)
- purchase_tracking_history_page (main.py:28289)
- purchase_tracking_status_export (main.py:28176)
- purchase_tracking_status_page (main.py:27843)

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

- _stmt_parse_pdf (main.py:43223)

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

- qr_init_upload (main.py:39892)
- qr_init_upload_ajax (main.py:39824)

## raw_inventory (22개 함수)

- _capture_stock_snapshot_on_input (main.py:31559)
- _cleanup_orphan_inventory (main.py:28449)
- _eod_alert_candidates (main.py:20094)
- _fetch_and_process_s3_csv (main.py:28852)
- _po_get_unregistered_products (main.py:27005)
- _process_raw_upload (main.py:39376)
- _process_raw_upload_master (main.py:39197)
- _raw_inventory_map_asof (main.py:25262)
- _select_stocktake_items (main.py:29261)
- _sync_item_names_by_code (main.py:28398)
- _take_stock_snapshot (main.py:31603)
- dashboard (main.py:11740)
- fetch_raw_inventory (main.py:6055)
- master_data_add (main.py:24125)
- master_data_upload (main.py:24173)
- master_page (main.py:22870)
- master_stocktake_detail_page (main.py:29512)
- purchase_tracking_status_export (main.py:28176)
- purchase_tracking_status_page (main.py:27843)
- raw_branch_page (main.py:39576)
- raw_upload_clear (main.py:39552)
- raw_upload_page (main.py:25757)

## raw_inventory_history (3개 함수)

- _fetch_and_process_s3_csv (main.py:28852)
- _raw_inventory_map_asof (main.py:25262)
- stock_closing_verify (main.py:6921)

## raw_inventory_sync_state (3개 함수)

- _fetch_and_process_s3_csv (main.py:28852)
- dashboard (main.py:11740)
- init_db (main.py:2586)

## receipt_entries (4개 함수)

- _closing_load_all (main.py:32173)
- _closing_save_receipt_groups (main.py:32998)
- closing_receipt_page (main.py:34205)
- closing_receipt_save (main.py:34253)

## receipt_entry_lines (4개 함수)

- _closing_load_all (main.py:32173)
- _closing_save_receipt_groups (main.py:32998)
- closing_receipt_page (main.py:34205)
- closing_receipt_save (main.py:34253)

## receipt_images (8개 함수)

- _receipt_ocr_backfill (main.py:35530)
- closing_image (main.py:35804)
- closing_image_delete (main.py:36395)
- closing_page (main.py:33393)
- closing_receipt_view (main.py:36339)
- closing_upload (main.py:35721)
- init_db (main.py:2586)
- receipt_ocr_image (main.py:35633)

## receipt_ocr_corrections (1개 함수)

- _closing_save_receipt_groups (main.py:32998)

## receipt_ocr_jobs (7개 함수)

- _receipt_ocr_backfill (main.py:35530)
- _receipt_ocr_enqueue (main.py:35519)
- closing_page (main.py:33393)
- closing_upload (main.py:35721)
- receipt_ocr_claim (main.py:35579)
- receipt_ocr_image (main.py:35633)
- receipt_ocr_result (main.py:35658)

## receipt_ocr_parser (1개 함수)

- _receipt_ocr_clean_payload (main.py:35549)

## receipt_ocr_results (2개 함수)

- _closing_receipt_ocr_prefill (main.py:33076)
- receipt_ocr_result (main.py:35658)

## rollup_actuals (3개 함수)

- _rollup_dirty_quietly (main.py:37634)
- _save_sales_rows (main.py:30324)
- cron_rollup_monthly_actuals (main.py:37695)

## rollup_dirty_month (2개 함수)

- mark_rollup_dirty (rollup_actuals.py:79)
- rollup_months (rollup_actuals.py:215)

## safety_stock (12개 함수)

- _compute_purchase_order_candidates (main.py:24720)
- _compute_safety_recommendations (main.py:40903)
- _eod_alert_candidates (main.py:20094)
- _po_get_unregistered_products (main.py:27005)
- _po_verify_build_context (main.py:40436)
- _safety_stock_dormant_sweep (main.py:24619)
- safety_stock_compare_apply (main.py:41356)
- safety_stock_delete (main.py:42033)
- safety_stock_delete_all (main.py:42054)
- safety_stock_page (main.py:41607)
- safety_stock_save (main.py:41933)
- safety_stock_upload (main.py:41970)

## safety_stock_change_log (1개 함수)

- safety_stock_compare_apply (main.py:41356)

## safety_stock_daily_snapshot (5개 함수)

- _capture_safety_stock_snapshot (main.py:25165)
- _safety_tracking_fetch (main.py:25335)
- _safety_tracking_summary (main.py:25410)
- init_db (main.py:2586)
- safety_stock_tracking_page (main.py:25429)

## safety_stock_dormant (1개 함수)

- _safety_stock_dormant_sweep (main.py:24619)

## sales_excluded_summary (4개 함수)

- _cleanup_sales_retention (main.py:30495)
- _known_excluded_names (main.py:30291)
- _save_sales_excluded (main.py:30301)
- _sync_sales_records (main.py:30395)

## sales_item_alias (2개 함수)

- _sales_alias_map (main.py:30235)
- init_db (main.py:2586)

## sales_records (12개 함수)

- _auto_safety_daily_stats (main.py:24677)
- _branch_safety_rows (main.py:1209)
- _cleanup_sales_retention (main.py:30495)
- _compute_safety_recommendations (main.py:40903)
- _eod_alert_candidates (main.py:20094)
- _safety_compare_load (main.py:41009)
- _safety_stock_dormant_sweep (main.py:24619)
- _save_sales_rows (main.py:30324)
- _sc_day_flows (main.py:6220)
- _sync_sales_records (main.py:30395)
- master_cron_manage_page (main.py:42358)
- recompute_month (rollup_actuals.py:134)

## scan_log (14개 함수)

- _do_scan_and_log (main.py:13473)
- _sc_day_flows (main.py:6220)
- _scan_confirm_core (main.py:13333)
- _scan_get_core (main.py:13029)
- _scan_speed_hit (main.py:13522)
- _stock_closing_live_items (main.py:6081)
- _today_scan_out_map (main.py:51)
- dashboard (main.py:11740)
- master_sc_estimate_test (main.py:7208)
- scan_done (main.py:13545)
- scan_log_delete (main.py:22254)
- scan_log_delete_all (main.py:22282)
- scan_log_page (main.py:14191)
- scan_post (main.py:13793)

## scan_pending_confirm (4개 함수)

- _scan_confirm_core (main.py:13333)
- _scan_get_core (main.py:13029)
- init_db (main.py:2586)
- scan_dup (main.py:13136)

## scan_probe_log (1개 함수)

- scan_probe (main.py:13754)

## scan_view_log (2개 함수)

- _scan_log_view (main.py:12908)
- scan_done (main.py:13545)

## sessions (9개 함수)

- _view_as_readonly_guard (main.py:237)
- create_session (auth/login.py:345)
- delete_session (auth/login.py:428)
- get_session (auth/login.py:362)
- init_auth_db (auth/login.py:53)
- master_view_as (main.py:22827)
- master_view_as_exit (main.py:22852)
- my_security_enroll (main.py:5875)
- revoke_device (auth/device.py:282)

## set (34개 함수)

- _apply_hq_targets (main.py:73)
- _capture_safety_stock_snapshot (main.py:25165)
- _compute_purchase_tracking_snapshot (main.py:37847)
- _dst_write_counts (main.py:9664)
- _fetch_and_process_purchase_records_csv (main.py:38051)
- _fetch_and_process_s3_csv (main.py:28852)
- _freshness_should_alert (main.py:38539)
- _payment_upsert_cash_movement (main.py:31854)
- _process_lead_time_upload (main.py:37954)
- _process_product_master_csv_text (main.py:38817)
- _process_purchase_records_upload (main.py:37748)
- _process_raw_upload (main.py:39376)
- _process_raw_upload_master (main.py:39197)
- _process_vendor_master_csv_text (main.py:39063)
- _sales_rolling_set_status (main.py:30536)
- api_daily_stocktake_draft_post (main.py:10098)
- api_presence_heartbeat (main.py:10339)
- closing_cash_save (main.py:34547)
- cron_upload_purchase_approvals (main.py:38448)
- mark_rollup_dirty (rollup_actuals.py:79)
- master_data_add (main.py:24125)
- master_data_upload (main.py:24173)
- master_survey_target_list_upload (main.py:18354)
- notice_popup_dismiss (main.py:1181)
- purchase_order_product_master_save (main.py:27266)
- purchase_order_product_master_upload (main.py:27638)
- qr_init_upload (main.py:39892)
- qr_init_upload_ajax (main.py:39824)
- receipt_ocr_result (main.py:35658)
- safety_stock_compare_apply (main.py:41356)
- safety_stock_save (main.py:41933)
- safety_stock_upload (main.py:41970)
- statement_check_alias_save (main.py:44791)
- upsert_suffix (db.py:81)

## sqlite_master (1개 함수)

- init_db (main.py:2586)

## starlette (1개 함수)

- _ui_v2_html_inject (main.py:338)

## statement_item_map (8개 함수)

- _stmt_alias_rows (main.py:43328)
- _stmt_import_file (main.py:44401)
- statement_check_alias_delete (main.py:44821)
- statement_check_alias_save (main.py:44791)
- statement_check_alias_update (main.py:44357)
- statement_check_aliases_page (main.py:44214)
- statement_check_export (main.py:44640)
- statement_check_save (main.py:44692)

## statement_rows (7개 함수)

- _stmt_compare (main.py:43447)
- _stmt_import_file (main.py:44401)
- statement_check_delete (main.py:44839)
- statement_check_export (main.py:44640)
- statement_check_month_page (main.py:44049)
- statement_check_page (main.py:44028)
- statement_check_save (main.py:44692)

## statement_uploads (8개 함수)

- _stmt_compare (main.py:43447)
- _stmt_detail_html (main.py:43575)
- _stmt_import_file (main.py:44401)
- statement_check_delete (main.py:44839)
- statement_check_export (main.py:44640)
- statement_check_month_page (main.py:44049)
- statement_check_page (main.py:44028)
- statement_check_save (main.py:44692)

## stock_closing_lines (6개 함수)

- _capture_stock_reflect_record (main.py:37495)
- init_db (main.py:2586)
- master_sc_estimate_test (main.py:7208)
- stock_closing_page (main.py:6410)
- stock_closing_save (main.py:7372)
- stock_closing_verify (main.py:6921)

## stock_closing_saves (11개 함수)

- _sc_mismatch_branches (main.py:11331)
- _sc_missing_branches (main.py:11291)
- _take_stock_snapshot (main.py:31603)
- cron_closing_changes_capture (main.py:37534)
- init_db (main.py:2586)
- master_sc_estimate_test (main.py:7208)
- stock_closing_page (main.py:6410)
- stock_closing_request (main.py:11219)
- stock_closing_save (main.py:7372)
- stock_closing_status_page (main.py:11614)
- stock_closing_verify (main.py:6921)

## stock_daily_snapshot (4개 함수)

- _capture_stock_snapshot_on_input (main.py:31559)
- _stock_closing_live_items (main.py:6081)
- _take_stock_snapshot (main.py:31603)
- stock_closing_save (main.py:7372)

## stock_reflect_records (1개 함수)

- _capture_stock_reflect_record (main.py:37495)

## stocktake_excluded_items (1개 함수)

- _select_stocktake_items (main.py:29261)

## stocktake_record (8개 함수)

- master_stocktake_detail_page (main.py:29512)
- master_stocktake_page (main.py:29403)
- master_stocktake_result_delete (main.py:29999)
- master_stocktake_result_export (main.py:30020)
- master_stocktake_result_page (main.py:29776)
- master_stocktake_result_resubmit (main.py:29961)
- master_stocktake_result_update (main.py:29933)
- master_stocktake_save (main.py:29728)

## stocktake_selection (4개 함수)

- _select_stocktake_items (main.py:29261)
- master_stocktake_detail_page (main.py:29512)
- master_stocktake_page (main.py:29403)
- master_stocktake_result_page (main.py:29776)

## style (15개 함수)

- _my_security_page (main.py:5818)
- _security_page_html (main.py:22640)
- _stmt_detail_html (main.py:43575)
- _stmt_list_html (main.py:43914)
- daily_stocktake_guide (main.py:9336)
- daily_stocktake_page (main.py:7706)
- master_cron_manage_page (main.py:42358)
- master_custom_channel_page (main.py:19363)
- master_qna_list (main.py:2158)
- master_stocktake_result_page (main.py:29776)
- purchase_order_new_product_guide (main.py:26557)
- purchase_order_product_settings_page (main.py:25884)
- qna_list_page (main.py:1789)
- statement_check_aliases_page (main.py:44214)
- statement_check_month_page (main.py:44049)

## survey (17개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19855)
- master_survey_answer_key_link (main.py:16986)
- master_survey_create (main.py:17114)
- master_survey_delete (main.py:17196)
- master_survey_duplicate (main.py:17207)
- master_survey_list_page (main.py:16675)
- master_survey_qr (main.py:17009)
- master_survey_questions_page (main.py:17288)
- master_survey_responses_export (main.py:18564)
- master_survey_responses_page (main.py:18038)
- master_survey_toggle (main.py:17151)
- master_survey_update_info (main.py:17164)
- survey_answer_key_page (main.py:17037)
- survey_edit_page (main.py:16399)
- survey_list_page (main.py:15637)
- survey_submit (main.py:16200)
- survey_write_page (main.py:15750)

## survey_answer (7개 함수)

- master_survey_question_delete (main.py:18016)
- master_survey_questions_page (main.py:17288)
- master_survey_responses_export (main.py:18564)
- master_survey_responses_page (main.py:18038)
- survey_edit_page (main.py:16399)
- survey_edit_submit (main.py:16617)
- survey_submit (main.py:16200)

## survey_question (14개 함수)

- master_survey_duplicate (main.py:17207)
- master_survey_list_page (main.py:16675)
- master_survey_question_delete (main.py:18016)
- master_survey_question_reorder (main.py:17911)
- master_survey_question_save (main.py:17835)
- master_survey_question_toggle (main.py:18002)
- master_survey_questions_page (main.py:17288)
- master_survey_responses_export (main.py:18564)
- master_survey_responses_page (main.py:18038)
- survey_answer_key_page (main.py:17037)
- survey_edit_page (main.py:16399)
- survey_edit_submit (main.py:16617)
- survey_submit (main.py:16200)
- survey_write_page (main.py:15750)

## survey_question_option (9개 함수)

- master_survey_duplicate (main.py:17207)
- master_survey_question_save (main.py:17835)
- master_survey_questions_page (main.py:17288)
- master_survey_responses_export (main.py:18564)
- master_survey_responses_page (main.py:18038)
- survey_answer_key_page (main.py:17037)
- survey_edit_page (main.py:16399)
- survey_submit (main.py:16200)
- survey_write_page (main.py:15750)

## survey_response (10개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19855)
- master_survey_list_page (main.py:16675)
- master_survey_responses_delete (main.py:18545)
- master_survey_responses_export (main.py:18564)
- master_survey_responses_page (main.py:18038)
- master_survey_responses_request_resubmit (main.py:18334)
- survey_edit_page (main.py:16399)
- survey_edit_submit (main.py:16617)
- survey_list_page (main.py:15637)
- survey_submit (main.py:16200)

## survey_score_legend (4개 함수)

- master_survey_create (main.py:17114)
- master_survey_duplicate (main.py:17207)
- survey_edit_page (main.py:16399)
- survey_write_page (main.py:15750)

## survey_section (8개 함수)

- master_survey_duplicate (main.py:17207)
- master_survey_question_reorder (main.py:17911)
- master_survey_questions_page (main.py:17288)
- master_survey_section_delete (main.py:17989)
- master_survey_section_save (main.py:17957)
- survey_answer_key_page (main.py:17037)
- survey_edit_page (main.py:16399)
- survey_write_page (main.py:15750)

## survey_target_list (5개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19855)
- master_survey_responses_export (main.py:18564)
- master_survey_responses_page (main.py:18038)
- master_survey_target_list_clear (main.py:18534)
- master_survey_target_list_upload (main.py:18354)

## system_settings (48개 함수)

- _apply_hq_targets (main.py:73)
- _cl_branch_on_set (main.py:37163)
- _cl_setting_on (main.py:37142)
- _cl_setting_set (main.py:37149)
- _compute_purchase_order_candidates (main.py:24720)
- _cron_failure_notifications_enabled (main.py:42114)
- _cron_job_enabled (main.py:42254)
- _cron_source_custom (main.py:42282)
- _freshness_should_alert (main.py:38539)
- _ns_teams_enabled (main.py:20846)
- _pagedesc_fetch (main.py:4318)
- _process_product_master_csv_text (main.py:38817)
- _process_vendor_master_csv_text (main.py:39063)
- _sales_rolling_set_status (main.py:30536)
- _sc_branch_on_set (main.py:10977)
- _sc_setting_on (main.py:10888)
- _sc_setting_text (main.py:10905)
- _scan_probe_enabled (main.py:13739)
- _select_stocktake_items (main.py:29261)
- _stocktake_send_announce (main.py:29210)
- api_page_desc (main.py:10303)
- closing_notify_toggle_branch_all (main.py:37429)
- column_defaults_save (main.py:4223)
- cron_check_new_purchase (main.py:19996)
- cron_check_qr_raw_mismatch (main.py:19934)
- cron_closing_reminder (main.py:37581)
- cron_fallback_status (main.py:38620)
- cron_send_eod_alert (main.py:20416)
- cron_send_unsubmitted_reminder (main.py:19782)
- cron_stock_closing_reminder (main.py:11550)
- master_cron_manage_page (main.py:42358)
- master_cron_manage_source_url (main.py:42867)
- master_cron_manage_toggle (main.py:42832)
- master_notification_settings_page (main.py:20775)
- master_teams_webhook_page (main.py:20961)
- master_test_eod_alert (main.py:20224)
- master_toggle_eod_alert (main.py:20301)
- master_toggle_eod_alert_test (main.py:20329)
- master_toggle_purchase_new_teams (main.py:20748)
- master_toggle_qr_raw_mismatch_teams (main.py:20721)

## tbody (1개 함수)

- _stmt_detail_html (main.py:43575)

## td (2개 함수)

- _closing_cash_html (main.py:32694)
- notice_list_page (main.py:1032)

## teams_custom_channel (5개 함수)

- cron_send_scheduled_messages (main.py:19736)
- master_custom_channel_add (main.py:19607)
- master_custom_channel_broadcast (main.py:19643)
- master_custom_channel_delete (main.py:19627)
- master_custom_channel_page (main.py:19363)

## teams_draft_message (4개 함수)

- master_draft_delete (main.py:21923)
- master_draft_list (main.py:21881)
- master_draft_save (main.py:21895)
- master_teams_webhook_page (main.py:20961)

## teams_scheduled_message (11개 함수)

- cron_send_scheduled_messages (main.py:19736)
- master_branch_schedule_add (main.py:21793)
- master_branch_schedule_delete (main.py:21868)
- master_branch_schedule_edit (main.py:21843)
- master_branch_schedule_list (main.py:21818)
- master_branch_schedule_toggle (main.py:21831)
- master_custom_channel_page (main.py:19363)
- master_schedule_add (main.py:19673)
- master_schedule_delete (main.py:19722)
- master_schedule_toggle (main.py:19707)
- master_teams_webhook_page (main.py:20961)

## teams_send_log (3개 함수)

- master_webhook_send_log_page (main.py:18732)
- send_teams_notification (main.py:5983)
- send_teams_notification_to_url (main.py:5938)

## teams_webhook (3개 함수)

- master_teams_webhook_page (main.py:20961)
- master_teams_webhook_save (main.py:21613)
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
- _closing_back_url (main.py:32120)
- _closing_branch_compare_html (main.py:33324)
- _origin_host (main.py:288)
- _sc_adjust_cell (main.py:6380)
- api_popose_po_export (main.py:10731)
- closing_cash_book_xlsx (main.py:34981)
- closing_changes_page (main.py:33879)
- closing_guide_file (main.py:35973)
- closing_image_delete (main.py:36395)
- closing_page (main.py:33393)
- master_daily_stocktake_export (main.py:10595)
- master_qr_generate_bulk (main.py:40815)
- master_survey_responses_export (main.py:18564)
- master_vendor_eval_export (main.py:15303)
- purchase_order_preview_export (main.py:40212)
- purchase_order_verify_export (main.py:40785)
- purchase_tracking_status_export (main.py:28176)
- safety_stock_compare_export (main.py:41503)
- safety_stock_compare_page (main.py:41160)
- safety_stock_tracking_export (main.py:25579)
- statement_check_export (main.py:44640)
- stock_closing_status_page (main.py:11614)

## vendor_evaluation_answer (8개 함수)

- eval_criteria_delete (main.py:22144)
- eval_criteria_option_delete (main.py:22207)
- master_vendor_eval_export (main.py:15303)
- master_vendor_eval_page (main.py:15053)
- vendor_eval_edit_page (main.py:14746)
- vendor_eval_edit_submit (main.py:14892)
- vendor_eval_history (main.py:14671)
- vendor_eval_submit (main.py:14600)

## vendor_evaluation_v2 (14개 함수)

- _vendor_eval_completed_target_count (main.py:417)
- master_vendor_eval_delete (main.py:15260)
- master_vendor_eval_delete_all (main.py:15278)
- master_vendor_eval_export (main.py:15303)
- master_vendor_eval_page (main.py:15053)
- master_vendor_eval_request_resubmit (main.py:15243)
- master_vendor_eval_summary (main.py:15367)
- vendor_eval_edit_page (main.py:14746)
- vendor_eval_edit_submit (main.py:14892)
- vendor_eval_history (main.py:14671)
- vendor_eval_page (main.py:14364)
- vendor_eval_reeval_next (main.py:14956)
- vendor_eval_reeval_start (main.py:14727)
- vendor_eval_submit (main.py:14600)

## vendor_master (8개 함수)

- _demo_purchase_rows (main.py:537)
- _process_vendor_master_csv_text (main.py:39063)
- _vendor_eval_target_vendor_count (main.py:410)
- init_db (main.py:2586)
- master_page (main.py:22870)
- vendor_master_add (main.py:15578)
- vendor_master_delete (main.py:15602)
- vendor_master_page (main.py:15482)
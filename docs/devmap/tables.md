# 테이블별 사용 함수


## accounts (18개 함수)

- _create_device_auto_session (main.py:5168)
- _device_branch_choices (main.py:5059)
- _security_page_html (main.py:21413)
- add_branch (auth/login.py:170)
- authenticate (auth/login.py:282)
- delete_branch (auth/login.py:241)
- get_branches (auth/login.py:148)
- get_session (auth/login.py:359)
- init_auth_db (auth/login.py:53)
- master_notice_list (main.py:1155)
- master_security_issue_code (main.py:21565)
- master_stocktake_detail_page (main.py:28008)
- master_stocktake_page (main.py:27899)
- master_stocktake_result_page (main.py:28272)
- master_stocktake_result_resubmit (main.py:28457)
- master_stocktake_save (main.py:28224)
- master_view_as (main.py:21588)
- update_branch_account (auth/login.py:197)

## adjustment_log (5개 함수)

- _apply_hq_targets (main.py:75)
- adjust_delete_all_logs (main.py:13005)
- adjust_delete_logs (main.py:12978)
- adjust_get (main.py:12690)
- adjust_post (main.py:12941)

## auto_login_tokens (2개 함수)

- create_auto_login_token (auth/login.py:422)
- get_auto_login_info (auth/login.py:434)

## calendar (3개 함수)

- _cash_book_collect (main.py:33107)
- closing_cash_book_page (main.py:33288)
- closing_cash_book_xlsx (main.py:33410)

## cand (1개 함수)

- _po_get_unregistered_products (main.py:25732)

## cash_daily_movements (2개 함수)

- _closing_cash_carry (main.py:31004)
- _payment_upsert_cash_movement (main.py:30283)

## class (10개 함수)

- _closing_cash_html (main.py:31123)
- _po_verify_render_section (main.py:38900)
- closing_cash_book_page (main.py:33288)
- master_notice_detail (main.py:1378)
- master_notice_list (main.py:1155)
- notice_list_page (main.py:977)
- purchase_order_product_settings_page (main.py:24612)
- safety_stock_compare_page (main.py:39505)
- safety_stock_page (main.py:39952)
- safety_stock_tracking_page (main.py:24157)

## closing_cash (5개 함수)

- _cash_book_collect (main.py:33107)
- _closing_cash_carry (main.py:31004)
- _closing_cash_load (main.py:30983)
- closing_cash_save (main.py:32976)
- closing_page (main.py:31822)

## closing_cash_lines (5개 함수)

- _cash_book_collect (main.py:33107)
- _closing_cash_carry (main.py:31004)
- _closing_cash_load (main.py:30983)
- closing_cash_save (main.py:32976)
- closing_page (main.py:31822)

## closing_change_records (1개 함수)

- _capture_closing_change_record (main.py:32285)

## closing_guide_files (4개 함수)

- _closing_guide_bar (main.py:31375)
- closing_guide_file (main.py:34402)
- closing_guide_upload (main.py:34266)
- closing_guide_view (main.py:34320)

## closing_issues (1개 함수)

- closing_save (main.py:33509)

## closing_memos (2개 함수)

- _closing_get_memos (main.py:30949)
- _closing_save_memo (main.py:30956)

## closing_row_orders (2개 함수)

- _closing_row_order (main.py:30673)
- closing_row_order_save (main.py:32821)

## closing_saves (8개 함수)

- _cl_notify_targets (main.py:35609)
- _closing_get_save (main.py:30940)
- _closing_verify_current (main.py:35074)
- _security_page_html (main.py:21413)
- closing_changes_page (main.py:32308)
- closing_page (main.py:31822)
- closing_save (main.py:33509)
- cron_closing_changes_capture (main.py:35963)

## collections (2개 함수)

- _capture_safety_stock_snapshot (main.py:23893)
- _closing_verify_day_diff (main.py:35108)

## cron_failure_log (3개 함수)

- _cron_last_failure (main.py:40681)
- cron_failure_log_page (main.py:40509)
- report_cron_failure (main.py:40471)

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

- _closing_branch_compare_html (main.py:31753)
- _closing_receipt_form_html (main.py:32591)
- _closing_verify_compare_html (main.py:31674)
- closing_changes_page (main.py:32308)
- closing_page (main.py:31822)
- closing_payments_page (main.py:34871)
- closing_verify_page (main.py:35183)
- closing_verify_preview (main.py:35238)
- daily_stocktake_page (main.py:7240)
- daily_stocktake_test (main.py:8756)
- master_daily_stocktake_page (main.py:9628)
- purchase_order_preview_page (main.py:24348)
- purchase_order_settings_guide (main.py:25395)
- stock_closing_page (main.py:5966)
- stock_closing_status_page (main.py:10828)
- stock_closing_verify (main.py:6477)
- stock_closing_verify_sample (main.py:6698)

## datetime (90개 함수)

- _auto_safety_daily_stats (main.py:23419)
- _backfill_safety_stock_snapshots (main.py:24032)
- _capture_closing_change_record (main.py:32285)
- _capture_stock_reflect_record (main.py:35924)
- _capture_stock_snapshot_on_input (main.py:29988)
- _cash_book_collect (main.py:33107)
- _cleanup_orphan_inventory (main.py:27176)
- _cleanup_sales_retention (main.py:28951)
- _closing_cash_carry (main.py:31004)
- _closing_cash_html (main.py:31123)
- _compute_purchase_tracking_snapshot (main.py:36250)
- _compute_safety_recommendations (main.py:39248)
- _db_admin_collect_overview (main.py:22132)
- _demo_purchase_rows (main.py:492)
- _dst_validate_common (main.py:9103)
- _eod_alert_candidates (main.py:18897)
- _fallback_sweep_stale (main.py:27391)
- _fetch_and_process_purchase_records_csv (main.py:36452)
- _hours_ago (main.py:40692)
- _hq_today (main.py:70)
- _kst_now (main.py:38440)
- _kst_today (main.py:13208)
- _now (auth/device.py:25)
- _payment_backfill_snapshots (main.py:30496)
- _payment_cleanup_old_records (main.py:29617)
- _payment_freshness (main.py:29500)
- _payment_parse_kst_ts (main.py:29800)
- _payment_parse_s3_lm (main.py:29811)
- _payment_refresh_start_snapshot (main.py:30337)
- _receipt_ocr_backfill (main.py:33959)
- _safety_compare_load (main.py:39354)
- _safety_stock_dormant_sweep (main.py:23361)
- _sales_rolling_dates (main.py:28981)
- _sc_day_flows (main.py:5776)
- _sc_match_flows (main.py:5843)
- _security_page_html (main.py:21413)
- _select_stocktake_items (main.py:27757)
- _stock_closing_editable_dates (main.py:5630)
- _stock_closing_live_items (main.py:5637)
- _sync_payment_latest (main.py:29821)

## device_auth_pending (4개 함수)

- consume_pending_login (auth/device.py:320)
- create_pending_login (auth/device.py:292)
- get_pending_login (auth/device.py:308)
- increment_pending_attempt (auth/device.py:327)

## device_registration_codes (2개 함수)

- create_registration_code (auth/device.py:133)
- verify_registration_code (auth/device.py:152)

## email (3개 함수)

- _payment_freshness (main.py:29500)
- _payment_parse_s3_lm (main.py:29811)
- send_email (main.py:40415)

## eod_alert_exclusion (4개 함수)

- _eod_alert_candidates (main.py:18897)
- purchase_order_eod_exception_list (main.py:26530)
- purchase_order_eod_exception_save (main.py:26544)
- purchase_order_product_settings_page (main.py:24612)

## eod_alert_log (2개 함수)

- _eod_alert_candidates (main.py:18897)
- cron_send_eod_alert (main.py:19219)

## eval_criteria (11개 함수)

- eval_criteria_add (main.py:20902)
- eval_criteria_delete (main.py:20947)
- eval_criteria_option_add (main.py:20984)
- eval_criteria_page (main.py:20742)
- eval_criteria_toggle (main.py:20970)
- eval_criteria_update_info (main.py:20926)
- master_vendor_eval_export (main.py:14154)
- master_vendor_eval_page (main.py:13904)
- vendor_eval_edit_page (main.py:13597)
- vendor_eval_history (main.py:13522)
- vendor_eval_page (main.py:13215)

## eval_criteria_option (8개 함수)

- eval_criteria_option_add (main.py:20984)
- eval_criteria_option_delete (main.py:21010)
- eval_criteria_option_edit (main.py:21036)
- eval_criteria_page (main.py:20742)
- vendor_eval_edit_page (main.py:13597)
- vendor_eval_edit_submit (main.py:13743)
- vendor_eval_page (main.py:13215)
- vendor_eval_submit (main.py:13451)

## fallback_payloads (8개 함수)

- _fallback_discard (main.py:27376)
- _fallback_peek (main.py:27359)
- _fallback_put (main.py:27325)
- _fallback_sweep_stale (main.py:27391)
- _fallback_take (main.py:27340)
- _payment_live_local_health (main.py:29565)
- cron_fallback_status (main.py:36981)
- master_cron_manage_page (main.py:40701)

## fastapi (39개 함수)

- _dst_draft_scope (main.py:9340)
- _dst_parse_counts (main.py:8922)
- _dst_parse_locs (main.py:8950)
- _dst_validate_common (main.py:9103)
- _generate_app_icon (main.py:21180)
- api_daily_stocktake_draft_get (main.py:9360)
- api_daily_stocktake_draft_post (main.py:9400)
- api_daily_stocktake_status (main.py:9308)
- api_page_desc (main.py:9520)
- api_presence_heartbeat (main.py:9556)
- api_presence_list (main.py:9601)
- closing_guide_file (main.py:34402)
- closing_guide_official (main.py:34388)
- closing_image (main.py:34233)
- closing_notify_toggle (main.py:35811)
- closing_notify_toggle_branch (main.py:35836)
- closing_notify_toggle_branch_all (main.py:35858)
- closing_reminder_test (main.py:35893)
- daily_stocktake_close (main.py:9182)
- daily_stocktake_delete (main.py:9480)
- daily_stocktake_reopen (main.py:9259)
- daily_stocktake_save (main.py:9133)
- inquiry_photo (main.py:34733)
- pwa_manifest (main.py:21107)
- pwa_service_worker (main.py:21124)
- qr_download (main.py:11619)
- scan_probe (main.py:12605)
- stock_closing_notify_desc (main.py:10303)
- stock_closing_notify_toggle (main.py:10267)
- stock_closing_notify_toggle_branch (main.py:10334)
- stock_closing_notify_toggle_branch_all (main.py:10396)
- stock_closing_reminder_test (main.py:10726)
- stock_closing_request (main.py:10433)
- stock_closing_request_test (main.py:10688)
- stock_closing_save (main.py:6928)
- ui_fonts (main.py:21345)
- ui_mock_preview (main.py:21210)
- ui_preview (main.py:21247)
- ui_v2_css (main.py:21238)

## hq_bonus_log (2개 함수)

- _apply_hq_targets (main.py:75)
- init_db (main.py:2410)

## html (54개 함수)

- _cash_book_rows_html (main.py:33243)
- _cl_notify_panel (main.py:35743)
- _closing_box (main.py:31806)
- _closing_branch_compare_html (main.py:31753)
- _closing_cash_html (main.py:31123)
- _closing_compare_table_html (main.py:31558)
- _closing_guide_bar (main.py:31375)
- _closing_receipt_form_html (main.py:32591)
- _closing_stat_chip (main.py:30569)
- _closing_status_card (main.py:30559)
- _closing_verify_compare_html (main.py:31674)
- _closing_verify_example_html (main.py:35161)
- _device_profile_form_fields (main.py:5127)
- _device_verify_html (main.py:5330)
- _my_security_page (main.py:5392)
- _po_verify_export_form_html (main.py:38972)
- _po_verify_page_html (main.py:38934)
- _po_verify_render_section (main.py:38900)
- _purchase_record_status_badge (main.py:656)
- _security_page_html (main.py:21413)
- adjust_get (main.py:12690)
- closing_cash_book_page (main.py:33288)
- closing_changes_page (main.py:32308)
- closing_guide_view (main.py:34320)
- closing_page (main.py:31822)
- closing_payments_page (main.py:34871)
- closing_receipt_view (main.py:34768)
- closing_verify_page (main.py:35183)
- closing_verify_preview (main.py:35238)
- dashboard (main.py:10954)
- inquiry_page (main.py:34445)
- inventory_page (main.py:11264)
- master_cron_manage_page (main.py:40701)
- master_data_page (main.py:22714)
- master_inquiries_page (main.py:34622)
- master_login_history_page (main.py:17654)
- master_stocktake_result_page (main.py:28272)
- master_survey_responses_page (main.py:16852)
- master_vendor_eval_page (main.py:13904)
- master_webhook_send_log_page (main.py:17546)

## id (3개 함수)

- _stmt_detail_html (main.py:41886)
- master_db_admin_page (main.py:22476)
- purchase_tracking_status_page (main.py:26570)

## if (7개 함수)

- _capture_stock_reflect_record (main.py:35924)
- _ensure_closing_change_records (main.py:32276)
- cron_cleanup_old_data (main.py:775)
- ensure_rollup_tables (rollup_actuals.py:18)
- init_auth_db (auth/login.py:53)
- init_db (main.py:2410)
- init_device_auth_db (auth/device.py:54)

## in (3개 함수)

- _db_admin_build_metric_jobs (main.py:22054)
- _db_admin_collect_overview (main.py:22132)
- cron_cleanup_old_data (main.py:775)

## information_schema (1개 함수)

- _db_admin_collect_overview (main.py:22132)

## input (2개 함수)

- _closing_cash_html (main.py:31123)
- purchase_order_product_settings_page (main.py:24612)

## inquiries (5개 함수)

- inquiry_page (main.py:34445)
- inquiry_photo (main.py:34733)
- inquiry_submit (main.py:34528)
- master_inquiries_page (main.py:34622)
- master_inquiries_read (main.py:34707)

## inquiry_photos (3개 함수)

- inquiry_photo (main.py:34733)
- inquiry_submit (main.py:34528)
- master_inquiries_page (main.py:34622)

## inventory (21개 함수)

- _capture_stock_snapshot_on_input (main.py:29988)
- _cleanup_orphan_inventory (main.py:27176)
- _daily_stocktake_items (main.py:7159)
- _fetch_and_process_s3_csv (main.py:27406)
- _process_raw_upload (main.py:37729)
- _process_raw_upload_master (main.py:37552)
- _safety_stock_dormant_sweep (main.py:23361)
- _stock_closing_live_items (main.py:5637)
- _take_stock_snapshot (main.py:30032)
- adjust_quantity (main.py:11964)
- api_qty (main.py:13020)
- cron_check_qr_raw_mismatch (main.py:18737)
- dashboard (main.py:10954)
- inventory_delete_selected (main.py:11430)
- inventory_page (main.py:11264)
- master_data_add (main.py:22885)
- master_data_upload (main.py:22933)
- master_stocktake_detail_page (main.py:28008)
- master_test_qr_raw_mismatch (main.py:19403)
- qr_init_upload (main.py:38241)
- qr_init_upload_ajax (main.py:38175)

## inventory_orphan_cleanup_log (2개 함수)

- _cleanup_orphan_inventory (main.py:27176)
- _log_row (main.py:27260)

## io (5개 함수)

- master_stocktake_result_export (main.py:28516)
- master_survey_target_list_upload (main.py:17168)
- purchase_order_product_master_upload (main.py:26365)
- safety_stock_compare_export (main.py:39848)
- safety_stock_upload (main.py:40313)

## items (22개 함수)

- _demo_purchase_rows (main.py:492)
- _do_scan_and_log (main.py:12365)
- _fetch_and_process_s3_csv (main.py:27406)
- _process_raw_upload (main.py:37729)
- _process_raw_upload_master (main.py:37552)
- _scan_get_core (main.py:12131)
- adjust_get (main.py:12690)
- adjust_post (main.py:12941)
- adjust_quantity (main.py:11964)
- generate_qr_image (main.py:11665)
- is_item_consumable (main.py:183)
- master_data_add (main.py:22885)
- master_data_delete_all (main.py:23018)
- master_data_delete_selected (main.py:22997)
- master_data_page (main.py:22714)
- master_data_upload (main.py:22933)
- master_page (main.py:21631)
- master_qr_generate_bulk (main.py:39160)
- qr_download (main.py:11619)
- qr_page (main.py:11688)
- scan_dup (main.py:12223)
- scan_post (main.py:12644)

## l (1개 함수)

- _sync_item_names_by_code (main.py:27125)

## login_history (2개 함수)

- create_session (auth/login.py:342)
- master_login_history_page (main.py:17654)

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

- _build_po_verify_excel (main.py:38990)
- _build_purchase_order_excel (main.py:38470)
- _parse_sales_xlsx (main.py:29136)
- master_daily_stocktake_export (main.py:9809)
- master_stocktake_result_export (main.py:28516)
- master_survey_responses_export (main.py:17378)
- master_vendor_eval_export (main.py:14154)
- purchase_tracking_status_export (main.py:26903)
- safety_stock_compare_export (main.py:39848)
- statement_check_export (main.py:42937)

## order_cycle_vendor_rule (4개 함수)

- _compute_purchase_order_candidates (main.py:23462)
- purchase_order_product_settings_page (main.py:24612)
- purchase_order_vendor_rule_delete (main.py:26349)
- purchase_order_vendor_rule_save (main.py:26300)

## order_policy (1개 함수)

- _parse_order_cycle (main.py:25893)

## page_presence (2개 함수)

- api_presence_heartbeat (main.py:9556)
- api_presence_list (main.py:9601)

## payment_day_snapshots (9개 함수)

- _closing_load_all (main.py:30602)
- _payment_available_branch_names (main.py:30489)
- _payment_available_dates (main.py:30482)
- _payment_insert_snapshot (main.py:30297)
- _payment_refresh_start_snapshot (main.py:30337)
- _payment_rows_for_date (main.py:30443)
- _payment_snapshot_row (main.py:30314)
- _security_page_html (main.py:21413)
- cron_backfill_payment_snapshots (main.py:863)

## payment_records (23개 함수)

- _cash_book_collect (main.py:33107)
- _cl_notify_panel (main.py:35743)
- _cl_notify_targets (main.py:35609)
- _closing_cash_carry (main.py:31004)
- _closing_guess_guardians (main.py:30887)
- _closing_load_all (main.py:30602)
- _closing_mslot_groups (main.py:31652)
- _closing_payment_fingerprint (main.py:30710)
- _closing_resolve_branch (main.py:30582)
- _closing_verify_current (main.py:35074)
- _payment_available_branch_names (main.py:30489)
- _payment_available_dates (main.py:30482)
- _payment_backfill_snapshots (main.py:30496)
- _payment_capture_start_snapshot (main.py:30389)
- _payment_cleanup_old_records (main.py:29617)
- _payment_create_final_snapshots (main.py:30404)
- _payment_live_rows (main.py:30255)
- _payment_rows_for_date (main.py:30443)
- _save_payment_rows (main.py:29415)
- closing_changes_page (main.py:32308)
- closing_page (main.py:31822)
- cron_backfill_payment_snapshots (main.py:863)
- master_cron_manage_page (main.py:40701)

## payment_slot_state (1개 함수)

- _save_payment_rows (main.py:29415)

## payment_sync_log (9개 함수)

- _payment_cleanup_old_records (main.py:29617)
- _payment_live_local_health (main.py:29565)
- _payment_log_insert (main.py:29545)
- _payment_prev_success (main.py:29481)
- closing_page (main.py:31822)
- closing_verify_page (main.py:35183)
- cron_check_external_data_freshness (main.py:36925)
- cron_fallback_status (main.py:36981)
- master_cron_manage_page (main.py:40701)

## permission_template (2개 함수)

- get_permission_templates (auth/login.py:475)
- save_permission_template (auth/login.py:496)

## permission_template_item (2개 함수)

- get_template_items (auth/login.py:485)
- save_permission_template (auth/login.py:496)

## pg_stat_user_tables (1개 함수)

- _db_admin_collect_overview (main.py:22132)

## pil (4개 함수)

- _compress_image_for_teams_upload (main.py:20451)
- _generate_app_icon (main.py:21180)
- closing_upload (main.py:34150)
- generate_qr_bytes (main.py:11520)

## product_lead_time (1개 함수)

- _process_lead_time_upload (main.py:36357)

## product_master (31개 함수)

- _cleanup_orphan_inventory (main.py:27176)
- _compute_purchase_order_candidates (main.py:23462)
- _compute_purchase_tracking_snapshot (main.py:36250)
- _compute_safety_recommendations (main.py:39248)
- _daily_stocktake_pm_map (main.py:7106)
- _demo_purchase_rows (main.py:492)
- _eod_alert_candidates (main.py:18897)
- _fetch_and_process_purchase_records_csv (main.py:36452)
- _item_cost_map (rollup_actuals.py:109)
- _po_get_unregistered_products (main.py:25732)
- _po_load_product_info (main.py:38451)
- _po_resolve_item_code (main.py:26465)
- _po_verify_build_context (main.py:38783)
- _process_product_master_csv_text (main.py:37172)
- _process_purchase_records_upload (main.py:36153)
- _set_manual_safety_override (main.py:25909)
- _set_min_safety_qty (main.py:25866)
- _set_order_cycle (main.py:25932)
- _stmt_products (main.py:41612)
- init_db (main.py:2410)
- is_item_consumable (main.py:183)
- purchase_order_product_master_bulk_apply (main.py:26191)
- purchase_order_product_master_bulk_save (main.py:26095)
- purchase_order_product_master_hide (main.py:26253)
- purchase_order_product_master_register_new (main.py:25799)
- purchase_order_product_master_save (main.py:25993)
- purchase_order_product_master_unhide_item (main.py:26276)
- purchase_order_product_master_upload (main.py:26365)
- purchase_order_product_settings_page (main.py:24612)
- purchase_order_settings_guide (main.py:25395)
- purchase_tracking_page (main.py:23030)

## psycopg2 (1개 함수)

- _capture_safety_stock_snapshot (main.py:23893)

## pull_requests (4개 함수)

- _create_pull_request (main.py:36705)
- cron_pull_request_complete (main.py:36789)
- cron_pull_request_pending (main.py:36758)
- master_pull_request_status (main.py:41089)

## purchase_approvals (2개 함수)

- cron_upload_purchase_approvals (main.py:36816)
- master_purchase_approvals_data (main.py:41114)

## purchase_order_monthly_exception (5개 함수)

- _compute_purchase_order_candidates (main.py:23462)
- purchase_order_monthly_exception_list (main.py:26476)
- purchase_order_monthly_exception_save (main.py:26496)
- purchase_order_product_settings_page (main.py:24612)
- purchase_order_settings_guide (main.py:25395)

## purchase_records (19개 함수)

- _compute_purchase_order_candidates (main.py:23462)
- _compute_purchase_tracking_snapshot (main.py:36250)
- _daily_stocktake_pm_map (main.py:7106)
- _eod_alert_candidates (main.py:18897)
- _fetch_and_process_purchase_records_csv (main.py:36452)
- _po_get_unregistered_products (main.py:25732)
- _process_purchase_records_upload (main.py:36153)
- _safety_stock_dormant_sweep (main.py:23361)
- _stmt_fetch_orders (main.py:41701)
- cron_check_external_data_freshness (main.py:36925)
- cron_fallback_status (main.py:36981)
- fetch_new_purchase_records_since (main.py:631)
- fetch_purchase_records (main.py:576)
- init_db (main.py:2410)
- master_cron_manage_page (main.py:40701)
- purchase_tracking_page (main.py:23030)
- purchase_tracking_status_export (main.py:26903)
- purchase_tracking_status_page (main.py:26570)
- recompute_month (rollup_actuals.py:134)

## purchase_tracking_snapshot (4개 함수)

- _compute_purchase_tracking_snapshot (main.py:36250)
- purchase_tracking_history_page (main.py:27016)
- purchase_tracking_status_export (main.py:26903)
- purchase_tracking_status_page (main.py:26570)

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

- _stmt_parse_pdf (main.py:41534)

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

- qr_init_upload (main.py:38241)
- qr_init_upload_ajax (main.py:38175)

## raw_inventory (25개 함수)

- _capture_stock_snapshot_on_input (main.py:29988)
- _cleanup_orphan_inventory (main.py:27176)
- _eod_alert_candidates (main.py:18897)
- _fetch_and_process_s3_csv (main.py:27406)
- _po_get_unregistered_products (main.py:25732)
- _process_raw_upload (main.py:37729)
- _process_raw_upload_master (main.py:37552)
- _raw_inventory_map_asof (main.py:23990)
- _select_stocktake_items (main.py:27757)
- _sync_item_names_by_code (main.py:27125)
- _take_stock_snapshot (main.py:30032)
- cron_check_external_data_freshness (main.py:36925)
- cron_fallback_status (main.py:36981)
- dashboard (main.py:10954)
- fetch_raw_inventory (main.py:5611)
- master_cron_manage_page (main.py:40701)
- master_data_add (main.py:22885)
- master_data_upload (main.py:22933)
- master_page (main.py:21631)
- master_stocktake_detail_page (main.py:28008)
- purchase_tracking_status_export (main.py:26903)
- purchase_tracking_status_page (main.py:26570)
- raw_branch_page (main.py:37927)
- raw_upload_clear (main.py:37903)
- raw_upload_page (main.py:24485)

## raw_inventory_history (3개 함수)

- _fetch_and_process_s3_csv (main.py:27406)
- _raw_inventory_map_asof (main.py:23990)
- stock_closing_verify (main.py:6477)

## raw_inventory_sync_state (5개 함수)

- _fetch_and_process_s3_csv (main.py:27406)
- cron_check_external_data_freshness (main.py:36925)
- cron_fallback_status (main.py:36981)
- dashboard (main.py:10954)
- master_cron_manage_page (main.py:40701)

## receipt_entries (4개 함수)

- _closing_load_all (main.py:30602)
- _closing_save_receipt_groups (main.py:31427)
- closing_receipt_page (main.py:32634)
- closing_receipt_save (main.py:32682)

## receipt_entry_lines (4개 함수)

- _closing_load_all (main.py:30602)
- _closing_save_receipt_groups (main.py:31427)
- closing_receipt_page (main.py:32634)
- closing_receipt_save (main.py:32682)

## receipt_images (8개 함수)

- _receipt_ocr_backfill (main.py:33959)
- closing_image (main.py:34233)
- closing_image_delete (main.py:34824)
- closing_page (main.py:31822)
- closing_receipt_view (main.py:34768)
- closing_upload (main.py:34150)
- init_db (main.py:2410)
- receipt_ocr_image (main.py:34062)

## receipt_ocr_corrections (1개 함수)

- _closing_save_receipt_groups (main.py:31427)

## receipt_ocr_jobs (7개 함수)

- _receipt_ocr_backfill (main.py:33959)
- _receipt_ocr_enqueue (main.py:33948)
- closing_page (main.py:31822)
- closing_upload (main.py:34150)
- receipt_ocr_claim (main.py:34008)
- receipt_ocr_image (main.py:34062)
- receipt_ocr_result (main.py:34087)

## receipt_ocr_parser (1개 함수)

- _receipt_ocr_clean_payload (main.py:33978)

## receipt_ocr_results (2개 함수)

- _closing_receipt_ocr_prefill (main.py:31505)
- receipt_ocr_result (main.py:34087)

## rollup_actuals (3개 함수)

- _save_sales_rows (main.py:28808)
- cron_rollup_monthly_actuals (main.py:36106)
- cron_sync_sales_latest (main.py:36081)

## rollup_dirty_month (2개 함수)

- mark_rollup_dirty (rollup_actuals.py:79)
- rollup_months (rollup_actuals.py:215)

## safety_stock (12개 함수)

- _compute_purchase_order_candidates (main.py:23462)
- _compute_safety_recommendations (main.py:39248)
- _eod_alert_candidates (main.py:18897)
- _po_get_unregistered_products (main.py:25732)
- _po_verify_build_context (main.py:38783)
- _safety_stock_dormant_sweep (main.py:23361)
- safety_stock_compare_apply (main.py:39701)
- safety_stock_delete (main.py:40376)
- safety_stock_delete_all (main.py:40397)
- safety_stock_page (main.py:39952)
- safety_stock_save (main.py:40276)
- safety_stock_upload (main.py:40313)

## safety_stock_change_log (1개 함수)

- safety_stock_compare_apply (main.py:39701)

## safety_stock_daily_snapshot (5개 함수)

- _capture_safety_stock_snapshot (main.py:23893)
- _safety_tracking_fetch (main.py:24063)
- _safety_tracking_summary (main.py:24138)
- init_db (main.py:2410)
- safety_stock_tracking_page (main.py:24157)

## safety_stock_dormant (1개 함수)

- _safety_stock_dormant_sweep (main.py:23361)

## sales_excluded_summary (4개 함수)

- _cleanup_sales_retention (main.py:28951)
- _known_excluded_names (main.py:28775)
- _save_sales_excluded (main.py:28785)
- _sync_sales_records (main.py:28879)

## sales_item_alias (2개 함수)

- _sales_alias_map (main.py:28719)
- init_db (main.py:2410)

## sales_records (13개 함수)

- _auto_safety_daily_stats (main.py:23419)
- _cleanup_sales_retention (main.py:28951)
- _compute_safety_recommendations (main.py:39248)
- _eod_alert_candidates (main.py:18897)
- _safety_compare_load (main.py:39354)
- _safety_stock_dormant_sweep (main.py:23361)
- _save_sales_rows (main.py:28808)
- _sc_day_flows (main.py:5776)
- _sync_sales_records (main.py:28879)
- cron_check_external_data_freshness (main.py:36925)
- cron_fallback_status (main.py:36981)
- master_cron_manage_page (main.py:40701)
- recompute_month (rollup_actuals.py:134)

## scan_log (12개 함수)

- _do_scan_and_log (main.py:12365)
- _sc_day_flows (main.py:5776)
- _scan_get_core (main.py:12131)
- _stock_closing_live_items (main.py:5637)
- _today_scan_out_map (main.py:53)
- dashboard (main.py:10954)
- master_sc_estimate_test (main.py:6764)
- scan_done (main.py:12396)
- scan_log_delete (main.py:21057)
- scan_log_delete_all (main.py:21085)
- scan_log_page (main.py:13042)
- scan_post (main.py:12644)

## scan_pending_confirm (3개 함수)

- _scan_get_core (main.py:12131)
- scan_confirm (main.py:12330)
- scan_dup (main.py:12223)

## scan_probe_log (1개 함수)

- scan_probe (main.py:12605)

## scan_view_log (2개 함수)

- _scan_log_view (main.py:12046)
- scan_done (main.py:12396)

## sessions (9개 함수)

- _view_as_readonly_guard (main.py:229)
- create_session (auth/login.py:342)
- delete_session (auth/login.py:415)
- get_session (auth/login.py:359)
- init_auth_db (auth/login.py:53)
- master_view_as (main.py:21588)
- master_view_as_exit (main.py:21613)
- my_security_enroll (main.py:5443)
- revoke_device (auth/device.py:279)

## set (34개 함수)

- _apply_hq_targets (main.py:75)
- _capture_safety_stock_snapshot (main.py:23893)
- _compute_purchase_tracking_snapshot (main.py:36250)
- _dst_write_counts (main.py:9002)
- _fetch_and_process_purchase_records_csv (main.py:36452)
- _fetch_and_process_s3_csv (main.py:27406)
- _freshness_should_alert (main.py:36907)
- _payment_upsert_cash_movement (main.py:30283)
- _process_lead_time_upload (main.py:36357)
- _process_product_master_csv_text (main.py:37172)
- _process_purchase_records_upload (main.py:36153)
- _process_raw_upload (main.py:37729)
- _process_raw_upload_master (main.py:37552)
- _process_vendor_master_csv_text (main.py:37418)
- _sales_rolling_set_status (main.py:28992)
- api_daily_stocktake_draft_post (main.py:9400)
- api_presence_heartbeat (main.py:9556)
- closing_cash_save (main.py:32976)
- cron_upload_purchase_approvals (main.py:36816)
- mark_rollup_dirty (rollup_actuals.py:79)
- master_data_add (main.py:22885)
- master_data_upload (main.py:22933)
- master_survey_target_list_upload (main.py:17168)
- notice_popup_dismiss (main.py:1126)
- purchase_order_product_master_save (main.py:25993)
- purchase_order_product_master_upload (main.py:26365)
- qr_init_upload (main.py:38241)
- qr_init_upload_ajax (main.py:38175)
- receipt_ocr_result (main.py:34087)
- safety_stock_compare_apply (main.py:39701)
- safety_stock_save (main.py:40276)
- safety_stock_upload (main.py:40313)
- statement_check_alias_save (main.py:43088)
- upsert_suffix (db.py:81)

## sqlite_master (1개 함수)

- init_db (main.py:2410)

## starlette (1개 함수)

- _ui_v2_html_inject (main.py:294)

## statement_item_map (8개 함수)

- _stmt_alias_rows (main.py:41639)
- _stmt_import_file (main.py:42712)
- statement_check_alias_delete (main.py:43118)
- statement_check_alias_save (main.py:43088)
- statement_check_alias_update (main.py:42668)
- statement_check_aliases_page (main.py:42525)
- statement_check_export (main.py:42937)
- statement_check_save (main.py:42989)

## statement_rows (7개 함수)

- _stmt_compare (main.py:41758)
- _stmt_import_file (main.py:42712)
- statement_check_delete (main.py:43136)
- statement_check_export (main.py:42937)
- statement_check_month_page (main.py:42360)
- statement_check_page (main.py:42339)
- statement_check_save (main.py:42989)

## statement_uploads (8개 함수)

- _stmt_compare (main.py:41758)
- _stmt_detail_html (main.py:41886)
- _stmt_import_file (main.py:42712)
- statement_check_delete (main.py:43136)
- statement_check_export (main.py:42937)
- statement_check_month_page (main.py:42360)
- statement_check_page (main.py:42339)
- statement_check_save (main.py:42989)

## stock_closing_lines (6개 함수)

- _capture_stock_reflect_record (main.py:35924)
- init_db (main.py:2410)
- master_sc_estimate_test (main.py:6764)
- stock_closing_page (main.py:5966)
- stock_closing_save (main.py:6928)
- stock_closing_verify (main.py:6477)

## stock_closing_saves (11개 함수)

- _sc_mismatch_branches (main.py:10545)
- _sc_missing_branches (main.py:10505)
- _take_stock_snapshot (main.py:30032)
- cron_closing_changes_capture (main.py:35963)
- init_db (main.py:2410)
- master_sc_estimate_test (main.py:6764)
- stock_closing_page (main.py:5966)
- stock_closing_request (main.py:10433)
- stock_closing_save (main.py:6928)
- stock_closing_status_page (main.py:10828)
- stock_closing_verify (main.py:6477)

## stock_daily_snapshot (4개 함수)

- _capture_stock_snapshot_on_input (main.py:29988)
- _stock_closing_live_items (main.py:5637)
- _take_stock_snapshot (main.py:30032)
- stock_closing_save (main.py:6928)

## stock_reflect_records (1개 함수)

- _capture_stock_reflect_record (main.py:35924)

## stocktake_excluded_items (1개 함수)

- _select_stocktake_items (main.py:27757)

## stocktake_record (8개 함수)

- master_stocktake_detail_page (main.py:28008)
- master_stocktake_page (main.py:27899)
- master_stocktake_result_delete (main.py:28495)
- master_stocktake_result_export (main.py:28516)
- master_stocktake_result_page (main.py:28272)
- master_stocktake_result_resubmit (main.py:28457)
- master_stocktake_result_update (main.py:28429)
- master_stocktake_save (main.py:28224)

## stocktake_selection (4개 함수)

- _select_stocktake_items (main.py:27757)
- master_stocktake_detail_page (main.py:28008)
- master_stocktake_page (main.py:27899)
- master_stocktake_result_page (main.py:28272)

## style (15개 함수)

- _my_security_page (main.py:5392)
- _security_page_html (main.py:21413)
- _stmt_detail_html (main.py:41886)
- _stmt_list_html (main.py:42225)
- daily_stocktake_guide (main.py:8674)
- daily_stocktake_page (main.py:7240)
- master_cron_manage_page (main.py:40701)
- master_custom_channel_page (main.py:18166)
- master_qna_list (main.py:1982)
- master_stocktake_result_page (main.py:28272)
- purchase_order_new_product_guide (main.py:25285)
- purchase_order_product_settings_page (main.py:24612)
- qna_list_page (main.py:1613)
- statement_check_aliases_page (main.py:42525)
- statement_check_month_page (main.py:42360)

## survey (17개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:18658)
- master_survey_answer_key_link (main.py:15801)
- master_survey_create (main.py:15928)
- master_survey_delete (main.py:16010)
- master_survey_duplicate (main.py:16021)
- master_survey_list_page (main.py:15490)
- master_survey_qr (main.py:15824)
- master_survey_questions_page (main.py:16102)
- master_survey_responses_export (main.py:17378)
- master_survey_responses_page (main.py:16852)
- master_survey_toggle (main.py:15965)
- master_survey_update_info (main.py:15978)
- survey_answer_key_page (main.py:15852)
- survey_edit_page (main.py:15214)
- survey_list_page (main.py:14470)
- survey_submit (main.py:15030)
- survey_write_page (main.py:14583)

## survey_answer (7개 함수)

- master_survey_question_delete (main.py:16830)
- master_survey_questions_page (main.py:16102)
- master_survey_responses_export (main.py:17378)
- master_survey_responses_page (main.py:16852)
- survey_edit_page (main.py:15214)
- survey_edit_submit (main.py:15432)
- survey_submit (main.py:15030)

## survey_question (14개 함수)

- master_survey_duplicate (main.py:16021)
- master_survey_list_page (main.py:15490)
- master_survey_question_delete (main.py:16830)
- master_survey_question_reorder (main.py:16725)
- master_survey_question_save (main.py:16649)
- master_survey_question_toggle (main.py:16816)
- master_survey_questions_page (main.py:16102)
- master_survey_responses_export (main.py:17378)
- master_survey_responses_page (main.py:16852)
- survey_answer_key_page (main.py:15852)
- survey_edit_page (main.py:15214)
- survey_edit_submit (main.py:15432)
- survey_submit (main.py:15030)
- survey_write_page (main.py:14583)

## survey_question_option (9개 함수)

- master_survey_duplicate (main.py:16021)
- master_survey_question_save (main.py:16649)
- master_survey_questions_page (main.py:16102)
- master_survey_responses_export (main.py:17378)
- master_survey_responses_page (main.py:16852)
- survey_answer_key_page (main.py:15852)
- survey_edit_page (main.py:15214)
- survey_submit (main.py:15030)
- survey_write_page (main.py:14583)

## survey_response (10개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:18658)
- master_survey_list_page (main.py:15490)
- master_survey_responses_delete (main.py:17359)
- master_survey_responses_export (main.py:17378)
- master_survey_responses_page (main.py:16852)
- master_survey_responses_request_resubmit (main.py:17148)
- survey_edit_page (main.py:15214)
- survey_edit_submit (main.py:15432)
- survey_list_page (main.py:14470)
- survey_submit (main.py:15030)

## survey_score_legend (4개 함수)

- master_survey_create (main.py:15928)
- master_survey_duplicate (main.py:16021)
- survey_edit_page (main.py:15214)
- survey_write_page (main.py:14583)

## survey_section (8개 함수)

- master_survey_duplicate (main.py:16021)
- master_survey_question_reorder (main.py:16725)
- master_survey_questions_page (main.py:16102)
- master_survey_section_delete (main.py:16803)
- master_survey_section_save (main.py:16771)
- survey_answer_key_page (main.py:15852)
- survey_edit_page (main.py:15214)
- survey_write_page (main.py:14583)

## survey_target_list (5개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:18658)
- master_survey_responses_export (main.py:17378)
- master_survey_responses_page (main.py:16852)
- master_survey_target_list_clear (main.py:17348)
- master_survey_target_list_upload (main.py:17168)

## system_settings (48개 함수)

- _apply_hq_targets (main.py:75)
- _cl_branch_on_set (main.py:35592)
- _cl_setting_on (main.py:35571)
- _cl_setting_set (main.py:35578)
- _compute_purchase_order_candidates (main.py:23462)
- _cron_failure_notifications_enabled (main.py:40457)
- _cron_job_enabled (main.py:40597)
- _cron_source_custom (main.py:40625)
- _freshness_should_alert (main.py:36907)
- _ns_teams_enabled (main.py:19649)
- _pagedesc_fetch (main.py:3986)
- _process_product_master_csv_text (main.py:37172)
- _process_vendor_master_csv_text (main.py:37418)
- _sales_rolling_set_status (main.py:28992)
- _sc_branch_on_set (main.py:10191)
- _sc_setting_on (main.py:10102)
- _sc_setting_text (main.py:10119)
- _scan_probe_enabled (main.py:12590)
- _select_stocktake_items (main.py:27757)
- _stocktake_send_announce (main.py:27706)
- api_page_desc (main.py:9520)
- closing_notify_toggle_branch_all (main.py:35858)
- column_defaults_save (main.py:3899)
- cron_check_new_purchase (main.py:18799)
- cron_check_qr_raw_mismatch (main.py:18737)
- cron_closing_reminder (main.py:36010)
- cron_fallback_status (main.py:36981)
- cron_send_eod_alert (main.py:19219)
- cron_send_unsubmitted_reminder (main.py:18585)
- cron_stock_closing_reminder (main.py:10764)
- master_cron_manage_page (main.py:40701)
- master_cron_manage_source_url (main.py:41178)
- master_cron_manage_toggle (main.py:41143)
- master_notification_settings_page (main.py:19578)
- master_teams_webhook_page (main.py:19764)
- master_test_eod_alert (main.py:19027)
- master_toggle_eod_alert (main.py:19104)
- master_toggle_eod_alert_test (main.py:19132)
- master_toggle_purchase_new_teams (main.py:19551)
- master_toggle_qr_raw_mismatch_teams (main.py:19524)

## tbody (1개 함수)

- _stmt_detail_html (main.py:41886)

## td (2개 함수)

- _closing_cash_html (main.py:31123)
- notice_list_page (main.py:977)

## teams_custom_channel (5개 함수)

- cron_send_scheduled_messages (main.py:18539)
- master_custom_channel_add (main.py:18410)
- master_custom_channel_broadcast (main.py:18446)
- master_custom_channel_delete (main.py:18430)
- master_custom_channel_page (main.py:18166)

## teams_draft_message (4개 함수)

- master_draft_delete (main.py:20726)
- master_draft_list (main.py:20684)
- master_draft_save (main.py:20698)
- master_teams_webhook_page (main.py:19764)

## teams_scheduled_message (11개 함수)

- cron_send_scheduled_messages (main.py:18539)
- master_branch_schedule_add (main.py:20596)
- master_branch_schedule_delete (main.py:20671)
- master_branch_schedule_edit (main.py:20646)
- master_branch_schedule_list (main.py:20621)
- master_branch_schedule_toggle (main.py:20634)
- master_custom_channel_page (main.py:18166)
- master_schedule_add (main.py:18476)
- master_schedule_delete (main.py:18525)
- master_schedule_toggle (main.py:18510)
- master_teams_webhook_page (main.py:19764)

## teams_send_log (3개 함수)

- master_webhook_send_log_page (main.py:17546)
- send_teams_notification (main.py:5539)
- send_teams_notification_to_url (main.py:5494)

## teams_webhook (3개 함수)

- master_teams_webhook_page (main.py:19764)
- master_teams_webhook_save (main.py:20416)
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

- _closing_back_url (main.py:30549)
- _closing_branch_compare_html (main.py:31753)
- _sc_adjust_cell (main.py:5936)
- api_popose_po_export (main.py:9945)
- closing_cash_book_xlsx (main.py:33410)
- closing_changes_page (main.py:32308)
- closing_guide_file (main.py:34402)
- closing_image_delete (main.py:34824)
- closing_page (main.py:31822)
- master_daily_stocktake_export (main.py:9809)
- master_qr_generate_bulk (main.py:39160)
- master_survey_responses_export (main.py:17378)
- master_vendor_eval_export (main.py:14154)
- purchase_order_preview_export (main.py:38559)
- purchase_order_verify_export (main.py:39130)
- purchase_tracking_status_export (main.py:26903)
- safety_stock_compare_export (main.py:39848)
- safety_stock_compare_page (main.py:39505)
- safety_stock_tracking_export (main.py:24307)
- statement_check_export (main.py:42937)
- stock_closing_status_page (main.py:10828)

## vendor_evaluation_answer (8개 함수)

- eval_criteria_delete (main.py:20947)
- eval_criteria_option_delete (main.py:21010)
- master_vendor_eval_export (main.py:14154)
- master_vendor_eval_page (main.py:13904)
- vendor_eval_edit_page (main.py:13597)
- vendor_eval_edit_submit (main.py:13743)
- vendor_eval_history (main.py:13522)
- vendor_eval_submit (main.py:13451)

## vendor_evaluation_v2 (14개 함수)

- _vendor_eval_completed_target_count (main.py:373)
- master_vendor_eval_delete (main.py:14111)
- master_vendor_eval_delete_all (main.py:14129)
- master_vendor_eval_export (main.py:14154)
- master_vendor_eval_page (main.py:13904)
- master_vendor_eval_request_resubmit (main.py:14094)
- master_vendor_eval_summary (main.py:14218)
- vendor_eval_edit_page (main.py:13597)
- vendor_eval_edit_submit (main.py:13743)
- vendor_eval_history (main.py:13522)
- vendor_eval_page (main.py:13215)
- vendor_eval_reeval_next (main.py:13807)
- vendor_eval_reeval_start (main.py:13578)
- vendor_eval_submit (main.py:13451)

## vendor_master (8개 함수)

- _demo_purchase_rows (main.py:492)
- _process_vendor_master_csv_text (main.py:37418)
- _vendor_eval_target_vendor_count (main.py:366)
- init_db (main.py:2410)
- master_page (main.py:21631)
- vendor_master_add (main.py:14429)
- vendor_master_delete (main.py:14453)
- vendor_master_page (main.py:14333)
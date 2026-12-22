# 테이블별 사용 함수


## accounts (19개 함수)

- _create_device_auto_session (main.py:5482)
- _device_branch_choices (main.py:5373)
- _security_page_html (main.py:22485)
- add_branch (auth/login.py:170)
- authenticate (auth/login.py:282)
- auto_login (main.py:5805)
- delete_branch (auth/login.py:241)
- get_branches (auth/login.py:148)
- get_session (auth/login.py:359)
- init_auth_db (auth/login.py:53)
- master_notice_list (main.py:1210)
- master_security_issue_code (main.py:22649)
- master_stocktake_detail_page (main.py:29357)
- master_stocktake_page (main.py:29248)
- master_stocktake_result_page (main.py:29621)
- master_stocktake_result_resubmit (main.py:29806)
- master_stocktake_save (main.py:29573)
- master_view_as (main.py:22672)
- update_branch_account (auth/login.py:197)

## adjustment_log (5개 함수)

- _apply_hq_targets (main.py:73)
- adjust_delete_all_logs (main.py:14042)
- adjust_delete_logs (main.py:14015)
- adjust_get (main.py:13727)
- adjust_post (main.py:13978)

## auto_login_tokens (2개 함수)

- create_auto_login_token (auth/login.py:432)
- get_auto_login_info (auth/login.py:448)

## calendar (3개 함수)

- _cash_book_collect (main.py:34523)
- closing_cash_book_page (main.py:34704)
- closing_cash_book_xlsx (main.py:34826)

## cand (1개 함수)

- _po_get_unregistered_products (main.py:26850)

## cash_daily_movements (2개 함수)

- _closing_cash_carry (main.py:32420)
- _payment_upsert_cash_movement (main.py:31699)

## class (10개 함수)

- _closing_cash_html (main.py:32539)
- _po_verify_render_section (main.py:40398)
- closing_cash_book_page (main.py:34704)
- master_notice_detail (main.py:1433)
- master_notice_list (main.py:1210)
- notice_list_page (main.py:1032)
- purchase_order_product_settings_page (main.py:25729)
- safety_stock_compare_page (main.py:41005)
- safety_stock_page (main.py:41452)
- safety_stock_tracking_page (main.py:25274)

## closing_cash (5개 함수)

- _cash_book_collect (main.py:34523)
- _closing_cash_carry (main.py:32420)
- _closing_cash_load (main.py:32399)
- closing_cash_save (main.py:34392)
- closing_page (main.py:33238)

## closing_cash_lines (5개 함수)

- _cash_book_collect (main.py:34523)
- _closing_cash_carry (main.py:32420)
- _closing_cash_load (main.py:32399)
- closing_cash_save (main.py:34392)
- closing_page (main.py:33238)

## closing_change_records (1개 함수)

- _capture_closing_change_record (main.py:33701)

## closing_guide_files (4개 함수)

- _closing_guide_bar (main.py:32791)
- closing_guide_file (main.py:35818)
- closing_guide_upload (main.py:35682)
- closing_guide_view (main.py:35736)

## closing_issues (1개 함수)

- closing_save (main.py:34925)

## closing_memos (2개 함수)

- _closing_get_memos (main.py:32365)
- _closing_save_memo (main.py:32372)

## closing_row_orders (2개 함수)

- _closing_row_order (main.py:32089)
- closing_row_order_save (main.py:34237)

## closing_saves (8개 함수)

- _cl_notify_targets (main.py:37025)
- _closing_get_save (main.py:32356)
- _closing_verify_current (main.py:36490)
- _security_page_html (main.py:22485)
- closing_changes_page (main.py:33724)
- closing_page (main.py:33238)
- closing_save (main.py:34925)
- cron_closing_changes_capture (main.py:37379)

## collections (2개 함수)

- _capture_safety_stock_snapshot (main.py:25010)
- _closing_verify_day_diff (main.py:36524)

## cron_failure_log (3개 함수)

- _cron_last_failure (main.py:42183)
- cron_failure_log_page (main.py:42011)
- report_cron_failure (main.py:41973)

## daily_stocktake_drafts (4개 함수)

- api_daily_stocktake_draft_get (main.py:9946)
- api_daily_stocktake_draft_post (main.py:9986)
- daily_stocktake_close (main.py:9762)
- daily_stocktake_save (main.py:9706)

## daily_stocktake_lines (6개 함수)

- _dst_missing_items (main.py:9655)
- _dst_write_counts (main.py:9552)
- daily_stocktake_delete (main.py:10151)
- daily_stocktake_page (main.py:7594)
- init_db (main.py:2465)
- master_daily_stocktake_export (main.py:10483)

## daily_stocktake_saves (10개 함수)

- _dst_get_or_create_save (main.py:9527)
- _dst_write_counts (main.py:9552)
- api_daily_stocktake_status (main.py:9894)
- daily_stocktake_close (main.py:9762)
- daily_stocktake_delete (main.py:10151)
- daily_stocktake_page (main.py:7594)
- daily_stocktake_reopen (main.py:9845)
- init_db (main.py:2465)
- master_daily_stocktake_export (main.py:10483)
- master_daily_stocktake_page (main.py:10299)

## data (17개 함수)

- _closing_branch_compare_html (main.py:33169)
- _closing_receipt_form_html (main.py:34007)
- _closing_verify_compare_html (main.py:33090)
- closing_changes_page (main.py:33724)
- closing_page (main.py:33238)
- closing_payments_page (main.py:36287)
- closing_verify_page (main.py:36599)
- closing_verify_preview (main.py:36654)
- daily_stocktake_page (main.py:7594)
- daily_stocktake_test (main.py:9306)
- master_daily_stocktake_page (main.py:10299)
- purchase_order_preview_page (main.py:25465)
- purchase_order_settings_guide (main.py:26512)
- stock_closing_page (main.py:6298)
- stock_closing_status_page (main.py:11502)
- stock_closing_verify (main.py:6809)
- stock_closing_verify_sample (main.py:7030)

## datetime (96개 함수)

- _auto_safety_daily_stats (main.py:24522)
- _backfill_safety_stock_snapshots (main.py:25149)
- _capture_closing_change_record (main.py:33701)
- _capture_stock_reflect_record (main.py:37340)
- _capture_stock_snapshot_on_input (main.py:31404)
- _cash_book_collect (main.py:34523)
- _cleanup_orphan_inventory (main.py:28294)
- _cleanup_sales_retention (main.py:30340)
- _closing_cash_carry (main.py:32420)
- _closing_cash_html (main.py:32539)
- _compute_purchase_tracking_snapshot (main.py:37692)
- _compute_safety_recommendations (main.py:40748)
- _db_admin_collect_overview (main.py:23217)
- _demo_purchase_rows (main.py:537)
- _dst_validate_common (main.py:9676)
- _eod_alert_candidates (main.py:19945)
- _fallback_sweep_stale (main.py:28682)
- _fetch_and_process_purchase_records_csv (main.py:37896)
- _hours_ago (main.py:42194)
- _hq_today (main.py:68)
- _ingest_http_last_modified_iso (main.py:28447)
- _kst_now (main.py:39938)
- _kst_today (main.py:14245)
- _now (auth/device.py:25)
- _payment_backfill_snapshots (main.py:31912)
- _payment_cleanup_old_records (main.py:31033)
- _payment_freshness (main.py:30916)
- _payment_parse_kst_ts (main.py:31216)
- _payment_parse_s3_lm (main.py:31227)
- _payment_refresh_start_snapshot (main.py:31753)
- _receipt_ocr_backfill (main.py:35375)
- _safety_compare_load (main.py:40854)
- _safety_stock_dormant_sweep (main.py:24464)
- _sales_rolling_dates (main.py:30370)
- _sc_day_flows (main.py:6108)
- _sc_match_flows (main.py:6175)
- _scan_confirm_core (main.py:13221)
- _scan_get_core (main.py:12917)
- _scan_speed_hit (main.py:13410)
- _security_page_html (main.py:22485)

## device_auth_pending (4개 함수)

- consume_pending_login (auth/device.py:320)
- create_pending_login (auth/device.py:292)
- get_pending_login (auth/device.py:308)
- increment_pending_attempt (auth/device.py:327)

## device_registration_codes (2개 함수)

- create_registration_code (auth/device.py:133)
- verify_registration_code (auth/device.py:152)

## email (4개 함수)

- _ingest_http_last_modified_iso (main.py:28447)
- _payment_freshness (main.py:30916)
- _payment_parse_s3_lm (main.py:31227)
- send_email (main.py:41917)

## eod_alert_exclusion (4개 함수)

- _eod_alert_candidates (main.py:19945)
- purchase_order_eod_exception_list (main.py:27648)
- purchase_order_eod_exception_save (main.py:27662)
- purchase_order_product_settings_page (main.py:25729)

## eod_alert_log (2개 함수)

- _eod_alert_candidates (main.py:19945)
- cron_send_eod_alert (main.py:20267)

## eval_criteria (11개 함수)

- eval_criteria_add (main.py:21950)
- eval_criteria_delete (main.py:21995)
- eval_criteria_option_add (main.py:22032)
- eval_criteria_page (main.py:21790)
- eval_criteria_toggle (main.py:22018)
- eval_criteria_update_info (main.py:21974)
- master_vendor_eval_export (main.py:15191)
- master_vendor_eval_page (main.py:14941)
- vendor_eval_edit_page (main.py:14634)
- vendor_eval_history (main.py:14559)
- vendor_eval_page (main.py:14252)

## eval_criteria_option (8개 함수)

- eval_criteria_option_add (main.py:22032)
- eval_criteria_option_delete (main.py:22058)
- eval_criteria_option_edit (main.py:22084)
- eval_criteria_page (main.py:21790)
- vendor_eval_edit_page (main.py:14634)
- vendor_eval_edit_submit (main.py:14780)
- vendor_eval_page (main.py:14252)
- vendor_eval_submit (main.py:14488)

## external_ingest_receipts (6개 함수)

- _external_ingest_status (main.py:28585)
- _record_external_ingest_receipt (main.py:28523)
- cron_check_external_data_freshness (main.py:38402)
- cron_fallback_status (main.py:38465)
- dashboard (main.py:11628)
- master_cron_manage_page (main.py:42203)

## fallback_payloads (10개 함수)

- _fallback_discard (main.py:28667)
- _fallback_peek (main.py:28650)
- _fallback_peek_with_meta (main.py:28636)
- _fallback_put (main.py:28477)
- _fallback_sweep_stale (main.py:28682)
- _fallback_take_with_meta (main.py:28497)
- _payment_live_local_health (main.py:30981)
- cron_fallback_status (main.py:38465)
- init_db (main.py:2465)
- master_cron_manage_page (main.py:42203)

## fastapi (39개 함수)

- _dst_draft_scope (main.py:9926)
- _dst_parse_counts (main.py:9472)
- _dst_parse_locs (main.py:9500)
- _dst_validate_common (main.py:9676)
- _generate_app_icon (main.py:22233)
- api_daily_stocktake_draft_get (main.py:9946)
- api_daily_stocktake_draft_post (main.py:9986)
- api_daily_stocktake_status (main.py:9894)
- api_page_desc (main.py:10191)
- api_presence_heartbeat (main.py:10227)
- api_presence_list (main.py:10272)
- closing_guide_file (main.py:35818)
- closing_guide_official (main.py:35804)
- closing_image (main.py:35649)
- closing_notify_toggle (main.py:37227)
- closing_notify_toggle_branch (main.py:37252)
- closing_notify_toggle_branch_all (main.py:37274)
- closing_reminder_test (main.py:37309)
- daily_stocktake_close (main.py:9762)
- daily_stocktake_delete (main.py:10151)
- daily_stocktake_reopen (main.py:9845)
- daily_stocktake_save (main.py:9706)
- inquiry_photo (main.py:36149)
- pwa_manifest (main.py:22155)
- pwa_service_worker (main.py:22172)
- qr_download (main.py:12347)
- scan_probe (main.py:13642)
- stock_closing_notify_desc (main.py:10977)
- stock_closing_notify_toggle (main.py:10941)
- stock_closing_notify_toggle_branch (main.py:11008)
- stock_closing_notify_toggle_branch_all (main.py:11070)
- stock_closing_reminder_test (main.py:11400)
- stock_closing_request (main.py:11107)
- stock_closing_request_test (main.py:11362)
- stock_closing_save (main.py:7260)
- ui_fonts (main.py:22403)
- ui_mock_preview (main.py:22263)
- ui_preview (main.py:22305)
- ui_v2_css (main.py:22296)

## hq_bonus_log (2개 함수)

- _apply_hq_targets (main.py:73)
- init_db (main.py:2465)

## html (54개 함수)

- _cash_book_rows_html (main.py:34659)
- _cl_notify_panel (main.py:37159)
- _closing_box (main.py:33222)
- _closing_branch_compare_html (main.py:33169)
- _closing_cash_html (main.py:32539)
- _closing_compare_table_html (main.py:32974)
- _closing_guide_bar (main.py:32791)
- _closing_receipt_form_html (main.py:34007)
- _closing_stat_chip (main.py:31985)
- _closing_status_card (main.py:31975)
- _closing_verify_compare_html (main.py:33090)
- _closing_verify_example_html (main.py:36577)
- _device_profile_form_fields (main.py:5441)
- _device_verify_html (main.py:5644)
- _my_security_page (main.py:5706)
- _po_verify_export_form_html (main.py:40470)
- _po_verify_page_html (main.py:40432)
- _po_verify_render_section (main.py:40398)
- _purchase_record_status_badge (main.py:701)
- _security_page_html (main.py:22485)
- adjust_get (main.py:13727)
- closing_cash_book_page (main.py:34704)
- closing_changes_page (main.py:33724)
- closing_guide_view (main.py:35736)
- closing_page (main.py:33238)
- closing_payments_page (main.py:36287)
- closing_receipt_view (main.py:36184)
- closing_verify_page (main.py:36599)
- closing_verify_preview (main.py:36654)
- dashboard (main.py:11628)
- inquiry_page (main.py:35861)
- inventory_page (main.py:11949)
- master_cron_manage_page (main.py:42203)
- master_data_page (main.py:23799)
- master_inquiries_page (main.py:36038)
- master_login_history_page (main.py:18691)
- master_stocktake_result_page (main.py:29621)
- master_survey_responses_page (main.py:17889)
- master_vendor_eval_page (main.py:14941)
- master_webhook_send_log_page (main.py:18583)

## id (3개 함수)

- _stmt_detail_html (main.py:43420)
- master_db_admin_page (main.py:23561)
- purchase_tracking_status_page (main.py:27688)

## if (7개 함수)

- _capture_stock_reflect_record (main.py:37340)
- _ensure_closing_change_records (main.py:33692)
- cron_cleanup_old_data (main.py:820)
- ensure_rollup_tables (rollup_actuals.py:18)
- init_auth_db (auth/login.py:53)
- init_db (main.py:2465)
- init_device_auth_db (auth/device.py:54)

## in (3개 함수)

- _db_admin_build_metric_jobs (main.py:23139)
- _db_admin_collect_overview (main.py:23217)
- cron_cleanup_old_data (main.py:820)

## information_schema (1개 함수)

- _db_admin_collect_overview (main.py:23217)

## input (2개 함수)

- _closing_cash_html (main.py:32539)
- purchase_order_product_settings_page (main.py:25729)

## inquiries (5개 함수)

- inquiry_page (main.py:35861)
- inquiry_photo (main.py:36149)
- inquiry_submit (main.py:35944)
- master_inquiries_page (main.py:36038)
- master_inquiries_read (main.py:36123)

## inquiry_photos (3개 함수)

- inquiry_photo (main.py:36149)
- inquiry_submit (main.py:35944)
- master_inquiries_page (main.py:36038)

## inventory (23개 함수)

- _adjust_quantity_with_conn (main.py:12692)
- _capture_stock_snapshot_on_input (main.py:31404)
- _cleanup_orphan_inventory (main.py:28294)
- _daily_stocktake_items (main.py:7513)
- _dst_base_version (main.py:7491)
- _fetch_and_process_s3_csv (main.py:28697)
- _process_raw_upload (main.py:39221)
- _process_raw_upload_master (main.py:39042)
- _safety_stock_dormant_sweep (main.py:24464)
- _stock_closing_live_items (main.py:5969)
- _take_stock_snapshot (main.py:31448)
- api_qty (main.py:14057)
- cron_check_qr_raw_mismatch (main.py:19785)
- dashboard (main.py:11628)
- inventory_delete_selected (main.py:12115)
- inventory_page (main.py:11949)
- master_data_add (main.py:23970)
- master_data_upload (main.py:24018)
- master_stocktake_detail_page (main.py:29357)
- master_test_qr_raw_mismatch (main.py:20451)
- qr_init_upload (main.py:39737)
- qr_init_upload_ajax (main.py:39669)
- voice_aliases_page (main.py:10066)

## inventory_orphan_cleanup_log (2개 함수)

- _cleanup_orphan_inventory (main.py:28294)
- _log_row (main.py:28378)

## io (5개 함수)

- master_stocktake_result_export (main.py:29865)
- master_survey_target_list_upload (main.py:18205)
- purchase_order_product_master_upload (main.py:27483)
- safety_stock_compare_export (main.py:41348)
- safety_stock_upload (main.py:41815)

## items (22개 함수)

- _adjust_quantity_with_conn (main.py:12692)
- _demo_purchase_rows (main.py:537)
- _do_scan_and_log (main.py:13361)
- _fetch_and_process_s3_csv (main.py:28697)
- _process_raw_upload (main.py:39221)
- _process_raw_upload_master (main.py:39042)
- _scan_get_core (main.py:12917)
- adjust_get (main.py:13727)
- adjust_post (main.py:13978)
- generate_qr_image (main.py:12393)
- is_item_consumable (main.py:181)
- master_data_add (main.py:23970)
- master_data_delete_all (main.py:24105)
- master_data_delete_selected (main.py:24084)
- master_data_page (main.py:23799)
- master_data_upload (main.py:24018)
- master_page (main.py:22715)
- master_qr_generate_bulk (main.py:40660)
- qr_download (main.py:12347)
- qr_page (main.py:12416)
- scan_dup (main.py:13024)
- scan_post (main.py:13681)

## l (1개 함수)

- _sync_item_names_by_code (main.py:28243)

## login_history (2개 함수)

- create_session (auth/login.py:342)
- master_login_history_page (main.py:18691)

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

- master_notice_create (main.py:1409)
- master_notice_delete (main.py:1650)
- master_notice_detail (main.py:1433)
- master_notice_list (main.py:1210)
- master_notice_update (main.py:1625)
- notice_detail_page (main.py:1079)
- notice_list_page (main.py:1032)
- notice_popup_check (main.py:1153)

## notice_popup_dismiss (3개 함수)

- master_notice_delete (main.py:1650)
- notice_popup_check (main.py:1153)
- notice_popup_dismiss (main.py:1181)

## notice_read_log (6개 함수)

- master_notice_delete (main.py:1650)
- master_notice_detail (main.py:1433)
- master_notice_list (main.py:1210)
- notice_detail_page (main.py:1079)
- notice_list_page (main.py:1032)
- notice_mark_read (main.py:1132)

## notification_events (1개 함수)

- send_push_notification (main.py:973)

## on (1개 함수)

- init_db (main.py:2465)

## openpyxl (10개 함수)

- _build_po_verify_excel (main.py:40488)
- _build_purchase_order_excel (main.py:39968)
- _parse_sales_xlsx (main.py:30546)
- master_daily_stocktake_export (main.py:10483)
- master_stocktake_result_export (main.py:29865)
- master_survey_responses_export (main.py:18415)
- master_vendor_eval_export (main.py:15191)
- purchase_tracking_status_export (main.py:28021)
- safety_stock_compare_export (main.py:41348)
- statement_check_export (main.py:44485)

## order_cycle_vendor_rule (4개 함수)

- _compute_purchase_order_candidates (main.py:24565)
- purchase_order_product_settings_page (main.py:25729)
- purchase_order_vendor_rule_delete (main.py:27467)
- purchase_order_vendor_rule_save (main.py:27418)

## order_policy (1개 함수)

- _parse_order_cycle (main.py:27011)

## page_presence (2개 함수)

- api_presence_heartbeat (main.py:10227)
- api_presence_list (main.py:10272)

## payment_day_snapshots (9개 함수)

- _closing_load_all (main.py:32018)
- _payment_available_branch_names (main.py:31905)
- _payment_available_dates (main.py:31898)
- _payment_insert_snapshot (main.py:31713)
- _payment_refresh_start_snapshot (main.py:31753)
- _payment_rows_for_date (main.py:31859)
- _payment_snapshot_row (main.py:31730)
- _security_page_html (main.py:22485)
- cron_backfill_payment_snapshots (main.py:918)

## payment_records (23개 함수)

- _cash_book_collect (main.py:34523)
- _cl_notify_panel (main.py:37159)
- _cl_notify_targets (main.py:37025)
- _closing_cash_carry (main.py:32420)
- _closing_guess_guardians (main.py:32303)
- _closing_load_all (main.py:32018)
- _closing_mslot_groups (main.py:33068)
- _closing_payment_fingerprint (main.py:32126)
- _closing_resolve_branch (main.py:31998)
- _closing_verify_current (main.py:36490)
- _payment_available_branch_names (main.py:31905)
- _payment_available_dates (main.py:31898)
- _payment_backfill_snapshots (main.py:31912)
- _payment_capture_start_snapshot (main.py:31805)
- _payment_cleanup_old_records (main.py:31033)
- _payment_create_final_snapshots (main.py:31820)
- _payment_live_rows (main.py:31671)
- _payment_rows_for_date (main.py:31859)
- _save_payment_rows (main.py:30831)
- closing_changes_page (main.py:33724)
- closing_page (main.py:33238)
- cron_backfill_payment_snapshots (main.py:918)
- master_cron_manage_page (main.py:42203)

## payment_slot_state (1개 함수)

- _save_payment_rows (main.py:30831)

## payment_sync_log (9개 함수)

- _payment_cleanup_old_records (main.py:31033)
- _payment_live_local_health (main.py:30981)
- _payment_log_insert (main.py:30961)
- _payment_prev_success (main.py:30897)
- closing_page (main.py:33238)
- closing_verify_page (main.py:36599)
- cron_check_external_data_freshness (main.py:38402)
- cron_fallback_status (main.py:38465)
- master_cron_manage_page (main.py:42203)

## permission_template (2개 함수)

- get_permission_templates (auth/login.py:489)
- save_permission_template (auth/login.py:510)

## permission_template_item (2개 함수)

- get_template_items (auth/login.py:499)
- save_permission_template (auth/login.py:510)

## pg_stat_user_tables (1개 함수)

- _db_admin_collect_overview (main.py:23217)

## pil (4개 함수)

- _compress_image_for_teams_upload (main.py:21499)
- _generate_app_icon (main.py:22233)
- closing_upload (main.py:35566)
- generate_qr_bytes (main.py:12254)

## product_lead_time (1개 함수)

- _process_lead_time_upload (main.py:37799)

## product_master (31개 함수)

- _cleanup_orphan_inventory (main.py:28294)
- _compute_purchase_order_candidates (main.py:24565)
- _compute_purchase_tracking_snapshot (main.py:37692)
- _compute_safety_recommendations (main.py:40748)
- _daily_stocktake_pm_map (main.py:7438)
- _demo_purchase_rows (main.py:537)
- _eod_alert_candidates (main.py:19945)
- _fetch_and_process_purchase_records_csv (main.py:37896)
- _item_cost_map (rollup_actuals.py:109)
- _po_get_unregistered_products (main.py:26850)
- _po_load_product_info (main.py:39949)
- _po_resolve_item_code (main.py:27583)
- _po_verify_build_context (main.py:40281)
- _process_product_master_csv_text (main.py:38662)
- _process_purchase_records_upload (main.py:37593)
- _set_manual_safety_override (main.py:27027)
- _set_min_safety_qty (main.py:26984)
- _set_order_cycle (main.py:27050)
- _stmt_products (main.py:43146)
- init_db (main.py:2465)
- is_item_consumable (main.py:181)
- purchase_order_product_master_bulk_apply (main.py:27309)
- purchase_order_product_master_bulk_save (main.py:27213)
- purchase_order_product_master_hide (main.py:27371)
- purchase_order_product_master_register_new (main.py:26917)
- purchase_order_product_master_save (main.py:27111)
- purchase_order_product_master_unhide_item (main.py:27394)
- purchase_order_product_master_upload (main.py:27483)
- purchase_order_product_settings_page (main.py:25729)
- purchase_order_settings_guide (main.py:26512)
- purchase_tracking_page (main.py:24117)

## product_voice_alias (2개 함수)

- _voice_alias_map (main.py:9639)
- voice_aliases_save (main.py:10111)

## psycopg2 (1개 함수)

- _capture_safety_stock_snapshot (main.py:25010)

## pull_requests (4개 함수)

- _create_pull_request (main.py:38182)
- cron_pull_request_complete (main.py:38266)
- cron_pull_request_pending (main.py:38235)
- master_pull_request_status (main.py:42623)

## purchase_approvals (2개 함수)

- cron_upload_purchase_approvals (main.py:38293)
- master_purchase_approvals_data (main.py:42648)

## purchase_order_monthly_exception (5개 함수)

- _compute_purchase_order_candidates (main.py:24565)
- purchase_order_monthly_exception_list (main.py:27594)
- purchase_order_monthly_exception_save (main.py:27614)
- purchase_order_product_settings_page (main.py:25729)
- purchase_order_settings_guide (main.py:26512)

## purchase_records (17개 함수)

- _compute_purchase_order_candidates (main.py:24565)
- _compute_purchase_tracking_snapshot (main.py:37692)
- _daily_stocktake_pm_map (main.py:7438)
- _eod_alert_candidates (main.py:19945)
- _fetch_and_process_purchase_records_csv (main.py:37896)
- _po_get_unregistered_products (main.py:26850)
- _process_purchase_records_upload (main.py:37593)
- _safety_stock_dormant_sweep (main.py:24464)
- _stmt_fetch_orders (main.py:43235)
- fetch_new_purchase_records_since (main.py:676)
- fetch_purchase_records (main.py:621)
- init_db (main.py:2465)
- master_cron_manage_page (main.py:42203)
- purchase_tracking_page (main.py:24117)
- purchase_tracking_status_export (main.py:28021)
- purchase_tracking_status_page (main.py:27688)
- recompute_month (rollup_actuals.py:134)

## purchase_tracking_snapshot (4개 함수)

- _compute_purchase_tracking_snapshot (main.py:37692)
- purchase_tracking_history_page (main.py:28134)
- purchase_tracking_status_export (main.py:28021)
- purchase_tracking_status_page (main.py:27688)

## push_notification_settings (4개 함수)

- push_get_settings (main.py:2259)
- push_subscribe (main.py:2204)
- push_update_settings (main.py:2281)
- send_push_notification (main.py:973)

## push_subscriptions (4개 함수)

- push_get_settings (main.py:2259)
- push_subscribe (main.py:2204)
- push_update_settings (main.py:2281)
- send_push_notification (main.py:973)

## pypdf (1개 함수)

- _stmt_parse_pdf (main.py:43068)

## pywebpush (1개 함수)

- send_push_notification (main.py:973)

## qna_answer (7개 함수)

- master_qna_answer (main.py:2176)
- master_qna_delete (main.py:2163)
- master_qna_detail (main.py:2076)
- qna_delete (main.py:2012)
- qna_detail_page (main.py:1829)
- qna_edit_form (main.py:1908)
- qna_edit_submit (main.py:1979)

## qna_post (10개 함수)

- master_qna_answer (main.py:2176)
- master_qna_delete (main.py:2163)
- master_qna_detail (main.py:2076)
- master_qna_list (main.py:2037)
- qna_delete (main.py:2012)
- qna_detail_page (main.py:1829)
- qna_edit_form (main.py:1908)
- qna_edit_submit (main.py:1979)
- qna_list_page (main.py:1668)
- qna_write_submit (main.py:1775)

## qr_init_log (2개 함수)

- qr_init_upload (main.py:39737)
- qr_init_upload_ajax (main.py:39669)

## raw_inventory (22개 함수)

- _capture_stock_snapshot_on_input (main.py:31404)
- _cleanup_orphan_inventory (main.py:28294)
- _eod_alert_candidates (main.py:19945)
- _fetch_and_process_s3_csv (main.py:28697)
- _po_get_unregistered_products (main.py:26850)
- _process_raw_upload (main.py:39221)
- _process_raw_upload_master (main.py:39042)
- _raw_inventory_map_asof (main.py:25107)
- _select_stocktake_items (main.py:29106)
- _sync_item_names_by_code (main.py:28243)
- _take_stock_snapshot (main.py:31448)
- dashboard (main.py:11628)
- fetch_raw_inventory (main.py:5943)
- master_data_add (main.py:23970)
- master_data_upload (main.py:24018)
- master_page (main.py:22715)
- master_stocktake_detail_page (main.py:29357)
- purchase_tracking_status_export (main.py:28021)
- purchase_tracking_status_page (main.py:27688)
- raw_branch_page (main.py:39421)
- raw_upload_clear (main.py:39397)
- raw_upload_page (main.py:25602)

## raw_inventory_history (3개 함수)

- _fetch_and_process_s3_csv (main.py:28697)
- _raw_inventory_map_asof (main.py:25107)
- stock_closing_verify (main.py:6809)

## raw_inventory_sync_state (3개 함수)

- _fetch_and_process_s3_csv (main.py:28697)
- dashboard (main.py:11628)
- init_db (main.py:2465)

## receipt_entries (4개 함수)

- _closing_load_all (main.py:32018)
- _closing_save_receipt_groups (main.py:32843)
- closing_receipt_page (main.py:34050)
- closing_receipt_save (main.py:34098)

## receipt_entry_lines (4개 함수)

- _closing_load_all (main.py:32018)
- _closing_save_receipt_groups (main.py:32843)
- closing_receipt_page (main.py:34050)
- closing_receipt_save (main.py:34098)

## receipt_images (8개 함수)

- _receipt_ocr_backfill (main.py:35375)
- closing_image (main.py:35649)
- closing_image_delete (main.py:36240)
- closing_page (main.py:33238)
- closing_receipt_view (main.py:36184)
- closing_upload (main.py:35566)
- init_db (main.py:2465)
- receipt_ocr_image (main.py:35478)

## receipt_ocr_corrections (1개 함수)

- _closing_save_receipt_groups (main.py:32843)

## receipt_ocr_jobs (7개 함수)

- _receipt_ocr_backfill (main.py:35375)
- _receipt_ocr_enqueue (main.py:35364)
- closing_page (main.py:33238)
- closing_upload (main.py:35566)
- receipt_ocr_claim (main.py:35424)
- receipt_ocr_image (main.py:35478)
- receipt_ocr_result (main.py:35503)

## receipt_ocr_parser (1개 함수)

- _receipt_ocr_clean_payload (main.py:35394)

## receipt_ocr_results (2개 함수)

- _closing_receipt_ocr_prefill (main.py:32921)
- receipt_ocr_result (main.py:35503)

## rollup_actuals (3개 함수)

- _rollup_dirty_quietly (main.py:37479)
- _save_sales_rows (main.py:30169)
- cron_rollup_monthly_actuals (main.py:37540)

## rollup_dirty_month (2개 함수)

- mark_rollup_dirty (rollup_actuals.py:79)
- rollup_months (rollup_actuals.py:215)

## safety_stock (12개 함수)

- _compute_purchase_order_candidates (main.py:24565)
- _compute_safety_recommendations (main.py:40748)
- _eod_alert_candidates (main.py:19945)
- _po_get_unregistered_products (main.py:26850)
- _po_verify_build_context (main.py:40281)
- _safety_stock_dormant_sweep (main.py:24464)
- safety_stock_compare_apply (main.py:41201)
- safety_stock_delete (main.py:41878)
- safety_stock_delete_all (main.py:41899)
- safety_stock_page (main.py:41452)
- safety_stock_save (main.py:41778)
- safety_stock_upload (main.py:41815)

## safety_stock_change_log (1개 함수)

- safety_stock_compare_apply (main.py:41201)

## safety_stock_daily_snapshot (5개 함수)

- _capture_safety_stock_snapshot (main.py:25010)
- _safety_tracking_fetch (main.py:25180)
- _safety_tracking_summary (main.py:25255)
- init_db (main.py:2465)
- safety_stock_tracking_page (main.py:25274)

## safety_stock_dormant (1개 함수)

- _safety_stock_dormant_sweep (main.py:24464)

## sales_excluded_summary (4개 함수)

- _cleanup_sales_retention (main.py:30340)
- _known_excluded_names (main.py:30136)
- _save_sales_excluded (main.py:30146)
- _sync_sales_records (main.py:30240)

## sales_item_alias (2개 함수)

- _sales_alias_map (main.py:30080)
- init_db (main.py:2465)

## sales_records (11개 함수)

- _auto_safety_daily_stats (main.py:24522)
- _cleanup_sales_retention (main.py:30340)
- _compute_safety_recommendations (main.py:40748)
- _eod_alert_candidates (main.py:19945)
- _safety_compare_load (main.py:40854)
- _safety_stock_dormant_sweep (main.py:24464)
- _save_sales_rows (main.py:30169)
- _sc_day_flows (main.py:6108)
- _sync_sales_records (main.py:30240)
- master_cron_manage_page (main.py:42203)
- recompute_month (rollup_actuals.py:134)

## scan_log (14개 함수)

- _do_scan_and_log (main.py:13361)
- _sc_day_flows (main.py:6108)
- _scan_confirm_core (main.py:13221)
- _scan_get_core (main.py:12917)
- _scan_speed_hit (main.py:13410)
- _stock_closing_live_items (main.py:5969)
- _today_scan_out_map (main.py:51)
- dashboard (main.py:11628)
- master_sc_estimate_test (main.py:7096)
- scan_done (main.py:13433)
- scan_log_delete (main.py:22105)
- scan_log_delete_all (main.py:22133)
- scan_log_page (main.py:14079)
- scan_post (main.py:13681)

## scan_pending_confirm (4개 함수)

- _scan_confirm_core (main.py:13221)
- _scan_get_core (main.py:12917)
- init_db (main.py:2465)
- scan_dup (main.py:13024)

## scan_probe_log (1개 함수)

- scan_probe (main.py:13642)

## scan_view_log (2개 함수)

- _scan_log_view (main.py:12796)
- scan_done (main.py:13433)

## sessions (9개 함수)

- _view_as_readonly_guard (main.py:237)
- create_session (auth/login.py:342)
- delete_session (auth/login.py:425)
- get_session (auth/login.py:359)
- init_auth_db (auth/login.py:53)
- master_view_as (main.py:22672)
- master_view_as_exit (main.py:22697)
- my_security_enroll (main.py:5763)
- revoke_device (auth/device.py:279)

## set (34개 함수)

- _apply_hq_targets (main.py:73)
- _capture_safety_stock_snapshot (main.py:25010)
- _compute_purchase_tracking_snapshot (main.py:37692)
- _dst_write_counts (main.py:9552)
- _fetch_and_process_purchase_records_csv (main.py:37896)
- _fetch_and_process_s3_csv (main.py:28697)
- _freshness_should_alert (main.py:38384)
- _payment_upsert_cash_movement (main.py:31699)
- _process_lead_time_upload (main.py:37799)
- _process_product_master_csv_text (main.py:38662)
- _process_purchase_records_upload (main.py:37593)
- _process_raw_upload (main.py:39221)
- _process_raw_upload_master (main.py:39042)
- _process_vendor_master_csv_text (main.py:38908)
- _sales_rolling_set_status (main.py:30381)
- api_daily_stocktake_draft_post (main.py:9986)
- api_presence_heartbeat (main.py:10227)
- closing_cash_save (main.py:34392)
- cron_upload_purchase_approvals (main.py:38293)
- mark_rollup_dirty (rollup_actuals.py:79)
- master_data_add (main.py:23970)
- master_data_upload (main.py:24018)
- master_survey_target_list_upload (main.py:18205)
- notice_popup_dismiss (main.py:1181)
- purchase_order_product_master_save (main.py:27111)
- purchase_order_product_master_upload (main.py:27483)
- qr_init_upload (main.py:39737)
- qr_init_upload_ajax (main.py:39669)
- receipt_ocr_result (main.py:35503)
- safety_stock_compare_apply (main.py:41201)
- safety_stock_save (main.py:41778)
- safety_stock_upload (main.py:41815)
- statement_check_alias_save (main.py:44636)
- upsert_suffix (db.py:81)

## sqlite_master (1개 함수)

- init_db (main.py:2465)

## starlette (1개 함수)

- _ui_v2_html_inject (main.py:338)

## statement_item_map (8개 함수)

- _stmt_alias_rows (main.py:43173)
- _stmt_import_file (main.py:44246)
- statement_check_alias_delete (main.py:44666)
- statement_check_alias_save (main.py:44636)
- statement_check_alias_update (main.py:44202)
- statement_check_aliases_page (main.py:44059)
- statement_check_export (main.py:44485)
- statement_check_save (main.py:44537)

## statement_rows (7개 함수)

- _stmt_compare (main.py:43292)
- _stmt_import_file (main.py:44246)
- statement_check_delete (main.py:44684)
- statement_check_export (main.py:44485)
- statement_check_month_page (main.py:43894)
- statement_check_page (main.py:43873)
- statement_check_save (main.py:44537)

## statement_uploads (8개 함수)

- _stmt_compare (main.py:43292)
- _stmt_detail_html (main.py:43420)
- _stmt_import_file (main.py:44246)
- statement_check_delete (main.py:44684)
- statement_check_export (main.py:44485)
- statement_check_month_page (main.py:43894)
- statement_check_page (main.py:43873)
- statement_check_save (main.py:44537)

## stock_closing_lines (6개 함수)

- _capture_stock_reflect_record (main.py:37340)
- init_db (main.py:2465)
- master_sc_estimate_test (main.py:7096)
- stock_closing_page (main.py:6298)
- stock_closing_save (main.py:7260)
- stock_closing_verify (main.py:6809)

## stock_closing_saves (11개 함수)

- _sc_mismatch_branches (main.py:11219)
- _sc_missing_branches (main.py:11179)
- _take_stock_snapshot (main.py:31448)
- cron_closing_changes_capture (main.py:37379)
- init_db (main.py:2465)
- master_sc_estimate_test (main.py:7096)
- stock_closing_page (main.py:6298)
- stock_closing_request (main.py:11107)
- stock_closing_save (main.py:7260)
- stock_closing_status_page (main.py:11502)
- stock_closing_verify (main.py:6809)

## stock_daily_snapshot (4개 함수)

- _capture_stock_snapshot_on_input (main.py:31404)
- _stock_closing_live_items (main.py:5969)
- _take_stock_snapshot (main.py:31448)
- stock_closing_save (main.py:7260)

## stock_reflect_records (1개 함수)

- _capture_stock_reflect_record (main.py:37340)

## stocktake_excluded_items (1개 함수)

- _select_stocktake_items (main.py:29106)

## stocktake_record (8개 함수)

- master_stocktake_detail_page (main.py:29357)
- master_stocktake_page (main.py:29248)
- master_stocktake_result_delete (main.py:29844)
- master_stocktake_result_export (main.py:29865)
- master_stocktake_result_page (main.py:29621)
- master_stocktake_result_resubmit (main.py:29806)
- master_stocktake_result_update (main.py:29778)
- master_stocktake_save (main.py:29573)

## stocktake_selection (4개 함수)

- _select_stocktake_items (main.py:29106)
- master_stocktake_detail_page (main.py:29357)
- master_stocktake_page (main.py:29248)
- master_stocktake_result_page (main.py:29621)

## style (15개 함수)

- _my_security_page (main.py:5706)
- _security_page_html (main.py:22485)
- _stmt_detail_html (main.py:43420)
- _stmt_list_html (main.py:43759)
- daily_stocktake_guide (main.py:9224)
- daily_stocktake_page (main.py:7594)
- master_cron_manage_page (main.py:42203)
- master_custom_channel_page (main.py:19214)
- master_qna_list (main.py:2037)
- master_stocktake_result_page (main.py:29621)
- purchase_order_new_product_guide (main.py:26402)
- purchase_order_product_settings_page (main.py:25729)
- qna_list_page (main.py:1668)
- statement_check_aliases_page (main.py:44059)
- statement_check_month_page (main.py:43894)

## survey (17개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19706)
- master_survey_answer_key_link (main.py:16838)
- master_survey_create (main.py:16965)
- master_survey_delete (main.py:17047)
- master_survey_duplicate (main.py:17058)
- master_survey_list_page (main.py:16527)
- master_survey_qr (main.py:16861)
- master_survey_questions_page (main.py:17139)
- master_survey_responses_export (main.py:18415)
- master_survey_responses_page (main.py:17889)
- master_survey_toggle (main.py:17002)
- master_survey_update_info (main.py:17015)
- survey_answer_key_page (main.py:16889)
- survey_edit_page (main.py:16251)
- survey_list_page (main.py:15507)
- survey_submit (main.py:16067)
- survey_write_page (main.py:15620)

## survey_answer (7개 함수)

- master_survey_question_delete (main.py:17867)
- master_survey_questions_page (main.py:17139)
- master_survey_responses_export (main.py:18415)
- master_survey_responses_page (main.py:17889)
- survey_edit_page (main.py:16251)
- survey_edit_submit (main.py:16469)
- survey_submit (main.py:16067)

## survey_question (14개 함수)

- master_survey_duplicate (main.py:17058)
- master_survey_list_page (main.py:16527)
- master_survey_question_delete (main.py:17867)
- master_survey_question_reorder (main.py:17762)
- master_survey_question_save (main.py:17686)
- master_survey_question_toggle (main.py:17853)
- master_survey_questions_page (main.py:17139)
- master_survey_responses_export (main.py:18415)
- master_survey_responses_page (main.py:17889)
- survey_answer_key_page (main.py:16889)
- survey_edit_page (main.py:16251)
- survey_edit_submit (main.py:16469)
- survey_submit (main.py:16067)
- survey_write_page (main.py:15620)

## survey_question_option (9개 함수)

- master_survey_duplicate (main.py:17058)
- master_survey_question_save (main.py:17686)
- master_survey_questions_page (main.py:17139)
- master_survey_responses_export (main.py:18415)
- master_survey_responses_page (main.py:17889)
- survey_answer_key_page (main.py:16889)
- survey_edit_page (main.py:16251)
- survey_submit (main.py:16067)
- survey_write_page (main.py:15620)

## survey_response (10개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19706)
- master_survey_list_page (main.py:16527)
- master_survey_responses_delete (main.py:18396)
- master_survey_responses_export (main.py:18415)
- master_survey_responses_page (main.py:17889)
- master_survey_responses_request_resubmit (main.py:18185)
- survey_edit_page (main.py:16251)
- survey_edit_submit (main.py:16469)
- survey_list_page (main.py:15507)
- survey_submit (main.py:16067)

## survey_score_legend (4개 함수)

- master_survey_create (main.py:16965)
- master_survey_duplicate (main.py:17058)
- survey_edit_page (main.py:16251)
- survey_write_page (main.py:15620)

## survey_section (8개 함수)

- master_survey_duplicate (main.py:17058)
- master_survey_question_reorder (main.py:17762)
- master_survey_questions_page (main.py:17139)
- master_survey_section_delete (main.py:17840)
- master_survey_section_save (main.py:17808)
- survey_answer_key_page (main.py:16889)
- survey_edit_page (main.py:16251)
- survey_write_page (main.py:15620)

## survey_target_list (5개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:19706)
- master_survey_responses_export (main.py:18415)
- master_survey_responses_page (main.py:17889)
- master_survey_target_list_clear (main.py:18385)
- master_survey_target_list_upload (main.py:18205)

## system_settings (48개 함수)

- _apply_hq_targets (main.py:73)
- _cl_branch_on_set (main.py:37008)
- _cl_setting_on (main.py:36987)
- _cl_setting_set (main.py:36994)
- _compute_purchase_order_candidates (main.py:24565)
- _cron_failure_notifications_enabled (main.py:41959)
- _cron_job_enabled (main.py:42099)
- _cron_source_custom (main.py:42127)
- _freshness_should_alert (main.py:38384)
- _ns_teams_enabled (main.py:20697)
- _pagedesc_fetch (main.py:4197)
- _process_product_master_csv_text (main.py:38662)
- _process_vendor_master_csv_text (main.py:38908)
- _sales_rolling_set_status (main.py:30381)
- _sc_branch_on_set (main.py:10865)
- _sc_setting_on (main.py:10776)
- _sc_setting_text (main.py:10793)
- _scan_probe_enabled (main.py:13627)
- _select_stocktake_items (main.py:29106)
- _stocktake_send_announce (main.py:29055)
- api_page_desc (main.py:10191)
- closing_notify_toggle_branch_all (main.py:37274)
- column_defaults_save (main.py:4102)
- cron_check_new_purchase (main.py:19847)
- cron_check_qr_raw_mismatch (main.py:19785)
- cron_closing_reminder (main.py:37426)
- cron_fallback_status (main.py:38465)
- cron_send_eod_alert (main.py:20267)
- cron_send_unsubmitted_reminder (main.py:19633)
- cron_stock_closing_reminder (main.py:11438)
- master_cron_manage_page (main.py:42203)
- master_cron_manage_source_url (main.py:42712)
- master_cron_manage_toggle (main.py:42677)
- master_notification_settings_page (main.py:20626)
- master_teams_webhook_page (main.py:20812)
- master_test_eod_alert (main.py:20075)
- master_toggle_eod_alert (main.py:20152)
- master_toggle_eod_alert_test (main.py:20180)
- master_toggle_purchase_new_teams (main.py:20599)
- master_toggle_qr_raw_mismatch_teams (main.py:20572)

## tbody (1개 함수)

- _stmt_detail_html (main.py:43420)

## td (2개 함수)

- _closing_cash_html (main.py:32539)
- notice_list_page (main.py:1032)

## teams_custom_channel (5개 함수)

- cron_send_scheduled_messages (main.py:19587)
- master_custom_channel_add (main.py:19458)
- master_custom_channel_broadcast (main.py:19494)
- master_custom_channel_delete (main.py:19478)
- master_custom_channel_page (main.py:19214)

## teams_draft_message (4개 함수)

- master_draft_delete (main.py:21774)
- master_draft_list (main.py:21732)
- master_draft_save (main.py:21746)
- master_teams_webhook_page (main.py:20812)

## teams_scheduled_message (11개 함수)

- cron_send_scheduled_messages (main.py:19587)
- master_branch_schedule_add (main.py:21644)
- master_branch_schedule_delete (main.py:21719)
- master_branch_schedule_edit (main.py:21694)
- master_branch_schedule_list (main.py:21669)
- master_branch_schedule_toggle (main.py:21682)
- master_custom_channel_page (main.py:19214)
- master_schedule_add (main.py:19524)
- master_schedule_delete (main.py:19573)
- master_schedule_toggle (main.py:19558)
- master_teams_webhook_page (main.py:20812)

## teams_send_log (3개 함수)

- master_webhook_send_log_page (main.py:18583)
- send_teams_notification (main.py:5871)
- send_teams_notification_to_url (main.py:5826)

## teams_webhook (3개 함수)

- master_teams_webhook_page (main.py:20812)
- master_teams_webhook_save (main.py:21464)
- send_teams_notification (main.py:5871)

## trusted_devices (11개 함수)

- _my_security_page (main.py:5706)
- _retire_same_named_active_devices (main.py:5467)
- active_device_count (auth/device.py:239)
- create_trusted_device (auth/device.py:186)
- device_counts_by_login (auth/device.py:249)
- get_device_by_token (auth/device.py:210)
- get_session (auth/login.py:359)
- list_devices (auth/device.py:270)
- my_security_revoke (main.py:5792)
- revoke_device (auth/device.py:279)
- touch_device (auth/device.py:227)

## urllib (23개 함수)

- _build_scan_url (main.py:12241)
- _closing_back_url (main.py:31965)
- _closing_branch_compare_html (main.py:33169)
- _origin_host (main.py:288)
- _sc_adjust_cell (main.py:6268)
- api_popose_po_export (main.py:10619)
- closing_cash_book_xlsx (main.py:34826)
- closing_changes_page (main.py:33724)
- closing_guide_file (main.py:35818)
- closing_image_delete (main.py:36240)
- closing_page (main.py:33238)
- master_daily_stocktake_export (main.py:10483)
- master_qr_generate_bulk (main.py:40660)
- master_survey_responses_export (main.py:18415)
- master_vendor_eval_export (main.py:15191)
- purchase_order_preview_export (main.py:40057)
- purchase_order_verify_export (main.py:40630)
- purchase_tracking_status_export (main.py:28021)
- safety_stock_compare_export (main.py:41348)
- safety_stock_compare_page (main.py:41005)
- safety_stock_tracking_export (main.py:25424)
- statement_check_export (main.py:44485)
- stock_closing_status_page (main.py:11502)

## vendor_evaluation_answer (8개 함수)

- eval_criteria_delete (main.py:21995)
- eval_criteria_option_delete (main.py:22058)
- master_vendor_eval_export (main.py:15191)
- master_vendor_eval_page (main.py:14941)
- vendor_eval_edit_page (main.py:14634)
- vendor_eval_edit_submit (main.py:14780)
- vendor_eval_history (main.py:14559)
- vendor_eval_submit (main.py:14488)

## vendor_evaluation_v2 (14개 함수)

- _vendor_eval_completed_target_count (main.py:417)
- master_vendor_eval_delete (main.py:15148)
- master_vendor_eval_delete_all (main.py:15166)
- master_vendor_eval_export (main.py:15191)
- master_vendor_eval_page (main.py:14941)
- master_vendor_eval_request_resubmit (main.py:15131)
- master_vendor_eval_summary (main.py:15255)
- vendor_eval_edit_page (main.py:14634)
- vendor_eval_edit_submit (main.py:14780)
- vendor_eval_history (main.py:14559)
- vendor_eval_page (main.py:14252)
- vendor_eval_reeval_next (main.py:14844)
- vendor_eval_reeval_start (main.py:14615)
- vendor_eval_submit (main.py:14488)

## vendor_master (8개 함수)

- _demo_purchase_rows (main.py:537)
- _process_vendor_master_csv_text (main.py:38908)
- _vendor_eval_target_vendor_count (main.py:410)
- init_db (main.py:2465)
- master_page (main.py:22715)
- vendor_master_add (main.py:15466)
- vendor_master_delete (main.py:15490)
- vendor_master_page (main.py:15370)
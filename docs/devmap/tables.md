# 테이블별 사용 함수


## accounts (18개 함수)

- _create_device_auto_session (main.py:5050)
- _device_branch_choices (main.py:4941)
- _security_page_html (main.py:21284)
- add_branch (auth/login.py:150)
- authenticate (auth/login.py:262)
- delete_branch (auth/login.py:221)
- get_branches (auth/login.py:128)
- get_session (auth/login.py:343)
- init_auth_db (auth/login.py:53)
- master_notice_list (main.py:1137)
- master_security_issue_code (main.py:21436)
- master_stocktake_detail_page (main.py:27813)
- master_stocktake_page (main.py:27704)
- master_stocktake_result_page (main.py:28077)
- master_stocktake_result_resubmit (main.py:28262)
- master_stocktake_save (main.py:28029)
- master_view_as (main.py:21459)
- update_branch_account (auth/login.py:177)

## adjustment_log (5개 함수)

- _apply_hq_targets (main.py:74)
- adjust_delete_all_logs (main.py:12876)
- adjust_delete_logs (main.py:12849)
- adjust_get (main.py:12561)
- adjust_post (main.py:12812)

## auto_login_tokens (2개 함수)

- create_auto_login_token (auth/login.py:406)
- get_auto_login_info (auth/login.py:418)

## calendar (3개 함수)

- _cash_book_collect (main.py:32817)
- closing_cash_book_page (main.py:32998)
- closing_cash_book_xlsx (main.py:33120)

## cand (1개 함수)

- _po_get_unregistered_products (main.py:25603)

## cash_daily_movements (2개 함수)

- _closing_cash_carry (main.py:30809)
- _payment_upsert_cash_movement (main.py:30088)

## class (10개 함수)

- _closing_cash_html (main.py:30928)
- _po_verify_render_section (main.py:38381)
- closing_cash_book_page (main.py:32998)
- master_notice_detail (main.py:1360)
- master_notice_list (main.py:1137)
- notice_list_page (main.py:959)
- purchase_order_product_settings_page (main.py:24483)
- safety_stock_compare_page (main.py:38986)
- safety_stock_page (main.py:39433)
- safety_stock_tracking_page (main.py:24028)

## closing_cash (5개 함수)

- _cash_book_collect (main.py:32817)
- _closing_cash_carry (main.py:30809)
- _closing_cash_load (main.py:30788)
- closing_cash_save (main.py:32686)
- closing_page (main.py:31559)

## closing_cash_lines (5개 함수)

- _cash_book_collect (main.py:32817)
- _closing_cash_carry (main.py:30809)
- _closing_cash_load (main.py:30788)
- closing_cash_save (main.py:32686)
- closing_page (main.py:31559)

## closing_change_records (1개 함수)

- _capture_closing_change_record (main.py:31995)

## closing_guide_files (4개 함수)

- _closing_guide_bar (main.py:31180)
- closing_guide_file (main.py:33893)
- closing_guide_upload (main.py:33757)
- closing_guide_view (main.py:33811)

## closing_issues (1개 함수)

- closing_save (main.py:33219)

## closing_memos (2개 함수)

- _closing_get_memos (main.py:30754)
- _closing_save_memo (main.py:30761)

## closing_row_orders (2개 함수)

- _closing_row_order (main.py:30478)
- closing_row_order_save (main.py:32531)

## closing_saves (8개 함수)

- _cl_notify_targets (main.py:35100)
- _closing_get_save (main.py:30745)
- _closing_verify_current (main.py:34565)
- _security_page_html (main.py:21284)
- closing_changes_page (main.py:32018)
- closing_page (main.py:31559)
- closing_save (main.py:33219)
- cron_closing_changes_capture (main.py:35454)

## collections (2개 함수)

- _capture_safety_stock_snapshot (main.py:23764)
- _closing_verify_day_diff (main.py:34599)

## cron_failure_log (3개 함수)

- _cron_last_failure (main.py:40162)
- cron_failure_log_page (main.py:39990)
- report_cron_failure (main.py:39952)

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

- _closing_branch_compare_html (main.py:31490)
- _closing_receipt_form_html (main.py:32301)
- _closing_verify_compare_html (main.py:31411)
- closing_changes_page (main.py:32018)
- closing_page (main.py:31559)
- closing_payments_page (main.py:34362)
- closing_verify_page (main.py:34674)
- closing_verify_preview (main.py:34729)
- daily_stocktake_page (main.py:7122)
- daily_stocktake_test (main.py:8638)
- master_daily_stocktake_page (main.py:9510)
- purchase_order_preview_page (main.py:24219)
- purchase_order_settings_guide (main.py:25266)
- stock_closing_page (main.py:5848)
- stock_closing_status_page (main.py:10710)
- stock_closing_verify (main.py:6359)
- stock_closing_verify_sample (main.py:6580)

## datetime (88개 함수)

- _auto_safety_daily_stats (main.py:23290)
- _backfill_safety_stock_snapshots (main.py:23903)
- _capture_closing_change_record (main.py:31995)
- _capture_stock_reflect_record (main.py:35415)
- _capture_stock_snapshot_on_input (main.py:29793)
- _cash_book_collect (main.py:32817)
- _cleanup_orphan_inventory (main.py:27047)
- _cleanup_sales_retention (main.py:28756)
- _closing_cash_carry (main.py:30809)
- _closing_cash_html (main.py:30928)
- _compute_purchase_tracking_snapshot (main.py:35741)
- _compute_safety_recommendations (main.py:38729)
- _db_admin_collect_overview (main.py:22003)
- _demo_purchase_rows (main.py:477)
- _dst_validate_common (main.py:8985)
- _eod_alert_candidates (main.py:18768)
- _fallback_sweep_stale (main.py:27262)
- _fetch_and_process_purchase_records_csv (main.py:35943)
- _hours_ago (main.py:40173)
- _hq_today (main.py:69)
- _kst_now (main.py:37921)
- _kst_today (main.py:13079)
- _now (auth/device.py:25)
- _payment_backfill_snapshots (main.py:30301)
- _payment_cleanup_old_records (main.py:29422)
- _payment_freshness (main.py:29305)
- _payment_parse_kst_ts (main.py:29605)
- _payment_parse_s3_lm (main.py:29616)
- _payment_refresh_start_snapshot (main.py:30142)
- _safety_compare_load (main.py:38835)
- _safety_stock_dormant_sweep (main.py:23232)
- _sales_rolling_dates (main.py:28786)
- _sc_day_flows (main.py:5658)
- _sc_match_flows (main.py:5725)
- _security_page_html (main.py:21284)
- _select_stocktake_items (main.py:27562)
- _stock_closing_editable_dates (main.py:5512)
- _stock_closing_live_items (main.py:5519)
- _sync_payment_latest (main.py:29626)
- _sync_payment_records (main.py:29448)

## device_auth_pending (4개 함수)

- consume_pending_login (auth/device.py:320)
- create_pending_login (auth/device.py:292)
- get_pending_login (auth/device.py:308)
- increment_pending_attempt (auth/device.py:327)

## device_registration_codes (2개 함수)

- create_registration_code (auth/device.py:133)
- verify_registration_code (auth/device.py:152)

## email (3개 함수)

- _payment_freshness (main.py:29305)
- _payment_parse_s3_lm (main.py:29616)
- send_email (main.py:39896)

## eod_alert_exclusion (4개 함수)

- _eod_alert_candidates (main.py:18768)
- purchase_order_eod_exception_list (main.py:26401)
- purchase_order_eod_exception_save (main.py:26415)
- purchase_order_product_settings_page (main.py:24483)

## eod_alert_log (2개 함수)

- _eod_alert_candidates (main.py:18768)
- cron_send_eod_alert (main.py:19090)

## eval_criteria (11개 함수)

- eval_criteria_add (main.py:20773)
- eval_criteria_delete (main.py:20818)
- eval_criteria_option_add (main.py:20855)
- eval_criteria_page (main.py:20613)
- eval_criteria_toggle (main.py:20841)
- eval_criteria_update_info (main.py:20797)
- master_vendor_eval_export (main.py:14025)
- master_vendor_eval_page (main.py:13775)
- vendor_eval_edit_page (main.py:13468)
- vendor_eval_history (main.py:13393)
- vendor_eval_page (main.py:13086)

## eval_criteria_option (8개 함수)

- eval_criteria_option_add (main.py:20855)
- eval_criteria_option_delete (main.py:20881)
- eval_criteria_option_edit (main.py:20907)
- eval_criteria_page (main.py:20613)
- vendor_eval_edit_page (main.py:13468)
- vendor_eval_edit_submit (main.py:13614)
- vendor_eval_page (main.py:13086)
- vendor_eval_submit (main.py:13322)

## fallback_payloads (8개 함수)

- _fallback_discard (main.py:27247)
- _fallback_peek (main.py:27230)
- _fallback_put (main.py:27196)
- _fallback_sweep_stale (main.py:27262)
- _fallback_take (main.py:27211)
- _payment_live_local_health (main.py:29370)
- cron_fallback_status (main.py:36467)
- master_cron_manage_page (main.py:40182)

## fastapi (39개 함수)

- _dst_draft_scope (main.py:9222)
- _dst_parse_counts (main.py:8804)
- _dst_parse_locs (main.py:8832)
- _dst_validate_common (main.py:8985)
- _generate_app_icon (main.py:21051)
- api_daily_stocktake_draft_get (main.py:9242)
- api_daily_stocktake_draft_post (main.py:9282)
- api_daily_stocktake_status (main.py:9190)
- api_page_desc (main.py:9402)
- api_presence_heartbeat (main.py:9438)
- api_presence_list (main.py:9483)
- closing_guide_file (main.py:33893)
- closing_guide_official (main.py:33879)
- closing_image (main.py:33724)
- closing_notify_toggle (main.py:35302)
- closing_notify_toggle_branch (main.py:35327)
- closing_notify_toggle_branch_all (main.py:35349)
- closing_reminder_test (main.py:35384)
- daily_stocktake_close (main.py:9064)
- daily_stocktake_delete (main.py:9362)
- daily_stocktake_reopen (main.py:9141)
- daily_stocktake_save (main.py:9015)
- inquiry_photo (main.py:34224)
- pwa_manifest (main.py:20978)
- pwa_service_worker (main.py:20995)
- qr_download (main.py:11490)
- scan_probe (main.py:12476)
- stock_closing_notify_desc (main.py:10185)
- stock_closing_notify_toggle (main.py:10149)
- stock_closing_notify_toggle_branch (main.py:10216)
- stock_closing_notify_toggle_branch_all (main.py:10278)
- stock_closing_reminder_test (main.py:10608)
- stock_closing_request (main.py:10315)
- stock_closing_request_test (main.py:10570)
- stock_closing_save (main.py:6810)
- ui_fonts (main.py:21216)
- ui_mock_preview (main.py:21081)
- ui_preview (main.py:21118)
- ui_v2_css (main.py:21109)

## hq_bonus_log (2개 함수)

- _apply_hq_targets (main.py:74)
- init_db (main.py:2392)

## html (54개 함수)

- _cash_book_rows_html (main.py:32953)
- _cl_notify_panel (main.py:35234)
- _closing_box (main.py:31543)
- _closing_branch_compare_html (main.py:31490)
- _closing_cash_html (main.py:30928)
- _closing_compare_table_html (main.py:31295)
- _closing_guide_bar (main.py:31180)
- _closing_receipt_form_html (main.py:32301)
- _closing_stat_chip (main.py:30374)
- _closing_status_card (main.py:30364)
- _closing_verify_compare_html (main.py:31411)
- _closing_verify_example_html (main.py:34652)
- _device_profile_form_fields (main.py:5009)
- _device_verify_html (main.py:5212)
- _my_security_page (main.py:5274)
- _po_verify_export_form_html (main.py:38453)
- _po_verify_page_html (main.py:38415)
- _po_verify_render_section (main.py:38381)
- _purchase_record_status_badge (main.py:641)
- _security_page_html (main.py:21284)
- adjust_get (main.py:12561)
- closing_cash_book_page (main.py:32998)
- closing_changes_page (main.py:32018)
- closing_guide_view (main.py:33811)
- closing_page (main.py:31559)
- closing_payments_page (main.py:34362)
- closing_receipt_view (main.py:34259)
- closing_verify_page (main.py:34674)
- closing_verify_preview (main.py:34729)
- dashboard (main.py:10836)
- inquiry_page (main.py:33936)
- inventory_page (main.py:11135)
- master_cron_manage_page (main.py:40182)
- master_data_page (main.py:22585)
- master_inquiries_page (main.py:34113)
- master_login_history_page (main.py:17525)
- master_stocktake_result_page (main.py:28077)
- master_survey_responses_page (main.py:16723)
- master_vendor_eval_page (main.py:13775)
- master_webhook_send_log_page (main.py:17417)

## id (3개 함수)

- _stmt_detail_html (main.py:41364)
- master_db_admin_page (main.py:22347)
- purchase_tracking_status_page (main.py:26441)

## if (8개 함수)

- _capture_stock_reflect_record (main.py:35415)
- _ensure_closing_change_records (main.py:31986)
- authenticate (auth/login.py:262)
- cron_cleanup_old_data (main.py:760)
- ensure_rollup_tables (rollup_actuals.py:18)
- init_auth_db (auth/login.py:53)
- init_db (main.py:2392)
- init_device_auth_db (auth/device.py:54)

## in (3개 함수)

- _db_admin_build_metric_jobs (main.py:21925)
- _db_admin_collect_overview (main.py:22003)
- cron_cleanup_old_data (main.py:760)

## information_schema (1개 함수)

- _db_admin_collect_overview (main.py:22003)

## input (2개 함수)

- _closing_cash_html (main.py:30928)
- purchase_order_product_settings_page (main.py:24483)

## inquiries (5개 함수)

- inquiry_page (main.py:33936)
- inquiry_photo (main.py:34224)
- inquiry_submit (main.py:34019)
- master_inquiries_page (main.py:34113)
- master_inquiries_read (main.py:34198)

## inquiry_photos (3개 함수)

- inquiry_photo (main.py:34224)
- inquiry_submit (main.py:34019)
- master_inquiries_page (main.py:34113)

## inventory (21개 함수)

- _capture_stock_snapshot_on_input (main.py:29793)
- _cleanup_orphan_inventory (main.py:27047)
- _daily_stocktake_items (main.py:7041)
- _fetch_and_process_s3_csv (main.py:27277)
- _process_raw_upload (main.py:37210)
- _process_raw_upload_master (main.py:37033)
- _safety_stock_dormant_sweep (main.py:23232)
- _stock_closing_live_items (main.py:5519)
- _take_stock_snapshot (main.py:29837)
- adjust_quantity (main.py:11835)
- api_qty (main.py:12891)
- cron_check_qr_raw_mismatch (main.py:18608)
- dashboard (main.py:10836)
- inventory_delete_selected (main.py:11301)
- inventory_page (main.py:11135)
- master_data_add (main.py:22756)
- master_data_upload (main.py:22804)
- master_stocktake_detail_page (main.py:27813)
- master_test_qr_raw_mismatch (main.py:19274)
- qr_init_upload (main.py:37722)
- qr_init_upload_ajax (main.py:37656)

## inventory_orphan_cleanup_log (2개 함수)

- _cleanup_orphan_inventory (main.py:27047)
- _log_row (main.py:27131)

## io (5개 함수)

- master_stocktake_result_export (main.py:28321)
- master_survey_target_list_upload (main.py:17039)
- purchase_order_product_master_upload (main.py:26236)
- safety_stock_compare_export (main.py:39329)
- safety_stock_upload (main.py:39794)

## items (22개 함수)

- _demo_purchase_rows (main.py:477)
- _do_scan_and_log (main.py:12236)
- _fetch_and_process_s3_csv (main.py:27277)
- _process_raw_upload (main.py:37210)
- _process_raw_upload_master (main.py:37033)
- _scan_get_core (main.py:12002)
- adjust_get (main.py:12561)
- adjust_post (main.py:12812)
- adjust_quantity (main.py:11835)
- generate_qr_image (main.py:11536)
- is_item_consumable (main.py:182)
- master_data_add (main.py:22756)
- master_data_delete_all (main.py:22889)
- master_data_delete_selected (main.py:22868)
- master_data_page (main.py:22585)
- master_data_upload (main.py:22804)
- master_page (main.py:21502)
- master_qr_generate_bulk (main.py:38641)
- qr_download (main.py:11490)
- qr_page (main.py:11559)
- scan_dup (main.py:12094)
- scan_post (main.py:12515)

## l (1개 함수)

- _sync_item_names_by_code (main.py:26996)

## login_history (2개 함수)

- create_session (auth/login.py:326)
- master_login_history_page (main.py:17525)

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

- _build_po_verify_excel (main.py:38471)
- _build_purchase_order_excel (main.py:37951)
- _parse_sales_xlsx (main.py:28941)
- master_daily_stocktake_export (main.py:9691)
- master_stocktake_result_export (main.py:28321)
- master_survey_responses_export (main.py:17249)
- master_vendor_eval_export (main.py:14025)
- purchase_tracking_status_export (main.py:26774)
- safety_stock_compare_export (main.py:39329)
- statement_check_export (main.py:42415)

## order_cycle_vendor_rule (4개 함수)

- _compute_purchase_order_candidates (main.py:23333)
- purchase_order_product_settings_page (main.py:24483)
- purchase_order_vendor_rule_delete (main.py:26220)
- purchase_order_vendor_rule_save (main.py:26171)

## order_policy (1개 함수)

- _parse_order_cycle (main.py:25764)

## page_presence (2개 함수)

- api_presence_heartbeat (main.py:9438)
- api_presence_list (main.py:9483)

## payment_day_snapshots (9개 함수)

- _closing_load_all (main.py:30407)
- _payment_available_branch_names (main.py:30294)
- _payment_available_dates (main.py:30287)
- _payment_insert_snapshot (main.py:30102)
- _payment_refresh_start_snapshot (main.py:30142)
- _payment_rows_for_date (main.py:30248)
- _payment_snapshot_row (main.py:30119)
- _security_page_html (main.py:21284)
- cron_backfill_payment_snapshots (main.py:845)

## payment_records (23개 함수)

- _cash_book_collect (main.py:32817)
- _cl_notify_panel (main.py:35234)
- _cl_notify_targets (main.py:35100)
- _closing_cash_carry (main.py:30809)
- _closing_guess_guardians (main.py:30692)
- _closing_load_all (main.py:30407)
- _closing_mslot_groups (main.py:31389)
- _closing_payment_fingerprint (main.py:30515)
- _closing_resolve_branch (main.py:30387)
- _closing_verify_current (main.py:34565)
- _payment_available_branch_names (main.py:30294)
- _payment_available_dates (main.py:30287)
- _payment_backfill_snapshots (main.py:30301)
- _payment_capture_start_snapshot (main.py:30194)
- _payment_cleanup_old_records (main.py:29422)
- _payment_create_final_snapshots (main.py:30209)
- _payment_live_rows (main.py:30060)
- _payment_rows_for_date (main.py:30248)
- _save_payment_rows (main.py:29220)
- closing_changes_page (main.py:32018)
- closing_page (main.py:31559)
- cron_backfill_payment_snapshots (main.py:845)
- master_cron_manage_page (main.py:40182)

## payment_slot_state (1개 함수)

- _save_payment_rows (main.py:29220)

## payment_sync_log (9개 함수)

- _payment_cleanup_old_records (main.py:29422)
- _payment_live_local_health (main.py:29370)
- _payment_log_insert (main.py:29350)
- _payment_prev_success (main.py:29286)
- closing_page (main.py:31559)
- closing_verify_page (main.py:34674)
- cron_check_external_data_freshness (main.py:36416)
- cron_fallback_status (main.py:36467)
- master_cron_manage_page (main.py:40182)

## permission_template (2개 함수)

- get_permission_templates (auth/login.py:459)
- save_permission_template (auth/login.py:480)

## permission_template_item (2개 함수)

- get_template_items (auth/login.py:469)
- save_permission_template (auth/login.py:480)

## pg_stat_user_tables (1개 함수)

- _db_admin_collect_overview (main.py:22003)

## pil (3개 함수)

- _compress_image_for_teams_upload (main.py:20322)
- _generate_app_icon (main.py:21051)
- generate_qr_bytes (main.py:11391)

## product_lead_time (1개 함수)

- _process_lead_time_upload (main.py:35848)

## product_master (31개 함수)

- _cleanup_orphan_inventory (main.py:27047)
- _compute_purchase_order_candidates (main.py:23333)
- _compute_purchase_tracking_snapshot (main.py:35741)
- _compute_safety_recommendations (main.py:38729)
- _daily_stocktake_pm_map (main.py:6988)
- _demo_purchase_rows (main.py:477)
- _eod_alert_candidates (main.py:18768)
- _fetch_and_process_purchase_records_csv (main.py:35943)
- _item_cost_map (rollup_actuals.py:109)
- _po_get_unregistered_products (main.py:25603)
- _po_load_product_info (main.py:37932)
- _po_resolve_item_code (main.py:26336)
- _po_verify_build_context (main.py:38264)
- _process_product_master_csv_text (main.py:36653)
- _process_purchase_records_upload (main.py:35644)
- _set_manual_safety_override (main.py:25780)
- _set_min_safety_qty (main.py:25737)
- _set_order_cycle (main.py:25803)
- _stmt_products (main.py:41090)
- init_db (main.py:2392)
- is_item_consumable (main.py:182)
- purchase_order_product_master_bulk_apply (main.py:26062)
- purchase_order_product_master_bulk_save (main.py:25966)
- purchase_order_product_master_hide (main.py:26124)
- purchase_order_product_master_register_new (main.py:25670)
- purchase_order_product_master_save (main.py:25864)
- purchase_order_product_master_unhide_item (main.py:26147)
- purchase_order_product_master_upload (main.py:26236)
- purchase_order_product_settings_page (main.py:24483)
- purchase_order_settings_guide (main.py:25266)
- purchase_tracking_page (main.py:22901)

## psycopg2 (1개 함수)

- _capture_safety_stock_snapshot (main.py:23764)

## pull_requests (4개 함수)

- _create_pull_request (main.py:36196)
- cron_pull_request_complete (main.py:36280)
- cron_pull_request_pending (main.py:36249)
- master_pull_request_status (main.py:40567)

## purchase_approvals (2개 함수)

- cron_upload_purchase_approvals (main.py:36307)
- master_purchase_approvals_data (main.py:40592)

## purchase_order_monthly_exception (5개 함수)

- _compute_purchase_order_candidates (main.py:23333)
- purchase_order_monthly_exception_list (main.py:26347)
- purchase_order_monthly_exception_save (main.py:26367)
- purchase_order_product_settings_page (main.py:24483)
- purchase_order_settings_guide (main.py:25266)

## purchase_records (19개 함수)

- _compute_purchase_order_candidates (main.py:23333)
- _compute_purchase_tracking_snapshot (main.py:35741)
- _daily_stocktake_pm_map (main.py:6988)
- _eod_alert_candidates (main.py:18768)
- _fetch_and_process_purchase_records_csv (main.py:35943)
- _po_get_unregistered_products (main.py:25603)
- _process_purchase_records_upload (main.py:35644)
- _safety_stock_dormant_sweep (main.py:23232)
- _stmt_fetch_orders (main.py:41179)
- cron_check_external_data_freshness (main.py:36416)
- cron_fallback_status (main.py:36467)
- fetch_new_purchase_records_since (main.py:616)
- fetch_purchase_records (main.py:561)
- init_db (main.py:2392)
- master_cron_manage_page (main.py:40182)
- purchase_tracking_page (main.py:22901)
- purchase_tracking_status_export (main.py:26774)
- purchase_tracking_status_page (main.py:26441)
- recompute_month (rollup_actuals.py:134)

## purchase_tracking_snapshot (4개 함수)

- _compute_purchase_tracking_snapshot (main.py:35741)
- purchase_tracking_history_page (main.py:26887)
- purchase_tracking_status_export (main.py:26774)
- purchase_tracking_status_page (main.py:26441)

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

- _stmt_parse_pdf (main.py:41012)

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

- qr_init_upload (main.py:37722)
- qr_init_upload_ajax (main.py:37656)

## raw_inventory (25개 함수)

- _capture_stock_snapshot_on_input (main.py:29793)
- _cleanup_orphan_inventory (main.py:27047)
- _eod_alert_candidates (main.py:18768)
- _fetch_and_process_s3_csv (main.py:27277)
- _po_get_unregistered_products (main.py:25603)
- _process_raw_upload (main.py:37210)
- _process_raw_upload_master (main.py:37033)
- _raw_inventory_map_asof (main.py:23861)
- _select_stocktake_items (main.py:27562)
- _sync_item_names_by_code (main.py:26996)
- _take_stock_snapshot (main.py:29837)
- cron_check_external_data_freshness (main.py:36416)
- cron_fallback_status (main.py:36467)
- dashboard (main.py:10836)
- fetch_raw_inventory (main.py:5493)
- master_cron_manage_page (main.py:40182)
- master_data_add (main.py:22756)
- master_data_upload (main.py:22804)
- master_page (main.py:21502)
- master_stocktake_detail_page (main.py:27813)
- purchase_tracking_status_export (main.py:26774)
- purchase_tracking_status_page (main.py:26441)
- raw_branch_page (main.py:37408)
- raw_upload_clear (main.py:37384)
- raw_upload_page (main.py:24356)

## raw_inventory_history (3개 함수)

- _fetch_and_process_s3_csv (main.py:27277)
- _raw_inventory_map_asof (main.py:23861)
- stock_closing_verify (main.py:6359)

## receipt_entries (4개 함수)

- _closing_load_all (main.py:30407)
- _closing_save_receipt_groups (main.py:31232)
- closing_receipt_page (main.py:32344)
- closing_receipt_save (main.py:32392)

## receipt_entry_lines (4개 함수)

- _closing_load_all (main.py:30407)
- _closing_save_receipt_groups (main.py:31232)
- closing_receipt_page (main.py:32344)
- closing_receipt_save (main.py:32392)

## receipt_images (5개 함수)

- closing_image (main.py:33724)
- closing_image_delete (main.py:34315)
- closing_page (main.py:31559)
- closing_receipt_view (main.py:34259)
- closing_upload (main.py:33659)

## rollup_actuals (3개 함수)

- _save_sales_rows (main.py:28613)
- cron_rollup_monthly_actuals (main.py:35597)
- cron_sync_sales_latest (main.py:35572)

## rollup_dirty_month (2개 함수)

- mark_rollup_dirty (rollup_actuals.py:79)
- rollup_months (rollup_actuals.py:215)

## safety_stock (12개 함수)

- _compute_purchase_order_candidates (main.py:23333)
- _compute_safety_recommendations (main.py:38729)
- _eod_alert_candidates (main.py:18768)
- _po_get_unregistered_products (main.py:25603)
- _po_verify_build_context (main.py:38264)
- _safety_stock_dormant_sweep (main.py:23232)
- safety_stock_compare_apply (main.py:39182)
- safety_stock_delete (main.py:39857)
- safety_stock_delete_all (main.py:39878)
- safety_stock_page (main.py:39433)
- safety_stock_save (main.py:39757)
- safety_stock_upload (main.py:39794)

## safety_stock_change_log (1개 함수)

- safety_stock_compare_apply (main.py:39182)

## safety_stock_daily_snapshot (5개 함수)

- _capture_safety_stock_snapshot (main.py:23764)
- _safety_tracking_fetch (main.py:23934)
- _safety_tracking_summary (main.py:24009)
- init_db (main.py:2392)
- safety_stock_tracking_page (main.py:24028)

## safety_stock_dormant (1개 함수)

- _safety_stock_dormant_sweep (main.py:23232)

## sales_excluded_summary (4개 함수)

- _cleanup_sales_retention (main.py:28756)
- _known_excluded_names (main.py:28580)
- _save_sales_excluded (main.py:28590)
- _sync_sales_records (main.py:28684)

## sales_item_alias (2개 함수)

- _sales_alias_map (main.py:28524)
- init_db (main.py:2392)

## sales_records (13개 함수)

- _auto_safety_daily_stats (main.py:23290)
- _cleanup_sales_retention (main.py:28756)
- _compute_safety_recommendations (main.py:38729)
- _eod_alert_candidates (main.py:18768)
- _safety_compare_load (main.py:38835)
- _safety_stock_dormant_sweep (main.py:23232)
- _save_sales_rows (main.py:28613)
- _sc_day_flows (main.py:5658)
- _sync_sales_records (main.py:28684)
- cron_check_external_data_freshness (main.py:36416)
- cron_fallback_status (main.py:36467)
- master_cron_manage_page (main.py:40182)
- recompute_month (rollup_actuals.py:134)

## scan_log (12개 함수)

- _do_scan_and_log (main.py:12236)
- _sc_day_flows (main.py:5658)
- _scan_get_core (main.py:12002)
- _stock_closing_live_items (main.py:5519)
- _today_scan_out_map (main.py:52)
- dashboard (main.py:10836)
- master_sc_estimate_test (main.py:6646)
- scan_done (main.py:12267)
- scan_log_delete (main.py:20928)
- scan_log_delete_all (main.py:20956)
- scan_log_page (main.py:12913)
- scan_post (main.py:12515)

## scan_pending_confirm (3개 함수)

- _scan_get_core (main.py:12002)
- scan_confirm (main.py:12201)
- scan_dup (main.py:12094)

## scan_probe_log (1개 함수)

- scan_probe (main.py:12476)

## scan_view_log (2개 함수)

- _scan_log_view (main.py:11917)
- scan_done (main.py:12267)

## sessions (9개 함수)

- _view_as_readonly_guard (main.py:228)
- create_session (auth/login.py:326)
- delete_session (auth/login.py:399)
- get_session (auth/login.py:343)
- init_auth_db (auth/login.py:53)
- master_view_as (main.py:21459)
- master_view_as_exit (main.py:21484)
- my_security_enroll (main.py:5325)
- revoke_device (auth/device.py:279)

## set (33개 함수)

- _apply_hq_targets (main.py:74)
- _capture_safety_stock_snapshot (main.py:23764)
- _compute_purchase_tracking_snapshot (main.py:35741)
- _dst_write_counts (main.py:8884)
- _fetch_and_process_purchase_records_csv (main.py:35943)
- _fetch_and_process_s3_csv (main.py:27277)
- _freshness_should_alert (main.py:36398)
- _payment_upsert_cash_movement (main.py:30088)
- _process_lead_time_upload (main.py:35848)
- _process_product_master_csv_text (main.py:36653)
- _process_purchase_records_upload (main.py:35644)
- _process_raw_upload (main.py:37210)
- _process_raw_upload_master (main.py:37033)
- _process_vendor_master_csv_text (main.py:36899)
- _sales_rolling_set_status (main.py:28797)
- api_daily_stocktake_draft_post (main.py:9282)
- api_presence_heartbeat (main.py:9438)
- closing_cash_save (main.py:32686)
- cron_upload_purchase_approvals (main.py:36307)
- mark_rollup_dirty (rollup_actuals.py:79)
- master_data_add (main.py:22756)
- master_data_upload (main.py:22804)
- master_survey_target_list_upload (main.py:17039)
- notice_popup_dismiss (main.py:1108)
- purchase_order_product_master_save (main.py:25864)
- purchase_order_product_master_upload (main.py:26236)
- qr_init_upload (main.py:37722)
- qr_init_upload_ajax (main.py:37656)
- safety_stock_compare_apply (main.py:39182)
- safety_stock_save (main.py:39757)
- safety_stock_upload (main.py:39794)
- statement_check_alias_save (main.py:42566)
- upsert_suffix (db.py:81)

## sqlite_master (1개 함수)

- init_db (main.py:2392)

## starlette (1개 함수)

- _ui_v2_html_inject (main.py:283)

## statement_item_map (8개 함수)

- _stmt_alias_rows (main.py:41117)
- _stmt_import_file (main.py:42190)
- statement_check_alias_delete (main.py:42596)
- statement_check_alias_save (main.py:42566)
- statement_check_alias_update (main.py:42146)
- statement_check_aliases_page (main.py:42003)
- statement_check_export (main.py:42415)
- statement_check_save (main.py:42467)

## statement_rows (7개 함수)

- _stmt_compare (main.py:41236)
- _stmt_import_file (main.py:42190)
- statement_check_delete (main.py:42614)
- statement_check_export (main.py:42415)
- statement_check_month_page (main.py:41838)
- statement_check_page (main.py:41817)
- statement_check_save (main.py:42467)

## statement_uploads (8개 함수)

- _stmt_compare (main.py:41236)
- _stmt_detail_html (main.py:41364)
- _stmt_import_file (main.py:42190)
- statement_check_delete (main.py:42614)
- statement_check_export (main.py:42415)
- statement_check_month_page (main.py:41838)
- statement_check_page (main.py:41817)
- statement_check_save (main.py:42467)

## stock_closing_lines (6개 함수)

- _capture_stock_reflect_record (main.py:35415)
- init_db (main.py:2392)
- master_sc_estimate_test (main.py:6646)
- stock_closing_page (main.py:5848)
- stock_closing_save (main.py:6810)
- stock_closing_verify (main.py:6359)

## stock_closing_saves (11개 함수)

- _sc_mismatch_branches (main.py:10427)
- _sc_missing_branches (main.py:10387)
- _take_stock_snapshot (main.py:29837)
- cron_closing_changes_capture (main.py:35454)
- init_db (main.py:2392)
- master_sc_estimate_test (main.py:6646)
- stock_closing_page (main.py:5848)
- stock_closing_request (main.py:10315)
- stock_closing_save (main.py:6810)
- stock_closing_status_page (main.py:10710)
- stock_closing_verify (main.py:6359)

## stock_daily_snapshot (4개 함수)

- _capture_stock_snapshot_on_input (main.py:29793)
- _stock_closing_live_items (main.py:5519)
- _take_stock_snapshot (main.py:29837)
- stock_closing_save (main.py:6810)

## stock_reflect_records (1개 함수)

- _capture_stock_reflect_record (main.py:35415)

## stocktake_excluded_items (1개 함수)

- _select_stocktake_items (main.py:27562)

## stocktake_record (8개 함수)

- master_stocktake_detail_page (main.py:27813)
- master_stocktake_page (main.py:27704)
- master_stocktake_result_delete (main.py:28300)
- master_stocktake_result_export (main.py:28321)
- master_stocktake_result_page (main.py:28077)
- master_stocktake_result_resubmit (main.py:28262)
- master_stocktake_result_update (main.py:28234)
- master_stocktake_save (main.py:28029)

## stocktake_selection (4개 함수)

- _select_stocktake_items (main.py:27562)
- master_stocktake_detail_page (main.py:27813)
- master_stocktake_page (main.py:27704)
- master_stocktake_result_page (main.py:28077)

## style (15개 함수)

- _my_security_page (main.py:5274)
- _security_page_html (main.py:21284)
- _stmt_detail_html (main.py:41364)
- _stmt_list_html (main.py:41703)
- daily_stocktake_guide (main.py:8556)
- daily_stocktake_page (main.py:7122)
- master_cron_manage_page (main.py:40182)
- master_custom_channel_page (main.py:18037)
- master_qna_list (main.py:1964)
- master_stocktake_result_page (main.py:28077)
- purchase_order_new_product_guide (main.py:25156)
- purchase_order_product_settings_page (main.py:24483)
- qna_list_page (main.py:1595)
- statement_check_aliases_page (main.py:42003)
- statement_check_month_page (main.py:41838)

## survey (17개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:18529)
- master_survey_answer_key_link (main.py:15672)
- master_survey_create (main.py:15799)
- master_survey_delete (main.py:15881)
- master_survey_duplicate (main.py:15892)
- master_survey_list_page (main.py:15361)
- master_survey_qr (main.py:15695)
- master_survey_questions_page (main.py:15973)
- master_survey_responses_export (main.py:17249)
- master_survey_responses_page (main.py:16723)
- master_survey_toggle (main.py:15836)
- master_survey_update_info (main.py:15849)
- survey_answer_key_page (main.py:15723)
- survey_edit_page (main.py:15085)
- survey_list_page (main.py:14341)
- survey_submit (main.py:14901)
- survey_write_page (main.py:14454)

## survey_answer (7개 함수)

- master_survey_question_delete (main.py:16701)
- master_survey_questions_page (main.py:15973)
- master_survey_responses_export (main.py:17249)
- master_survey_responses_page (main.py:16723)
- survey_edit_page (main.py:15085)
- survey_edit_submit (main.py:15303)
- survey_submit (main.py:14901)

## survey_question (14개 함수)

- master_survey_duplicate (main.py:15892)
- master_survey_list_page (main.py:15361)
- master_survey_question_delete (main.py:16701)
- master_survey_question_reorder (main.py:16596)
- master_survey_question_save (main.py:16520)
- master_survey_question_toggle (main.py:16687)
- master_survey_questions_page (main.py:15973)
- master_survey_responses_export (main.py:17249)
- master_survey_responses_page (main.py:16723)
- survey_answer_key_page (main.py:15723)
- survey_edit_page (main.py:15085)
- survey_edit_submit (main.py:15303)
- survey_submit (main.py:14901)
- survey_write_page (main.py:14454)

## survey_question_option (9개 함수)

- master_survey_duplicate (main.py:15892)
- master_survey_question_save (main.py:16520)
- master_survey_questions_page (main.py:15973)
- master_survey_responses_export (main.py:17249)
- master_survey_responses_page (main.py:16723)
- survey_answer_key_page (main.py:15723)
- survey_edit_page (main.py:15085)
- survey_submit (main.py:14901)
- survey_write_page (main.py:14454)

## survey_response (10개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:18529)
- master_survey_list_page (main.py:15361)
- master_survey_responses_delete (main.py:17230)
- master_survey_responses_export (main.py:17249)
- master_survey_responses_page (main.py:16723)
- master_survey_responses_request_resubmit (main.py:17019)
- survey_edit_page (main.py:15085)
- survey_edit_submit (main.py:15303)
- survey_list_page (main.py:14341)
- survey_submit (main.py:14901)

## survey_score_legend (4개 함수)

- master_survey_create (main.py:15799)
- master_survey_duplicate (main.py:15892)
- survey_edit_page (main.py:15085)
- survey_write_page (main.py:14454)

## survey_section (8개 함수)

- master_survey_duplicate (main.py:15892)
- master_survey_question_reorder (main.py:16596)
- master_survey_questions_page (main.py:15973)
- master_survey_section_delete (main.py:16674)
- master_survey_section_save (main.py:16642)
- survey_answer_key_page (main.py:15723)
- survey_edit_page (main.py:15085)
- survey_write_page (main.py:14454)

## survey_target_list (5개 함수)

- cron_send_survey_unsubmitted_reminder (main.py:18529)
- master_survey_responses_export (main.py:17249)
- master_survey_responses_page (main.py:16723)
- master_survey_target_list_clear (main.py:17219)
- master_survey_target_list_upload (main.py:17039)

## system_settings (48개 함수)

- _apply_hq_targets (main.py:74)
- _cl_branch_on_set (main.py:35083)
- _cl_setting_on (main.py:35062)
- _cl_setting_set (main.py:35069)
- _compute_purchase_order_candidates (main.py:23333)
- _cron_failure_notifications_enabled (main.py:39938)
- _cron_job_enabled (main.py:40078)
- _cron_source_custom (main.py:40106)
- _freshness_should_alert (main.py:36398)
- _ns_teams_enabled (main.py:19520)
- _pagedesc_fetch (main.py:3868)
- _process_product_master_csv_text (main.py:36653)
- _process_vendor_master_csv_text (main.py:36899)
- _sales_rolling_set_status (main.py:28797)
- _sc_branch_on_set (main.py:10073)
- _sc_setting_on (main.py:9984)
- _sc_setting_text (main.py:10001)
- _scan_probe_enabled (main.py:12461)
- _select_stocktake_items (main.py:27562)
- _stocktake_send_announce (main.py:27511)
- api_page_desc (main.py:9402)
- closing_notify_toggle_branch_all (main.py:35349)
- column_defaults_save (main.py:3781)
- cron_check_new_purchase (main.py:18670)
- cron_check_qr_raw_mismatch (main.py:18608)
- cron_closing_reminder (main.py:35501)
- cron_fallback_status (main.py:36467)
- cron_send_eod_alert (main.py:19090)
- cron_send_unsubmitted_reminder (main.py:18456)
- cron_stock_closing_reminder (main.py:10646)
- master_cron_manage_page (main.py:40182)
- master_cron_manage_source_url (main.py:40656)
- master_cron_manage_toggle (main.py:40621)
- master_notification_settings_page (main.py:19449)
- master_teams_webhook_page (main.py:19635)
- master_test_eod_alert (main.py:18898)
- master_toggle_eod_alert (main.py:18975)
- master_toggle_eod_alert_test (main.py:19003)
- master_toggle_purchase_new_teams (main.py:19422)
- master_toggle_qr_raw_mismatch_teams (main.py:19395)

## tbody (1개 함수)

- _stmt_detail_html (main.py:41364)

## td (2개 함수)

- _closing_cash_html (main.py:30928)
- notice_list_page (main.py:959)

## teams_custom_channel (5개 함수)

- cron_send_scheduled_messages (main.py:18410)
- master_custom_channel_add (main.py:18281)
- master_custom_channel_broadcast (main.py:18317)
- master_custom_channel_delete (main.py:18301)
- master_custom_channel_page (main.py:18037)

## teams_draft_message (4개 함수)

- master_draft_delete (main.py:20597)
- master_draft_list (main.py:20555)
- master_draft_save (main.py:20569)
- master_teams_webhook_page (main.py:19635)

## teams_scheduled_message (11개 함수)

- cron_send_scheduled_messages (main.py:18410)
- master_branch_schedule_add (main.py:20467)
- master_branch_schedule_delete (main.py:20542)
- master_branch_schedule_edit (main.py:20517)
- master_branch_schedule_list (main.py:20492)
- master_branch_schedule_toggle (main.py:20505)
- master_custom_channel_page (main.py:18037)
- master_schedule_add (main.py:18347)
- master_schedule_delete (main.py:18396)
- master_schedule_toggle (main.py:18381)
- master_teams_webhook_page (main.py:19635)

## teams_send_log (3개 함수)

- master_webhook_send_log_page (main.py:17417)
- send_teams_notification (main.py:5421)
- send_teams_notification_to_url (main.py:5376)

## teams_webhook (3개 함수)

- master_teams_webhook_page (main.py:19635)
- master_teams_webhook_save (main.py:20287)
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

- _closing_back_url (main.py:30354)
- _closing_branch_compare_html (main.py:31490)
- _sc_adjust_cell (main.py:5818)
- api_popose_po_export (main.py:9827)
- closing_cash_book_xlsx (main.py:33120)
- closing_changes_page (main.py:32018)
- closing_guide_file (main.py:33893)
- closing_image_delete (main.py:34315)
- closing_page (main.py:31559)
- master_daily_stocktake_export (main.py:9691)
- master_qr_generate_bulk (main.py:38641)
- master_survey_responses_export (main.py:17249)
- master_vendor_eval_export (main.py:14025)
- purchase_order_preview_export (main.py:38040)
- purchase_order_verify_export (main.py:38611)
- purchase_tracking_status_export (main.py:26774)
- safety_stock_compare_export (main.py:39329)
- safety_stock_compare_page (main.py:38986)
- safety_stock_tracking_export (main.py:24178)
- statement_check_export (main.py:42415)
- stock_closing_status_page (main.py:10710)

## vendor_evaluation_answer (8개 함수)

- eval_criteria_delete (main.py:20818)
- eval_criteria_option_delete (main.py:20881)
- master_vendor_eval_export (main.py:14025)
- master_vendor_eval_page (main.py:13775)
- vendor_eval_edit_page (main.py:13468)
- vendor_eval_edit_submit (main.py:13614)
- vendor_eval_history (main.py:13393)
- vendor_eval_submit (main.py:13322)

## vendor_evaluation_v2 (14개 함수)

- _vendor_eval_completed_target_count (main.py:358)
- master_vendor_eval_delete (main.py:13982)
- master_vendor_eval_delete_all (main.py:14000)
- master_vendor_eval_export (main.py:14025)
- master_vendor_eval_page (main.py:13775)
- master_vendor_eval_request_resubmit (main.py:13965)
- master_vendor_eval_summary (main.py:14089)
- vendor_eval_edit_page (main.py:13468)
- vendor_eval_edit_submit (main.py:13614)
- vendor_eval_history (main.py:13393)
- vendor_eval_page (main.py:13086)
- vendor_eval_reeval_next (main.py:13678)
- vendor_eval_reeval_start (main.py:13449)
- vendor_eval_submit (main.py:13322)

## vendor_master (8개 함수)

- _demo_purchase_rows (main.py:477)
- _process_vendor_master_csv_text (main.py:36899)
- _vendor_eval_target_vendor_count (main.py:351)
- init_db (main.py:2392)
- master_page (main.py:21502)
- vendor_master_add (main.py:14300)
- vendor_master_delete (main.py:14324)
- vendor_master_page (main.py:14204)
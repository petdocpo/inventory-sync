# DATAFLOW.md — inventory-sync 데이터 흐름과 운영 지식 (수동 작성, 빌드로 덮어쓰지 않음)

이 파일은 devmap 자동 인덱스(OVERVIEW/routes/tables/functions)와 달리 **사람이 유지하는 운영 지식**이다.
새 세션은 이 파일 + OVERVIEW.md만 읽어도 코드베이스 재탐색 없이 작업을 시작할 수 있다.

## 1. 4대 외부 데이터 수신 (생명선)

| 데이터 | 경로 | 주기 | 신선도 기준 | 적재 테이블 |
|---|---|---|---|---|
| 재고현황(유비플러스) | cron sync-raw-inventory | 15분 | 1시간 | raw_inventory |
| 결제내역 | cron sync-payment-latest/records | 15분 | 1시간 | payment_records, payment_day_snapshots |
| 판매내역 | cron sync-sales-latest/records | 1일 | 30시간 | sales_records |
| 구매내역 | cron sync-purchase-records | 1일 | 30시간 | purchase_records |

- 감시: `/api/cron/check-external-data-freshness` (cron-job.org 15분 등록 필요 — 등록 여부 사용자 확인). 초과 시 Teams/이메일 알림, 동일 항목 12시간 억제.
- 외부 소스 실패 시 `.htm` 원본이 `fallback_payloads`에 저장되고 `fallback-ingest` 크론이 재투입한다. 미소비 잔량은 주기 점검 대상(개인정보 포함 가능).
- 상품마스터/거래처마스터는 데일리 필수 아님. 변경 시 수동 업로드 or 주 1회. 업로드 body 10MB 제한 있음.
- cron-job.org가 모든 크론을 외부에서 호출. 엔드포인트는 전부 `Authorization: Bearer $CRON_SECRET`, 미설정 시에도 fail-closed.
- 실패 이력: `cron_failure_log` 테이블, `/master/cron-failure-log` 페이지.

## 2. 인증/보안 모델 (2026-12-16 현재)

- 세션: `session_token` 쿠키 → `get_session()` (auth/login.py:343). 없으면 `/login` 303.
- 마스터/본사: `role=='master'` 또는 `branch_type=='hq'`. statement-check만 `_stmt_master_guard` 별도 사용.
- **기기 2단계 인증** (auth/device.py): 마스터/hq는 비밀번호 + 신뢰기기 필수.
  - 흐름: 비밀번호 로그인 → device_auth_pending(15분) → 6자리 등록코드(24시간, 1회용, 계정별) → 기기구분(지점PC 1/2·개인) → 개인이면 사용자명 필수 → trusted_devices(HMAC 해시만 저장, 180일 쿠키)
  - 이후 자동접속: login_history에 device_user_name/device_kind/auth_method 기록, 90일 보관(cleanup 크론)
  - 지점 PC 같은 슬롯 재등록 시 이전 기기 자동 폐기
  - 마스터 코드 발급: `/master/security` (메뉴: 보안 → 등록코드 발급)
- **고객명 PII**: payment_records/sales_records/closing_cash_lines에 평문 없음(2026-12-16 운영 확인 0건). HMAC-SHA256(PII_HMAC_KEY). `/auto-login` 고객 페이지는 이름 표시 불가(설계상 정상).
- QR: HMAC 서명. `QR_REQUIRE_SIGNATURE` 미설정 = 무서명 QR 아직 허용(인쇄물 교체 후 1로 설정할 것).
- 고객 QR 스캔 `/scan` 경로는 로그인 없이 열림(의도). 고객용 공개 흐름: scan*, auto-login, survey answer-key, PWA assets, /health.
- **서버 측 지점 권한 경계**: `_user_is_master_or_hq()`/`_user_can_access_branch()`(main.py:11363~)가 공통 기준이다. 지점 계정은 QR 생성/인쇄/다운로드, `/api/qty`, `/adjust`에서 자기 지점만 가능하다. `/qr/download/{filename}`는 파일명을 알면 서명 QR을 즉석 발급할 수 있던 경로라 이제 로그인+지점 권한이 필요하다. `/master/purchase-order/preview`와 `/preview/export`는 master/hq + `purchase-order-preview` 메뉴 권한이 필요하다.
- **라우트 권한 감사(2026-12-16)**: devmap `none` 22개는 고객 QR/로그인/기기등록/PWA/health/UI 자산 등 의도된 공개 경로로 분류했다. `/master/*` 1차 정적 점검에서는 자기 세션 종료용 `/master/view-as/exit` 외 권한 표지 없는 경로가 없었다. 지점 쓰기 경로(재고 삭제, 조정로그 삭제, QnA/설문/거래처평가 수정, 실사 저장)는 서버가 세션 지점으로 강제하거나 대상 row의 `branch_code`를 다시 확인한다.
- 비밀번호: 전 계정 PBKDF 해시(2026-12-16 일괄 변환 완료). 로그인 시 레거시 자동 재해시 로직도 존재.
- 지점 로그인 IP 제한: auth/login.py BRANCH_IP_ALLOWLIST. 등록기기 있으면 IP 무관.
- **XSS 감사(2026-12-16)**: 구형 레거시 페이지는 DB 값을 HTML에 무이스케이프로 렌더링하고 있었다. 신형 페이지(보안/문의/로그인기록/마감 계열)는 함수마다 `from html import escape as _esc`를 두고 이스케이프하는 것이 이 코드베이스의 패턴이다. 수정 완료: scan_log(고객 User-Agent/IP — 비인증 고객이 심는 저장형 XSS였음), QnA 목록/상세/수정(지점 입력), master 설문응답(writer_name/answer_text/contact — 지점 입력), master 거래처평가(comment/evaluated_by), master 웹훅발송이력(문의 본문 등이 흘러드는 message/title). 회귀 테스트: test_security_pii_device.py XssEscapingTest.
- **XSS 잔여 배치 완료(2026-12-16 2차)**: inventory/dashboard/adjust/qr 페이지의 품목명·지점명(유비플러스 외부 동기화 데이터)과 검색어·preset 반사형 입력값도 전부 이스케이프했다. 마스터가 직접 작성하는 필드(설문 문항 question_text/option_label, 공지 등)는 의도적 입력으로 간주하고 이스케이프하지 않았다. 새 페이지 작성 패턴: DB/사용자 입력값은 항상 `_esc(str(v))` (속성은 `quote=True`).

## 3. 잔여 보안 과제 (미해결)

- inventory-sync **Preview** DATABASE_URL에 구 비밀번호 잔존(Production만 갱신됨). Preview 안 쓰면 삭제 권장.
- f-string SQL 52곳 — **2026-12-16 전수 감사 완료, 인젝션 위험 없음**. 45곳 DDL(내부 상수 pk/_col/_ddl), 4곳 동적WHERE는 값이 전부 바인드 파라미터(14052/14069/25717/42384), 나머지 헬퍼 생성 상수. 동적WHERE 작성 시 이 패턴(플레이스홀더 누적+params 바인드)을 유지할 것. 근거: _verify_out/_sql_deep.txt
- 공용기기 자동로그인: 현재 개인/공용 정책 동일. 공용은 세션 단축 등 별도 정책 검토 가능.
- pyflakes 죽은코드: main.py:5485~ (return 뒤 Teams MessageCard 잔재), main.py:30246 (`if False` 잔재) — 무해하나 정리 권장.
- XSS 잔여(2026-12-16 최종): escape 별칭(`h()`, `_html.escape`)까지 인식해 재측정한 결과, 외부 동기화 데이터 등급은 purchase_order_preview/master_stocktake_result/safety_stock/purchase_tracking_history/master_data/product_settings(지점 필터)까지 전부 수정 완료. stock_closing_status와 safety_stock_tracking은 헬퍼 내부 이스케이프(`_sc_request_button`, `h()`)로 이미 안전했다. 남은 후보는 **마스터 직접 작성 데이터**(설문 문항/섹션, 웹훅 메시지·채널명, 거래처 마스터 vendor_name, 평가기준 label/description)뿐 — 의도적 입력으로 이스케이프하지 않는 기존 결정과 일치. 고위험 경로(고객 UA, 지점 입력 QnA/설문/평가/실사 기록자, 지점 업로드 RAW 재고)는 전부 차단됨. 새 페이지 작성 후에는 `_verify_out/_xss_sweep2.py`를 돌려볼 것(오탐 있음 — escape 래퍼/숫자 필드/헬퍼 내부 이스케이프는 수동 해석).

## 3-보강. 라우트/보안/효율 2차 점검 메모 (2026-12-17)

- 검증 기준선: `DATABASE_URL= QR_DB_PATH=<temp> python -m pytest -q`에서 **249 passed**. 무인증 GET 스모크 179개 경로에서 운영 의도 외 5xx는 없었고, POST 185개 정적 점검에서는 `/scan/probe`를 제외한 모든 쓰기 경로에 세션/크론/등록코드/QR 서명 중 하나의 인증 표지가 있었다. Fresh SQLite는 survey 등 일부 테이블이 없어 표준 스모크에는 한계가 있다(기존 메모대로 mock/운영DB 읽기전용 사용).
- 새 우선 보안 후보: ③ 쿠키 인증 POST 전반에 CSRF 토큰/Origin 검증 미들웨어가 없다(SameSite=Lax만 의존). ④ `/scan` rate limit 없음. 다만 30일 실측 APPLY 최대치는 IP당 하루 43건/브라우저당 32건 수준이라 급한 남용 신호는 없었다. ⑤ 명세서 ZIP은 압축 해제 후 크기·파일 수 제한이 없고 일부 xlsx 업로드도 명시 크기 제한이 없다. ⑦ 세션 토큰은 DB 평문 저장. ~~① auto-login~~ ~~② docs 공개~~ ~~⑥ 경로 검증~~ ~~HSTS~~ → **2026-12-17 1차 hardening(8a55876)으로 해결** — auto-login은 제거 대신 사용자 지시에 따라 매장 IP 락+지점당 1토큰 rotation으로 강화했고, docs 비공개/HSTS/commonpath/QR urlencode도 같은 커밋에 적용됨. 회귀 테스트는 test_autologin_hardening.py(15개).
- 기능/UX 후보: ~~QR querystring 미인코딩~~ → 해결(8a55876, `_build_scan_url` + urlencode). `/master`는 hq에게 메뉴를 보여주지만 일부 링크는 master-only라 hq 클릭 시 로그인으로 튕긴다(예: branch-manage, data, cron-manage 등) — 정책 결정 필요.
- 효율/데이터 후보: ~~cleanup payment_slot_state 오류~~ **이미 해결됨(정정)** — c30e8c1에서 `False`로 들어간 cast를 3887b5a(2026-12-16 배포)가 `True`로 수정했고, 실패 로그도 12-15에서 멈췄다. `inventory_orphan_cleanup_log` 1,179건도 정상 — run_at이 UTC라 12-17 06:30 UTC가 돼야 7일 경과하며, 다음 cleanup 실행 때 자동 삭제된다. `scan_probe_log`는 1.6k건에 11MB로 크다(30일 보관) — payload 축소/보관 단축 여지. `scan_view_log` catalog note는 “7일 축소”라고 적혀 있으나 실제 retention은 30일이므로 문구 불일치.
- 외부 조사 요지: RapidOCR v3.3+는 Korean PP-OCRv5 mobile ONNX를 공식 지원한다. KORIE는 한국 영수증 774장/17,587 word crop/2,886 IE annotation benchmark이며 PaddleOCR CER 15.84%가 baseline 최우수다. Hugging Face `tls8012/paddleocr_tuned`는 KORIE/웹 금액 조각으로 PP-OCRv5를 튜닝해 금액 완전일치 84.1→88.6%(CTC), 80.2→91.8%(NRTR)를 보고하지만 pdparams 111MB·Paddle 스택 필요. `DonggHo/receipt-vlm`은 Qwen3-VL-2B LoRA로 한국 영수증 JSON 구조화 실험(합성 데이터 한계). 재고 예측은 Chronos-Bolt(제로샷·분위수 예측)보다 먼저 Croston/SBA·Holt-Winters·ROP/안전재고 백테스트를 구축하는 것이 실무적으로 낮은 리스크다.

## 4. 핵심 하위 시스템 위치

| 시스템 | 진입점 | 비고 |
|---|---|---|
| 재고 마감 | stock_closing_page main.py:5857 | 실사/QR/유비플러스 오차 |
| 일일 재고조사 | daily_stocktake_page main.py:7131 | |
| 결제 마감 | closing_page main.py:31502 | 영수증/현금장부 |
| 발주 추천 | purchase_order_preview_page main.py:24175 | order_policy.py, 안전재고 |
| 안전재고 추적 | safety_stock_tracking_page main.py:23984 | |
| 거래명세서 대조 | statement_check_page main.py:41730 | zip 업로드, alias 학습 |
| 매출 롤업 | rollup_actuals.py | 월별 장례건수 영구 보관 |
| Teams 알림 | teams_send_log, /master/teams-webhook | Adaptive Card 방식 |
| 포포즈 연동 | /api/popose/* main.py:9813~ | Bearer CRON_SECRET |

## 4-보강. 핵심 비즈니스 로직 상세 (코드 발췌 정리, 2026-12-16)

### 재고 수량 모델 — 4개 수량의 관계
- `inventory` 테이블 = **QR 재고**(이 시스템의 자체 장부). 스캔 IN +1 / OUT -1, 수기조정(`/adjust`)이 여기에 반영된다. `adjust_quantity()`는 음수 방지 `max(0, ...)`를 적용하고, 행이 없으면 새로 만든다. 본사 등 제외 지점(`_is_inventory_excluded_branch`)은 무조건 0 반환.
- `raw_inventory` 테이블 = **유비플러스 원본 재고**(외부). `fetch_raw_inventory()`는 `source` DESC 정렬 후 `branch|item` 키로 첫 행만 채택 — 즉 **master 소스가 있으면 우선, 없으면 branch 소스**. 지점 화면에서는 `branch_code` 인자를 줘서 풀스캔/egress를 줄인다.
- `/api/qty`가 반환하는 `qr_qty`(inventory)와 `raw_qty`(raw_inventory)의 비교가 재고 대조의 기본 단위다.
- 마감 화면의 4수량: `scan_qty`(당일 스캔 반영)/`qr_qty`(QR 장부)/`ups_qty`(유비플러스)/`counted_qty`(실사 입력). `_stock_closing_live_items`가 이들을 합성한다.
- `_today_scan_out_map()`: 오늘(KST 자정~익일 자정, UTC 변환) scan_log의 OUT 건수를 지점+품번별로 집계. 본사 보너스 필터의 "미스캔 출고" 보정에 사용.

### 고객 QR 스캔 파이프라인 (`/scan`, 무로그인 공개 경로)
처리 순서(`_scan_get_core`): 봇 UA 판별(OK만 반환, 재고 변경 없음) → 파라미터 검증 → **QR HMAC 서명 검사**(위조 거부, 무서명은 `QR_REQUIRE_SIGNATURE` 설정 전까지 허용+LEGACY_UNSIGNED_SCAN 관측) → 제외 지점 거부 → items에 지점 존재 확인 → **1분 내 동일 지점+품번+구분 중복이면 `/scan/dup` 확인 화면으로 303**(읽기 전용, 토큰은 scan_pending_confirm) → 정상이면 `_do_scan_and_log`.
- `_do_scan_and_log`: `adjust_quantity(±1)` → scan_log에 result_quantity/UA/IP/request_id 기록 → **`/scan/done?rid=...`으로 303 리다이렉트(Post/Redirect/Get)**. 완료 화면은 읽기 전용이라 새로고침/뒤로가기/탭복원이 재고를 다시 변경하지 않는다. 같은 rid 재열람은 scan_view_log 카운트로 "이미 처리된 스캔" 표시.
- scan_view_log outcome 종류: BOT_UA, REJECT_BAD_PARAM, REJECT_BAD_SIG, REJECT_UNSIGNED, LEGACY_UNSIGNED_SCAN, REJECT_EXCLUDED_BRANCH, REJECT_NO_BRANCH, DUP_PROMPT, APPLY, WARN_UNKNOWN_ITEM, DONE_VIEW, DONE_REVIEW.
- items에 없는 품번도 스캔은 반영되고 WARN_UNKNOWN_ITEM으로만 기록(의도된 관용 동작).

### 재고 마감(stock_closing) 상태 기계
- 조회 날짜 기본값은 **KST 어제**(자정 넘겨 마감하는 운영 패턴). 미래 날짜는 오늘로 보정.
- 저장/마감 가능 기간: **해당 일자 + 익일**(오늘/어제만 편집 가능, `_stock_closing_editable_dates`).
- view_mode 4종: `live`(편집 가능 기간, 실시간 합성) / `draft_snapshot`(기간 지난 임시저장 열람) / `closed`(마감 확정) / `past_live`(저장 없는 과거, 재구성 불가 참고용).
- 쓰기는 `view_mode=='live'`이고 **마스터가 아닌 지점 계정만** 가능(`can_write`). 마스터는 조회 전용.
- 저장: stock_closing_saves(헤더, status draft/closed) + stock_closing_lines(품목별 스냅샷). 마감 시 수정 금지 트리거가 DB에 존재(PII sanitize 때 일시 비활성화했던 트리거).

### 발주 계산(order_policy.py, 순수 함수 모듈)
- DB/네트워크 비접근 순수 함수. 확정 공식 v2:
  - 정기 화요일: 도착 시 예상재고 = `max(0, P - D*L_max)`, 발주량 `Q = max(0, D*R*(1+b) - 예상재고)` → MOQ 올림
  - 중간 화요일 보충: `H=(다음 정기 발주일+L_max)-오늘`, `F=max(D*H*(1+b), min_safety)`, P<F이면 Q=F-P (상한은 정기 수량)
  - 긴급(화요일 외): `현재고 < D_alert*H_e`이면 후보, `Q=max(0, D*H_e*(1+b)-P)`, D_alert=max(D_장기, D_최근14일)
- 리드타임 상수: 정기 R=14/L_max=3, 월간 R=28|35/L_max=11. 버퍼 b=5%. 주기 기준일 CYCLE_ANCHOR=2026-11-10(화요일).
- 발주 방식 해석 우선순위(`effective_order_cycle`): ① order_excluded/'none' → 미발주 ② 지점 월발주 예외 → monthly(상품 설정보다 우선) ③ order_cycle 명시 ④ 레거시: lead_time_days>=35 → monthly, 아니면 weekly.
- 거래처 규칙(`match_vendor_rule`): 거래처명 정규화 후 정확 비교, **지점 지정 규칙이 전지점 규칙보다 우선**.
- 수요 D는 판매내역(sales_records)에서 산출. 안전재고 커버일수는 `AUTO_SAFETY_BASE_COVER` — 2026-12-22부터 **주간 14일/월간 35일 고정**(리드타임 무관, gap 보정은 긴급발주 전용). 실효 안전재고는 자동 우선: 수동우선 체크·소모품만 max(수동,min), 그 외 max(자동,min) + 비소모품 하한 3. 발주수량은 부족분(실효−현재고)을 MOQ 올림. 음수재고 과다(max(실효×3,30) 초과)는 데이터 이상으로 후보 제외. 상세는 AGENTS.md "발주수량 산정 로직 근본 수정" 인계 참조.

### 본사 보너스 필터(hq_bonus) 개요
- `_calc_hq_total(add_h, add_q, sub_d, scan_out)`: 미스캔 출고 `unscanned_out=max(0, sub_d-scan_out)`, 증가분 필터 `positive_adjust_filter=max(0, add_q+unscanned_out)`, `filtered_increase=max(0, add_h-positive_adjust_filter)`, 반환 `filtered_increase+add_q`. hq_bonus_log에 일별 기준선(last_hq_total)을 두고 system_settings의 hq_filter_baseline_done/hq_rollover_baseline_date로 초기화/일 롤오버를 관리.

### 계정/권한 모델 (운영 DB 실측, 2026-12-16)
- 계정 저장소는 **`accounts` 테이블**(users 테이블 없음). 컬럼: login_id, password(PBKDF), role, branch_code, branch_name, **branch_type, team**. 세션의 branch_type은 이 컬럼에서 온다.
- `get_branches()`는 `accounts WHERE role='branch'`를 읽고 기본적으로 `branch_type='branch'`만 반환 — 본사(hq) 계정은 지점 드롭다운/실사/발주/설문 대상에서 자동 제외. 전체가 필요하면 호출부에서 `branch_type=None` 명시.
- 실측 16계정: admin_hq=master(유일), **hq는 admin_op1(1팀)/admin_op2(2팀)/admin_op3(3팀)/admin_ops(무팀) 4개뿐**, 나머지 11개는 한글 지점계정(type=branch, 팀 배정됨). admin_hs는 type=branch(본사 아님 — 의도인지 사용자 확인 필요).
- hq 계정의 branch_code는 지점 매칭용이 아니라 login_id를 복사한 내부 식별자(add_branch 참고).
- 따라서 실지점 계정이 hq 권한으로 타지점을 보는 경로는 존재하지 않음(2026-12-16 확인 — handoff_pending_20261211의 양주점 제보 미해결 건 종결).

### 결제내역 수신 — 슬롯 교체 저장 모델
- `payment_records`는 개별 insert가 아니라 **(pay_date, snapshot_slot) 단위 교체 저장**이다. 같은 슬롯을 재실행해도 중복이 생기지 않는다(`_save_payment_rows`, main.py:29211).
- 슬롯 종류: `'L'`=크론 최신 동기화(sync-payment-latest, 15분), 숫자 슬롯=PC 에이전트 업로드(과거 7일치를 15분마다 재업로드 — 늦은 취소/정정 전파용 보험), `'M'`=수기 등록/조정(34452).
- **내용 지문 최적화**: `_payment_rows_fingerprint`(행 정렬 후 sha256)가 직전 적용분(payment_slot_state.payload_hash)과 같으면 DELETE+INSERT 생략 → PC의 반복 재업로드 대부분은 'unchanged'로 끝난다.
- `/closing/changes`(32007): 마감 스냅샷(closing_saves)은 절대 수정하지 않고, 마감 이후 유비플러스 정정으로 바뀐 payment_records와 **읽기 전용 비교**만 보여주는 화면. 슬롯 정렬: L → M → 숫자(역순) → 기타. 지점 계정은 자기 지점만, 마스터/hq는 `closing` 메뉴 권한 필요.
- 결제 마감 화면(closing_page)의 일치 판정: 지점별 결제 건수/금액(pc/pa)과 영수증 입력(rc/ra)의 차이 dc/da가 0이어야 '일치'. 영수증 미입력은 별도 상태.

### 거래명세서 대조(statement-check, 마스터 전용, `_stmt_master_guard` 별도 가드)
- 흐름: 거래처 명세서 파일(zip/xlsx/pdf) 업로드 → statement_uploads(월/거래처 메타) + statement_rows(품목 행) → 품목 매칭 → purchase_records(발주내역)와 월별 대조(`/master/statement-check/month`).
- 파싱(main.py:40669~41100): `_stmt_parse_xlsx`/`_stmt_parse_pdf`가 비정형 서식을 정제한다. 핵심 정제기: `_stmt_split_glued_money`(붙은 금액 분리), `_stmt_split_name_nums`(품명+숫자 혼합 분리), `_stmt_parse_leading_date`(행 앞 날짜), `_stmt_branch_from_text`/`_stmt_vendor_from_filename`/`_stmt_vendor_from_text`(지점·거래처 추론), `_stmt_month_candidates`(월 추론).
- 품목 매칭 우선순위(`_stmt_match_item`): ① 별칭 정확 일치(거래처 한정 우선, 무거래처 별칭은 전체) ② 상품명 정확 일치('[거래처]' 접두사 제거 mname 우선) ③ 포함 관계 유일 일치 ④ 토큰 집합 매칭('한지수목함 네이비 소형' vs '한지수목함_소형(S)_네이비' 같은 순서/표기 차이 흡수). 매칭 근거는 match_note('별칭'/'상품명'/'유사'/...)로 기록.
- 미매칭 품목은 사용자가 화면에서 품번을 지정하면 별칭으로 학습된다(statement alias — sales_item_alias와는 별개 테이블).
- 판매 품명 별칭(sales_item_alias, 28514)은 별도 계통: 품번 없는 판매 행에 품번을 부여해 수요 집계에서 유실하지 않기 위한 것. match_keyword 포함 매칭 지원, '키링액자' 임시 묶음은 AGENTS.md 보류 작업 참조.

### 포포즈(smallbiz-app) 연동 API — `/api/popose/*` (9813~)
- 인증: `Authorization: Bearer $CRON_SECRET` 헤더(`_popose_auth`). 전부 GET + JSON/xlsx 응답.
- `/api/popose/po-candidates`: 정기 발주 대상 JSON.
- `/api/popose/eod-candidates`: 긴급발주 알림 대상 JSON — `_eod_alert_candidates()` 재사용(Teams 긴급 알림과 같은 로직).
- `/api/popose/po-export`: 발주서 xlsx. kind=weekly|monthly|all|eod, `sel='bc:ic,bc:ic'`로 긴급 선택 품목 지정, branch_code 지점 필터. 포포즈가 이 파일을 받아 자체 발주 프로세스에 사용.

### Teams 알림 발송(5376~)
- `send_teams_notification(branch_code, ...)`: branch_code(또는 'master')에 등록된 웹훅으로 Adaptive Card 1.4 발송. 웹훅 미등록 시 조용히 무시. `send_teams_notification_to_url`은 자유 채널용 URL 직접 지정.
- **모든 발송 시도는 teams_send_log에 기록**(성공/실패+detail, sent_by, device_info). 링크/파일 첨부는 Action.OpenUrl 버튼.
- 발송 이력/채널/반복 메시지 관리는 `/master/teams-webhook`(지점별 아코디언), 자유 채널·예약 발송은 `/master/custom-channel`(teams_custom_channel/teams_scheduled_message 테이블).

### 결제 마감(closing) 핵심 흐름
- 비교 구분(`CLOSING_COMPARE_ROWS`, 29944): 카드사 10개 + 현금(CLOSING_CASH_GROUP) + '카드명 누락'. 결제내역은 카드사별로, 영수증 입력은 영수증 인쇄 구분(`CLOSING_RECEIPT_ROWS`)별로 묶어 `_closing_compare`가 건수/금액을 나란히 놓는다. 고정 구분 외 값은 뒤에 알파순 추가. 지점별 행 순서 커스텀은 closing_row_orders(드래그, 순열 검증 — 구성 변경 불가).
- 마감 저장(`closing_save`, 33219): **영수증 입력 필수 + 불일치 행 메모 필수 + 지점 계정은 마감 담당자명 필수**. 저장 시점 값이 closing_saves에 고정되고, 이후 영수증/현금시재/메모 수정은 전부 잠금(locked 리다이렉트). 마스터/hq는 closing 메뉴 권한 필요, 지점은 `_closing_resolve_branch`가 자기 지점으로 강제.
- 결제 지문(`_closing_payment_fingerprint`): 화면에 표시된 결제 행의 정렬+sha256. 15분마다 같은 슬롯이 교체 저장돼도 내용이 같으면 지문 불변 — 마감 후 정정 여부 판별의 기준.
- 현금시재(`closing_cash_save`, 32686): 실제 시재 + 수기 행(기타 입금/시재 사용)을 지점×일자 단위 교체 저장. 전일 시재를 다음날 입력하는 흐름(ret_date) 지원. 실제 시재 미입력 시 오차 경고는 표시하지 않음(의도).
- `/closing/changes`는 이 마감 스냅샷 vs 현재 payment_records의 읽기 전용 재대조(해소/유지/신규 불일치 추적, 2026-12-11 배포·시연 완료).

### 일일 재고조사(daily_stocktake)와 긴급발주 알럿(EOD)
- 일일 재고조사(`daily_stocktake_page`, 7131~): 날짜/거래처/품류/검색 필터로 **소모품 제외** 품목의 실사 수량 입력·저장. 지점은 자기 지점, 마스터는 지점 선택 후 실사 가능. 결과는 master_stocktake_result_page에서 지점별 QR/RAW 오차와 함께 조회·수정·재제출 요청.
- 긴급발주 알럿(`_eod_alert_candidates`, lookback 56일): 화요일 발주→목요일 도착 주기에서 **수요일 전 소진 예상** 품목을 고른다. 기준은 안전재고가 아니라 `raw_inventory 현재고 < 일평균판매 × 도착까지일수`. 제외 조건: product_master 미등록/소모품/전체미발주, 판매 0, eod_alert_exclusion 등록, 최근 EOD_ALERT_DEDUP_DAYS 내 발송(eod_alert_log), 미입고 발주(접수/승인) 존재. suggest_qty는 MOQ 반영. 이 계산은 Teams 알림 크론과 `/api/popose/eod-candidates`, po-export kind=eod가 공유한다.

### 검증 자산 (재사용 가능)
- `_verify_out/_smoke_authz.py`: 운영DB 읽기전용 GET + mock 쓰기 스모크 17종. 권한/렌더링 변경 후 실행 기준선은 TOTAL 17, FAIL 0.
- `_verify_out/_xss_sweep2.py`: f-string HTML 미이스케이프 DB필드 정적 스캐너. 새 페이지 추가 후 실행 권장(오탐 있음 — escape 래퍼/숫자 필드는 수동 걸러서 해석).
- sqlite 로컬 모드는 postgres 전용 스키마라 init_db 자체가 실패 — 테스트는 운영DB 읽기전용 또는 mock 사용.

## 5. 배포/비용 규칙

- main push = Vercel 자동 배포. 배포마다 함수 번들 ~35MB 누적 과금 → 불필요 배포 금지, 오래된 배포 주기적 정리.
- 에이전트는 `vercel --prod` 실행 금지. push 여부도 사용자 확인.
- 커밋 전 `check_before_commit.ps1` 실행.

## 6. 테스트

- 핵심 테스트: test_security_pii_device.py, test_payment_changes_live.py, test_closing_reconciliation.py
- `_verify_out/e2e_payment_closing_test.py`는 수집 오류(파일 참조 깨짐) — pytest 기본 실행에서 제외 필요
- 2026-12-16 기준 **전체 227 passed / 0 failed**. 과거 상시 실패 17건은 전부 테스트 드리프트였음을 확인하고 테스트를 현재 동작 기준으로 정정했다: fetch_raw_inventory 지점 인자 추가에 따른 mock 0인자 lambda, CRON_SECRET 미설정 시 fail-closed 401(보안 강화된 동작이며 테스트가 구 동작을 고정하고 있었음), 슬롯24 스냅샷 라벨 익일 00:06, 21/22시 슬롯 스냅샷 폐지+온디맨드 캡처 아키텍처 전환, 스냅샷 보관 기간(수정 가능 기간 경과 후 삭제, 마감본만 100일), hq_bonus 일 롤오버 마커 시뮬레이션, 마감 페이지 기본 조회일=KST 어제. **앞으로 실패가 생기면 회귀로 간주하고 원인을 봐야 한다.**

## 7. devmap 사용법

```
python devmap.py build        # 코드 변경 후 인덱스 재생성
python devmap.py route /scan  # 라우트 검색
python devmap.py fn 이름      # 함수 정의+호출자
python devmap.py table 이름   # 테이블 사용처
python devmap.py noauth       # 인증없는 라우트 감사
```
새 작업 시작 시: 관련 라우트/함수를 devmap으로 찾고 해당 라인만 읽는다. main.py 전체를 탐색하지 않는다.

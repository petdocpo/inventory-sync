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

## 5. 배포/비용 규칙

- main push = Vercel 자동 배포. 배포마다 함수 번들 ~35MB 누적 과금 → 불필요 배포 금지, 오래된 배포 주기적 정리.
- 에이전트는 `vercel --prod` 실행 금지. push 여부도 사용자 확인.
- 커밋 전 `check_before_commit.ps1` 실행.

## 6. 테스트

- 핵심 테스트: test_security_pii_device.py, test_payment_changes_live.py, test_closing_reconciliation.py
- `_verify_out/e2e_payment_closing_test.py`는 수집 오류(파일 참조 깨짐) — pytest 기본 실행에서 제외 필요
- test_stock_closing.py 일부는 mock 인자/날짜 기대값 문제로 상시 실패 중(기능 무관)

## 7. devmap 사용법

```
python devmap.py build        # 코드 변경 후 인덱스 재생성
python devmap.py route /scan  # 라우트 검색
python devmap.py fn 이름      # 함수 정의+호출자
python devmap.py table 이름   # 테이블 사용처
python devmap.py noauth       # 인증없는 라우트 감사
```
새 작업 시작 시: 관련 라우트/함수를 devmap으로 찾고 해당 라인만 읽는다. main.py 전체를 탐색하지 않는다.

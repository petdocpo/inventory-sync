# AGENTS.md — inventory-sync 작업 규칙

## 배포 (중요)

- **에이전트는 `vercel --prod`를 실행하지 않는다.** 코드 수정·커밋·푸시까지만 하고, 배포 여부는 사용자가 결정한다.
- 이 프로젝트는 **GitHub 연동이 연결돼 있어 `main`에 push하면 Vercel이 자동 배포**한다(`.vercel/repo.json` 참조). 즉 push 자체가 배포를 유발하므로, 배포를 원치 않으면 push도 보류해야 한다. push 없이 배포가 필요하면 사용자가 `vercel --prod`를 직접 실행한다.
- 이유: Vercel **Function Storage**는 배포마다 함수 번들(현재 ~35MB/배포)이 누적 보관되는 과금 항목이다. 배포가 잦을수록 GB 단위로 쌓이며 오래된 배포는 자동 삭제되지 않는다(2026-11에 209개 배포 누적 사례). 오래된 배포 정리가 필요하면 최신 N개만 남기고 삭제한다.
- 배포 전 `.vercelignore`에 불필요 대용량 파일이 포함되지 않는지 확인한다(`_verify_out/`, `_sql_out/`, `*.db` 등은 이미 제외됨).


## 코드 탐색 (중요 — 세션 시작 시)

- **main.py는 4만줄+다. 전체를 탐색하지 말고 `docs/devmap/` 인덱스를 먼저 사용한다.**
- `docs/devmap/DATAFLOW.md`: 외부수신/인증/보안 모델 등 운영 지식 (사람 유지)
- `docs/devmap/OVERVIEW.md`, `routes.md`, `tables.md`, `functions.md`: `python devmap.py build` 자동생성
- 검색 CLI: `python devmap.py route /scan` / `fn 이름` / `table 이름` / `cron` / `noauth`
- 코드(라우트/함수)를 고쳤으면 커밋 전 `python devmap.py build`로 인덱스를 갱신한다.

## 기타

- Python/FastAPI 단일 `main.py`(3만 줄+) + `auth/`, `order_policy.py`, `db.py`. Postgres(Supabase).
- 크론 엔드포인트는 `Authorization: Bearer $CRON_SECRET` 인증, 외부 스케줄러(cron-job.org)가 호출한다.
- 포포즈(smallbiz-app)용 API: `/api/popose/*` — CRON_SECRET Bearer 인증.

## 보류 작업 (사용자 후속 지시 대기)

- ~~`sales_item_alias.match_keyword='키링액자'` 임시 조치~~ — **영구 확정(2026-12-21)**. 운영 데이터 확인 결과 키링 포함 판매 품명은 전부 같은 실물 상품 `ACAC01-000001`이고 채널 라벨([프로모션]고객센터/광주)만 다른 것이라 분리할 대상이 없었다. 향후 다른 키링 상품이 신규 출시되면 그때 개별 alias로 분리.
- ~~안전재고 커버일수 weekly 축소~~ — **확인 완료(2026-12-21)**: 코드가 리팩터링되며 `AUTO_SAFETY_BASE_COVER["weekly"]`는 이미 7이다. 별도 변경 없음.

## 산출물 형식 (사용자 선호)

- **시각 자료·비교 자료·보고서는 캔버스(.canvas.tsx)가 아니라 HTML 파일 또는 이미지로 만든다.** 캔버스는 IDE 안에서만 보여서 사용자가 직접 열어보기 어렵다. HTML은 브라우저에서 바로 열리고 인쇄/공유 가능하다. 저장 위치는 보통 `C:\Users\PETDOC\Downloads\`.

## DB 관리 페이지 (2026-12-10 구현)

- 경로: `/master/db-admin` (마스터 → 기타설정 → DB 관리). 테이블명/쉬운 의미/실제 사용·적재 루트/보관 기한/최근 기준 월 환산 적재량/현재 크기·행수를 라이브 조회한다.
- 테이블 주석·보관정책·적재량 측정 규칙은 `db_table_catalog.py`에 있다. `_verify_out/_db_annotations.py`를 운영 코드용으로 옮긴 것이므로 새 테이블이 생기면 여기에 주석을 추가한다. cleanup-old-data가 참조하는 테이블의 보관일수도 이 파일이 단일 기준이므로 여기만 바꾸면 실제 삭제 주기와 DB 관리 페이지 표시가 함께 바뀐다.
- 적재량은 날짜 컬럼 기준 최근 30일(보관기한이 더 짧으면 그 일수)을 측정해 30일로 환산한다. 기본 캐시 10분(`DB_ADMIN_CACHE_TTL_SECONDS`). 수치는 추정치다.
- 참고: sales_records는 rolling 원본 365일+월별 영구 롤업, purchase_records는 보관 무제한(2026-12-10). scan_view_log/scan_probe_log 7일. purchase_history는 inventory UI가 사용하는 외부 Supabase 원본과 inventory DB의 로컬 테이블이 따로 있어 이중 구조다.

## 보안 작업 인계 (2026-12-15)

**완료됨**: DB 비밀번호 교체(풀러 경유 SQL ALTER 불가 — 반드시 Supabase 대시보드 리셋 경로), RLS 20개 테이블, QR HMAC 서명, 마감 개인정보 마스킹, 마감 메뉴 숨김(복구: main.py `closing-group` 필터 한 줄 제거), 지점 IP 로그인 제한(auth/login.py BRANCH_IP_ALLOWLIST).

**고객명 해시 마이그레이션(완료됨)**:
- `PII_HMAC_KEY`는 로컬 `.env`와 Vercel Production에 등록됨. 값은 출력/커밋하지 않는다.
- `payment_records.customer_name_hash`, `sales_records.customer_name_hash`, `closing_cash_lines.customer_hash`를 추가하고 운영 기존 행을 HMAC-SHA256으로 백필했다(`migrate_pii_hash.py backfill`).
- 신규 쓰기 경로는 평문 컬럼을 비우고 해시만 저장한다. 마감 비교/중복결제/지문/롤업은 `pii.py`의 정규화 키 또는 hash 컬럼을 사용한다. 신규 JSON 스냅샷과 change diff에는 고객명 평문을 저장하지 않는다.
- **평문 원문 삭제 완료(2026-12-15, 사용자가 백업 없이 삭제 승인).** `payment_records`/`sales_records`/`closing_cash_lines`의 고객명 평문은 0건이고, 기존 결제/마감 JSON 스냅샷의 고객명도 해시로 치환했다. `closing_saves`에는 수정 금지 트리거가 있어 `migrate_pii_hash.py sanitize-json`이 해당 트리거를 일시 비활성화한 뒤 즉시 재활성화한다.
- 결제/판매 고객 데이터에는 고객 연락처 컬럼이 없다. 문의/설문 연락처도 비어 있었다. 거래처 담당자 연락처(`vendor_master`)는 고객 개인정보가 아니므로 사용자 결정에 따라 유지한다.
- `/master/security`에서 백필/평문 잔존/JSON 스냅샷 잔존 수치를 확인할 수 있다.

**기기 인증/2단계 인증(적용됨)**:
- `DEVICE_AUTH_SECRET`은 로컬 `.env`와 Vercel Production에 등록됨. 값은 출력/커밋하지 않는다.
- **전 계정(지점 포함) 최초 비밀번호 + 신뢰기기 2단계 인증이 강제된다(2026-12-23 변경, 사용자 지시).** 등록 기기가 없으면 비밀번호가 맞아도 세션이 안 나오고 /device-verify로 간다. 지점 기기 등록을 위해 마스터가 /master/security에서 계정별 6자리 코드를 발급해 전달해야 한다. 같은 날 전체 세션 삭제(일괄 로그아웃)도 실행했다 — 기기 등록된 브라우저는 device 쿠키로 자동 복귀한다. 6자리 1회용 코드는 `/master/security`에서 발급하고, 사용자는 `/device-verify` 또는 `/my-security`에서 코드와 함께 A. 기기 지점 선택, B. 개인/공용 선택, C. 기기 사용자명(개인 기기만 필수)을 등록한다. 기기 토큰/등록코드는 DB에 HMAC 해시만 저장한다.
- 등록된 브라우저는 이후 `/login`에서 신뢰기기 쿠키만으로 자동 접속한다. 자동 접속은 `auth_method='device-auto'`로 `login_history`에 남고, 계정·기기 지점·개인/공용 구분·기기 사용자명이 함께 저장된다. 공용 기기는 개인 사용자명을 비우고 `[공용] 지점명`으로 표시한다. 접속 로그는 90일 보관 후 cleanup 대상이다. 로그아웃은 `/login?manual=1`로 보내 즉시 자동 재로그인되는 것을 막는다.
- 일반 지점도 `/my-security`에서 기기를 등록할 수 있으며, 등록 기기가 있으면 지점 IP 제한을 우회할 수 있다. 기기 폐기 시 해당 기기 세션도 종료된다. 기기 인증 관련 시각은 UTC naive로 통일한다(로컬 PC KST와 Vercel UTC 혼용 방지).
- 마스터/본사 하단 메뉴에는 `보안` 그룹이 있고 `등록코드 발급`(`/master/security`), `접속 기록`(`/master/login-history`), `내 기기`(`/my-security`)로 연결된다.
- 마스터 복구용 코드는 필요할 때 CLI로 `auth.device.create_registration_code('admin_hq', 'cli-recovery')`를 실행해 `Downloads\inventory-sync_master_device_code.txt`에만 기록한다(커밋/대화 출력 금지). 등록코드는 24시간, 로그인 후 기기인증 대기 화면은 15분 유효하다.
- 고객 QR `/scan` 흐름은 로그인/기기 인증 대상이 아니며 계속 무로그인으로 동작한다.

**잔여 정리**: inventory-sync Preview DATABASE_URL은 구 비밀번호 잔존(Production만 갱신됨) — 사용 안 하면 무해하나 정리 권장. scan_view_log/probe_log 보관은 30일 적용 완료(db_table_catalog.py 기준). QR 서명 강제 전환(QR_REQUIRE_SIGNATURE=1)은 인쇄 QR 교체 시 사용자가 직접 진행 — 후속 작업 목록에서는 제외(2026-12-21 사용자 지시).

## raw_inventory 차분 갱신 / 영수증 로컬 OCR 파일럿 (2026-12-17)

- `raw_inventory.uploaded_at`은 이제 **해당 행의 내용이 마지막으로 바뀐 시각**이다. 파일/동기화 수신 성공 시각은 `raw_inventory_sync_state.last_synced_at`을 본다. 자동 S3 동기화는 바뀐 행만 UPSERT하고 파일에서 사라진 행만 삭제한다. 신선도/크론 상태 조회는 sync_state 우선, 수동 업로드 분은 raw_inventory의 uploaded_at을 함께 본다.
- 영수증 OCR 파일럿은 **외부 OCR API를 사용하지 않는다**. 서버는 `receipt_ocr_jobs`/`receipt_ocr_results` 큐와 결과 저장만 하고, 인식은 PC/워커의 `ocr_agent.py`가 RapidOCR PP-OCRv4 Korean ONNX(CPU)로 수행한다. OCR 결과는 자동 저장하지 않고 `/closing`의 영수증 미입력 화면 입력칸에만 미리 채운다. 사람이 사진과 비교·수정 후 저장해야 한다.
- OCR 워커 실행은 `run_ocr_agent.bat`를 사용한다. `.env`에 `INVENTORY_SYNC_URL`(배포 도메인)과 `CRON_SECRET`이 필요하다. 의존성은 루트 `requirements.txt`가 아니라 `requirements-ocr.txt`에 분리돼 있으며 `.venv-ocr/`은 git/Vercel에서 제외한다. 첫 실행은 ONNX 모델 다운로드가 있다.
- OCR 원문 라인은 카드번호/전화번호 패턴을 마스킹해 저장하며 jobs/results는 30일 보관 후 cleanup-old-data 대상이다. 여러 사진의 같은 구분값이 서로 다르면 자동 합산하지 않고 자동 입력에서 제외한다.

## 칼럼 너비 시스템 근본 수정 (2026-12-21, 커밋 78c8245)

- **너비 증폭 라쳇 수정**: 너비 캡처는 반드시 colgroup 인라인 스타일을 정규 소스로 한다. `th.offsetWidth`는 숨김 칼럼이 있으면 테이블 고정 폭이 가시 칼럼에 재분배돼 부풀려지고, 저장→복원 반복 시 너비가 증폭된다(과거 1549px/1318px 오염의 원인).
- 서버 `/api/column-defaults`는 `_w`/`_o` 배열에 범위 밖 값이 하나라도 있으면 키를 통째로 거부한다 — 값만 빼면 배열 길이가 칼럼 수와 어긋나 복원 검증이 영구 실패한다.
- 테이블 기본 너비(압축 후): dst-main 831px, pm-main 1346px, guide-main 955px, db-admin 1020px. colver 변경 시 저장 키 전부 리셋됨에 유의.

## 운영 반영 상태 / 후속 우선순위 (2026-12-17)

- `55da319`, `99c5129`, `eb29adf`를 origin/main에 push했고 Vercel production 배포는 Ready로 확인했다. 현재 production alias 중 `inventory-sync-teal.vercel.app`의 `/api/ocr/receipt/claim`이 앱의 401 JSON을 반환해 OCR endpoint 배포를 확인했다.
- 1차 기능/보안 점검과 1차 효율화는 완료했지만 “추가 작업 없음” 상태는 아니다. 남은 우선 후보는 QR 서명 강제 전환, 보안 헤더, 공개 `/scan` rate limit, 파일 업로드 리소스 제한, 대형 화면 페이지네이션/lazy loading, pyflakes/중복 FastAPI 객체 정리다.
- 조사 결과 OCR 다음 유력 후보는 PP-OCRv4 Korean → PP-OCRv5 Korean mobile 전환, KORIE 한국 영수증 데이터셋 기반 평가, 영수증 튜닝 모델(`tls8012/paddleocr_tuned`) 검토다. 개발 전 실제 영수증 표본으로 현재 v4와 v5를 비교 측정해야 한다.

## 무파괴 보안/OCR hardening (2026-12-17 추가)

- 앱 공통 응답에 `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`, `X-Frame-Options: SAMEORIGIN`, `Permissions-Policy`(camera/microphone self, geolocation 차단)를 추가했다. CSP는 inline script가 많은 현재 구조에서 깨질 위험이 있어 아직 적용하지 않았다.
- 영수증 이미지는 sha256 `content_hash`를 저장하고 같은 지점/날짜의 완전히 동일한 이미지는 OCR을 다시 돌리지 않는다. 업로드는 25MP 초과 이미지를 거부한다. `receipt_ocr_corrections`에는 OCR 미리채움 값과 사람 확정값이 다를 때만 숫자 차이를 기록한다(원문/카드번호 없음, 보관 1년).
- `ocr_agent.py`는 **기본 v5**(2026-12-21 사용자 지시로 전환). 롤백은 환경변수 `OCR_REC_VERSION=v4`. 첫 실행 시 v5 모델 다운로드가 있다. 실제 영수증 인식 품질이 나쁘면 v4로 롤백하고 사용자에게 보고.
- 로컬 SQLite 테스트는 `DATABASE_URL= QR_DB_PATH=<temp> python -m pytest -q` 형태로 실행해야 한다. 이렇게 하면 외부 DB 없이 빠르게 전체 테스트가 가능하다.

## rollup dirty 재처리 독립 경로 확보 (2026-12-17 완료)

- 원인: 롤업은 `sync-sales-latest` 성공 시에만 편승 실행되는 구조였고, 판매/결제 수신 크론 4개(`sync-sales-latest`/`sync-sales-records`/`sync-payment-latest`/`sync-payment-records`)가 2026-12-16 17:39 KST에 크론 관리 페이지에서 꺼지면서 롤업 실행 경로 자체가 소멸해 `rollup_dirty_month` 2026-12가 2일간 미처리로 남았었다.
- 조치: 밀린 2026-12는 로컬에서 `rollup_months`를 직접 실행해 처리 완료(processed_at 2026-12-17). 코드는 `_rollup_dirty_quietly()` 헬퍼를 추가해 ①`sync-raw-inventory`(15분, 실행 검증됨)가 dirty 월만 재처리, ②`cleanup-old-data`(매일, 실행 검증됨)가 dirty+현재/직전 월을 재계산, ③`sync-sales-records` 성공 시에도 편승 실행하도록 바꿨다. 판매 크론이 꺼져 있거나 실패해도 dirty 월이 영구 미처리로 남지 않는다.
- 참고: 구매 롤업은 dirty 표시 경로가 없어(판매만 `mark_sales_rollup_dirty`) 현재/직전 월 안전망 재계산에 의존한다. 과거 월 구매 원본이 수정되면 수동으로 `/api/cron/rollup-monthly-actuals?months=YYYY-MM` 호출이 필요하다.
- 판매/결제 수신 크론 중단 상태는 사용자가 인지하고 있으며 후속 작업 목록에서 제외하기로 했다(2026-12-21 사용자 지시).
- **판매·구매 수신 폴백 복구(2026-12-24)**: PC exporter가 개인정보를 소스에서 제거한다(판매 고객명, 구매 담당자·메모 전부 빈값 — 서버 파서는 고객명 선택사항/담당자·메모 미사용이라 영향 없음). export 직후 PC가 소비 크론(sync-sales-latest / sync-purchase-records)을 직접 트리거해 외부 스케줄러 무관하게 즉시 적재된다. sync-sales-latest는 system_settings에서 on으로 복구. 판매는 rolling14 하루 1회 수집. 참고: 고객명이 아예 안 오므로 신규 판매행의 customer_name_hash도 비어 있다 — 고객 기반 매칭 분석은 신규 행에서 불가.

## 유령 스캔 구조적 차단 + 연속 스캔 속도 제한 (2026-12-18, 0ded46a/b33f593 계열 — push 보류)

- `/scan` GET은 절대 재고를 바꾸지 않는다. 1회용 토큰만 발급하고, 실제 반영은 `POST /scan/confirm`에서 토큰 원자 소진(DELETE...RETURNING) + pg advisory lock(`scanq|{branch_code}` 지점 단위) + 반영 직전 중복/속도/심야 재검사를 통과해야 한다.
- 프리페치/미리보기 헤더(Sec-Purpose/Purpose/X-Purpose/X-moz)는 503 거부. 확인 화면은 reason='apply'일 때만 JS 자동 POST하고 dup/night/speed는 사람 확인(탭) 화면이다.
- `SCAN_SPEED_LIMIT_SECONDS = 2`: 같은 지점+IP에서 서로 다른 품목이 2초 안에 연속 반영되면 기계 재생(탭 일괄 복원) 의심 — 사람은 다른 QR 조준에 물리적으로 2초 이상 걸린다. 근거: 김해점 05:56 서로 다른 4개 품목 1초 간격 유령 버스트. 같은 품목 연속은 중복 검사(1분)가 담당하고 dup 사유가 우선한다. QR 시트 고속 입고 운영이 생기면 이 값/로직 재검토 필요.
- reason 값: apply(정상 자동) / dup(1분 내 동일 품목) / speed(연속 속도) / night(심야 00~06시). scan_view_log outcome도 SPEED_PROMPT/CONFIRM_SPEED_SKIP 추가.
- 레거시 POST /scan은 `LEGACY_POST_SCAN_ENABLED=True` + 서명 필수로 잠겨 있고, scan_view_log에 LEGACY_UNSIGNED_SCAN 실사용이 14일간 0건이면 False로 바꿔 410 처리 예정. SCAN_SERVICE_MARKER="2"로 신/구 트래픽 구분.
- scan_pending_confirm 고아 토큰은 cleanup-old-data가 1일 후 삭제한다.



## 계정/보안 관리 병합 + 칼럼 너비 저장 근본 수정 (2026-12-21)

- `/master/branch-manage`를 `/master/security`에 아코디언(기본 닫힘)으로 병합 — 콘텐츠는 `_branch_manage_content(user)`가 공유하고 기존 URL도 유지된다. 마스터 메뉴 카드는 "계정/보안 관리"로 통합, 하단 보안 메뉴에 "지점 관리" 추가. 보안 페이지 진입은 security 또는 branch-manage 권한 중 하나로 완화.
- `/my-security` 폐기 기기는 기본 숨김 + 토글 버튼.
- 칼럼 너비 저장 근본 수정: 숨김 칼럼(display:none)은 offsetWidth가 0이라 저장값이 0으로 오염되고 복원 검증이 통째로 실패하던 구조적 결함이 원인이었다. 저장/캡처/마스터 기본값 수집 모두 colgroup fallback 사용, 복원은 깨진 칼럼만 건너뜀. 마스터는 드래그 종료 시 1.5초 디바운스로 서버 기본값 자동 저장(버튼 불필요).
- admin_fi 계정(hq, 팀 무제한) 생성 — stocktake/stocktake-result/daily-stocktake 3개 메뉴만 부여. 운영 DB 직접 생성(2026-12-21).

## 순차 진행 작업 큐 (2026-12-21 사용자 지시 — 세션 시작 시 이 순서대로 다음 미완료 항목 진행)

사용자 지시: "다 전부 별도 세션으로 순차적 진행해서 보고해줘". 각 항목은 독립 세션에서 하나씩 진행하고 완료 시 이 목록에서 상태를 갱신한다. 순서대로 진행한다.

- [x] **1. pyflakes/중복 FastAPI 객체 정리** — 완료(2026-12-21). invalid escape 전수 제거(JS 정규식 8건 — 출력 동일성 보장 변환), f-string 플레이스홀더 없음 6건 제거, 중복 라우트 0건 확인(361개 전부 유일). 미사용 지역변수 29건은 실행 영향 없는 표면 경고이고 우변에 함수 호출이 섞여 있어 일괄 삭제가 위험 — 개별 검토 사항으로 보류(사용자 결정).
- [x] **2. 대형 화면 페이지네이션/lazy loading** — 완료(2026-12-21): **측정 결과 적용 불필요로 종결**. 운영 데이터 기준 지점당 품목 ~151개(재고 목록 최대치), scan-log는 이미 LIMIT 200, sales_records 4.5만 행이지만 렌더링 경로는 전부 날짜/지점 필터 또는 DISTINCT/집계로 제한됨. 무제한 렌더링 페이지 없음. 150행 규모 고정 테이블은 서버 렌더링~200KB로 모바일에서도 무리 없고, 페이지네이션은 오히려 스크롤 탐색 UX를 해쳐 미적용이 정답.
- [ ] **3. CSP 헤더 적용** (가장 큼 — 마지막): inline script가 수백 개라 nonce 방식은 사실상 불가. 현실적 경로: `Content-Security-Policy-Report-Only`로 `script-src 'unsafe-inline'` 베이스라인부터 시작해 보고 수집 → 점진 강화. 또는 script-src만 제외한 CSP(frame-ancestors, object-src 'none', base-uri 'self' 등) 적용 — 이것만으로도 clickjacking/object injection 방어 가치 있음. 적용 전 실기기 확인 필수.
- [ ] **4. Preview 환경 구 DATABASE_URL 정리**: `vercel env rm DATABASE_URL preview` — 단 Preview에서 의도적으로 쓰는 값인지 먼저 확인(Production은 이미 신규). 사용자 승인 후 실행.

각 항목 완료 후: 전체 pytest(`DATABASE_URL= QR_DB_PATH=<temp> python -m pytest -q`) 통과 + `python devmap.py build` + 커밋. push는 배포 트리거라 항목별로 사용자에게 보고 후 결정. 보고서는 HTML로 Downloads에.

## 후속 작업 (2026-12-17 사용자 인계 — 다음 세션에서 진행)

1. ~~**rollup_dirty_month 2026-12 미처리 확인**~~ — 완료(위 섹션 참조).
2. ~~**smallbiz 판매 목록 고객 표시 해시화**~~ — 완료(2026-12-17, smallbiz-app `bfbe3fd`, 운영 배포 `dpl_9ZtVt2Kx1waTAg2K2EfEDVENHwCs` READY). smallbiz는 거래 그룹핑/판매번호/건수 집계를 customer_name_hash로 하고, 화면·CSV에는 해시 앞 8자리 익명 라벨(`고객#XXXXXXXX`)을 표시한다. 고객 검색은 라벨/해시 prefix만 가능(평문 검색은 일치 없음 처리). 카드 결제내역도 같은 라벨이라 교차 대조 가능. smallbiz CHANGELOG 2026-12-17 항목 참조.

## 2026-12-17 2차 점검 세션 인계

- 코드 개발은 사용자의 “최종 보고 후 이행” 지시 때문에 이번 세션에서는 적용하지 않았다. 검증 결과와 외부 조사 상세는 `C:/Users/PETDOC/Downloads/inventory_sync_deep_research_report_20261217.html`에 저장했다.
- **1차 무파괴 hardening 완료(8a55876, 전체 264 passed)**: auto-login은 사용자 지시에 따라 제거가 아니라 매장 IP 락+지점당 1토큰 rotation으로 강화. QR urlencode(`_build_scan_url`), docs 비공개, HSTS, ui-fonts/_mock commonpath 적용. (정정: cleanup `payment_slot_state` cast는 3887b5a에서 이미 True로 수정돼 12-16 배포됐고 실패도 12-15에 멈췄다 — 잔여 작업 아님)

## 2차 보안·안정성 hardening (2026-12-18 완료, 전체 283 passed)

- **유령 스캔 방어**: 심야(00~06시 KST) 스캔과 1분 내 중복 스캔은 즉시 반영 대신 `scan_pending_confirm` 확인 화면(`/scan/dup?token=`, reason=night/dup)으로 유도. 원인은 브라우저 탭 복원/미리보기 재요청 + dup 체크 레이스(커밋 전 동시 요청 통과, 40일간 0~2초 간격 이중반영 250건). `scan_pending_confirm.reason` 컬럼 추가. 회귀: test_scan_ghost_guard.py.
- **CSRF Origin 가드**: `_csrf_origin_guard` 미들웨어 — 세션 쿠키를 쓰는 POST/PUT/DELETE/PATCH에서 Origin(없으면 Referer) host와 요청 Host가 다르면 403. 둘 다 없으면 허용(SameSite 의존). Bearer 인증 크론/포포즈/OCR은 무관.
- **업로드 리소스 제한**: 업로드 상수를 파일 상단으로 이동. 명세서 ZIP은 해제 후 크기/파일수 제한(ZIP bomb 방어), 각 xlsx 업로드 헬퍼에 크기 제한 적용.
- **hq 메뉴 정책(중요 — 동작 변화)**: master 전용 /master 엔드포인트 145개가 strict role 검사 대신 `_master_menu_user(user, key)`를 쓴다. master는 종전대로 전부 접근. hq는 `menu_permission`에 enabled=1 행이 명시적으로 있을 때만 해당 메뉴 접근·표시. **운영에 이미 admin_ops에 부여된 data/survey/branch-manage/notification-settings/webhook-send-log/login-history가 이제 실제로 열린다**(이전엔 엔드포인트가 막고 있어 부여가 작동하지 않았음). 권한 편집 API(`/master/branch-manage/permissions/*`)와 기기 등록코드 발급/폐기(`/master/security/issue-code`, `revoke-device`)는 escalation 방지로 master 전용 유지. hq 공용 메뉴는 `HQ_OPEN_MASTER_MENUS`(preview/statement-check/stocktake/stocktake-result/daily-stocktake/security)로 종전과 동일. 권한 편집 UI는 master 전용 메뉴를 행 없으면 enabled=False로 표시(템플릿 적용 시 대량 부여 방지). `/purchase-history/delete`, `/scan-log/delete*` 등 /master 밖 파괴적 엔드포인트는 master 전용 유지. 회귀: test_master_menu_policy.py.
- **scan 보관 정책 정리**: scan_probe_log는 7일(db_table_catalog 기준 실제 적용), scan_view_log는 포렌식 가치(유령 스캔 조사의 유일한 출처)와 슬림한 행 크기(6.7MB/30일)를 고려해 30일 유지로 결정 — 카탈로그 문구 정정.
- **유령 스캔 2차 — GET 무해화 + 2단계 반영(2026-12-18 추가, 커뮤니티 딥서치 적용)**: `/scan` GET은 더 이상 재고를 바꾸지 않고 scan_pending_confirm 토큰(reason=apply/dup/night)만 발급해 `/scan/dup`으로 보낸다. reason=apply면 확인 화면이 JS 자동 POST(사람 개입 없이 즉시 진행, UX 동일), dup/night는 수동 탭 필요. 실제 반영은 `POST /scan/confirm` 한 곳에서만: 1회용 토큰 원자 소진(DELETE...RETURNING) + pg advisory lock 지점+품번+구분 직렬화 + 반영 직전 중복/심야 재검사. auto 실행이 중복이면 미반영(CONFIRM_DUP_SKIP), 심야면 수동 확인으로 전환(manual=night). prefetch/prerender/preview 헤더(Sec-Purpose/Purpose/X-Purpose/X-moz) 요청은 503 거부 — MDN 명세상 non-2xx는 추측 로딩을 폐기시킴. 미리보기/이탈로 남는 고아 토큰은 cleanup-old-data가 1일 후 삭제. GET /scan/confirm 레거시는 배포 전 열려 있던 확인 화면 호환으로 유지. 근거 자료: Chrome/MDN speculation rules(부수효과는 activation으로), 창고 스캐너 idempotency(device_op_id), NFC 태그 인증의 one-POST-per-tap 패턴.
- **scan rate limit은 구현 보류**: 매장 고정 IP를 직원들이 공유해 정상 최대 61건/일/IP(경기일산점) 관측 — IP 기준 제한은 정상 스캔 차단 위험. 물리적 QR 접근 필요 + 이번 중복/심야 방어로 오남용 대부분 차단됨. QR HMAC 서명 강제(QR_REQUIRE_SIGNATURE=1, 인쇄 QR 교체 후)가 더 효과적인 방어.
- 2026-12-22 기준 발주 로직 3종 수정(부족분 발주·자동 우선, 음수재고 가드, 커버 14/35 고정)과 판매 파서 완화는 전부 main push·배포 완료. 배포 규칙상 push/vercel 실행은 사용자 결정.

## 발주수량 산정 로직 근본 수정 (2026-12-22, 커밋 428ee26 — main push·배포 완료)

- **실효 안전재고 우선순위**: 수동 우선(manual_safety_override) 체크 품목·소모품은 수동값, 그 외 비소모품은 **자동 계산값 우선**(`max(auto, min_safety_qty)`). 수동값은 자동값 상한(×3) 참고용일 뿐 하한이 아니다. 과거에는 `max(수동,자동,최소)`라서 수동값이 전 품목의 영구 하한이었고, override 체크 품목은 0개였다.
- **발주수량 = 부족분**(실효 안전재고 − 현재고)을 MOQ 배수로 올림. 과거에는 실효 안전재고 전량을 발주해 재고 이중 누적. 음수 재고는 부족분에 자동 포함(홀 메움) — 데이터 이상으로 인한 대량 음수(예: 김포 보라실 -4833)는 대량 발주로 이어지므로 검수 시 확인 필요.
- **비소모품 최소 하한 3개 고정**(`NON_CONSUMABLE_MIN_STOCK`). 과거에는 하한=MOQ라 MOQ 105 스톤함이 재고 100인데 105개 발주됐다. MOQ는 발주 단위(올림)로만 사용.
- 운영 미러 검증(2026-12-22): 후보 88→49건. 검증 스크립트는 `_t_tmp/verify_new_order_logic.py`(합성 시나리오), `_t_tmp/dump_live.py`+`run_mirror.py`(운영 미러 — DISTINCT ON을 window function으로 변환하는 프록시 사용).
- 판매내역 수동 입력은 기존 기능 사용: 마스터 → 발주 주기 트래킹 → 판매내역 엑셀 업로드. 고객명 비워도 됨(평문 미저장), 스키마 변경 불필요, 날짜 단위 교체 저장이라 자동 수신 복구 시 자동 정리됨.

## 음수 재고 과다 발주 가드 + 판매 파서 완화 (2026-12-22 추가)

- **음수 재고 가드**(`_neg_stock_data_broken`): 음수 절대값이 `max(실효안전×NEG_STOCK_EXCLUDE_FACTOR(3), NEG_STOCK_EXCLUDE_MIN(30))`을 넘으면 발주 후보에서 제외하고 상태를 "재고 데이터 이상(음수) — 실사 확인 필요"로 표시. 배경: 유비플러스 상류 소모품 재고가 24시간 기계적으로 감소(자동차감 오동작 추정)하고 12-08 이후 교정 배치가 멈춰 보라실 -4833 같은 비현실 값이 됨. 소규모 음수(입고 누락 잡음)는 통과시키고 부족분에 반영하며 사유에 "음수재고 N개 반영" 표기. 실사 후 재고를 바로잡으면 자동 복귀.
- **판매내역 xlsx/csv 파서 고객명 선택화**: 유비플러스 상품판매내역 내보내기 형식에는 고객명 칼럼이 없음. 없어도 업로드 가능(빈값 처리).
- **유비플러스 재고 데이터 이상 증거(조사 결과)**: raw_inventory_history에서 ①동기화 간격마다 1~4개씩 24시간 연속 감소 ②12-04 02:44/12-08 05:15 전 지점 동시 수천 개 점프 후 1회 동기화 만에 원복(상류 데이터가 두 상태를 오감) ③12-09 이후 교정 점프 없음. 보라실·쇼핑백·발도장엽서·종이액자 등 소모품 다수. 사용자가 유비플러스 측 확인+실사 보정 예정.
- 남양주점은 신규 지점이나 사용자 지시로 시스템 온보딩 보류(2026-12-22). raw_inventory에는 존재하나 accounts 미등록. 판매는 서비스(품번 없음) 위주.

## 정기 발주 커버 고정 14/35일 (2026-12-22 추가, d452a2d)

- 정기 발주 자동 안전재고 커버는 **주간 14일/월간 35일 고정** — 매주 화 발주·금 입고로 금→금 순회 + 한 주 건너뛰기 감안(사용자 확정). 과거 기본 7/30일 + 재고 변수(gap) 방식은 폐기.
- **gap(+@, 발주~입고 공백) 보정은 긴급발주(EOD)에만 존재** — `_eod_alert_candidates`의 별도 로직(EOD_BASE_COVER_DAYS + gap). 정기 발주 경로에는 gap 개념이 없으므로 AUTO_SAFETY_MAX_COVER/ARRIVAL_LAG 상수도 삭제됨. detail의 gap_days 필드는 스냅샷 스키마 호환으로 남겨두되 항상 0.
- 미러 영향: 후보 51→71건, "자동 계산값 반영"이 실효 주도 비율로 상승. 참고: 판매일수 <14일이면 자동값 미사용 규칙은 그대로라(예: 광주 러블리 판매 9일/56일) 저회전 품목은 여전히 최소 하한 3개 중심.

## 차주(2026-12-29주) 발주 점검 체크리스트 (2026-12-22 기록 — 점검 완료 후 삭제)

- **12-22 발주 72건 수동 적재**(수기 발주용.xlsx 1건 + 주 발주.xlsx 71건, 10개 지점 37품목) — purchase_records에 '접수' 상태. 입고 후 유비플러스 상태 변경 + 수신 재개 시 같은 키(일시·지점·품명·품번·수량)로 상태만 갱신. **수량·시간을 다르게 입력한 건은 중복 행 가능** — 발주 점검 전 `purchase_records`에서 12-22분 중복/상태 확인.
- **미입고 잔류 주의**: 접수/승인 상태가 남은 품목은 발주 후보에서 자동 제외 — 실입고됐는데 상태 미변경이면 차주 발주 누락.
- **판매 자동수신 중단 중**: 12-16~22는 Sheet1.xlsx로 수동 적재 완료(2,694행). 차주도 꺼져 있으면 발주 전 수동 업로드 선행 필요 — 고객명 칼럼 불필요(파서 완화 배포됨), 날짜 단위 교체라 자동 복구 시 자동 정리.
- **음수재고 17개 행 실사·보정 확인** — 미보정 시 소모품 발주 계속 제외/왜곡. 보정 후 첫 발주량 검증.
- **신규 로직 첫 실운영 주 기준선**: 12-22 미러 기준 후보 71건/약 10,773 입력단위. 과소·과잉 사례 수집해 정책 미조정.
- 자세한 배경은 smallbiz-app `docs/research/30_order_logic_revision_ops_20261222.md` 참조.

## 재고 동기화 파이프라인 상태 (2026-12-23 조사)

- **S3 기본 경로 장애 중(12-16~)**: `sync-raw-inventory`의 S3 CSV URL이 403 Forbidden (12-16부터 480회+). 퍼블릭 읽기가 막혔거나 객체가 없음(비공개 버킷에서 missing key도 403). fallback(PC 직접 push)이 유일한 수신 경로로 동작 중 — PC의 `stock_export.py --post`가 15분마다 SOAP으로 유비플러스 수불부를 뽑아 올린다. S3 경로를 복구할지 폐기할지는 사용자 결정 필요.
- **no_new_data 의미**: 서버는 15분마다 수신을 확인하지만 sha256이 직전 applied와 같으면 `no_new_data`로 스킵하고 `raw_inventory_sync_state.last_synced_at`을 갱신하지 않는다(의도된 설계). 따라서 무변경 기간(야간 등)에는 화면의 동기화 시각이 멈춰 보인다 — 파이프라인 장애가 아니다. 자정에는 증감 카운터(당일 기준)가 리셋되며 해시만 바뀌고 수량은 안 바뀐다.
- **진단 방법**: `external_ingest_receipts`에 15분 주기 수신 기록이 있으면 파이프라인은 살아있는 것. 마지막 applied 시각이 아니라 최신 receipt created_at(상태 무관)을 봐야 한다.
- 이 오인을 막기 위해 메인 재고 화면 카드는 "RAW 마지막 확인"(최신 receipt) + "마지막 재고 변경"(last_synced/uploaded)을 분리 표시한다(2026-12-23).

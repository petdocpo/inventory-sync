# inventory-sync 읽기 전용 조사 결과

조사일시: 2026-12-21 21:15 KST 무렵
비밀값(토큰/키/비밀번호/쿠키)은 확인하더라도 본 문서에 기록하지 않았다.

## 1. Vercel CLI 로그인 여부

- 명령: `vercel whoami`
- 상태: 로그인됨
- 계정 이메일: **미확인** — `whoami` 출력은 이메일 형식이 아니라 계정 식별자 `petdocpo`였다. 이메일은 출력되지 않았다.
- CLI 버전 출력: Vercel CLI 65.12.1

## 2. GitHub CLI 로그인 여부

- 명령: `gh auth status`
- 상태: **미설치** (`gh: command not found`)
- 계정명: 확인 불가

## 3. `.env`, `.env.*`, 설정 파일의 키 이름 존재 여부

값은 조회·기록하지 않았고 키 이름만 기록한다.

| 파일 | 확인된 키 이름 |
|---|---|
| `.env` | `DATABASE_URL`, `PURCHASE_SUPABASE_URL`, `PURCHASE_SUPABASE_ANON_KEY`, `CRON_SECRET`, `PURCHASE_RECORDS_CSV_URL`, `GMAIL_SENDER_ADDRESS`, `GMAIL_APP_PASSWORD`, `PII_HMAC_KEY`, `DEVICE_AUTH_SECRET`, `INVENTORY_SYNC_URL` |
| `.env.local` | `VERCEL_OIDC_TOKEN` |
| `config/settings.env.example` | `RAW_DB_HOST`, `RAW_DB_PORT`, `RAW_DB_NAME`, `RAW_DB_USER`, `RAW_DB_PASSWORD`, `QR_DB_PATH`, `POWER_AUTOMATE_WEBHOOK_URL`, `COMPARE_INTERVAL_MINUTES`, `SERVER_HOST`, `SERVER_PORT` |
| `vercel.json` | `version`, `functions`, `regions`, `routes` |
| `.vercel/repo.json` | `remoteName`, `projects` |

추가 판정:

- `.env`에 `SUPABASE_URL` 키는 없고, 대신 `PURCHASE_SUPABASE_URL`이 있다.
- `.env`에 `SALES_S3_BASE_URL` 키는 없다. 이 이름은 코드 상수로만 확인됐다.
- `config/` 아래에서 확인된 설정 파일은 `config/settings.env.example` 1개였다.

## 4. S3 다운로드 인증 방식

판정: **익명 HTTPS** (S3 직접 다운로드 기준)

근거:

- `main.py:28426` `_fetch_and_process_s3_csv()`가 S3 재고현황 CSV 다운로드 함수다.
- `main.py:28440~28442`에서 `httpx.AsyncClient(timeout=30.0)`를 만들고 `client.get(CSV_URL)`만 호출한다. AWS 서명 헤더, 자격증명, boto3/botocore 사용이 없다.
- `main.py:41677` `_cron_source_default("sync-raw-inventory")`가 S3 HTTPS CSV URL을 반환한다.
- `main.py:41698` `_cron_source_url()`은 사용자 지정 URL 또는 기본 URL 문자열을 그대로 반환한다.
- 조사한 Python 코드에서 `boto3`, `botocore`, `AWS_ACCESS`, `AWS_SECRET` 사용은 발견하지 못했다.

보충: PC fallback 페이로드를 서버에 POST로 올려 소비하는 경로는 존재하지만, 이는 S3 다운로드 인증이 아니라 대체 수신 경로다. 따라서 “S3에서 직접 가져오는 방식” 자체는 익명 HTTPS로 판정한다.

## 5. 마지막 수신 성공 시각

- 로그 스캔 결과: **2026-12-21 21:01:06**
- 근거 파일: `C:\Users\PETDOC\ubiplus\fallback_watchdog.log`
- 판정 근거: 로그 원문은 기록하지 않았고, `sync-raw-inventory`/`stock_export` POST 맥락에서 HTTP 200/OK가 함께 나타난 최신 타임스탬프만 추출했다.
- 스캔 범위: 프로젝트 내부 로그성 파일 27개와 위 fallback 로그 1개, 총 28개. 프로젝트 내부 로그에서는 raw inventory 성공 수신 타임스탬프를 찾지 못했다.

# inventory-sync 점검 findings

조사 대상: company-pc / `C:\Users\PETDOC\inventory-sync`  
조사 방식: 읽기 전용. 비밀값·토큰·쿠키는 출력하거나 기록하지 않았다.

## 1. `vercel whoami` 출력

종료코드: `0`

```text
Vercel CLI 65.12.1
petdocpo
```

참고: PowerShell이 첫 줄을 stderr로 분류해 NativeCommandError 형식이 함께 표시됐지만, 실제 계정 출력 `petdocpo`와 종료코드 0이 확인됐다.

## 2. `gh auth status` 출력

종료코드: `127`

```text
gh: command not found
gh_exit=127
```

추가 존재 확인(내용·토큰 미열람):

- `Get-Command gh`: `NOT_FOUND` (`git`만 `C:\Program Files\Git\cmd\git.exe`)
- `winget list --id GitHub.cli`: 설치 패키지 없음, exit `-1978335212`
- `hosts.yml` 존재 여부: `C:\Users\PETDOC\AppData\Roaming\gh\hosts.yml`, `C:\Users\PETDOC\AppData\Roaming\GitHub CLI\hosts.yml`, `C:\Users\PETDOC\.config\gh\hosts.yml`, `C:\Users\PETDOC\AppData\Local\gh\hosts.yml` 모두 `False`
- `gh.exe` targeted search: `C:\Program Files`, `C:\Program Files (x86)`, `%LOCALAPPDATA%\Programs`, `%LOCALAPPDATA%\Microsoft\WinGet`에서 결과 없음

결론: company-pc에는 GitHub CLI가 설치돼 있지 않고, gh 로그인 설정 파일도 없다.

## 3. inventory-sync 설정 파일의 키 이름 목록(값 제외)

```text
.env = DATABASE_URL, PURCHASE_SUPABASE_URL, PURCHASE_SUPABASE_ANON_KEY, CRON_SECRET, PURCHASE_RECORDS_CSV_URL, GMAIL_SENDER_ADDRESS, GMAIL_APP_PASSWORD, PII_HMAC_KEY, DEVICE_AUTH_SECRET, INVENTORY_SYNC_URL
.env.local = VERCEL_OIDC_TOKEN
config\settings.env.example = RAW_DB_HOST, RAW_DB_PORT, RAW_DB_NAME, RAW_DB_USER, RAW_DB_PASSWORD, QR_DB_PATH, POWER_AUTOMATE_WEBHOOK_URL, COMPARE_INTERVAL_MINUTES, SERVER_HOST, SERVER_PORT
vercel.json = version, functions, regions, routes
.vercel\repo.json = remoteName, projects
```

## 4. S3 다운로드 인증 방식과 코드 근거

결론: 코드상 인증 헤더·AWS SigV4 서명·자격증명 사용 없이 plain HTTPS GET으로 다운로드한다. 접근 가능 여부는 기본 S3 객체의 공개 설정 또는 custom URL이 presigned URL인지에 의존한다.

코드 근거:

- `main.py:28433` — `CSV_URL = _cron_source_url("sync-raw-inventory")`
- `main.py:28435-28438` — PC fallback payload가 있으면 S3 다운로드 대신 fallback 내용 사용
- `main.py:28440-28442` — `httpx.AsyncClient(timeout=30.0)` 생성 후 `client.get(CSV_URL)`, `resp.raise_for_status()`; headers/auth/signature 파라미터 없음
- `main.py:41676-41677` — `sync-raw-inventory` 기본 URL은 hardcoded HTTPS S3 객체 URL
- `main.py:41685-41700` — `system_settings`의 `cron_src:sync-raw-inventory` custom URL이 있으면 우선 사용하고 없으면 기본 URL 사용

## 5. 마지막 수신 성공 시각 로그 근거

검사 파일: `C:\Users\PETDOC\ubiplus\fallback_watchdog.log` (총 17,399줄; 끝 500줄 검사)

```text
17380|[2026-12-22 03:16:04] [sync-raw-inventory] STALE … last_success 1.0h 경과
17383|[2026-12-22 03:16:07]   [post] HTTP 200: {"status":"ok","job":"sync-raw-inventory","target":"latest","bytes":186888}
17384|[2026-12-22 03:16:07]   [result] OK: {'status': 'ok', 'job': 'sync-raw-inventory', 'target': 'latest', 'bytes': 186888}
```

따라서 확인된 마지막 수신 성공 시각은 **2026-12-22 03:16:07**이다.

## 검증 근거

- 최종 원격 PowerShell 조회 세션: `df8b9f4a9e78b418`, 종료코드 `0`, 출력 이벤트 326건
- 로컬 증거 파일: `C:\Users\USER\Downloads\파일럿\inventory_final_probe_output.clean.txt`
- 설치/로그인 흔적 확인 세션: `d6198e95457614a1`

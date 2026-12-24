# lane-result card_d49dd84961

## 결과 서술
# CSP Report-Only 첫 카드 구현 보고

## 결론

완료. 다음 우선순위였던 CSP 헤더 적용을 첫 소형 카드로 분리해, 기존 inline script/style을 깨지 않는 Report-Only 기준선과 위반 report 수집 경로를 구현했다. 프로덕션 배포, 외부 서비스 변경, 운영 DB 변경은 수행하지 않았다.

## 구현 내용

- 모든 앱 응답에 `Content-Security-Policy-Report-Only` 기준선을 추가했다. `object-src 'none'`, `base-uri 'self'`, `frame-ancestors 'self'`, `form-action 'self'`를 포함하고 inline script/style은 현재 구조상 관측용으로 허용한다.
- `POST /api/security/csp-report`를 추가해 legacy `csp-report`와 report-to 배치 형태를 받는다.
- 원문 payload는 저장하지 않고 document/blocked/source URI에서 query와 fragment를 제거한 메타만 `security_csp_reports`에 저장한다. 길이 제한, 숫자 필드 정규화, IP당 분당 30건 고정창 rate limit, 16KB body 제한, 배치 5건 제한을 뒀다.
- `security_csp_reports`를 init 스키마, `db_table_catalog.py` 주석/보관정책, 30일 cleanup-old-data 대상에 연결했다.
- devmap 인덱스를 재생성했다.

## 검증

- targeted pytest `test_security_headers.py`: 4 passed, exit 0.
- 전체 pytest: 300 passed, exit 0.
- `python devmap.py build`: indexed 926 funcs, 368 routes, exit 0.
- 커밋된 diff 기준 `git diff --check`: exit 0.

## 한계/후속

이번 카드는 Report-Only 관측 기반선이다. 실제 enforced CSP 전환은 report 누적 후 inline script/style 및 외부 리소스 허용 범위를 좁히는 후속 카드가 필요하다. Preview DATABASE_URL 정리는 외부 서비스 변경이라 이번 범위에서 제외했다.

## 기계 판독 요약
- schema_version: `pilot-lane-result/1`
- base_sha: `6967b45a8cf691c94f08a548ae23364c57beca54`
- head_sha: `ade224713e6951f7d46eaf75bc4d0c7baee17127`
- instruction_sha256: `609af96271305014deac6e3dc26029c9dc5cafd2910c9ffbc7e6eb210ab88c2d`

## 실행 명령
- `DATABASE_URL= QR_DB_PATH=<temp> python -m pytest -q test_security_headers.py` — exit `0`
- `DATABASE_URL= QR_DB_PATH=<temp> python -m pytest -q (300 passed)` — exit `0`
- `python devmap.py build (indexed 926 funcs, 368 routes)` — exit `0`
- `git diff --check origin/main..HEAD` — exit `0`

## 미결 항목
- 없음

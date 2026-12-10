# AGENTS.md — inventory-sync 작업 규칙

## 배포 (중요)

- **에이전트는 `vercel --prod`를 실행하지 않는다.** 코드 수정·커밋·푸시까지만 하고, 배포 여부는 사용자가 결정한다.
- 이 프로젝트는 **GitHub 연동이 연결돼 있어 `main`에 push하면 Vercel이 자동 배포**한다(`.vercel/repo.json` 참조). 즉 push 자체가 배포를 유발하므로, 배포를 원치 않으면 push도 보류해야 한다. push 없이 배포가 필요하면 사용자가 `vercel --prod`를 직접 실행한다.
- 이유: Vercel **Function Storage**는 배포마다 함수 번들(현재 ~35MB/배포)이 누적 보관되는 과금 항목이다. 배포가 잦을수록 GB 단위로 쌓이며 오래된 배포는 자동 삭제되지 않는다(2026-11에 209개 배포 누적 사례). 오래된 배포 정리가 필요하면 최신 N개만 남기고 삭제한다.
- 배포 전 `.vercelignore`에 불필요 대용량 파일이 포함되지 않는지 확인한다(`_verify_out/`, `_sql_out/`, `*.db` 등은 이미 제외됨).

## 기타

- Python/FastAPI 단일 `main.py`(3만 줄+) + `auth/`, `order_policy.py`, `db.py`. Postgres(Supabase).
- 크론 엔드포인트는 `Authorization: Bearer $CRON_SECRET` 인증, 외부 스케줄러(cron-job.org)가 호출한다.
- 포포즈(smallbiz-app)용 API: `/api/popose/*` — CRON_SECRET Bearer 인증.

## 보류 작업 (사용자 후속 지시 대기)

- `sales_item_alias.match_keyword='키링액자'` — 품번 없는 판매 품명 중 '키링액자'가 포함된 것을 전부 `ACAC01-000001`([아모리펫] 키링 양면 액자)에 묶는 **임시 조치**(2026-12-01). 사용자가 실제 상품 구성을 정리한 뒤 분리 기준을 알려주면 개별 `alias_name` 행으로 분리할 것. 관련 코드: `main.py` init_db 시드부 TODO 주석, `_sales_alias_map`/`_split_sales_rows`.
- 안전재고 커버일수: `AUTO_SAFETY_CYCLE_COVER["weekly"]=14` → 7일 축소 시뮬레이션 결과 ~3% 발주량 감소, 실질 부족 위험 2건 수준(2026-12-01 분석 `_verify_out/_safety_sim.py`). 사용자가 적용 결정 시 상수만 변경.

## 산출물 형식 (사용자 선호)

- **시각 자료·비교 자료·보고서는 캔버스(.canvas.tsx)가 아니라 HTML 파일 또는 이미지로 만든다.** 캔버스는 IDE 안에서만 보여서 사용자가 직접 열어보기 어렵다. HTML은 브라우저에서 바로 열리고 인쇄/공유 가능하다. 저장 위치는 보통 `C:\Users\PETDOC\Downloads\`.

## DB 관리 페이지 (2026-12-10 구현)

- 경로: `/master/db-admin` (마스터 → 기타설정 → DB 관리). 테이블명/쉬운 의미/실제 사용·적재 루트/보관 기한/최근 기준 월 환산 적재량/현재 크기·행수를 라이브 조회한다.
- 테이블 주석·보관정책·적재량 측정 규칙은 `db_table_catalog.py`에 있다. `_verify_out/_db_annotations.py`를 운영 코드용으로 옮긴 것이므로 새 테이블이 생기면 여기에 주석을 추가한다. cleanup-old-data가 참조하는 테이블의 보관일수도 이 파일이 단일 기준이므로 여기만 바꾸면 실제 삭제 주기와 DB 관리 페이지 표시가 함께 바뀐다.
- 적재량은 날짜 컬럼 기준 최근 30일(보관기한이 더 짧으면 그 일수)을 측정해 30일로 환산한다. 기본 캐시 10분(`DB_ADMIN_CACHE_TTL_SECONDS`). 수치는 추정치다.
- 참고: sales_records는 rolling 원본 365일+월별 영구 롤업, purchase_records는 보관 무제한(2026-12-10). scan_view_log/scan_probe_log 7일. purchase_history는 inventory UI가 사용하는 외부 Supabase 원본과 inventory DB의 로컬 테이블이 따로 있어 이중 구조다.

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

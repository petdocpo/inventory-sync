# lane-result card_6ab759aad5

## 결과 서술
# 공개 스캔 rate limit 보고

완료. 무인증 `GET /scan`이 확인 토큰을 무제한 발급하지 않도록 같은 IP의 토큰 발급 유도 응답을 기본 60회/분으로 제한했다. 제한 시 재고 변경과 토큰 발급 없이 429를 반환하고 `RATE_LIMIT`로 관측한다. 운영 배포·외부 서비스 변경·삭제는 없다.

`scan_view_log.viewed_at`을 명시적으로 기록해 제한 판정과 포렌식 시각을 일치시켰다. 토큰 발급으로 이어진 outcome(APPLY/WARN/DUP/SPEED/NIGHT prompt)만 계수해 서명 관측 로그의 이중 기록이 제한을 과하게 만들지 않게 했다.

검증: targeted test 1 passed, 전체 pytest 298 passed, devmap build exit 0, diff check exit 0.

## 기계 판독 요약
- schema_version: `pilot-lane-result/1`
- base_sha: `6967b45a8cf691c94f08a548ae23364c57beca54`
- head_sha: `2e41b9be90e20bc6d2678a893f62a54dfdec9ec4`
- instruction_sha256: `c8e34b0c6a1f8bbd845a813fdea9f753a0f0a8cf5e61f05cc199fefecf1717ff`

## 실행 명령
- `pytest -q test_scan_ghost_guard.py::ScanGhostGuardTest::test_scan_get_rate_limit_blocks_repeat_token_minting` — exit `0`
- `pytest -q (298 passed)` — exit `0`
- `python devmap.py build` — exit `0`
- `git diff --check` — exit `0`

## 미결 항목
- 없음

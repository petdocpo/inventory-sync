"""
devmap.py — inventory-sync 코드베이스 인덱서/검색기 (RAG 지식베이스)

용도: 3만줄+ main.py를 세션마다 다시 읽지 않고, 필요한 부분만 빠르게 찾기 위한
구조 인덱스를 생성·검색한다.

생성:
    python devmap.py build          # docs/devmap/ 아래 인덱스 생성

검색:
    python devmap.py route /scan            # 경로로 라우트 검색 (부분일치)
    python devmap.py fn _split_sales_rows   # 함수 검색: 정의 위치 + 호출자
    python devmap.py table sales_records    # 테이블을 읽/쓰는 함수 목록
    python devmap.py cron                   # 크론 엔드포인트 전체
    python devmap.py noauth                 # 인증 없는 라우트(검토용)
    python devmap.py stats                  # 요약 통계
"""
import ast
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / "docs" / "devmap"
SOURCES = ["main.py", "auth/device.py", "auth/login.py", "order_policy.py", "db.py", "pii.py", "rollup_actuals.py"]

TABLE_RE = re.compile(r"(?:FROM|JOIN|INTO|UPDATE|TABLE)\s+([a-z_][a-z0-9_]*)", re.I)


def parse_file(path):
    src = (ROOT / path).read_text(encoding="utf-8")
    tree = ast.parse(src)
    lines = src.splitlines()
    return src, tree, lines


def funcs_of(tree, fname):
    """모든 함수: 이름, 라인, 크기, 내부 호출, SQL 테이블, 라우트 여부."""
    out = {}
    for node in ast.walk(tree):
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        end = getattr(node, "end_lineno", node.lineno)
        try:
            body = ast.unparse(node)
        except Exception:
            body = ""
        routes = []
        for d in node.decorator_list:
            try:
                s = ast.unparse(d)
            except Exception:
                continue
            m = re.match(r"app\.(get|post|put|delete|patch|api_route)\(\s*['\"]([^'\"]+)['\"]", s)
            if m:
                routes.append({"method": m.group(1).upper(), "path": m.group(2)})
        calls = sorted({c.func.id for c in ast.walk(node)
                        if isinstance(c, ast.Call) and isinstance(c.func, ast.Name)})
        calls += sorted({c.func.attr for c in ast.walk(node)
                         if isinstance(c, ast.Call) and isinstance(c, ast.Call) and isinstance(c.func, ast.Attribute)})
        tables = sorted({t.lower() for t in TABLE_RE.findall(body)
                         if t.lower() not in ("select",)})
        out[node.name] = {
            "name": node.name, "file": fname, "line": node.lineno, "end": end,
            "size": end - node.lineno + 1, "routes": routes, "calls": sorted(set(calls)),
            "tables": tables,
            "async": isinstance(node, ast.AsyncFunctionDef),
            "doc": (ast.get_docstring(node) or "").split("\n")[0][:150],
        }
    return out


def classify_auth(f):
    """핸들러 본문의 인증 패턴 분류."""
    try:
        src_lines = (ROOT / f["file"]).read_text(encoding="utf-8").splitlines()
        body = "\n".join(src_lines[f["line"] - 1: min(f["end"], f["line"] + 120)])
    except Exception:
        return "unknown"
    head = body[:2500]
    if "_popose_auth" in head or "CRON_SECRET" in head or "verify_cron" in head or "_cron_auth" in head or "cron_guard" in head:
        return "cron"
    if "_stmt_master_guard" in head:
        return "master/hq"
    has_session = "get_session" in head
    if not has_session:
        if "session_token" not in head.split("def", 1)[-1][:400]:
            return "none"
        return "review"
    if re.search(r"role\"\]\s*!=\s*\"master\"|role.*master.*branch_type.*hq|is_master", head):
        return "master/hq"
    if "branch" in head and re.search(r"user\[.branch_code.\]", head):
        return "login+branch"
    return "login"


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    all_funcs = {}
    for f in SOURCES:
        if not (ROOT / f).exists():
            continue
        _, tree, _ = parse_file(f)
        for name, info in funcs_of(tree, f).items():
            key = f"{f}:{name}"
            all_funcs[key] = info

    # 역참조: 호출자 맵 (이름 기준 — 동명이 함수는 드묾)
    callers = {}
    for key, info in all_funcs.items():
        for c in info["calls"]:
            callers.setdefault(c, []).append(key)

    # 라우트 인덱스
    routes = []
    for key, info in all_funcs.items():
        for r in info["routes"]:
            routes.append({
                "method": r["method"], "path": r["path"], "handler": info["name"],
                "file": info["file"], "line": info["line"], "size": info["size"],
                "auth": classify_auth(info), "tables": info["tables"],
                "doc": info["doc"],
            })
    routes.sort(key=lambda x: x["line"])

    index = {"funcs": all_funcs, "callers": callers, "routes": routes}
    (OUT / "index.json").write_text(json.dumps(index, ensure_ascii=False), encoding="utf-8")
    write_docs(index)
    print(f"indexed {len(all_funcs)} funcs, {len(routes)} routes -> docs/devmap/")


def write_docs(index):
    funcs, callers, routes = index["funcs"], index["callers"], index["routes"]

    # OVERVIEW.md
    ov = ["# inventory-sync 코드 맵 (자동생성 — `python devmap.py build`)\n"]
    crons = [r for r in routes if r["auth"] == "cron"]
    noauth = [r for r in routes if r["auth"] in ("none", "review")]
    ov.append(f"- 라우트 {len(routes)}개 / 함수 {len(funcs)}개")
    ov.append(f"- 크론 엔드포인트 {len(crons)}개, 인증없음/검토 라우트 {len(noauth)}개\n")
    ov.append("## 파일\n")
    ov.append("| 파일 | 역할 |")
    ov.append("|---|---|")
    ov.append("| main.py | FastAPI 전체 라우트/비즈니스 로직 (3만줄+) |")
    ov.append("| db.py | SQLite/Postgres 겸용 접근 레이어. `?` 플레이스홀더 자동 변환 |")
    ov.append("| auth/device.py | 신뢰기기 등록/검증. trusted_devices 테이블 |")
    ov.append("| auth/login.py | 로그인/세션/IP제한. get_session() |")
    ov.append("| order_policy.py | 발주 정책 계산 |")
    ov.append("| pii.py | 고객명 HMAC-SHA256 해시 |")
    ov.append("| rollup_actuals.py | 월별 장례건수 롤업 |")
    ov.append("| db_table_catalog.py | 테이블 주석/보관기한 단일 기준 |")
    ov.append("\n## 크론 엔드포인트\n")
    ov.append("| 경로 | 핸들러 | 라인 |")
    ov.append("|---|---|---|")
    for r in crons:
        ov.append(f"| {r['path']} | {r['handler']} | main.py:{r['line']} |")
    ov.append("\n## 라우트를 가장 많이 쓰는 테이블\n")
    tcnt = {}
    for r in routes:
        for t in r["tables"]:
            tcnt[t] = tcnt.get(t, 0) + 1
    for t, c in sorted(tcnt.items(), key=lambda x: -x[1])[:15]:
        ov.append(f"- {t}: {c}개 라우트")
    (OUT / "OVERVIEW.md").write_text("\n".join(ov), encoding="utf-8")

    # routes.md — 전체 라우트 표
    rl = ["# 전체 라우트 인덱스\n", "| 메서드 | 경로 | 핸들러 | 위치 | 인증 | 크기 |", "|---|---|---|---|---|---|"]
    for r in routes:
        rl.append(f"| {r['method']} | {r['path']} | {r['handler']} | {r['file']}:{r['line']} | {r['auth']} | {r['size']} |")
    (OUT / "routes.md").write_text("\n".join(rl), encoding="utf-8")

    # tables.md — 테이블별 읽/쓰 함수
    tmap = {}
    for key, info in funcs.items():
        for t in info["tables"]:
            tmap.setdefault(t, []).append(f"{info['name']} ({info['file']}:{info['line']})")
    tl = ["# 테이블별 사용 함수\n"]
    for t in sorted(tmap):
        users = sorted(set(tmap[t]))
        tl.append(f"\n## {t} ({len(users)}개 함수)\n")
        for u in users[:40]:
            tl.append(f"- {u}")
    (OUT / "tables.md").write_text("\n".join(tl), encoding="utf-8")

    # functions.md — 큰 함수/핵심 함수 위주
    fl = ["# 함수 인덱스 (80줄 이상 또는 라우트 핸들러)\n"]
    big = sorted(funcs.values(), key=lambda x: -x["size"])
    fl.append("| 함수 | 위치 | 크기 | 설명 |")
    fl.append("|---|---|---|---|")
    for f in big:
        if f["size"] < 80 and not f["routes"]:
            continue
        fl.append(f"| {f['name']} | {f['file']}:{f['line']} | {f['size']} | {f['doc']} |")
    (OUT / "functions.md").write_text("\n".join(fl), encoding="utf-8")


def load():
    p = OUT / "index.json"
    if not p.exists():
        print("인덱스 없음. `python devmap.py build` 먼저 실행"); sys.exit(1)
    return json.loads(p.read_text(encoding="utf-8"))


def main():
    if len(sys.argv) < 2 or sys.argv[1] == "build":
        build()
        return
    cmd = sys.argv[1]
    idx = load()
    funcs, callers, routes = idx["funcs"], idx["callers"], idx["routes"]

    if cmd == "route" and len(sys.argv) > 2:
        q = sys.argv[2]
        for r in routes:
            if q in r["path"]:
                print(f"{r['method']} {r['path']}  →  {r['handler']}  {r['file']}:{r['line']}  [{r['auth']}] ({r['size']}줄)")
                if r["tables"]:
                    print(f"   tables: {', '.join(r['tables'][:12])}")
    elif cmd == "fn" and len(sys.argv) > 2:
        q = sys.argv[2]
        for key, f in funcs.items():
            if q.lower() in f["name"].lower():
                print(f"{f['name']}  {f['file']}:{f['line']}~{f['end']} ({f['size']}줄)  {f['doc']}")
                if f["tables"]:
                    print(f"   tables: {', '.join(f['tables'][:12])}")
                c = sorted(set(callers.get(f["name"], [])))
                if c:
                    print(f"   호출자: {', '.join(x.split(':')[1] for x in c[:15])}")
    elif cmd == "table" and len(sys.argv) > 2:
        q = sys.argv[2].lower()
        for key, f in funcs.items():
            if q in f["tables"]:
                print(f"{f['name']}  {f['file']}:{f['line']}  ({f['size']}줄)")
    elif cmd == "cron":
        for r in routes:
            if r["auth"] == "cron":
                print(f"{r['method']} {r['path']}  {r['file']}:{r['line']}")
    elif cmd == "noauth":
        for r in routes:
            if r["auth"] in ("none", "review"):
                print(f"{r['method']} {r['path']}  {r['handler']}  {r['file']}:{r['line']}  [{r['auth']}]")
    elif cmd == "stats":
        print(f"funcs={len(funcs)} routes={len(routes)}")
        from collections import Counter
        print(Counter(r["auth"] for r in routes))
    else:
        print(__doc__)


if __name__ == "__main__":
    main()

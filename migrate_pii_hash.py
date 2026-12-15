"""고객명 HMAC-SHA256 해시 마이그레이션.

1단계: python migrate_pii_hash.py backfill
  - 해시 컬럼을 추가하고 기존 평문으로부터 HMAC을 백필한다.
  - 평문 삭제와 JSON 치환은 복구 불가이므로 사용자 승인 후에만 실행한다.

옵션:
  python migrate_pii_hash.py verify     — 백필/잔여 평문 상태만 출력
  python migrate_pii_hash.py sanitize-json --yes  — JSON 스냅샷 속 고객명을 해시로 치환(복구 불가)
  python migrate_pii_hash.py scrub-plaintext --yes — 테이블 평문 컬럼 공백화(복구 불가)
"""
import argparse
import json
import sys

from dotenv import load_dotenv
load_dotenv()

from db import get_conn, USE_POSTGRES  # noqa: E402
from pii import customer_hmac, pii_key_configured  # noqa: E402

TABLES = (
    ("payment_records", "customer_name", "customer_name_hash"),
    ("sales_records", "customer_name", "customer_name_hash"),
    ("closing_cash_lines", "customer", "customer_hash"),
)


def add_columns(conn):
    for table, _name_col, hash_col in TABLES:
        if USE_POSTGRES:
            conn.execute(f"ALTER TABLE IF EXISTS {table} ADD COLUMN IF NOT EXISTS {hash_col} TEXT")
        else:
            exists = conn.execute("SELECT name FROM sqlite_master WHERE type='table' AND name=?", (table,)).fetchone()
            if exists:
                cols = {r[1] for r in conn.execute(f"PRAGMA table_info({table})").fetchall()}
                if hash_col not in cols:
                    conn.execute(f"ALTER TABLE {table} ADD COLUMN {hash_col} TEXT")
    conn.commit()


def _write_updates(conn, table, hash_col, updates):
    if not updates:
        return
    sql = f"UPDATE {table} SET {hash_col}=%s WHERE id=%s" if USE_POSTGRES else f"UPDATE {table} SET {hash_col}=? WHERE id=?"
    if USE_POSTGRES:
        import psycopg2.extras
        cur = conn.raw.cursor()
        psycopg2.extras.execute_batch(cur, sql, updates, page_size=1000)
        cur.close()
    else:
        conn.raw.executemany(sql, updates)


def backfill(conn):
    add_columns(conn)
    stats = {}
    for table, name_col, hash_col in TABLES:
        rows = conn.execute(
            f"SELECT id, {name_col} AS nm, {hash_col} AS hv FROM {table} WHERE {name_col} IS NOT NULL AND {name_col}<>''"
        ).fetchall()
        updates = []
        for r in rows:
            digest = customer_hmac(r["nm"])
            if digest and digest != (r["hv"] or ""):
                updates.append((digest, int(r["id"])))
        for start in range(0, len(updates), 5000):
            _write_updates(conn, table, hash_col, updates[start:start + 5000])
            conn.commit()
            print(f"{table}: {min(start + 5000, len(updates))}/{len(updates)} backfilled")
        stats[table] = {"plain_rows": len(rows), "updated": len(updates)}
    return stats


def verify(conn):
    out = {}
    for table, name_col, hash_col in TABLES:
        row = conn.execute(
            f"SELECT COUNT(*) AS total, "
            f"SUM(CASE WHEN {name_col} IS NOT NULL AND {name_col}<>'' THEN 1 ELSE 0 END) AS plain_rows, "
            f"SUM(CASE WHEN {hash_col} IS NOT NULL AND {hash_col}<>'' THEN 1 ELSE 0 END) AS hash_rows "
            f"FROM {table}"
        ).fetchone()
        out[table] = dict(row)
    # JSON 페이로드에 실제 평문 값이 남아 있는지 센다. 빈 customer_name 키는 신규 포맷에도 남으므로 키 존재만 보지 않는다.
    try:
        cnt = 0
        for rr in conn.execute("SELECT payload_json FROM payment_day_snapshots WHERE payload_json LIKE ?", ("%customer_name%",)).fetchall():
            try:
                payload = json.loads(rr["payload_json"] or "[]")
            except Exception:
                continue
            if any(isinstance(x, dict) and str(x.get("customer_name") or "").strip() for x in (payload if isinstance(payload, list) else [])):
                cnt += 1
        out["payment_day_snapshots_with_plaintext"] = cnt
    except Exception:
        pass
    try:
        cnt = 0
        for rr in conn.execute("SELECT snapshot_json FROM closing_saves WHERE snapshot_json LIKE ?", ("%customer_name%",)).fetchall():
            try:
                snap = json.loads(rr["snapshot_json"] or "{}")
            except Exception:
                continue
            if any(isinstance(x, dict) and str(x.get("customer_name") or "").strip() for x in (snap.get("payment_rows") or [])):
                cnt += 1
        out["closing_saves_with_plaintext"] = cnt
    except Exception:
        pass
    return out


def sanitize_json(conn):
    """JSON 스냅샷 속 고객명 평문을 해시로 치환한다. 복구 불가."""
    changed = {"payment_day_snapshots": 0, "closing_saves": 0}
    rows = conn.execute("SELECT id, payload_json FROM payment_day_snapshots WHERE payload_json LIKE ?", ("%customer_name%",)).fetchall()
    for r in rows:
        try:
            payload = json.loads(r["payload_json"] or "[]")
        except Exception:
            continue
        dirty = False
        for item in payload if isinstance(payload, list) else []:
            if isinstance(item, dict) and item.get("customer_name"):
                hv = customer_hmac(item.get("customer_name"))
                if hv:
                    item["customer_name_hash"] = hv
                item["customer_name"] = ""
                dirty = True
        if dirty:
            conn.execute("UPDATE payment_day_snapshots SET payload_json=? WHERE id=?",
                         (json.dumps(payload, ensure_ascii=False, separators=(",", ":")), int(r["id"])))
            changed["payment_day_snapshots"] += 1
    conn.commit()
    rows = conn.execute("SELECT id, snapshot_json FROM closing_saves WHERE snapshot_json LIKE ?", ("%customer_name%",)).fetchall()
    trigger_disabled = False
    if USE_POSTGRES and rows:
        # closing_saves는 수정 금지 트리거가 있지만, 개인정보 원문 제거만 예외적으로 허용하고 즉시 다시 활성화한다.
        conn.execute("ALTER TABLE closing_saves DISABLE TRIGGER trg_closing_saves_no_update")
        trigger_disabled = True
    for r in rows:
        try:
            snap = json.loads(r["snapshot_json"] or "{}")
        except Exception:
            continue
        dirty = False
        for item in snap.get("payment_rows") or []:
            if isinstance(item, dict) and item.get("customer_name"):
                hv = customer_hmac(item.get("customer_name"))
                if hv:
                    item["customer_name_hash"] = hv
                item["customer_name"] = ""
                dirty = True
        if dirty:
            conn.execute("UPDATE closing_saves SET snapshot_json=? WHERE id=?",
                         (json.dumps(snap, ensure_ascii=False, separators=(",", ":")), int(r["id"])))
            changed["closing_saves"] += 1
    if trigger_disabled:
        conn.execute("ALTER TABLE closing_saves ENABLE TRIGGER trg_closing_saves_no_update")
    conn.commit()
    return changed


def scrub_plaintext(conn):
    stats = {}
    for table, name_col, hash_col in TABLES:
        conn.execute(
            f"UPDATE {table} SET {name_col}='' WHERE {name_col} IS NOT NULL AND {name_col}<>'' "
            f"AND {hash_col} IS NOT NULL AND {hash_col}<>''"
        )
        stats[table] = "scrubbed where hash present"
    conn.commit()
    return stats


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("action", choices=["backfill", "verify", "sanitize-json", "scrub-plaintext"])
    ap.add_argument("--yes", action="store_true")
    args = ap.parse_args()
    if not pii_key_configured():
        print("PII_HMAC_KEY가 설정되지 않았습니다. 작업을 중단합니다.", file=sys.stderr)
        return 2
    conn = get_conn()
    try:
        if args.action == "backfill":
            print(backfill(conn))
        elif args.action == "verify":
            print(verify(conn))
        elif args.action == "sanitize-json":
            if not args.yes:
                print("복구 불가 작업입니다. --yes 필요", file=sys.stderr)
                return 2
            print(sanitize_json(conn))
        elif args.action == "scrub-plaintext":
            if not args.yes:
                print("복구 불가 작업입니다. --yes 필요", file=sys.stderr)
                return 2
            print(scrub_plaintext(conn))
    finally:
        conn.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

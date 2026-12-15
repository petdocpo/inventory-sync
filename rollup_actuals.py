# -*- coding: utf-8 -*-
"""월별 영구 집계(rollup) — 원본 sales/purchase 보관기간과 무관하게 예산 실적을 보존한다.

원본 테이블은 365일 보관 정책으로 줄이고, 이 모듈의 월별 집계는 삭제하지 않는다.
집계는 현재 월/직전 월을 매일 다시 계산하고, 원본 재업로드로 dirty 표시된 월을 추가 계산한다.
"""
from datetime import datetime, timedelta

from db import get_conn

CASE_RULE_VERSION = "proxy-v1"


def _now_iso():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def ensure_rollup_tables(conn):
    conn.execute("""
        CREATE TABLE IF NOT EXISTS monthly_purchase_actual (
            year_month TEXT NOT NULL,
            branch_name TEXT NOT NULL,
            item_code TEXT NOT NULL DEFAULT '',
            item_name TEXT NOT NULL DEFAULT '',
            vendor TEXT NOT NULL DEFAULT '',
            purchase_qty REAL DEFAULT 0,
            purchase_amt REAL DEFAULT 0,
            source_rows INTEGER DEFAULT 0,
            computed_at TEXT,
            UNIQUE(year_month, branch_name, item_code, item_name, vendor)
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS monthly_sales_actual (
            year_month TEXT NOT NULL,
            branch_name TEXT NOT NULL,
            item_code TEXT NOT NULL DEFAULT '',
            item_name TEXT NOT NULL DEFAULT '',
            gross_qty REAL DEFAULT 0,
            negative_qty REAL DEFAULT 0,
            net_qty REAL DEFAULT 0,
            unit_cost_at_calc REAL DEFAULT 0,
            sales_cost REAL DEFAULT 0,
            source_rows INTEGER DEFAULT 0,
            computed_at TEXT,
            UNIQUE(year_month, branch_name, item_code, item_name)
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS monthly_branch_case_actual (
            year_month TEXT NOT NULL,
            branch_name TEXT NOT NULL,
            case_count_proxy INTEGER DEFAULT 0,
            corrected_case_count INTEGER,
            case_rule_version TEXT,
            computed_at TEXT,
            UNIQUE(year_month, branch_name)
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS rollup_dirty_month (
            year_month TEXT PRIMARY KEY,
            reason TEXT,
            requested_at TEXT,
            processed_at TEXT
        )
    """)
    conn.commit()


def _ensure():
    conn = get_conn()
    try:
        ensure_rollup_tables(conn)
    finally:
        conn.close()


def mark_rollup_dirty(year_months, reason="manual"):
    """재계산이 필요한 월을 dirty로 표시한다. 실패해도 원본 적재를 막지 않는다."""
    months = sorted({str(m)[:7] for m in (year_months or []) if str(m)[:7]})
    if not months:
        return
    now = _now_iso()
    try:
        conn = get_conn()
        try:
            ensure_rollup_tables(conn)
            for ym in months:
                conn.execute("""
                    INSERT INTO rollup_dirty_month (year_month, reason, requested_at, processed_at)
                    VALUES (?, ?, ?, NULL)
                    ON CONFLICT (year_month) DO UPDATE SET
                      reason=excluded.reason,
                      requested_at=excluded.requested_at,
                      processed_at=NULL
                """, (ym, str(reason or "")[:100], now))
            conn.commit()
        finally:
            conn.close()
    except Exception:
        pass


def mark_sales_rollup_dirty(sale_dates, reason="sales_upload"):
    mark_rollup_dirty({str(d)[:7] for d in (sale_dates or [])}, reason)


def _item_cost_map(conn):
    rows = conn.execute("""
        SELECT item_code, purchase_price
        FROM product_master
        WHERE item_code IS NOT NULL AND item_code <> ''
        ORDER BY item_code, id
    """).fetchall()
    out = {}
    for r in rows:
        code = str(r["item_code"] or "")
        if not code or code in out:
            continue
        try:
            out[code] = float(r["purchase_price"] or 0)
        except Exception:
            out[code] = 0.0
    return out


def _delete_month(conn, ym):
    conn.execute("DELETE FROM monthly_purchase_actual WHERE year_month=?", (ym,))
    conn.execute("DELETE FROM monthly_sales_actual WHERE year_month=?", (ym,))
    conn.execute("DELETE FROM monthly_branch_case_actual WHERE year_month=?", (ym,))


def recompute_month(conn, ym):
    """한 월의 구매/판매/건수 롤업을 통째로 재계산한다."""
    now = _now_iso()
    # product_master는 다른 동기화 작업이 스키마/내용을 갱신할 수 있으므로
    # 롤업 테이블에 쓰기 잠금을 잡기 전에 먼저 읽는다(데드락 완화).
    cost_map = _item_cost_map(conn)
    _delete_month(conn, ym)

    # 구매 실적: 입고만 인정. 2026-12-04 재동기화 사고형태(분 단위 일시·품목·수량·금액 동일)는 1건만 인정.
    purch_rows = conn.execute("""
        SELECT ym, branch_name, item_code, item_name, vendor,
               SUM(quantity) purchase_qty, SUM(total_price) purchase_amt, COUNT(*) source_rows
        FROM (
            SELECT DISTINCT substr(purchase_datetime,1,7) ym,
                   branch_name, vendor, item_code, item_name,
                   substr(purchase_datetime,1,16) purchase_minute,
                   quantity, total_price
            FROM purchase_records
            WHERE status='입고' AND substr(purchase_datetime,1,7)=?
        ) x
        GROUP BY ym, branch_name, item_code, item_name, vendor
    """, (ym,)).fetchall()
    for r in purch_rows:
        conn.execute("""
            INSERT INTO monthly_purchase_actual
            (year_month, branch_name, item_code, item_name, vendor,
             purchase_qty, purchase_amt, source_rows, computed_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (ym, r["branch_name"] or "", r["item_code"] or "", r["item_name"] or "",
              r["vendor"] or "", float(r["purchase_qty"] or 0), float(r["purchase_amt"] or 0),
              int(r["source_rows"] or 0), now))

    # 판매 실적: 양수/음수를 따로 남기고 순수량도 저장한다. 원가는 계산 시점 값으로 고정.
    sales_rows = conn.execute("""
        SELECT substr(sale_date,1,7) ym, branch_name, item_code, item_name,
               SUM(CASE WHEN quantity > 0 THEN quantity ELSE 0 END) gross_qty,
               SUM(CASE WHEN quantity < 0 THEN -quantity ELSE 0 END) negative_qty,
               SUM(quantity) net_qty,
               COUNT(*) source_rows
        FROM sales_records
        WHERE substr(sale_date,1,7)=?
        GROUP BY 1,2,3,4
    """, (ym,)).fetchall()
    for r in sales_rows:
        code = r["item_code"] or ""
        unit_cost = float(cost_map.get(code, 0.0) or 0.0)
        net_qty = float(r["net_qty"] or 0)
        conn.execute("""
            INSERT INTO monthly_sales_actual
            (year_month, branch_name, item_code, item_name,
             gross_qty, negative_qty, net_qty, unit_cost_at_calc, sales_cost,
             source_rows, computed_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (ym, r["branch_name"] or "", code, r["item_name"] or "",
              float(r["gross_qty"] or 0), float(r["negative_qty"] or 0), net_qty,
              unit_cost, net_qty * unit_cost, int(r["source_rows"] or 0), now))

    # 장례 건수: 현재 화면과 동일한 proxy(날짜+고객명 해시). 보정 규칙은 별도 버전으로 추가한다.
    case_rows = conn.execute("""
        SELECT substr(sale_date,1,7) ym, branch_name,
               COUNT(DISTINCT sale_date || '|' || COALESCE(customer_name_hash,'')) case_count
        FROM sales_records
        WHERE substr(sale_date,1,7)=?
        GROUP BY 1,2
    """, (ym,)).fetchall()
    for r in case_rows:
        conn.execute("""
            INSERT INTO monthly_branch_case_actual
            (year_month, branch_name, case_count_proxy, corrected_case_count,
             case_rule_version, computed_at)
            VALUES (?, ?, ?, NULL, ?, ?)
        """, (ym, r["branch_name"] or "", int(r["case_count"] or 0),
              CASE_RULE_VERSION, now))

    return {
        "purchase_rows": len(purch_rows),
        "sales_rows": len(sales_rows),
        "case_rows": len(case_rows),
    }


def rollup_months(months=None, include_safety=True):
    """지정 월 또는 dirty+현재/직전 월을 재계산한다.

    months: ['YYYY-MM', ...] 또는 'YYYY-MM,YYYY-MM'
    include_safety: 지정 월이 없을 때 현재/직전 월을 항상 포함.
    """
    _ensure()
    if isinstance(months, str):
        months = [m.strip() for m in months.split(",") if m.strip()]
    target = sorted({str(m)[:7] for m in (months or []) if len(str(m)) >= 7})

    conn = get_conn()
    try:
        ensure_rollup_tables(conn)
        if not target:
            rows = conn.execute(
                "SELECT year_month FROM rollup_dirty_month WHERE processed_at IS NULL"
            ).fetchall()
            target = sorted({r["year_month"] for r in rows})
            if include_safety:
                now = datetime.now()
                target.extend([now.strftime("%Y-%m"), (now.replace(day=1) - timedelta(days=1)).strftime("%Y-%m")])
                target = sorted(set(target))
        result = {"months": {}, "status": "ok"}
        for ym in target:
            try:
                result["months"][ym] = recompute_month(conn, ym)
                conn.execute(
                    "UPDATE rollup_dirty_month SET processed_at=? WHERE year_month=?",
                    (_now_iso(), ym))
                conn.commit()
            except Exception as e:
                conn.rollback()
                # 동시 동기화와의 짧은 잠금 충돌은 한 번 재시도한다.
                if "deadlock detected" in str(e).lower() or "lock timeout" in str(e).lower():
                    try:
                        import time
                        time.sleep(2)
                        result["months"][ym] = recompute_month(conn, ym)
                        conn.execute(
                            "UPDATE rollup_dirty_month SET processed_at=? WHERE year_month=?",
                            (_now_iso(), ym))
                        conn.commit()
                        result["months"][ym]["retried"] = True
                        continue
                    except Exception as e2:
                        conn.rollback()
                        e = e2
                result["months"][ym] = {"error": str(e)[:300]}
                result["status"] = "partial_error"
        return result
    finally:
        conn.close()

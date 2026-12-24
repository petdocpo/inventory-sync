# SQLite 미러에서 실제 함수 실행 — env는 import 전에 설정
import sys, os, asyncio, re, pickle
os.environ["DATABASE_URL"] = ""
os.environ["QR_DB_PATH"] = os.path.abspath("_t_tmp/mirror.db")
if os.path.exists(os.environ["QR_DB_PATH"]):
    os.remove(os.environ["QR_DB_PATH"])
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import main_old as main
from db import get_conn

data = pickle.load(open("_t_tmp/live_dump.pkl", "rb"))
def _v(x):
    from decimal import Decimal
    import datetime as _dt
    if isinstance(x, Decimal):
        return float(x)
    if isinstance(x, _dt.datetime):
        return x.isoformat(sep=" ")
    if isinstance(x, _dt.date):
        return x.isoformat()
    if isinstance(x, bool):
        return int(x)
    return x
for _k in data:
    data[_k] = [{kk: _v(vv) for kk, vv in row.items()} for row in data[_k]]
conn = get_conn()
conn.execute("CREATE TABLE IF NOT EXISTS product_master (id INTEGER PRIMARY KEY, branch_name TEXT, category TEXT, item_name TEXT, item_code TEXT, lead_time_days INTEGER, supplier TEXT, moq INTEGER, is_consumable INTEGER, order_excluded INTEGER, min_safety_qty INTEGER, order_cycle TEXT, order_excluded_auto INTEGER, manual_safety_override INTEGER, purchase_unit_qty INTEGER)")
conn.execute("CREATE TABLE IF NOT EXISTS safety_stock (id INTEGER PRIMARY KEY, branch_name TEXT, item_name TEXT, item_code TEXT, qty INTEGER, moq INTEGER, safety_qty INTEGER)")
conn.execute("CREATE TABLE IF NOT EXISTS purchase_records (id INTEGER PRIMARY KEY AUTOINCREMENT, branch_name TEXT, item_name TEXT, item_code TEXT, status TEXT, purchase_datetime TEXT, quantity REAL)")
conn.execute("CREATE TABLE IF NOT EXISTS sales_records (id INTEGER PRIMARY KEY AUTOINCREMENT, sale_date TEXT, sale_datetime TEXT, branch_name TEXT, customer_name TEXT, customer_name_hash TEXT, item_name TEXT, item_code TEXT, quantity INTEGER, created_at TEXT)")
conn.execute("CREATE TABLE IF NOT EXISTS purchase_order_monthly_exception (id INTEGER PRIMARY KEY AUTOINCREMENT, item_code TEXT, item_name TEXT, branch_code TEXT)")
conn.execute("CREATE TABLE IF NOT EXISTS system_settings (key TEXT PRIMARY KEY, value TEXT)")

for r in data["pm"]:
    conn.execute("INSERT INTO product_master (id,branch_name,category,item_name,item_code,lead_time_days,supplier,moq,is_consumable,order_excluded,min_safety_qty,order_cycle,manual_safety_override,purchase_unit_qty) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
        (r.get('id'),r.get('branch_name'),r.get('category'),r.get('item_name'),r.get('item_code'),r.get('lead_time_days'),r.get('supplier'),r.get('moq'),r.get('is_consumable'),r.get('order_excluded'),r.get('min_safety_qty'),r.get('order_cycle'),r.get('manual_safety_override'),r.get('purchase_unit_qty')))
for r in data["ss"]:
    conn.execute("INSERT INTO safety_stock (id,branch_name,item_name,item_code,qty,moq) VALUES (?,?,?,?,?,?)",
        (r.get('id'),r.get('branch_name'),r.get('item_name'),r.get('item_code'),r.get('qty'),r.get('moq')))
for r in data["pr"]:
    conn.execute("INSERT INTO purchase_records (branch_name,item_name,item_code,status,purchase_datetime,quantity) VALUES (?,?,?,?,?,?)",
        (r.get('branch_name'),r.get('item_name'),r.get('item_code'),r.get('status'),r.get('purchase_datetime'),r.get('quantity')))
for r in data["sr"]:
    conn.execute("INSERT INTO sales_records (sale_date,sale_datetime,branch_name,customer_name,item_name,item_code,quantity) VALUES (?,?,?,?,?,?,?)",
        (r.get('sale_date'),r.get('sale_datetime'),r.get('branch_name'),'',r.get('item_name'),r.get('item_code'),r.get('quantity')))
for r in data["me"]:
    conn.execute("INSERT INTO purchase_order_monthly_exception (item_code,item_name,branch_code) VALUES (?,?,?)",
        (r.get('item_code'),r.get('item_name'),r.get('branch_code')))
for r in data["settings"]:
    conn.execute("INSERT OR REPLACE INTO system_settings (key,value) VALUES (?,?)", (r.get('key'),r.get('value')))
conn.execute("DELETE FROM accounts")
for r in data["ac"]:
    conn.execute("INSERT INTO accounts (login_id,password,role,branch_code,branch_name,branch_type,team) VALUES (?,?,?,?,?,?,?)",
        (r.get('login_id'),'x','branch',r.get('branch_code'),r.get('branch_name'),r.get('branch_type'),r.get('team')))
conn.commit(); conn.close()

def _v(x):
    from decimal import Decimal
    import datetime as _dt
    if isinstance(x, Decimal):
        return float(x)
    if isinstance(x, (_dt.datetime, _dt.date)):
        return x.isoformat(sep=' ') if isinstance(x, _dt.datetime) else x.isoformat()
    if isinstance(x, bool):
        return int(x)
    return x

def translate_distinct_on(q):
    m = re.match(r"\s*SELECT\s+DISTINCT\s+ON\s*\(([^)]+)\)\s+(.*?)\s+FROM\s+(.*?)\s+ORDER\s+BY\s+(.*?)\s*$", q, re.S | re.I)
    if not m:
        return q
    keys, cols, tail, order = m.groups()
    return (f"SELECT {cols} FROM (SELECT {cols}, ROW_NUMBER() OVER (PARTITION BY {keys} ORDER BY {order}) AS _rn "
            f"FROM {tail}) WHERE _rn = 1")

class ConnProxy:
    def __init__(self, inner):
        self._inner = inner
    def execute(self, query, params=None):
        q = translate_distinct_on(" ".join(str(query).split()))
        return self._inner.execute(q, params) if params is not None else self._inner.execute(q)
    def __getattr__(self, name):
        return getattr(self._inner, name)

_real_get_conn = main.get_conn
main.get_conn = lambda: ConnProxy(_real_get_conn())

raw_map = {(r["branch_code"], r["item_code"]): (r["quantity"] or 0) for r in data["raw"]}

result = asyncio.run(main._compute_purchase_order_candidates(
    run_dormant_sweep=False, as_of_date="2026-12-22", raw_map_override=raw_map))

cands = result["weekly"] + result["monthly"]
print('=== 신규 로직 결과 (2026-12-22 기준, 운영 미러) ===')
print('발주 후보 수:', len(cands), '(주간', len(result["weekly"]), '/ 월간', len(result["monthly"]), ')')
print('총 발주 수량(내부):', sum(c["final_qty"] for c in cands))

for code, label in (("CSST01-000033", "다담스톤함"), ("CSST01-000043", "스톤함유리")):
    for d in [x for x in result["auto_detail"] if x["item_code"] == code]:
        print(f'{label} {d["branch_name"]}: manual={d["manual_qty"]} auto={d["auto_qty"]} eff={d["eff_qty"]} floor={d["floor_qty"]} cur={d["current_qty"]} 상태={d.get("order_status")} qty={d.get("order_qty")} 사유={d.get("quantity_reason")}')

from collections import Counter
rc = Counter()
for d in result["auto_detail"]:
    if d.get("in_order"):
        rc[d.get("quantity_reason") or "?"] += 1
print()
print('=== 발주 포함 행 수량 사유 분포 ===')
for k, v in rc.most_common(15):
    print(f'  {v:3d}건: {k}')

import json
out = {
    "candidates": [{k: c.get(k) for k in ("branch_name","item_code","item_name","safety_qty","manual_qty","auto_qty","moq","need_qty","final_qty","order_unit_qty","current_qty","daily_avg")} for c in cands],
    "detail": [{k: d.get(k) for k in ("branch_name","item_code","item_name","manual_qty","auto_qty","eff_qty","floor_qty","current_qty","order_status","order_qty","quantity_reason","sale_days","daily_avg","in_order")} for d in result["auto_detail"]],
}
open("_t_tmp/live_mirror_result_old.json", "w", encoding="utf-8").write(json.dumps(out, ensure_ascii=False, indent=1))
print('saved json')

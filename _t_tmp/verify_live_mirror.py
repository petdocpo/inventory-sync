# 운영 데이터를 SQLite에 미러링해 실제 _compute_purchase_order_candidates 실행 — 신규 로직 영향 측정
import sys, os, asyncio, re
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# 1) 운영 Postgres에서 데이터 읽기 (import main 전에 .env 로드)
from dotenv import load_dotenv
load_dotenv('config/settings.env.example'); load_dotenv('.env')
import db as live_db
live = live_db.get_conn()

def rows(q, p=()):
    return [dict(r) for r in live.execute(q, p).fetchall()]

pm = rows("SELECT * FROM product_master")
ssx = rows("SELECT * FROM safety_stock")
pr = rows("SELECT branch_name, item_name, item_code, status, purchase_datetime, quantity FROM purchase_records")
sr = rows("SELECT sale_date, sale_datetime, branch_name, customer_name, item_name, item_code, quantity FROM sales_records WHERE sale_date >= '2026-10-20'")
me = rows("SELECT * FROM purchase_order_monthly_exception")
ac = rows("SELECT branch_code, branch_name, login_id, password, branch_type, team FROM accounts WHERE role='branch'")
raw = rows("SELECT branch_code, item_code, quantity FROM raw_inventory")
settings = rows("SELECT key, value FROM system_settings")
live.close()
print('mirror source:', len(pm), 'pm /', len(ssx), 'ss /', len(pr), 'pr /', len(sr), 'sr /', len(ac), 'branches')

# 2) SQLite 환경으로 전환 후 main import
os.environ["DATABASE_URL"] = ""
os.environ["QR_DB_PATH"] = os.path.abspath("_t_tmp/mirror.db")
if os.path.exists(os.environ["QR_DB_PATH"]):
    os.remove(os.environ["QR_DB_PATH"])
import main
from db import get_conn

conn = get_conn()
conn.execute("CREATE TABLE IF NOT EXISTS product_master (id INTEGER PRIMARY KEY, branch_name TEXT, category TEXT, item_name TEXT, item_code TEXT, purchase_price REAL, sale_price REAL, tax_setting TEXT, lead_time_days INTEGER, supplier TEXT, unit TEXT, moq INTEGER, is_consumable INTEGER, updated_at TEXT, product_type TEXT, consumable_type TEXT, order_excluded INTEGER, min_safety_qty INTEGER, order_cycle TEXT, order_excluded_auto INTEGER, manual_safety_override INTEGER, purchase_unit_qty INTEGER)")
conn.execute("CREATE TABLE IF NOT EXISTS safety_stock (id INTEGER PRIMARY KEY, branch_name TEXT, item_name TEXT, item_code TEXT, qty INTEGER, moq INTEGER, safety_qty INTEGER)")
conn.execute("CREATE TABLE IF NOT EXISTS purchase_records (id INTEGER PRIMARY KEY AUTOINCREMENT, branch_name TEXT, item_name TEXT, item_code TEXT, status TEXT, purchase_datetime TEXT, quantity REAL)")
conn.execute("CREATE TABLE IF NOT EXISTS sales_records (id INTEGER PRIMARY KEY AUTOINCREMENT, sale_date TEXT, sale_datetime TEXT, branch_name TEXT, customer_name TEXT, customer_name_hash TEXT, item_name TEXT, item_code TEXT, quantity INTEGER, created_at TEXT)")
conn.execute("CREATE TABLE IF NOT EXISTS purchase_order_monthly_exception (id INTEGER PRIMARY KEY AUTOINCREMENT, item_code TEXT, item_name TEXT, branch_code TEXT)")
conn.execute("CREATE TABLE IF NOT EXISTS system_settings (key TEXT PRIMARY KEY, value TEXT)")

for r in pm:
    conn.execute("INSERT INTO product_master (id,branch_name,category,item_name,item_code,lead_time_days,supplier,moq,is_consumable,order_excluded,min_safety_qty,order_cycle,manual_safety_override,purchase_unit_qty) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
        (r.get('id'),r.get('branch_name'),r.get('category'),r.get('item_name'),r.get('item_code'),r.get('lead_time_days'),r.get('supplier'),r.get('moq'),r.get('is_consumable'),r.get('order_excluded'),r.get('min_safety_qty'),r.get('order_cycle'),r.get('manual_safety_override'),r.get('purchase_unit_qty')))
for r in ssx:
    conn.execute("INSERT INTO safety_stock (id,branch_name,item_name,item_code,qty,moq) VALUES (?,?,?,?,?,?)",
        (r.get('id'),r.get('branch_name'),r.get('item_name'),r.get('item_code'),r.get('qty'),r.get('moq')))
for r in pr:
    conn.execute("INSERT INTO purchase_records (branch_name,item_name,item_code,status,purchase_datetime,quantity) VALUES (?,?,?,?,?,?)",
        (r.get('branch_name'),r.get('item_name'),r.get('item_code'),r.get('status'),r.get('purchase_datetime'),r.get('quantity')))
for r in sr:
    conn.execute("INSERT INTO sales_records (sale_date,sale_datetime,branch_name,customer_name,item_name,item_code,quantity) VALUES (?,?,?,?,?,?,?)",
        (r.get('sale_date'),r.get('sale_datetime'),r.get('branch_name'),'',r.get('item_name'),r.get('item_code'),r.get('quantity')))
for r in me:
    conn.execute("INSERT INTO purchase_order_monthly_exception (item_code,item_name,branch_code) VALUES (?,?,?)",
        (r.get('item_code'),r.get('item_name'),r.get('branch_code')))
for r in settings:
    conn.execute("INSERT OR REPLACE INTO system_settings (key,value) VALUES (?,?)", (r.get('key'),r.get('value')))
for r in ac:
    conn.execute("INSERT INTO accounts (login_id,password,role,branch_code,branch_name,branch_type,team) VALUES (?,?,?,?,?,?,?)",
        (r.get('login_id'),r.get('password'),'branch',r.get('branch_code'),r.get('branch_name'),r.get('branch_type'),r.get('team')))
conn.commit(); conn.close()

# 3) DISTINCT ON → SQLite window function 변환 프록시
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

raw_map = {(r["branch_code"], r["item_code"]): (r["quantity"] or 0) for r in raw}

result = asyncio.run(main._compute_purchase_order_candidates(
    run_dormant_sweep=False, as_of_date="2026-12-22", raw_map_override=raw_map))

cands = result["weekly"] + result["monthly"]
print()
print('=== 신규 로직 결과 (2026-12-22 기준) ===')
print('발주 후보 수:', len(cands), '(주간', len(result["weekly"]), '/ 월간', len(result["monthly"]), ')')
print('총 발주 수량(내부):', sum(c["final_qty"] for c in cands))

# 주요 사례 확인
for code, label in (("CSST01-000033", "광주 다담스톤함"), ("CSST01-000043", "화성2 스톤함")):
    hit = [c for c in cands if c["item_code"] == code]
    det = [d for d in result["auto_detail"] if d["item_code"] == code]
    for d in det:
        print(f'{label} {d["branch_name"]}: manual={d["manual_qty"]} auto={d["auto_qty"]} eff={d["eff_qty"]} floor={d["floor_qty"]} cur={d["current_qty"]} 상태={d.get("order_status")} order_qty={d.get("order_qty")}')
    for c in hit:
        print(f'  → 후보: need={c["need_qty"]} final={c["final_qty"]}')

# 사유 분포
from collections import Counter
rc = Counter()
for d in result["auto_detail"]:
    if d.get("in_order"):
        rc[d.get("quantity_reason") or "?"] += 1
print()
print('=== 발주 포함 행의 수량 사유 분포 ===')
for k, v in rc.most_common(15):
    print(f'  {v:3d}건: {k}')

# 저장
import json
out = {
    "candidates": [{k: c[k] for k in ("branch_name","item_code","item_name","safety_qty","manual_qty","auto_qty","moq","need_qty","final_qty","order_unit_qty","current_qty","daily_avg")} for c in cands],
    "detail": [{k: d.get(k) for k in ("branch_name","item_code","item_name","manual_qty","auto_qty","eff_qty","floor_qty","current_qty","order_status","order_qty","quantity_reason","sale_days","daily_avg","in_order")} for d in result["auto_detail"]],
}
open("_t_tmp/live_mirror_result.json", "w", encoding="utf-8").write(json.dumps(out, ensure_ascii=False, indent=1))
print()
print('saved _t_tmp/live_mirror_result.json')

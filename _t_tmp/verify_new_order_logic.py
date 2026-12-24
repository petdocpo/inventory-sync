# 새 발주 로직 시나리오 검증 — SQLite 임시 DB + 합성 데이터
import sys, os, asyncio
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ["DATABASE_URL"] = ""
os.environ["QR_DB_PATH"] = os.path.abspath("_t_tmp/verify_logic.db")
if os.path.exists(os.environ["QR_DB_PATH"]):
    os.remove(os.environ["QR_DB_PATH"])

import main
from db import get_conn

# init_db는 product_master 등을 만들지 않으므로 테스트용 최소 스키마를 직접 생성
conn0 = get_conn()
conn0.execute("CREATE TABLE IF NOT EXISTS product_master (id INTEGER PRIMARY KEY AUTOINCREMENT, item_code TEXT, item_name TEXT, branch_name TEXT, lead_time_days INTEGER, moq INTEGER, is_consumable INTEGER DEFAULT 0, order_excluded INTEGER DEFAULT 0, order_excluded_auto INTEGER, order_cycle TEXT, supplier TEXT, category TEXT, manual_safety_override INTEGER DEFAULT 0, purchase_unit_qty INTEGER DEFAULT 1, min_safety_qty INTEGER)")
conn0.execute("CREATE TABLE IF NOT EXISTS safety_stock (id INTEGER PRIMARY KEY AUTOINCREMENT, branch_name TEXT, item_name TEXT, item_code TEXT, qty INTEGER, moq INTEGER, safety_qty INTEGER)")
conn0.execute("CREATE TABLE IF NOT EXISTS purchase_order_monthly_exception (id INTEGER PRIMARY KEY AUTOINCREMENT, item_code TEXT, item_name TEXT, branch_code TEXT)")
conn0.execute("CREATE TABLE IF NOT EXISTS purchase_records (id INTEGER PRIMARY KEY AUTOINCREMENT, branch_name TEXT, item_name TEXT, item_code TEXT, status TEXT, purchase_datetime TEXT, quantity REAL)")
conn0.execute("CREATE TABLE IF NOT EXISTS system_settings (key TEXT PRIMARY KEY, value TEXT)")
conn0.execute("CREATE TABLE IF NOT EXISTS sales_records (id INTEGER PRIMARY KEY AUTOINCREMENT, sale_date TEXT, sale_datetime TEXT, branch_name TEXT, customer_name TEXT, customer_name_hash TEXT, item_name TEXT, item_code TEXT, quantity INTEGER, created_at TEXT)")
conn0.commit()
conn0.close()


BR = "경기 광주점"
BC = "gj"
conn = get_conn()
conn.execute("INSERT INTO accounts (login_id, password, role, branch_code, branch_name, branch_type) VALUES (?,?,?,?,?,?)",
             ("gj", "x", "branch", BC, BR, "branch"))

def pm(item_code, name, moq=1, consumable=0, override=0, min_safe=0, lead=10, cat="유골함"):
    conn.execute(
        "INSERT INTO product_master (item_code, item_name, branch_name, lead_time_days, moq, is_consumable, order_excluded, supplier, category, manual_safety_override, purchase_unit_qty, min_safety_qty) "
        "VALUES (?,?,?,?,?,?,0,'테스트상사',?,?,1,?)",
        (item_code, name, BR, lead, moq, consumable, cat, override, min_safe))

def ss(item_code, name, qty):
    conn.execute("INSERT INTO safety_stock (branch_name, item_name, item_code, qty, moq) VALUES (?,?,?,?,1)",
                 (BR, name, item_code, qty))

def sales(item_code, name, days, qty=1, start_offset=0):
    from datetime import date, timedelta
    base = date(2026, 12, 22)
    for i in range(days):
        d = (base - timedelta(days=i + start_offset)).isoformat()
        conn.execute("INSERT INTO sales_records (sale_date, sale_datetime, branch_name, customer_name, item_name, item_code, quantity) VALUES (?,?,?,'',?,?,?)",
                     (d, d + " 12:00", BR, name, item_code, qty))

# 시나리오 구성
# S1 광주 다담: 수동18 자동6 재고13 → 후보 아님
pm("C1", "다담스톤함", moq=1); ss("C1", "다담스톤함", 18); sales("C1", "다담스톤함", 28, 1)
# S2 화성 스톤함: 수동20 moq105 판매3일 재고100 → 후보 아님 (구로직: 105 발주)
pm("C2", "기본스톤함유리", moq=105); ss("C2", "기본스톤함유리", 20); sales("C2", "기본스톤함유리", 3, 1)
# S3 음수 재고: 수동0 재고-2 → 재고 0이라 gap 3일 가산 커버10 → 자동8, need = 8-(-2) = 10
pm("C3", "음수재고품", moq=1); ss("C3", "음수재고품", 0); sales("C3", "음수재고품", 28, 1)
# S4 부족분: 자동6 재고4 → need 2
pm("C4", "부족분품", moq=1); ss("C4", "부족분품", 0); sales("C4", "부족분품", 28, 1)
# S5 MOQ 올림: 자동6 재고4 moq5 → need 2 → 5
pm("C5", "모크품", moq=5); ss("C5", "모크품", 0); sales("C5", "모크품", 28, 1)
# S6 수동우선 ON: 수동20 자동6 재고15 → eff20 need5
pm("C6", "수동우선품", moq=1, override=1); ss("C6", "수동우선품", 20); sales("C6", "수동우선품", 28, 1)
# S7 소모품: 수동10 재고3 → eff10 need7
pm("C7", "소모품", moq=1, consumable=1, cat="기타"); ss("C7", "소모품", 10)
# S8 하한3: 판매없음 수동0 재고2 → eff3 need1 / 재고3이면 제외
pm("C8", "하한품", moq=1); ss("C8", "하한품", 0)
pm("C9", "하한충분품", moq=1); ss("C9", "하한충분품", 0)
conn.commit(); conn.close()


# SQLite는 DISTINCT ON을 지원하지 않음 — 테스트 데이터는 품번/지점×품목당 1행이라 중복 제거가 무의미하므로 제거하고 실행
import re as _re
class _ConnProxy:
    def __init__(self, inner):
        self._inner = inner
    def execute(self, query, params=None):
        q = _re.sub(r"SELECT DISTINCT ON \([^)]+\)", "SELECT", str(query))
        return self._inner.execute(q, params) if params is not None else self._inner.execute(q)
    def __getattr__(self, name):
        return getattr(self._inner, name)

_real_get_conn = main.get_conn
def _proxy_get_conn():
    return _ConnProxy(_real_get_conn())
main.get_conn = _proxy_get_conn

raw = {
    (BC, "C1"): 13, (BC, "C2"): 100, (BC, "C3"): -2, (BC, "C4"): 4,
    (BC, "C5"): 4, (BC, "C6"): 15, (BC, "C7"): 3, (BC, "C8"): 2, (BC, "C9"): 3,
}

result = asyncio.run(main._compute_purchase_order_candidates(
    run_dormant_sweep=False, as_of_date="2026-12-22", raw_map_override=raw))

cands = {c["item_code"]: c for c in result["weekly"] + result["monthly"]}
detail = {d["item_code"]: d for d in result.get("auto_detail", [])}

fails = []
def check(name, cond, extra=""):
    print(("PASS" if cond else "FAIL"), name, extra)
    if not cond:
        fails.append(name)

check("S1 다담 재고13 자동6 → 후보 아님", "C1" not in cands, f"eff={detail.get('C1',{}).get('eff_qty')}")
check("S2 스톤함 moq105 재고100 → 후보 아님", "C2" not in cands, f"eff={detail.get('C2',{}).get('eff_qty')} floor={detail.get('C2',{}).get('floor_qty')}")
check("S2 실효=3(하한)", detail.get("C2", {}).get("eff_qty") == 3)
c3 = cands.get("C3")
check("S3 음수재고 커버10 자동8 need10", c3 is not None and c3["need_qty"] == 10 and c3["final_qty"] == 10 and c3["safety_qty"] == 8, str(c3 and (c3["need_qty"], c3["final_qty"], c3["safety_qty"])))
c4 = cands.get("C4")
check("S4 부족분 need2 final2", c4 is not None and c4["need_qty"] == 2 and c4["final_qty"] == 2, str(c4 and (c4["need_qty"], c4["final_qty"])))
c5 = cands.get("C5")
check("S5 need2→MOQ5올림", c5 is not None and c5["need_qty"] == 2 and c5["final_qty"] == 5, str(c5 and (c5["need_qty"], c5["final_qty"])))
c6 = cands.get("C6")
check("S6 수동우선 eff20 need5", c6 is not None and c6["safety_qty"] == 20 and c6["need_qty"] == 5 and c6["final_qty"] == 5, str(c6 and (c6["safety_qty"], c6["need_qty"])))
c7 = cands.get("C7")
check("S7 소모품 need7", c7 is not None and c7["need_qty"] == 7, str(c7 and (c7["need_qty"], c7["safety_qty"])))
c8 = cands.get("C8")
check("S8 하한3 need1", c8 is not None and c8["safety_qty"] == 3 and c8["need_qty"] == 1, str(c8 and (c8["safety_qty"], c8["need_qty"])))
check("S9 재고3=하한 충족 → 후보 아님", "C9" not in cands)

print()
print("실패:", len(fails), fails if fails else "")
sys.exit(1 if fails else 0)

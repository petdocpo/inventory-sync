# 로컬 전용 검증: product-settings 화면 렌더 + order_cycle 저장/동기화 + 거래처 규칙
# DATABASE_URL="" + QR_DB_PATH=로컬 sqlite만 사용. 운영 DB 미접촉.
import os, sys, sqlite3, json

DB = "_test_order_cycle.db"
if os.path.exists(DB):
    os.remove(DB)
os.environ["DATABASE_URL"] = ""
os.environ["QR_DB_PATH"] = DB
sys.path.insert(0, ".")

import main  # init_db() 실행됨
from db import get_conn, USE_POSTGRES
from auth.login import create_session

assert not USE_POSTGRES, "Postgres 연결됨 - 중단"
print("DB backend: SQLite ->", DB)

conn = get_conn()
conn.execute("""
CREATE TABLE product_master (
  id TEXT, branch_name TEXT, category TEXT, item_name TEXT, item_code TEXT,
  purchase_price TEXT, sale_price TEXT, tax_setting TEXT, lead_time_days TEXT,
  supplier TEXT, unit TEXT, moq TEXT, is_consumable TEXT, updated_at TEXT,
  product_type TEXT, consumable_type TEXT, order_excluded TEXT, min_safety_qty TEXT,
  order_cycle TEXT, order_excluded_auto INTEGER
)""")
conn.execute("""
CREATE TABLE IF NOT EXISTS menu_permission (
  login_id TEXT, menu_key TEXT, enabled INTEGER, updated_at TEXT
)""")
conn.execute("""
CREATE TABLE IF NOT EXISTS purchase_order_monthly_exception (
  id TEXT, item_code TEXT, item_name TEXT, branch_code TEXT, created_at TEXT
)""")
conn.execute("""
CREATE TABLE IF NOT EXISTS eod_alert_exclusion (
  id TEXT, item_code TEXT, item_name TEXT, branch_code TEXT, created_at TEXT
)""")
conn.execute("""
CREATE TABLE IF NOT EXISTS order_cycle_vendor_rule (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  vendor_name TEXT NOT NULL, branch_code TEXT, order_cycle TEXT NOT NULL,
  memo TEXT, updated_at TEXT
)""")
for col in ("branch_type", "team"):
    try:
        conn.execute(f"ALTER TABLE accounts ADD COLUMN {col} TEXT")
    except Exception:
        pass
conn.execute("UPDATE accounts SET branch_type='branch' WHERE role='branch' AND branch_type IS NULL")
now = "2026-11-24T00:00:00"
rows = [
    ("1", "경기 김포점", "T001", "테스트상품A", "0"),
    ("2", "부산점",     "T001", "테스트상품A", "0"),
    ("3", "김해점",     "T002", "테스트상품B", "0"),
]
for rid, bn, ic, inm, excl in rows:
    conn.execute(
        "INSERT INTO product_master (id, branch_name, item_name, item_code, purchase_price, lead_time_days, moq, is_consumable, order_excluded, updated_at) VALUES (?,?,?,?,?,?,?,?,?,?)",
        (rid, bn, inm, ic, "1000", "14", "1", "1", excl, now))
conn.commit()

token = create_session("admin_hq", "master", None)
print("session token created")

from fastapi.testclient import TestClient
client = TestClient(main.app)
client.cookies.set("session_token", token)

results = []
def check(name, cond, extra=""):
    results.append((name, bool(cond)))
    print(("PASS" if cond else "FAIL"), name, extra)

# 1) 화면 렌더 — 4개 선택지
r = client.get("/master/purchase-order/product-settings")
check("GET product-settings 200", r.status_code == 200, f"status={r.status_code}")
html = r.text
check("자동 옵션", 'value="auto"' in html and ">자동<" in html)
check("정기 옵션", ">정기<" in html)
check("월 발주 옵션", ">월 발주<" in html)
check("미발주 옵션", ">미발주<" in html)
check("pm-cycle select", 'class="pm-cycle"' in html)
check("pmBulkCycle", 'id="pmBulkCycle"' in html)
check("pmCycle 추가폼", 'id="pmCycle"' in html)
check("거래처 규칙 섹션", "거래처별 발주 방식 규칙" in html)
check("pmCaptureOriginals", "pmCaptureOriginals" in html)
check("pmRowChanged", "pmRowChanged" in html)

import re, pathlib
scripts = re.findall(r"<script[^>]*>(.*?)</script>", html, re.S)
js_path = "_verify_out/_rendered_pm_scripts.js"
pathlib.Path(js_path).write_text("\n;\n".join(scripts), encoding="utf-8")
print("extracted", len(scripts), "script blocks ->", js_path)

def pm_rows(ic):
    return conn.execute(
        "SELECT id, order_cycle, order_excluded, order_excluded_auto FROM product_master WHERE item_code=? ORDER BY id",
        (ic,)).fetchall()

# 2) monthly 저장 -> 품번 동기화, excluded 불변
r = client.post("/master/purchase-order/product-master/save", json={
    "id": "1", "purchase_price": 1000, "lead_time_days": 14, "moq": 1,
    "is_consumable": True, "order_cycle": "monthly"})
check("save monthly 200", r.status_code == 200, f"{r.status_code} {r.text[:200]}")
vals = pm_rows("T001")
check("monthly 동기 저장", all(v["order_cycle"] == "monthly" for v in vals) and len(vals) == 2)
check("monthly 시 excluded/auto 불변", all(str(v["order_excluded"]) in ("0","0.0") and not v["order_excluded_auto"] for v in vals))

# 3) none 저장 -> excluded=1 + auto=1
r = client.post("/master/purchase-order/product-master/save", json={
    "id": "2", "purchase_price": 1000, "lead_time_days": 14, "moq": 1,
    "is_consumable": True, "order_cycle": "none"})
check("save none 200", r.status_code == 200)
vals = pm_rows("T001")
check("none 동기 저장", all(v["order_cycle"] == "none" for v in vals))
check("none 시 excluded=1+auto=1", all(str(v["order_excluded"]) in ("1","1.0") and v["order_excluded_auto"] == 1 for v in vals),
      str([dict(v) for v in vals]))

# 4) weekly 복귀 -> auto=1이므로 excluded 해제 + auto=0
r = client.post("/master/purchase-order/product-master/save", json={
    "id": "1", "purchase_price": 1000, "lead_time_days": 14, "moq": 1,
    "is_consumable": True, "order_cycle": "weekly"})
vals = pm_rows("T001")
check("weekly 복귀 시 excluded 해제", all(v["order_cycle"] == "weekly" and str(v["order_excluded"]) in ("0","0.0") and not v["order_excluded_auto"] for v in vals))

# 5) 수동 숨김(auto=0) 보존: id=3을 hide로 숨긴 뒤 weekly 저장해도 excluded 유지
r = client.post("/master/purchase-order/product-master/hide", json={"id": "3", "hidden": True})
check("hide 200", r.status_code == 200)
v = conn.execute("SELECT order_excluded, order_excluded_auto FROM product_master WHERE id='3'").fetchone()
check("hide -> excluded=1, auto=0", str(v["order_excluded"]) in ("1","1.0") and not v["order_excluded_auto"], str(dict(v)))
r = client.post("/master/purchase-order/product-master/save", json={
    "id": "3", "purchase_price": 1000, "lead_time_days": 14, "moq": 1,
    "is_consumable": True, "order_cycle": "weekly"})
v = conn.execute("SELECT order_cycle, order_excluded, order_excluded_auto FROM product_master WHERE id='3'").fetchone()
check("수동 숨김 보존(weekly 저장 후에도 excluded=1)", v["order_cycle"] == "weekly" and str(v["order_excluded"]) in ("1","1.0"), str(dict(v)))
# 미발주(none) 선택 후 weekly 복귀: 수동 숨김(auto=0) 행은 excluded 유지
r = client.post("/master/purchase-order/product-master/save", json={
    "id": "3", "purchase_price": 1000, "lead_time_days": 14, "moq": 1,
    "is_consumable": True, "order_cycle": "none"})
r = client.post("/master/purchase-order/product-master/save", json={
    "id": "3", "purchase_price": 1000, "lead_time_days": 14, "moq": 1,
    "is_consumable": True, "order_cycle": "weekly"})
v = conn.execute("SELECT order_cycle, order_excluded, order_excluded_auto FROM product_master WHERE id='3'").fetchone()
check("none->weekly 후에도 수동 숨김 excluded=1 유지", v["order_cycle"] == "weekly" and str(v["order_excluded"]) in ("1","1.0") and not v["order_excluded_auto"], str(dict(v)))

# 6) auto 저장 -> order_cycle NULL
r = client.post("/master/purchase-order/product-master/save", json={
    "id": "3", "purchase_price": 1000, "lead_time_days": 14, "moq": 1,
    "is_consumable": True, "order_cycle": "auto"})
v = conn.execute("SELECT order_cycle, order_excluded FROM product_master WHERE id='3'").fetchone()
check("auto -> order_cycle NULL", v["order_cycle"] is None, f"got={v['order_cycle']}")
check("auto 후에도 수동 숨김 유지", str(v["order_excluded"]) in ("1","1.0"))

# 7) 잘못된 값 -> 400
r = client.post("/master/purchase-order/product-master/save", json={
    "id": "1", "purchase_price": 1000, "lead_time_days": 14, "moq": 1,
    "is_consumable": True, "order_cycle": "bogus"})
check("invalid cycle 400", r.status_code == 400, f"status={r.status_code}")

# 8) bulk-apply + bulk-save
r = client.post("/master/purchase-order/product-master/bulk-apply", json={"ids": ["3"], "order_cycle": "monthly"})
check("bulk-apply monthly", r.status_code == 200 and r.json().get("success") == 1, f"{r.status_code} {r.text[:200]}")
v = conn.execute("SELECT order_cycle FROM product_master WHERE id='3'").fetchone()
check("p3 monthly 저장", v["order_cycle"] == "monthly")
r = client.post("/master/purchase-order/product-master/bulk-save", json={"rows": [
    {"id": "1", "purchase_price": 1000, "lead_time_days": 14, "moq": 1, "is_consumable": True,
     "order_cycle": "none", "category": "", "product_type": "", "consumable_type": ""}]})
check("bulk-save none", r.status_code == 200, f"{r.status_code} {r.text[:200]}")
vals = pm_rows("T001")
check("bulk-save none 동기화", all(v["order_cycle"] == "none" for v in vals))

# 9) 키 없는 저장은 order_cycle 유지
r = client.post("/master/purchase-order/product-master/save", json={
    "id": "3", "purchase_price": 2000, "lead_time_days": 20, "moq": 2,
    "is_consumable": True})
v = conn.execute("SELECT order_cycle FROM product_master WHERE id='3'").fetchone()
check("order_cycle 키 없으면 유지", v["order_cycle"] == "monthly", f"got={v['order_cycle']}")

# 10) 거래처 규칙 엔드포인트
r = client.post("/master/purchase-order/vendor-rule/save", json={
    "vendor_name": "숨의", "branch_code": None, "order_cycle": "monthly", "memo": "테스트"})
check("vendor-rule save 200", r.status_code == 200, f"{r.status_code} {r.text[:200]}")
v = conn.execute("SELECT vendor_name, branch_code, order_cycle FROM order_cycle_vendor_rule").fetchall()
check("규칙 저장(전 지점)", len(v) == 1 and v[0]["branch_code"] is None and v[0]["order_cycle"] == "monthly")
# 동일 (vendor, NULL) 재저장 -> 중복 없이 갱신
r = client.post("/master/purchase-order/vendor-rule/save", json={
    "vendor_name": "숨의", "branch_code": None, "order_cycle": "weekly", "memo": "수정"})
v = conn.execute("SELECT order_cycle, memo FROM order_cycle_vendor_rule WHERE vendor_name='숨의'").fetchall()
check("규칙 upsert(중복 없음+갱신)", len(v) == 1 and v[0]["order_cycle"] == "weekly" and v[0]["memo"] == "수정", str([dict(x) for x in v]))
# 지점 지정 규칙 추가 + 잘못된 cycle 거부
r = client.post("/master/purchase-order/vendor-rule/save", json={
    "vendor_name": "블루어", "branch_code": "김해점", "order_cycle": "monthly"})
check("지점 규칙 추가", r.status_code == 200)
r = client.post("/master/purchase-order/vendor-rule/save", json={
    "vendor_name": "블루어", "branch_code": "부산점", "order_cycle": "none"})
check("none 규칙 400", r.status_code == 400, f"status={r.status_code}")
# 삭제
rid = conn.execute("SELECT id FROM order_cycle_vendor_rule WHERE vendor_name='숨의'").fetchone()["id"]
r = client.post("/master/purchase-order/vendor-rule/delete", json={"id": rid})
check("규칙 삭제", r.status_code == 200)
n = conn.execute("SELECT COUNT(*) c FROM order_cycle_vendor_rule WHERE vendor_name='숨의'").fetchone()["c"]
check("삭제 확인", n == 0)

conn.close()
fails = [n for n, ok in results if not ok]
print("\n==== RESULT:", "ALL PASS" if not fails else f"{len(fails)} FAIL: {fails}", "====")
sys.exit(1 if fails else 0)

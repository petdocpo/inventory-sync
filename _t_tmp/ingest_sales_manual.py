# Sheet1.xlsx(상품판매내역)를 sales_records에 수동 적재 — 운영 수신 로직과 동일 규칙 복제
# - 12-15는 DB에 이미 정상 수신분이 있으므로 제외, 12-16 이후만 적재
# - 품번 없는 행은 sales_item_alias 매핑 시 유지, 아니면 제외(SALES_DROP_NO_CODE와 동일)
# - 고객명 없이(customer_name/customer_hash 빈값) 삽입
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from dotenv import load_dotenv
load_dotenv('config/settings.env.example'); load_dotenv('.env')
import openpyxl
from datetime import datetime
from collections import Counter
from db import get_conn

FILE = r"C:\Users\PETDOC\Downloads\Sheet1.xlsx"
MIN_DATE = "2026-12-16"

# ── 1) 파싱 ──
wb = openpyxl.load_workbook(FILE, read_only=True, data_only=True)
ws = wb.active
rows_iter = ws.iter_rows(values_only=True)
raw_rows = list(rows_iter)
wb.close()

parsed = []
skipped = []
date_formats = ("%Y-%m-%d %H:%M", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d")
for idx, r in enumerate(raw_rows[2:], start=3):
    if not r or r[0] is None or str(r[0]).strip() == "":
        continue
    dt_val = r[0]
    dt = None
    if isinstance(dt_val, datetime):
        dt = dt_val
    else:
        s = str(dt_val).strip()
        for fmt in date_formats:
            try:
                dt = datetime.strptime(s, fmt)
                break
            except ValueError:
                continue
    if dt is None:
        skipped.append((idx, f"판매일시 형식 오류: {dt_val}"))
        continue
    branch_name = str(r[1] or "").strip()
    item_name = str(r[2] or "").strip()
    item_code = str(r[3] or "").strip()
    if not branch_name or not item_name:
        skipped.append((idx, "지점 또는 상품명 비어 있음"))
        continue
    try:
        qty = int(float(str(r[4]).replace(",", "")))
    except (ValueError, TypeError):
        skipped.append((idx, f"수량 형식 오류: {r[4]}"))
        continue
    parsed.append((dt.strftime("%Y-%m-%d"), dt.strftime("%Y-%m-%d %H:%M"), branch_name, "", item_name, item_code, qty))

before_filter = len(parsed)
parsed = [r for r in parsed if r[0] >= MIN_DATE]
print(f"파싱: 전체 {before_filter}행 중 {MIN_DATE} 이후 {len(parsed)}행 (12-15는 기존 정상 수신분 보호를 위해 제외), 형식오류 {len(skipped)}행")

# ── 2) 품번 없는 행 필터 (운영 _split_sales_rows 동일) ──
conn = get_conn()
alias_rows = conn.execute("SELECT alias_name, item_code, match_keyword FROM sales_item_alias").fetchall()
exact = {r["alias_name"]: r["item_code"] for r in alias_rows}
keywords = []
for r in alias_rows:
    kw = (r["match_keyword"] or "").strip()
    if kw:
        keywords.append(("".join(kw.split()), r["item_code"]))
keywords.sort(key=lambda x: -len(x[0]))

kept = []
excluded = {}
for r in parsed:
    code = r[5]
    if not code:
        alias_code = exact.get(r[4])
        if not alias_code:
            norm = "".join(str(r[4]).split())
            for kw, kw_code in keywords:
                if kw in norm:
                    alias_code = kw_code
                    break
        if alias_code:
            kept.append(r[:5] + (alias_code,) + r[6:])
            continue
    if code:
        kept.append(r)
    else:
        agg = excluded.setdefault((r[0], r[4]), [0, 0])
        agg[0] += 1
        agg[1] += r[6]

print(f"품번 있음/별칭 매핑 유지: {len(kept)}행 / 품번 없어 제외: {sum(v[0] for v in excluded.values())}행 ({len(excluded)}종)")

# ── 3) 지점명 검증 ──
branches = {b["branch_name"] for b in conn.execute("SELECT branch_name FROM accounts WHERE role='branch'").fetchall()}
unknown_br = sorted({r[2] for r in kept} - branches)
if unknown_br:
    print("⚠️ 미등록 지점명:", unknown_br)
conn.close()

target_dates = sorted({r[0] for r in kept})
print("적재 대상 날짜:", target_dates)
per_date = Counter(r[0] for r in kept)
print("날짜별 행수:", dict(sorted(per_date.items())))
print("지점별 행수:", dict(sorted(Counter(r[2] for r in kept).items())))

# ── 4) 확인 없이 바로 적재 (대상 날짜는 DB에 비어 있음 — 사실상 추가 삽입) ──
now_iso = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
conn = get_conn()
try:
    before = {r["sale_date"]: r["c"] for r in conn.execute(
        "SELECT sale_date, COUNT(*) c FROM sales_records WHERE sale_date >= ? GROUP BY sale_date", (MIN_DATE,)).fetchall()}
    print("적재 전 DB 해당 기간 행수:", before or "(비어 있음)")
    for d in target_dates:
        conn.execute("DELETE FROM sales_records WHERE sale_date=?", (d,))
    BATCH = 500
    for start in range(0, len(kept), BATCH):
        chunk = kept[start:start + BATCH]
        ph = ",".join(["(?, ?, ?, ?, ?, ?, ?, ?, ?)"] * len(chunk))
        params = []
        for r in chunk:
            params.extend([r[0], r[1], r[2], "", "", r[4], r[5], r[6], now_iso])
        conn.execute(
            "INSERT INTO sales_records (sale_date, sale_datetime, branch_name, customer_name, customer_name_hash, item_name, item_code, quantity, created_at) VALUES " + ph,
            tuple(params))
    conn.commit()
    print(f"적재 완료: {len(kept)}행")
    after = {r["sale_date"]: r["c"] for r in conn.execute(
        "SELECT sale_date, COUNT(*) c FROM sales_records WHERE sale_date >= ? GROUP BY sale_date ORDER BY sale_date", (MIN_DATE,)).fetchall()}
    print("적재 후 DB 일별 행수:", dict(sorted(after.items())))
finally:
    conn.close()

# ── 5) 롤업 dirty 표시 (운영과 동일) ──
try:
    from rollup_actuals import mark_sales_rollup_dirty
    mark_sales_rollup_dirty(target_dates, "sales_replace")
    print("롤업 dirty 표시 완료:", target_dates)
except Exception as e:
    print("롤업 dirty 표시 실패(수동 재계산 필요):", e)

# 제외 상위 품명 안내
if excluded:
    top = sorted(excluded.items(), key=lambda kv: -kv[1][0])[:8]
    print("제외된 품번없음 상위:", [f"{n}({v[0]}건)" for (dd, n), v in top])

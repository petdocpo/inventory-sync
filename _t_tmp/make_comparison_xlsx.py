# 신/구 로직 비교 xlsx 생성
import json
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

new = json.load(open("_t_tmp/live_mirror_result.json", encoding="utf-8"))
old = json.load(open("_t_tmp/live_mirror_result_old.json", encoding="utf-8"))

def key(r): return (r["branch_name"], r["item_code"] or r["item_name"])
new_c = {key(c): c for c in new["candidates"]}
old_c = {key(c): c for c in old["candidates"]}
new_d = {key(d): d for d in new["detail"]}
old_d = {key(d): d for d in old["detail"]}

wb = Workbook()
head_font = Font(bold=True, color="FFFFFF", size=10)
head_fill = PatternFill("solid", fgColor="1F4E79")
thin = Border(*[Side(style="thin", color="CCCCCC")]*4)
fills = {
    "제외": PatternFill("solid", fgColor="E2EFDA"),   # 녹 — 개선
    "감소": PatternFill("solid", fgColor="DDEBF7"),   # 청
    "증가": PatternFill("solid", fgColor="FCE4D6"),   # 적
    "신규": PatternFill("solid", fgColor="FFF2CC"),   # 황
    "주의": PatternFill("solid", fgColor="F8CBAD"),
}

def style_sheet(ws, headers, widths):
    for ci, h in enumerate(headers, 1):
        c = ws.cell(row=1, column=ci, value=h)
        c.font = head_font; c.fill = head_fill
        c.alignment = Alignment(horizontal="center", vertical="center")
    for ci, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(ci)].width = w
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = "A1:" + get_column_letter(len(headers)) + str(ws.max_row + 10)

# ── 시트1: 신/구 비교 ──
ws = wb.active; ws.title = "신구비교"
all_keys = sorted(set(new_c) | set(old_c))
rows_out = []
tot_old = tot_new = 0
cnt = {"제외":0, "감소":0, "증가":0, "신규":0, "동일":0}
for k in all_keys:
    o = old_c.get(k); n = new_c.get(k)
    oq = (o.get("order_unit_qty") or o.get("final_qty") or 0) if o else 0
    nq = (n.get("order_unit_qty") or n.get("final_qty") or 0) if n else 0
    if o and not n: st = "제외"
    elif n and not o: st = "신규"
    elif nq < oq: st = "감소"
    elif nq > oq: st = "증가"
    else: st = "동일"
    cnt[st] += 1; tot_old += oq; tot_new += nq
    nd = new_d.get(k) or {}
    rows_out.append([
        k[0], (n or o).get("item_name"), k[1],
        nd.get("current_qty") if nd.get("current_qty") is not None else (o or n).get("current_qty"),
        round(nd.get("daily_avg") or 0, 3),
        nd.get("auto_qty") if nd.get("auto_qty") is not None else "?",
        nd.get("eff_qty") if nd.get("eff_qty") is not None else "?",
        nd.get("need_qty") if nd.get("need_qty") is not None else "-",
        (n or o).get("moq"),
        oq, nq, nq - oq, st,
        nd.get("quantity_reason") or "",
    ])
ws.append(["지점","상품명","품번","현재고","일평균","자동안전(신)","실효안전(신)","부족분(신)","MOQ","구 발주수량(입력단위)","신 발주수량(입력단위)","차이(신-구)","변화","신 로직 수량 사유"])
for r in rows_out:
    ws.append(r)
    ws.cell(row=ws.max_row, column=13).fill = fills.get(r[12], PatternFill())
style_sheet(ws, [c.value for c in ws[1]], [11,30,15,8,9,11,11,10,8,11,11,11,8,38])

# ── 시트2: 신규 로직 발주 후보 (실제 발주서 기준) ──
ws2 = wb.create_sheet("신규 발주후보")
ws2.append(["지점","상품명","품번","현재고","일평균","자동안전","실효안전","부족분","MOQ","발주수량(입력단위)","수량 사유","주의"])
det_by_key = new_d
for c in sorted(new["candidates"], key=lambda x:(x["branch_name"], x["item_name"])):
    k = key(c); d = det_by_key.get(k) or {}
    ws2.append([c["branch_name"], c["item_name"], c["item_code"], c.get("current_qty"),
                round(c.get("daily_avg") or 0, 3), c.get("auto_qty"), c.get("safety_qty"),
                c.get("need_qty"), c.get("moq"), c.get("order_unit_qty") or c.get("final_qty"),
                d.get("quantity_reason") or "",
                ("⚠ 음수재고 — 실재고 확인 필요" if (c.get("current_qty") or 0) < 0
                 else "⚠ 부족분 " + str(c.get("need_qty")) + "개인데 MOQ " + str(c.get("moq")) + " 올림 — 과잉 가능"
                 if c.get("moq") and c.get("need_qty") is not None and 0 < (c.get("need_qty") or 0) < (c.get("moq") or 0) * 0.3
                 else "")])
    if ws2.cell(row=ws2.max_row, column=12).value:
        for cc in range(1, 13):
            ws2.cell(row=ws2.max_row, column=cc).fill = PatternFill("solid", fgColor="F8CBAD")
style_sheet(ws2, [c.value for c in ws2[1]], [11,30,15,8,9,9,9,8,8,10,38,8])

# ── 시트3: 요약 ──
ws3 = wb.create_sheet("요약", 0)
ws3.column_dimensions["A"].width = 34; ws3.column_dimensions["B"].width = 16
sm = [
    ("비교 기준일", "2026-12-22"),
    ("데이터", "운영 DB 미러(판매 12-22까지 적재분 반영)"),
    ("", ""),
    ("구 로직 발주 건수", len(old_c)),
    ("신 로직 발주 건수", len(new_c)),
    ("구 로직 총 발주수량", tot_old),
    ("신 로직 총 발주수량", tot_new),
    ("총량 차이(신-구)", tot_new - tot_old),
    ("", ""),
    ("발주 제외로 바뀐 품목", cnt["제외"]),
    ("수량 감소", cnt["감소"]),
    ("수량 증가", cnt["증가"]),
    ("신규 발주(구엔 없던 것)", cnt["신규"]),
    ("수량 동일", cnt["동일"]),
    ("", ""),
    ("[주의 1] 음수재고 소모품", "김포 보라실 재고 -4,833 등 — 재고 데이터 이상이 실재고 확인 전까지 대량 발주로 이어짐"),
    ("[주의 2] MOQ 올림 과잉", "종이액자·발도장엽서(MOQ 2000): 부족분 수십~수백 개인데 2,000 발주 — 검수 시 조정 권장"),
    ("", ""),
    ("비교 기준", "동일 데이터(2026-12-22 운영 미러)에 구/신 로직을 각각 실행 — 데이터 차이 없이 로직 차이만 비교"),
    ("참고", "구 로직은 판매 적재 후라 156건(12-22 00:35 파일의 88건 당시보다 판매 데이터가 채워져 더 많음)"),
]
for a, b in sm:
    ws3.append([a, b])
    ws3.cell(row=ws3.max_row, column=1).font = Font(bold=True, size=10)

out = r"C:\Users\PETDOC\Downloads\발주로직_신구비교_20261222.xlsx"
wb.save(out)
print("saved:", out)
print("cnt:", cnt, "tot_old:", tot_old, "tot_new:", tot_new)

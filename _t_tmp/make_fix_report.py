# 수정 결과 보고서 HTML 생성
import json, html
from datetime import date

d = json.load(open('_t_tmp/live_mirror_result.json', encoding='utf-8'))
cands = d['candidates']

def esc(x):
    return html.escape(str(x or ''))

# 분류
neg_fill = [c for c in cands if (c['current_qty'] or 0) < 0]
big_moq = [c for c in cands if c['moq'] >= 10 and (c['need_qty'] or 0) < c['moq']]
floor3 = [c for c in cands if (c['safety_qty'] or 0) == 3]
auto_driven = [c for c in cands if (c['auto_qty'] or 0) > 0 and c['safety_qty'] == c['auto_qty']]

total = sum(c['final_qty'] for c in cands)
total_neg = sum(c['final_qty'] for c in neg_fill)

rows_html = ""
for c in sorted(cands, key=lambda x: (x['branch_name'], -(x['need_qty'] or 0))):
    cur = c['current_qty'] or 0
    cur_style = 'color:#DC2626;font-weight:bold;' if cur < 0 else ''
    rows_html += f"""<tr>
      <td>{esc(c['branch_name'])}</td><td>{esc(c['item_name'])}</td>
      <td class="num" style="{cur_style}">{cur}</td>
      <td class="num">{c['manual_qty']}</td><td class="num">{c['auto_qty']}</td>
      <td class="num"><b>{c['safety_qty']}</b></td>
      <td class="num">{c['need_qty']}</td><td class="num">{c['moq']}</td>
      <td class="num"><b>{c['final_qty']}</b></td><td class="num">{c['order_unit_qty']}</td>
    </tr>"""

neg_html = ""
for c in sorted(neg_fill, key=lambda x: x['current_qty']):
    neg_html += f"""<tr><td>{esc(c['branch_name'])}</td><td>{esc(c['item_name'])}</td>
      <td class="num" style="color:#DC2626;font-weight:bold;">{c['current_qty']}</td>
      <td class="num">{c['safety_qty']}</td><td class="num">{c['need_qty']}</td><td class="num"><b>{c['final_qty']}</b></td></tr>"""

moq_html = ""
for c in sorted(big_moq, key=lambda x: -x['moq']):
    moq_html += f"""<tr><td>{esc(c['branch_name'])}</td><td>{esc(c['item_name'])}</td>
      <td class="num">{c['need_qty']}</td><td class="num">{c['moq']}</td><td class="num"><b>{c['final_qty']}</b></td></tr>"""

page = f"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><title>발주 로직 수정 결과 보고 (2026-12-22)</title>
<style>
body {{ font-family: 'Malgun Gothic', sans-serif; max-width: 1100px; margin: 24px auto; padding: 0 16px; color: #1F2937; font-size: 14px; }}
h1 {{ font-size: 22px; border-bottom: 3px solid #1E2761; padding-bottom: 8px; }}
h2 {{ font-size: 17px; margin-top: 32px; border-left: 5px solid #1E2761; padding-left: 8px; }}
h3 {{ font-size: 15px; margin-top: 20px; }}
table {{ border-collapse: collapse; width: 100%; margin-top: 8px; font-size: 12.5px; }}
th, td {{ border: 1px solid #D1D5DB; padding: 5px 7px; }}
th {{ background: #1E2761; color: white; }}
tr:nth-child(even) {{ background: #F9FAFB; }}
.num {{ text-align: right; }}
.card {{ background: #F8FAFC; border: 1px solid #CBD5E1; border-radius: 8px; padding: 12px 16px; margin-top: 10px; }}
.warn {{ background: #FEF3C7; border: 1px solid #F59E0B; border-radius: 8px; padding: 12px 16px; margin-top: 10px; }}
.good {{ background: #ECFDF5; border: 1px solid #10B981; border-radius: 8px; padding: 12px 16px; margin-top: 10px; }}
.bad {{ background: #FEF2F2; border: 1px solid #EF4444; border-radius: 8px; padding: 12px 16px; margin-top: 10px; }}
code {{ background: #E5E7EB; padding: 1px 5px; border-radius: 4px; font-size: 12px; }}
.grid {{ display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 10px; margin-top: 10px; }}
.stat {{ background: white; border: 1px solid #CBD5E1; border-radius: 8px; padding: 12px; text-align: center; }}
.stat .v {{ font-size: 26px; font-weight: bold; color: #1E2761; }}
.stat .l {{ font-size: 12px; color: #6B7280; }}
</style></head><body>
<h1>발주수량 산정 로직 수정 결과 보고</h1>
<p style="color:#6B7280;">2026-12-22 · inventory-sync · 커밋 428ee26 (로컬 — 푸시/배포 보류)</p>

<h2>1. 수정한 세 가지 결함</h2>
<div class="bad"><b>① 자동 우선 원칙이 코드에 없었음</b><br>
합의된 규칙은 "수동 우선 체크 품목 외에는 자동 계산 우선"이지만, 코드는 <code>max(수동, 자동, 최소값)</code>으로
수동값을 항상 하한처럼 사용했다. 수동 우선 플래그(<code>manual_safety_override</code>)는 394개 품번 중 <b>0개</b>만 체크된 상태라
사실상 모든 품목이 수동값 하한으로 움직이고 있었다. UI 안내 문구("체크 시에만 수동 우선")와 구현이 정반대였다.</div>
<div class="bad"><b>② 발주수량 = 안전재고 전량</b><br>
현재고를 빼지 않고 실효 안전재고를 통째로 발주해 입고 후 재고가 이중 누적됐다.
(광주 다담스톤함: 재고 13·안전 18인데 5개가 아니라 18개 발주)</div>
<div class="bad"><b>③ MOQ를 재고 하한으로 사용</b><br>
"최소 1 LOT 유지" 규칙이 하한을 MOQ로 잡아 MOQ 105인 스톤함의 실효 안전재고가 20→105로 부풀고,
재고 100개인데도 105개 발주가 걸렸다.</div>

<h2>2. 수정 후 규칙</h2>
<div class="good">
<b>실효 안전재고</b><br>
· 수동 우선 체크 품목·소모품 = max(수동 입력값, 상품별 최소 안전재고)<br>
· 그 외 비소모품 = max(자동 계산값, 상품별 최소 안전재고) — 수동값은 하한으로 반영되지 않음<br>
· 비소모품 최소 하한 3개 — MOQ는 하한이 아니라 발주 단위(올림)로만 사용<br><br>
<b>발주수량 = 부족분(실효 안전재고 − 현재고)을 MOQ 배수로 올림</b> — 음수 재고는 부족분에 자동 포함<br><br>
<b>검증</b>: 합성 시나리오 9개 전부 통과(자동우선/부족분/MOQ올림/수동우선/소모품/하한/음수재고), pytest 296개 통과
</div>

<h2>3. 운영 데이터 미러 검증 결과 (2026-12-22 기준)</h2>
<div class="grid">
<div class="stat"><div class="v">88 → 49</div><div class="l">발주 후보 건수 (기존 검수 파일 대비)</div></div>
<div class="stat"><div class="v">0건</div><div class="l">다담스톤함·스톤함유리 과다발주 — 전 지점 "재고 충분" 제외</div></div>
<div class="stat"><div class="v">{total:,}개</div><div class="l">후보 총 발주수량 — 이 중 음수 메움분 {total_neg:,}개(아래 주의)</div></div>
</div>

<div class="card"><b>문제였던 두 품목의 수정 후 판정 (전 지점)</b><br>
· 광주점 다담스톤함: 수동 18 / 자동 6 / 실효 <b>6</b> / 현재 13 → <b>재고 충분, 발주 제외</b> (지적하신 대로)<br>
· 화성2호점 스톤함유리: 수동 20 / 자동 0 / 실효 <b>3(최소 하한)</b> / 현재 100 → <b>재고 충분, 발주 제외</b> —
수동 20은 수동 우선 미체크라 반영되지 않고, MOQ 105도 더는 하한이 아님<br>
· 참고: 같은 품목이라도 판매가 있는 지점은 자동값이 살아있음 (일산 스톤함유리 자동 14, 세종 11 등) — 재고가 그 아래로 떨어지면 그때 부족분만 발주</div>

<h2>4. 수정 후 발주 후보 전체 (49건)</h2>
<table><tr><th>지점</th><th>상품</th><th>현재고</th><th>수동</th><th>자동</th><th>실효</th><th>부족분</th><th>MOQ</th><th>발주(내부)</th><th>발주서수량</th></tr>
{rows_html}</table>

<h2>5. 주의해서 봐야 할 사례</h2>
<div class="warn"><b>① 음수 재고 메움 발주 ({len(neg_fill)}건, {total_neg:,}개)</b><br>
부족분 로직상 음수 재고는 자동으로 메우는 방향이 맞지만(일산 한지수목함 -19 사례처럼 실제 미입고분이면 필요),
아래 대량 음수는 <b>재고 데이터 이상</b>일 가능성이 높다. 특히 김포 보라실 -4,833개는 단위 혼동이 의심된다.
발주 전에 해당 지점 실재고 확인이 필요하다.
<table><tr><th>지점</th><th>상품</th><th>현재고</th><th>실효</th><th>부족분</th><th>발주</th></tr>{neg_html}</table></div>

<div class="warn"><b>② MOQ 올림 과잉 ({len(big_moq)}건)</b><br>
부족분이 MOQ보다 작으면 올림 때문에 입고 후 재고가 크게 늘어난다. MOQ 자체가 거래처 제약이라 피할 수는 없지만,
저회전 품목은 발주 자체를 미루는 게 나을 수 있다. 검수 단계에서 조정 필요.
<table><tr><th>지점</th><th>상품</th><th>부족분</th><th>MOQ</th><th>발주</th></tr>{moq_html}</table></div>

<div class="card"><b>③ 최소 하한 3개 품목 ({len(floor3)}건)</b> — 판매 이력이 부족한 비소모품은 실효 3개로 계산돼
재고가 2개 이하로 떨어지면 소량 발주가 걸린다. 합의된 동작이지만, 사실상 단종/저회전 품목이라면
상품 설정에서 미발주(숨김) 처리하는 편이 낫다.</div>

<div class="card"><b>④ 판매 데이터 공백 주의</b> — 현재 sales_records는 12-15까지라 자동 계산값이 실제보다 낮게 나온다.
12-16 이후 판매를 업로드로 채우면 자동값이 올라가 후보·수량이 늘어날 수 있다. 이는 정상적인 반영이다.</div>

<h2>6. 판매내역 수동 입력 — 이미 기능이 있습니다</h2>
<div class="good">
<b>위치: 마스터 → 발주 주기 트래킹 → "🧾 판매내역(유비플러스) 엑셀 업로드"</b><br>
· 유비플러스에서 뽑은 엑셀(.xlsx)을 그대로 올리면 됨 — 컬럼: 판매일시/지점/고객명/상품명/품번/수량<br>
· <b>칼럼 수정 불필요</b> — customer_name은 원래 nullable이고 스키마 변경 없이 그대로 적재됨<br>
· <b>고객명은 비워 두면 됨</b> — 어차피 평문은 저장되지 않고 해시만 보관(PII 정책), 연락처는 애초에 저장하지 않음<br>
· 파일에 든 날짜는 기존 데이터를 지우고 교체 — 자동 수신이 꺼진 기간을 채우는 용도로 정확히 맞음<br>
· 나중에 자동 수신이 복구돼도 같은 날짜는 실제 데이터로 자동 교체되므로 수동 입력분이 남아 더블카운트될 일이 없음<br>
· 롤업(월별 집계)도 자동으로 dirty 표시돼 재계산됨<br>
· 주의: 한 파일은 4MB 이하, 날짜 단위로 나눠서 업로드. 같은 날짜가 두 파일에 걸치면 먼저 올린 게 지워짐<br>
· 안내 문구도 이번 커밋에서 이 내용으로 보강해 둠
</div>

<h2>7. 남은 결정 사항 (코드는 현재 합의된 대로 동작)</h2>
<div class="card">
· <b>대량 음수 재고 정합성</b> — 김포 보라실 -4,833 같은 데이터 이상은 재고 실사/동기화 쪽 문제라 발주 로직과 별도로 봐야 함<br>
· <b>저회전 고MOQ 품목</b> — 스톤함(MOQ 105)처럼 한 번 시키면 몇 년치가 되는 품목은 하한 3개에 걸려 소진 시 105개 발주가 뜰 수 있음. 검수에서 조정하거나, 아예 미발주 처리하거나, MOQ 협상이 필요할 수 있음<br>
· <b>수동 안전재고 값들</b> — 비소모품 미체크 품목의 수동값은 이제 자동값 상한(×3) 참고 외에는 쓰이지 않음. 특정 품목을 수동으로 관리하고 싶으면 상품 설정에서 "수동 안전재고 우선" 체크 필요<br>
· <b>배포</b> — 커밋은 로컬(devin/inventory-inspection)에만 있고 푸시하지 않았음. 푸시하면 main 머지 시 자동 배포되므로 시점은 사용자 결정
</div>
</body></html>"""

out = r"C:\Users\PETDOC\Downloads\발주로직수정_결과_20261222.html"
open(out, "w", encoding="utf-8").write(page)
print("saved", out, len(page), "bytes")
print("neg_fill", len(neg_fill), "big_moq", len(big_moq), "floor3", len(floor3), "auto_driven", len(auto_driven))

# HTML 보고서 생성 — 발주서 검수 결과 분석
import sys, pathlib, math, html
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from analyze_po_workbook import load_analysis
from order_policy import regular_order_qty
from collections import Counter

OUT = r'C:\Users\PETDOC\Downloads\발주서검수_분석_20261222.html'
rows, meta = load_analysis()


def esc(x):
    return html.escape('' if x is None else str(x))


def num(x):
    if x is None:
        return '-'
    try:
        f = float(x)
        return str(int(f)) if f == int(f) else f'{f:.1f}'
    except Exception:
        return esc(x)


def f2(x):
    return '-' if x is None else f'{x:.2f}'


def days(x):
    if x is None:
        return '판매없음'
    if x < 0:
        return '0'
    return f'{x:.1f}'


def auto_only_qty(d):
    need = max(0, int(d['auto_calc'] or 0) - int(d['cur'] or 0))
    return math.ceil(need / d['moq_calc']) * d['moq_calc'] if need > 0 else 0


def policy_qty(d):
    # 참고용: 정기 14일/입고 3일/버퍼 5%. 현재 운영 로직이 아니라 order_policy.py의 미연결 공식.
    return regular_order_qty(d['avg_exact'], max(0, d['cur']), buffer=.05, moq=d['moq_calc'])


def classify_action(d):
    cur = int(d['cur'] or 0)
    sysq = int(d['sysq'] or 0)
    if cur < 0:
        return ('stock', '음수 재고 — 발주 전 재고 데이터 확인')
    if sysq == 0:
        if d.get('pending_orders'):
            return ('pending', '미입고분 입고/중복 접수 확인')
        return ('neutral', '시스템 제외 — 수기 필요성 개별 확인')
    if (d['avg_exact'] or 0) <= 0:
        if cur > 0:
            return ('hold', '보류 검토 — 최근 56일 판매 없음')
        return ('review', '최소 진열재고 필요 여부 확인')
    cd = d.get('cur_days') or 0
    pd = d.get('post_days') or 0
    if cd >= 30:
        return ('hold', '보류 검토 — 현재고만 30일+')
    if cd >= 14:
        return ('hold', '보류/축소 검토 — 현재고만 14일+')
    if sysq > int(d.get('need_moq') or 0):
        return ('reduce', '부족분 기준으로 축소 검토')
    if pd >= 30:
        return ('review', '입고 후 30일+ — 안전재고/MOQ 재검토')
    return ('ok', '상대적으로 정상 범위')


def badge(cls, text):
    return f'<span class="badge {cls}">{esc(text)}</span>'


def row_action_badge(d):
    return badge(d['action_cls'], d['action'])


for d in rows:
    d['auto_only_qty'] = auto_only_qty(d)
    d['policy_qty'] = policy_qty(d)
    d['action_cls'], d['action'] = classify_action(d)


def make_table(items, cols, table_id=''):
    th = ''.join(f'<th>{esc(c[0])}</th>' for c in cols)
    body = []
    for d in items:
        tds = ''.join(f'<td class="{c[2]}">{c[1](d)}</td>' for c in cols)
        body.append(f'<tr>{tds}</tr>')
    return (f'<div class="tblwrap"><table id="{table_id}"><thead><tr>{th}</tr></thead>'
            f'<tbody>{"".join(body)}</tbody></table></div>')


ordered = [d for d in rows if d['sysq'] > 0]
withavg = [d for d in ordered if (d['avg_exact'] or 0) > 0]
small_sales = [d for d in rows if d['moq_calc'] < 100 and (d['avg_exact'] or 0) > 0]
small_ordered = [d for d in small_sales if d['sysq'] > 0]
small_sys = sum(d['sysq'] for d in small_ordered)
small_need = sum(d['need_moq'] for d in small_ordered)
vanish = [d for d in ordered if d['cur'] >= d['auto_calc']]
driver_ordered = Counter(d['driver'] for d in ordered)

bucket_defs = [('0~7일', 0, 7), ('7~14일', 7, 14), ('14~21일', 14, 21),
               ('21~30일', 21, 30), ('30~60일', 30, 60), ('60일+', 60, 10**9)]
buckets = []
for label, lo, hi in bucket_defs:
    buckets.append((label, sum(1 for d in withavg if (d['post_days'] or 0) >= lo and (d['post_days'] or 0) < hi)))
maxbc = max([x[1] for x in buckets] or [1])
bar_html = ''.join(
    f'<div class="barrow"><div class="barlabel">{esc(label)}</div>'
    f'<div class="bartrack"><div class="bar" style="width:{cnt / maxbc * 100:.1f}%"></div></div>'
    f'<div class="barcnt">{cnt}</div></div>'
    for label, cnt in buckets
)

risky = sorted(withavg, key=lambda d: ((d['post_days'] or 0), max(0, d['sysq'] - d['need_moq'])), reverse=True)[:22]
negatives = [d for d in rows if d['cur'] < 0]
diffs = [d for d in rows if str(d['시스템 판정/비고']).startswith('수량 불일치')]
sysonly = [d for d in rows if str(d['시스템 판정/비고']).startswith('기존 양식에 없음')]
legacyonly = [d for d in rows if str(d['시스템 판정/비고']).startswith('시스템 발주 대상 아님')]
pendingrows = [d for d in rows if str(d['시스템 판정/비고']).startswith('시스템에서는 미입고')]
sample = next(d for d in rows if d['지점'] == '경기 광주점' and '다담스톤함_소형' in d['상품명'])

common_cols = [
    ('지점', lambda d: esc(d['지점']), ''),
    ('상품명', lambda d: esc(d['상품명']), 'item'),
    ('현재', lambda d: num(d['cur']), 'r'),
    ('일평균', lambda d: f2(d['avg_exact']), 'r'),
    ('현재 커버', lambda d: days(d['cur_days']), 'r'),
    ('수동 안전', lambda d: num(d['manual_db']), 'r'),
    ('자동 안전', lambda d: num(d['auto_calc']), 'r'),
    ('실효 안전', lambda d: num(d['eff_calc']), 'r'),
    ('시스템 발주', lambda d: f'<b>{num(d["sysq"])}</b>', 'r'),
    ('부족분 기준', lambda d: num(d['need_moq']), 'r'),
    ('입고후 커버', lambda d: days(d['post_days']), 'r'),
    ('결정 요인', lambda d: esc(d['driver']), ''),
    ('판단', lambda d: row_action_badge(d), ''),
]
risky_html = make_table(risky, common_cols, 'riskyTable')
sysonly_html = make_table(sysonly, common_cols, 'sysonlyTable')

neg_cols = [
    ('지점', lambda d: esc(d['지점']), ''),
    ('상품명', lambda d: esc(d['상품명']), 'item'),
    ('현재', lambda d: num(d['cur']), 'r neg'),
    ('일평균', lambda d: f2(d['avg_exact']), 'r'),
    ('실효 안전', lambda d: num(d['eff_calc']), 'r'),
    ('시스템 발주', lambda d: num(d['sysq']), 'r'),
    ('입고후 재고', lambda d: num(d['post_stock']), 'r'),
    ('부족분 기준', lambda d: num(d['need_moq']), 'r'),
    ('비고', lambda d: esc(d['시스템 판정/비고']), ''),
]
neg_html = make_table(negatives, neg_cols, 'negTable')

diff_cols = [
    ('지점', lambda d: esc(d['지점']), ''),
    ('상품명', lambda d: esc(d['상품명']), 'item'),
    ('현재', lambda d: num(d['cur']), 'r'),
    ('일평균', lambda d: f2(d['avg_exact']), 'r'),
    ('시스템', lambda d: f'<b>{num(d["sysq"])}</b>', 'r'),
    ('수기', lambda d: num(d['legacyq']), 'r'),
    ('부족분 기준', lambda d: num(d['need_moq']), 'r'),
    ('자동안전 기준', lambda d: num(d['auto_only_qty']), 'r'),
    ('참고 수요식', lambda d: num(d['policy_qty']), 'r'),
    ('판단', lambda d: row_action_badge(d), ''),
]
diff_html = make_table(diffs, diff_cols, 'diffTable')

legacy_cols = [
    ('지점', lambda d: esc(d['지점']), ''),
    ('상품명', lambda d: esc(d['상품명']), 'item'),
    ('현재', lambda d: num(d['cur']), 'r'),
    ('일평균', lambda d: f2(d['avg_exact']), 'r'),
    ('실효/추정 안전', lambda d: num(d['eff_calc']), 'r'),
    ('수기 수량', lambda d: num(d['legacyq']), 'r'),
    ('시스템 판단', lambda d: esc(d['사유']), ''),
]
legacy_html = make_table(legacyonly, legacy_cols, 'legacyTable')


def pending_detail(d):
    vals = []
    for p in d.get('pending_orders', [])[:4]:
        vals.append(esc(f"{p.get('purchase_datetime', '')[:16]} · {num(p.get('inventory_qty') or p.get('quantity'))}개 · {p.get('status')}"))
    return '<br>'.join(vals) or '-'

pending_cols = [
    ('지점', lambda d: esc(d['지점']), ''),
    ('상품명', lambda d: esc(d['상품명']), 'item'),
    ('현재', lambda d: num(d['cur']), 'r'),
    ('수기 수량', lambda d: num(d['legacyq']), 'r'),
    ('미입고 상태', lambda d: esc(d['시스템 판정/비고']), ''),
    ('미입고 접수/승인 내역', pending_detail, ''),
]
pending_html = make_table(pendingrows, pending_cols, 'pendingTable')

full_cols = [
    ('#', lambda d: num(d['_row']), 'r'),
    ('지점', lambda d: esc(d['지점']), ''),
    ('상품명', lambda d: esc(d['상품명']), 'item'),
    ('검수 판정', lambda d: esc(d['시스템 판정/비고']), ''),
    ('현재', lambda d: num(d['cur']), 'r'),
    ('일평균', lambda d: f2(d['avg_exact']), 'r'),
    ('수동', lambda d: num(d['manual_db']), 'r'),
    ('자동', lambda d: num(d['auto_calc']), 'r'),
    ('실효', lambda d: num(d['eff_calc']), 'r'),
    ('시스템', lambda d: f'<b>{num(d["sysq"])}</b>', 'r'),
    ('수기', lambda d: num(d['legacyq']), 'r'),
    ('부족분', lambda d: num(d['need_moq']), 'r'),
    ('자동기준', lambda d: num(d['auto_only_qty']), 'r'),
    ('수요식', lambda d: num(d['policy_qty']), 'r'),
    ('현재 커버', lambda d: days(d['cur_days']), 'r'),
    ('입고후 커버', lambda d: days(d['post_days']), 'r'),
    ('결정요인', lambda d: esc(d['driver']), ''),
    ('판단', lambda d: row_action_badge(d), ''),
]
full_html = make_table(rows, full_cols, 'fullTable')

driver_text = ' · '.join(f'{k} {v}건' for k, v in driver_ordered.most_common())
manual_gt_auto = sum(1 for d in rows if d['manual_db'] > d['auto_calc'])
cur14 = sum(1 for d in withavg if (d['cur_days'] or 0) >= 14)
post60 = sum(1 for d in withavg if (d['post_days'] or 0) >= 60)
small_over_pct = ((small_sys - small_need) / small_need * 100) if small_need else 0

css = r'''
:root{--ink:#172033;--muted:#667085;--line:#E4E7EC;--blue:#1E2761;--red:#B42318;}
*{box-sizing:border-box}body{font-family:"Malgun Gothic","Apple SD Gothic Neo",Arial,sans-serif;margin:0;background:#F2F4F7;color:var(--ink);font-size:14px;line-height:1.45}.page{max-width:1500px;margin:0 auto;padding:28px}h1{font-size:28px;margin:0 0 6px;color:var(--blue)}h2{font-size:20px;margin:30px 0 10px;color:var(--blue)}h3{font-size:16px;margin:22px 0 8px}p{margin:6px 0}.muted{color:var(--muted)}.card{background:white;border:1px solid var(--line);border-radius:14px;padding:18px;margin:14px 0;box-shadow:0 1px 2px rgba(16,24,40,.04)}.hero{background:linear-gradient(135deg,#172554,#1E3A8A);color:white;border:none}.hero h1,.hero .muted{color:white}.pill{display:inline-block;border-radius:999px;padding:4px 10px;font-size:12px;font-weight:700;margin:3px 4px 3px 0}.pill.warn{background:#FEF0C7;color:#93370D}.pill.info{background:#DBEAFE;color:#1D4ED8}.pill.bad{background:#FEE2E2;color:#991B1B}.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px}.kpi{background:white;border:1px solid var(--line);border-radius:12px;padding:14px}.kpi .v{font-size:26px;font-weight:800;color:var(--blue)}.kpi .l{font-size:12px;color:var(--muted);margin-top:3px}.verdict{border-left:6px solid var(--red);background:#FFF7F6}.verdict strong{color:var(--red)}.grid2{display:grid;grid-template-columns:1.15fr .85fr;gap:14px}@media(max-width:980px){.grid2{grid-template-columns:1fr}}.formula{font-family:Consolas,monospace;background:#F8FAFC;border:1px solid var(--line);border-radius:10px;padding:12px;overflow:auto}.calc{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:10px;margin-top:10px}.calc div{border:1px solid var(--line);border-radius:10px;padding:10px;background:#FCFCFD}.calc b{display:block;font-size:22px;color:var(--blue)}.tblwrap{overflow:auto;border:1px solid var(--line);border-radius:10px;max-height:720px}table{border-collapse:separate;border-spacing:0;width:100%;background:white;font-size:12.5px}th{position:sticky;top:0;background:#1E2761;color:white;text-align:left;padding:8px 7px;z-index:2;white-space:nowrap}td{border-bottom:1px solid #EAECF0;padding:7px;vertical-align:top}tr:hover td{background:#F8FAFC}td.r{text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums}td.item{min-width:230px}td.neg{color:var(--red);font-weight:800}.badge{display:inline-block;border-radius:999px;padding:3px 8px;font-size:11px;font-weight:700;white-space:nowrap}.badge.hold{background:#FEE2E2;color:#991B1B}.badge.reduce{background:#FFEDD5;color:#9A3412}.badge.review{background:#FEF9C3;color:#854D0E}.badge.stock{background:#F3E8FF;color:#6B21A8}.badge.pending{background:#DBEAFE;color:#1D4ED8}.badge.ok{background:#D1FADF;color:#067647}.badge.neutral{background:#E5E7EB;color:#374151}.barrow{display:grid;grid-template-columns:80px 1fr 34px;align-items:center;gap:8px;margin:7px 0}.barlabel{font-size:12px;color:var(--muted)}.bartrack{height:18px;background:#EEF2F6;border-radius:8px;overflow:hidden}.bar{height:100%;background:linear-gradient(90deg,#60A5FA,#1E3A8A);border-radius:8px}.barcnt{font-weight:700;text-align:right}.small{font-size:12px;color:var(--muted)}.toc a{display:inline-block;margin:3px 10px 3px 0;color:#1D4ED8;text-decoration:none}.searchbox{width:100%;max-width:460px;padding:9px 10px;border:1px solid #D0D5DD;border-radius:8px;margin:6px 0 10px}code{background:#F2F4F7;padding:1px 4px;border-radius:4px}@media print{body{background:white}.page{padding:0;max-width:none}.card{box-shadow:none;break-inside:avoid}th{position:static}.tblwrap{max-height:none;overflow:visible}}
'''

body = f'''
<div class="page">
<div class="card hero">
  <h1>발주서 검수 결과 분석</h1>
  <p>원본: 발주서검수결과_20261222_0035.xlsx · 분석 기준일 2026-12-22</p>
  <p class="muted">핵심 질문: “펫네스트 다담스톤함 소형처럼 재고가 충분한데 왜 발주가 나왔는가?”</p>
  <div><span class="pill bad">구조적 과다발주 위험 확인</span><span class="pill warn">판매 데이터는 {esc(meta['maxsale'])}까지 — 일평균 과소추정 가능</span><span class="pill info">수량 계산식과 안전재고 기준 혼합</span></div>
</div>

<div class="card verdict">
  <h2 style="margin-top:0">1. 결론 — 지적하신 내용이 맞습니다</h2>
  <p><strong>경기 광주점 [펫네스트] 다담스톤함_소형(S)</strong>은 자동 안전재고 기준으로만 보면 <b>6개</b>이고 현재고는 <b>13개</b>라서 발주할 필요가 없습니다.</p>
  <p>그런데 시스템이 18개를 산출한 이유는 두 단계가 겹쳐 있기 때문입니다.</p>
  <ol>
    <li>자동 계산값 6개가 아니라 <b>기존 수동 안전재고 18개</b>가 실효 안전재고로 선택됐습니다.</li>
    <li>현재고 13개가 18개보다 낮다는 이유만으로 발주 대상이 됐고, 시스템은 부족분 5개가 아니라 <b>실효 안전재고 18개를 그대로 발주 수량</b>으로 출력합니다.</li>
  </ol>
  <p>즉, “안전재고가 과하다”는 문제와 “안전재고를 발주 수량으로 그대로 쓰는 구조” 문제가 동시에 있습니다.</p>
  <div class="calc">
    <div><span class="small">현재고</span><b>{sample['cur']}개</b></div>
    <div><span class="small">일평균</span><b>{sample['avg_exact']:.2f}개</b></div>
    <div><span class="small">자동 안전재고<br>0.82×7일</span><b>{sample['auto_calc']}개</b></div>
    <div><span class="small">수동 안전재고</span><b>{sample['manual_db']}개</b></div>
    <div><span class="small">현재 시스템 발주</span><b style="color:#B42318">{sample['sysq']}개</b></div>
    <div><span class="small">자동 기준이면</span><b style="color:#067647">0개</b></div>
    <div><span class="small">수동 18 유지 시 부족분</span><b>5개</b></div>
    <div><span class="small">order_policy 참고식</span><b>{sample['policy_qty']}개</b></div>
  </div>
  <p class="small">order_policy 참고식은 아직 운영 발주 계산에 연결되지 않은 별도 정책식(14일 주기·입고 3일·버퍼 5%)입니다. 운영 적용값이 아니라 비교 참고치입니다.</p>
</div>

<div class="kpis">
  <div class="kpi"><div class="v">107건</div><div class="l">검수 파일 전체 행</div></div>
  <div class="kpi"><div class="v">88건</div><div class="l">시스템 발주수량이 있는 행</div></div>
  <div class="kpi"><div class="v">{len(vanish)}/88</div><div class="l">자동 안전재고만 기준으로 하면 사라지는 발주</div></div>
  <div class="kpi"><div class="v">{cur14}/{len(withavg)}</div><div class="l">판매 있는 발주행 중 현재고만 14일+ 커버</div></div>
  <div class="kpi"><div class="v">{post60}/{len(withavg)}</div><div class="l">입고 후 재고가 60일+가 되는 발주행</div></div>
  <div class="kpi"><div class="v">+{small_over_pct:.0f}%</div><div class="l">소형·판매있음 품목: 시스템 {small_sys}개 vs 부족분 {small_need}개</div></div>
</div>

<div class="grid2">
  <div class="card">
    <h2>2. 구조적 원인</h2>
    <div class="formula">현재고 &lt; 실효 안전재고 → 발주 대상<br>발주수량 = ceil(실효 안전재고 / MOQ) × MOQ<br><br>※ 현재고는 대상 여부에만 쓰고, 수량 계산에서는 빼지 않음</div>
    <p>이 구조에서는 재고가 안전재고보다 <b>1개만 부족해도 안전재고 전체를 다시 주문</b>합니다. 반대로 재고가 음수로 크게 부족해도 안전재고만 주문하므로 도착 후에도 부족할 수 있습니다.</p>
    <p>수동 안전재고도 자동 계산을 사실상 덮어쓰고 있습니다. 전체 107건 중 수동값이 자동값보다 큰 행은 <b>{manual_gt_auto}건</b>이고, 시스템 발주 88건의 결정 요인은 <b>{esc(driver_text)}</b>입니다. 자동 계산 단독 주도는 0건입니다.</p>
  </div>
  <div class="card">
    <h2>입고 후 재고 커버일수 분포</h2>
    <p class="small">판매 이력이 있는 시스템 발주행 {len(withavg)}건 기준. 판매 데이터가 12/15에서 멈춰 있어 실제보다 커버일수가 길게 나올 수 있습니다.</p>
    {bar_html}
  </div>
</div>

<div class="card toc"><b>목차</b><br><a href="#risk">과다발주 우선 검토</a><a href="#negative">음수 재고</a><a href="#diff">수량 불일치</a><a href="#sysonly">시스템만 산출</a><a href="#legacy">시스템 제외/미입고</a><a href="#full">전체 표</a><a href="#recommend">개선안</a></div>

<div class="card" id="risk">
  <h2>3. 과다발주 우선 검토 — 입고 후 커버일수 상위</h2>
  <p>현재고만으로 14일 또는 30일 이상 버티는데도 시스템 발주가 나온 행이 많습니다. 특히 MOQ 하한이 큰 블루어 품목은 “한 번 필요하면 1 LOT” 논리가 안전재고 하한으로 들어가면서 과대 발주를 증폭합니다.</p>
  {risky_html}
</div>

<div class="card" id="negative">
  <h2>4. 음수 재고 — 수량 로직의 반대쪽 문제</h2>
  <p>음수 재고는 실제 창고 재고가 음수라는 뜻이 아니라 재고 동기화/스캔 누락 등 데이터 불일치 신호로 먼저 봐야 합니다. 다만 수식상으로도 현재 방식은 모순입니다. 예를 들어 현재고 -19개, 안전재고 15개인데 15개만 발주하면 입고 후에도 -4개입니다.</p>
  {neg_html}
</div>

<div class="card" id="diff">
  <h2>5. 수량 불일치 11건 — 시스템/수기/대안 비교</h2>
  <p class="small">부족분 기준 = 현재 실효 안전재고를 유지한다고 가정하고 max(0, 실효−현재고)를 MOQ 배수로 올림. 자동안전 기준 = 수동 안전재고를 빼고 자동 계산만 target으로 본 참고치. 수요식 = order_policy.py의 미연결 14일 정기식 참고치.</p>
  {diff_html}
</div>

<div class="card" id="sysonly">
  <h2>6. 기존 양식에 없고 시스템만 산출한 25건</h2>
  <p>이 항목들은 기존 수기 발주서에는 없으므로 특히 과다발주가 그대로 추가될 위험이 큽니다. “보류/축소” 배지가 붙은 행은 이번 발주에서 제외하거나 수량을 다시 계산하는 편이 안전합니다.</p>
  {sysonly_html}
</div>

<div class="card" id="legacy">
  <h2>7. 시스템이 발주 대상에서 제외한 수기 항목</h2>
  <h3>재고 충분/미등록/숨김 등으로 제외된 15건</h3>
  {legacy_html}
  <h3>미입고 접수/승인으로 보류된 4건</h3>
  <p class="small">쓰담쓰담유골함 광주점은 12/16과 12/18 접수가 모두 열려 있어 중복 접수 여부를 확인할 필요가 있습니다.</p>
  {pending_html}
</div>

<div class="card" id="full">
  <h2>8. 전체 107건 상세 표</h2>
  <input class="searchbox" placeholder="지점/상품명/판정 검색" oninput="filterFull(this.value)">
  {full_html}
</div>

<div class="card" id="recommend">
  <h2>9. 권장 조치</h2>
  <h3>이번 발주 운영</h3>
  <ul>
    <li>시스템 자동 수량을 그대로 발주서에 사용하지 않는 편이 안전합니다. 최소한 “보류/축소” 배지 행은 사람이 다시 확인해야 합니다.</li>
    <li>다담스톤함 소형 광주점은 자동 기준으로는 0개, 수동 18개를 유지해도 부족분은 5개입니다. 18개 발주는 과합니다.</li>
    <li>판매 데이터가 12/15에서 멈춰 있으므로, 최근 실제 판매가 많았던 품목은 이번 파일의 일평균이 낮게 나옵니다. 그래도 이번 과다발주의 주원인은 데이터 공백이 아니라 수량식 구조입니다.</li>
    <li>음수 재고는 발주 수량 계산 전에 재고 동기화/스캔 누락 여부를 먼저 확인해야 합니다.</li>
  </ul>
  <h3>코드/정책 개선 우선순위</h3>
  <ol>
    <li><b>안전재고(재주문 기준)와 발주수량 분리</b> — 가장 급합니다. 최소 수정은 <code>max(0, 실효안전재고−현재고−미입고)</code>를 MOQ 올림하는 것입니다.</li>
    <li><b>이미 있는 order_policy.py 수요식을 운영 계산에 연결할지 결정</b> — 테스트된 14일/월간 수요식이 있지만 현재 `_compute_purchase_order_candidates`에서는 전혀 호출되지 않습니다.</li>
    <li><b>수동 안전재고의 의미 재정의</b> — 현재는 자동값보다 큰 수동값이 사실상 영구 하한입니다. “최소 진열재고”인지 “사람이 강제한 재주문점”인지 나누지 않으면 자동화가 작동하지 않습니다.</li>
    <li><b>MOQ를 안전재고 하한으로 쓰는 규칙 재검토</b> — MOQ는 발주가 필요할 때 수량을 올리는 제약이어야지, 그 자체로 재고 목표가 되면 저회전 품목에서 수개월치 재고가 쌓입니다.</li>
    <li><b>미입고 수량 반영</b> — 접수/승인 상태가 있다고 무조건 제외하지 말고, 미입고 수량을 가용재고에 더해 부족분을 계산해야 합니다.</li>
    <li><b>검수 엑셀에 계산 근거 컬럼 고정</b> — 수동/자동/실효 안전재고, 결정 요인, 현재 커버일수, 부족분 기준 수량을 항상 보여줘야 사람이 검수할 수 있습니다.</li>
  </ol>
</div>

<div class="card">
  <h2>분석 방법 및 주의</h2>
  <ul class="small">
    <li>엑셀의 현재고/일평균을 우선 사용하고, 운영 DB의 안전재고·상품·판매 데이터로 자동 안전재고를 재계산했습니다. 대표 품목의 자동값 6개는 파일의 일평균 0.82와 정확히 일치합니다.</li>
    <li>시스템 발주 88건은 모두 <code>ceil(실효 안전재고 / MOQ) × MOQ</code>와 정확히 일치했습니다. 즉 수량이 우연이 아니라 현재 코드 공식 그대로입니다.</li>
    <li>판매 원천은 최근 {esc(meta['maxsale'])}까지입니다. 이후 날짜가 계산상 무판매로 들어가 일평균이 낮아지므로, 커버일수는 실제보다 길게 추정될 수 있습니다.</li>
    <li>2000개 단위 소모품은 총량을 크게 왜곡해서, 별도로 MOQ 100 미만·판매 이력 있는 품목 기준을 함께 계산했습니다.</li>
  </ul>
</div>
</div>
<script>
function filterFull(q){{q=(q||'').trim().toLowerCase();document.querySelectorAll('#fullTable tbody tr').forEach(function(tr){{tr.style.display=!q||tr.innerText.toLowerCase().includes(q)?'':'none';}});}}
</script>
'''

html_doc = ('<!doctype html><html lang="ko"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>발주서 검수 결과 분석 — 2026-12-22</title>'
            f'<style>{css}</style></head><body>{body}</body></html>')

pathlib.Path(OUT).write_text(html_doc, encoding='utf-8')
print(OUT)
print('bytes', pathlib.Path(OUT).stat().st_size)

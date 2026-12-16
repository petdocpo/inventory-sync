import re, ast
from collections import Counter

src = open('main.py', encoding='utf-8').read()
tree = ast.parse(src)

# 문자열형 위험 필드(숫자/id/bool 제외). 여기에 해당하면 무조건 후보.
RISKY_KEYS = {
    'customer', 'customer_name', 'memo', 'note', 'comment', 'message', 'title',
    'name', 'ua', 'user_agent', 'writer', 'writer_name', 'contact', 'reason',
    'text', 'answer', 'answer_text', 'question', 'item_name', 'branch_name',
    'content', 'body', 'description', 'desc', 'label', 'option_label',
    'question_text', 'sent_by', 'evaluated_by', 'closed_by', 'saved_by',
    'device_label', 'login_id', 'ip', 'address', 'phone', 'email',
    'vendor_name', 'alias_name', 'keyword', 'match_keyword', 'detail', 'remarks',
}
# 숫자/bool 필드 — 이스케이프 불필요(HTML에서 문자열만 위험)
SAFE_KEYS = {
    'id', 'qty', 'cnt', 'count', 'num', 'ok', 'warn', 'total', 'price', 'amount',
    'delta', 'diff_qty', 'ups_qty', 'counted_qty', 'scan_qty', 'qr_qty',
    'result_quantity', 'stock', 'quantity', 'days', 'rank', 'seq', 'year', 'month',
    'weekday', 'amount_total', 'count_in', 'count_out', 'n', 'v', 'idx',
}
# 비HTML 목적이라고 보기 어려운 함수라도 일단 HTML 태그 포함 여부로 판별

def func_has_html(fn_node):
    for sub in ast.walk(fn_node):
        if isinstance(sub, ast.Constant) and isinstance(sub.value, str):
            if re.search(r'<(div|td|tr|th|table|span|option|input|select|button|a |a>|p |p>|h\d|label|li|ul|form|script|textarea)\b', sub.value):
                return True
    return False

hits = []
for node in ast.walk(tree):
    if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
        continue
    if not func_has_html(node):
        continue
    fn_src = ast.get_source_segment(src, node) or ''
    for sub in ast.walk(node):
        if not isinstance(sub, ast.JoinedStr):
            continue
        # f-string이 HTML 태그를 포함하지 않으면 스킵 (데이터 처리용)
        lit = ''.join(x.value for x in sub.values if isinstance(x, ast.Constant) and isinstance(x.value, str))
        if '<' not in lit:
            continue
        for v in sub.values:
            if not isinstance(v, ast.FormattedValue):
                continue
            seg = ast.get_source_segment(src, v.value) or ''
            if 'escape(' in seg or '_esc(' in seg or '_fmt' in seg or 'strftime' in seg:
                continue
            # subscript key 추출
            keys = re.findall(r"\[\s*['\"]([a-zA-Z_0-9]+)['\"]\s*\]", seg)
            if not keys:
                continue
            risky = [k for k in keys if k in RISKY_KEYS]
            unknown = [k for k in keys if k not in RISKY_KEYS and k not in SAFE_KEYS]
            if risky or unknown:
                tag = 'RISKY' if risky else 'unknown'
                hits.append((node.name, sub.lineno, tag, ','.join(risky or unknown), seg[:90]))

print(f"candidates: {len(hits)}")
c = Counter(h[0] for h in hits)
for fn, n in c.most_common(30):
    print(f"  {fn}: {n}")
print("---RISKY first---")
risky_hits = [h for h in hits if h[2] == 'RISKY']
for fn, ln, tag, keys, seg in risky_hits[:80]:
    print(f"{fn}:{ln} [{keys}] {seg}")
print(f"---total risky {len(risky_hits)}, unknown {len(hits)-len(risky_hits)}---")

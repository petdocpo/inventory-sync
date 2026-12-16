import re, ast
from collections import Counter

src = open('main.py', encoding='utf-8').read()
tree = ast.parse(src)

hits = []
for node in ast.walk(tree):
    if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
        continue
    for sub in ast.walk(node):
        if not isinstance(sub, ast.JoinedStr):
            continue
        for v in sub.values:
            if not isinstance(v, ast.FormattedValue):
                continue
            e = v.value
            if isinstance(e, ast.Call) and isinstance(e.func, ast.Name) and e.func.id == '_esc':
                continue
            seg = ast.get_source_segment(src, e) or ''
            if re.search(r"\w+\s*\[\s*['\"]", seg):
                hits.append((node.name, sub.lineno, seg[:80]))

print(f"raw-subscript-interpolations: {len(hits)}")
c = Counter(h[0] for h in hits)
for fn, n in c.most_common(40):
    print(f"  {fn}: {n}")
print("---samples---")
for fn, ln, seg in hits[:60]:
    print(f"{fn}:{ln}: {seg}")

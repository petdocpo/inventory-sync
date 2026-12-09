# -*- coding: utf-8 -*-
"""Vercel 오래된 배포 일괄 삭제 — 프로젝트별 최신 1개만 유지."""
import json, sys, time, urllib.request, urllib.error

TOKEN = json.load(open(r'C:\Users\PETDOC\AppData\Roaming\com.vercel.cli\Data\auth.json', encoding='utf-8'))['token']
TEAM = 'team_BRDlUbFAlYtIhoCl3FDNJtYS'
PROJECTS = {
    'inventory-sync': 'prj_7HJh7xGQNWIKKksp6s0cEqdOEusP',
    'smallbiz-app': 'prj_TDmJ7ikwC2YkPFf0MKA6DxPjpmka',
}
KEEP = 3  # 최신 N개 유지 (롤백 여지)

def api(path, method='GET'):
    req = urllib.request.Request('https://api.vercel.com' + path,
                                 headers={'Authorization': 'Bearer ' + TOKEN}, method=method)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            body = r.read()
            return r.status, json.loads(body) if body else {}
    except urllib.error.HTTPError as e:
        return e.code, e.read()[:200]

def list_all(project_id):
    deps, until = [], None
    while True:
        q = f'/v6/deployments?projectId={project_id}&limit=100&teamId={TEAM}'
        if until:
            q += f'&until={until}'
        st, body = api(q)
        if st != 200:
            print('LIST FAIL', st, body); break
        batch = body.get('deployments', [])
        if not batch:
            break
        deps.extend(batch)
        pag = body.get('pagination') or {}
        nxt = pag.get('next')
        if not nxt or len(batch) < 100:
            break
        until = nxt
        time.sleep(0.2)
    return deps

for name, pid in PROJECTS.items():
    deps = list_all(pid)
    deps.sort(key=lambda d: d.get('created', 0), reverse=True)
    keep = deps[:KEEP]
    rest = deps[KEEP:]
    print(f'[{name}] total={len(deps)} keep={len(keep)} delete={len(rest)}')
    for d in keep:
        print('  KEEP', d['uid'], d['url'])
    ok = fail = 0
    for i, d in enumerate(rest):
        st, body = api(f'/v13/deployments/{d["uid"]}?teamId={TEAM}', 'DELETE')
        if st == 200:
            ok += 1
        else:
            fail += 1
            print('  FAIL', d['uid'], st, body)
        if (i + 1) % 25 == 0:
            print(f'  ... {i+1}/{len(rest)} deleted={ok} fail={fail}')
        time.sleep(0.15)
    print(f'[{name}] DONE deleted={ok} failed={fail}')

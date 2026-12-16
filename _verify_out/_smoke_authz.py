# 실사용 스모크: 운영 DB 읽기전용 GET 렌더링 + 쓰기경로 mock 검증
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.stdout.reconfigure(encoding='utf-8')
os.environ.setdefault("PII_HMAC_KEY", "smoke-pii")
os.environ.setdefault("DEVICE_AUTH_SECRET", "smoke-device")

import main
from unittest import mock
from fastapi.testclient import TestClient

# 운영 실제 지점/품번 샘플 (읽기 전용)
conn = main.get_conn()
row = conn.execute("SELECT branch_code, item_code FROM items WHERE position('_' in item_code) > 0 AND branch_code != '본사' LIMIT 1").fetchone()
under_item = (row["branch_code"], row["item_code"]) if row else None
row2 = conn.execute("SELECT branch_code, item_code FROM items WHERE branch_code != '본사' AND position('_' in item_code) = 0 LIMIT 1").fetchone()
plain_item = (row2["branch_code"], row2["item_code"]) if row2 else None
conn.close()
print("sample items:", plain_item, under_item)

USERS = {
    "branch": {"role": "branch", "branch_code": plain_item[0] if plain_item else "경기김포점", "branch_type": "branch", "login_id": "smoke-branch"},
    "hq": {"role": "branch", "branch_code": "admin_op1", "branch_type": "hq", "login_id": "admin_op1"},
    "master": {"role": "master", "branch_code": "admin_hq", "branch_type": "branch", "login_id": "admin_hq"},
}

results = []
def check(name, cond, detail=""):
    results.append((name, bool(cond)))
    print(("PASS" if cond else "FAIL"), name, detail[:150])

client = TestClient(main.app, base_url="https://testserver")

r = client.get("/health"); check("health 200", r.status_code == 200, str(r.status_code))
r = client.get("/login"); check("login 200", r.status_code == 200, str(r.status_code))
r = client.get("/qr", follow_redirects=False); check("qr anon 303->login", r.status_code == 303, str(r.status_code))

with mock.patch.object(main, "get_session", side_effect=lambda t: USERS.get(t)):
    # qr_page 렌더링 — 실제 운영 데이터로 branch/hq/master
    for tok in ("branch", "hq", "master"):
        client.cookies.set("session_token", tok)
        r = client.get("/qr")
        check("qr_page %s 200" % tok, r.status_code == 200, str(r.status_code) + " len=" + str(len(r.text)))
    # qr_page 지점 격리 확인: branch 계정 HTML에 타지점 옵션이 없는지
    client.cookies.set("session_token", "branch")
    html = client.get("/qr").text
    others = [b for b in ("경기일산점","경기양주점","세종점","부산점","김해점") if b != USERS["branch"]["branch_code"]]
    leaked = [b for b in others if b in html]
    check("qr_page branch 타지점 미노출", not leaked, "leaked=" + str(leaked))
    # hq는 전지점 필터가 보여야 함
    client.cookies.set("session_token", "hq")
    hq_html = client.get("/qr").text
    check("qr_page hq 전지점 필터 노출", any(b in hq_html for b in others), "")
    # qr_download 실제 파일명 왕복
    client.cookies.set("session_token", "branch")
    for label, it in [("plain", plain_item), ("underscore", under_item)]:
        if not it or it[0] != USERS["branch"]["branch_code"]:
            continue
        fname = "%s_%s_OUT.png" % it
        r = client.get("/qr/download/" + fname)
        check("qr_download %s (%s)" % (label, fname), r.status_code == 200 and len(r.content) > 100,
              str(r.status_code) + " bytes=" + str(len(r.content)))
    # master는 아무 지점이나 다운로드 가능
    client.cookies.set("session_token", "master")
    if under_item:
        fname = "%s_%s_IN.png" % under_item
        r = client.get("/qr/download/" + fname)
        check("qr_download master any-branch", r.status_code == 200 and len(r.content) > 100, str(r.status_code))
    # adjust_get 렌더링
    for tok in ("branch", "master"):
        client.cookies.set("session_token", tok)
        r = client.get("/adjust")
        check("adjust_get %s 200" % tok, r.status_code == 200, str(r.status_code) + " len=" + str(len(r.text)))
    # api_qty 실제 아이템
    if plain_item:
        client.cookies.set("session_token", "branch")
        r = client.get("/api/qty?branch_code=%s&item_code=%s" % plain_item)
        check("api_qty own 200 json", r.status_code == 200 and "qr_qty" in r.text, str(r.status_code) + " " + r.text[:80])
    # qr_print 실제 렌더링 (본인 지점)
    if plain_item:
        client.cookies.set("session_token", "branch")
        key = "%s|테스트품|%s" % plain_item
        r = client.get("/qr/print?print_items=" + key + "&scan_type_filter=OUT")
        check("qr_print own 200", r.status_code == 200 and "data:image/png;base64" in r.text, str(r.status_code))
    # purchase preview 실제 compute 렌더링 (master, 운영 읽기만)
    client.cookies.set("session_token", "master")
    r = client.get("/master/purchase-order/preview", follow_redirects=False)
    check("po preview master real-compute 200", r.status_code == 200, str(r.status_code) + " len=" + str(len(r.text)))
    # POST /adjust 자기지점 허용(쓰기는 mock)
    if plain_item:
        import asyncio
        connfake = mock.MagicMock()
        connfake.execute.return_value.fetchone.return_value = {"item_name": "테스트품"}
        with mock.patch.object(main, "adjust_quantity", return_value=7) as adj, \
             mock.patch.object(main, "get_conn", return_value=connfake):
            resp = asyncio.run(main.adjust_post(session_token="branch", item_key="%s|%s" % plain_item, delta=7))
            check("adjust_post own 허용", getattr(resp, "status_code", 303) == 303 and adj.called, "adj.called=" + str(adj.called))
        # hq 타지점 허용(서버 정책상 hq는 전지점)
        other = "경기일산점" if plain_item[0] != "경기일산점" else "세종점"
        with mock.patch.object(main, "adjust_quantity", return_value=7) as adj2, \
             mock.patch.object(main, "get_conn", return_value=connfake):
            resp = asyncio.run(main.adjust_post(session_token="hq", item_key="%s|X1" % other, delta=7))
            check("adjust_post hq 타지점 허용", adj2.called, "adj.called=" + str(adj2.called))

fails = [n for n, ok in results if not ok]
print("\nTOTAL %d, FAIL %d" % (len(results), len(fails)))
if fails: print("FAILED:", fails)
sys.exit(1 if fails else 0)

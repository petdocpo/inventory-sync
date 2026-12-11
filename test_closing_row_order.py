"""매출 마감 비교표 행 순서 — 지점별 분리·순서 변경만 허용 회귀 테스트."""
import sys

sys.stdout.reconfigure(encoding="utf-8")
import main


def _fake_conn(order_json=None):
    """closing_row_orders만 흉내 내는 최소 연결"""
    class Cur:
        def fetchone(self):
            return {"order_json": order_json} if order_json is not None else None
    class Conn:
        def execute(self, sql, params=()):
            return Cur()
    return Conn()


def test_default_order_when_no_setting():
    order = main._closing_row_order(_fake_conn(None), "경기화성1호점")
    assert order == list(main.CLOSING_COMPARE_ROWS)


def test_default_order_when_branch_empty():
    order = main._closing_row_order(_fake_conn('["BC카드"]'), "")
    assert order == list(main.CLOSING_COMPARE_ROWS)


def test_valid_permutation_accepted():
    import json
    perm = list(reversed(main.CLOSING_COMPARE_ROWS))
    order = main._closing_row_order(_fake_conn(json.dumps(perm, ensure_ascii=False)), "경기화성1호점")
    assert order == perm


def test_invalid_orders_rejected():
    import json
    base = list(main.CLOSING_COMPARE_ROWS)
    cases = [
        base[:-1],                          # 행 삭제
        base + ["카카오페이"],               # 행 추가
        ["국민카드"] + base[1:],            # 이름 변경
        base + base[:1],                    # 중복
        "not-a-list",
        [],
    ]
    for c in cases:
        assert not main._closing_row_order_valid(c), c
        order = main._closing_row_order(_fake_conn(json.dumps(c, ensure_ascii=False)), "b")
        assert order == base, c
    # 깨진 JSON
    assert main._closing_row_order(_fake_conn("{broken"), "b") == base


def test_compare_uses_row_order():
    perm = list(reversed(main.CLOSING_COMPARE_ROWS))
    rows = main._closing_compare({"BC카드": (1, 1000)}, {}, perm)
    labels = [r[0] for r in rows]
    assert labels[:len(perm)] == perm
    # 기본 호출은 기존 순서 유지(하위호환)
    rows2 = main._closing_compare({}, {})
    assert [r[0] for r in rows2][:len(main.CLOSING_COMPARE_ROWS)] == list(main.CLOSING_COMPARE_ROWS)


def test_branch_isolation_keys():
    """서로 다른 지점은 서로 다른 저장 키를 쓰므로 한 지점 설정이 다른 지점에 영향 없음 — 엔드포인트가
    _closing_resolve_branch를 써 지점 계정을 자기 지점으로 강제하는지 소스로 검증."""
    src = open("main.py", encoding="utf-8").read()
    ep = src[src.index('closing/row-order'):]
    ep = ep[:ep.index('@app.get("/closing/payment-status")')]
    assert "_closing_resolve_branch(conn, user, is_all, branch_param)" in ep
    assert "WHERE branch_key=?" in ep
    # 지점 계정 강제 로직 확인
    rb = src[src.index("def _closing_resolve_branch"):]
    rb = rb[:rb.index("def _closing_load_all")]
    assert 'key = _closing_norm(user.get("branch_code"))' in rb  # 지점 계정은 요청값 무시


if __name__ == "__main__":
    test_default_order_when_no_setting()
    test_default_order_when_branch_empty()
    test_valid_permutation_accepted()
    test_invalid_orders_rejected()
    test_compare_uses_row_order()
    test_branch_isolation_keys()
    print("ALL 6 TESTS PASSED")

import main


def test_same_increase_and_adjustment_counts_once():
    assert main._calc_hq_total(1, 1, 0, 0) == 1
    assert main._calc_hq_total(5, 5, 0, 0) == 5


def test_increase_without_adjustment_is_preserved():
    assert main._calc_hq_total(5, 0, 0, 0) == 5
    assert main._calc_hq_total(1, 0, 0, 0) == 1


def test_refund_then_unscanned_resale_is_filtered():
    assert main._calc_hq_total(1, 0, 1, 0) == 0


def test_refund_then_scanned_resale_still_nets_zero_with_scan():
    assert main._calc_hq_total(1, 0, 1, 1) == 1


def test_scanned_sale_does_not_double_decrease():
    assert main._calc_hq_total(0, 0, 1, 1) == 0


def test_negative_adjustment_is_preserved():
    assert main._calc_hq_total(0, -1, 1, 0) == -1


def test_mixed_positive_and_negative_adjustment_uses_net_once():
    assert main._calc_hq_total(2, 1, 1, 0) == 1


def test_inbound_and_scanned_sale_only_applies_inbound():
    assert main._calc_hq_total(5, 0, 1, 1) == 5


def _setup_hq_test_db(monkeypatch):
    import sqlite3
    raw = sqlite3.connect(":memory:")
    raw.row_factory = sqlite3.Row
    raw.execute("CREATE TABLE system_settings (key TEXT PRIMARY KEY, value TEXT)")
    raw.execute("CREATE TABLE hq_bonus_log (id INTEGER PRIMARY KEY AUTOINCREMENT, branch_code TEXT, item_code TEXT, last_hq_total INTEGER, hq_date TEXT, updated_at TEXT, UNIQUE(branch_code, item_code))")
    raw.execute("CREATE TABLE adjustment_log (id INTEGER PRIMARY KEY AUTOINCREMENT, branch_code TEXT, item_name TEXT, item_code TEXT, delta INTEGER, result_quantity INTEGER, adjusted_at TEXT)")
    raw.commit()
    calls = []

    class Conn:
        def execute(self, *args):
            return raw.execute(*args)
        def commit(self):
            raw.commit()
        def close(self):
            pass

    def fake_get_conn():
        return Conn()

    def fake_adjust(branch_code, item_code, delta, absolute=False):
        calls.append((branch_code, item_code, delta, absolute))
        return 10 + delta

    monkeypatch.setattr(main, "get_conn", fake_get_conn)
    monkeypatch.setattr(main, "adjust_quantity", fake_adjust)
    return raw, calls



def _mark_rollover_done(raw):
    """일 롤오버가 오늘 이미 처리된 상태로 만든다 — 그래야 같은 날짜 델타 적용 경로에 도달한다."""
    raw.execute(
        "INSERT OR REPLACE INTO system_settings (key, value) VALUES ('hq_rollover_baseline_date', ?)",
        (main._hq_today(),))
    raw.commit()


def test_apply_hq_targets_baselines_without_adjusting(monkeypatch):
    raw, calls = _setup_hq_test_db(monkeypatch)
    rows = [("B1", "Item", "I1", 5)]
    result = main._apply_hq_targets(rows, "now")
    assert result["baseline"] == 1
    assert calls == []
    saved = raw.execute("SELECT last_hq_total FROM hq_bonus_log WHERE branch_code='B1' AND item_code='I1'").fetchone()
    assert saved["last_hq_total"] == 5


def test_apply_hq_targets_applies_delta_once(monkeypatch):
    raw, calls = _setup_hq_test_db(monkeypatch)
    rows = [("B1", "Item", "I1", 5)]
    main._apply_hq_targets(rows, "first")
    _mark_rollover_done(raw)
    result = main._apply_hq_targets([("B1", "Item", "I1", 8)], "second")
    assert result["applied"] == 1
    assert calls == [("B1", "I1", 3, False)]
    logged = raw.execute("SELECT delta, result_quantity FROM adjustment_log").fetchone()
    assert logged["delta"] == 3


def test_apply_hq_targets_reverses_same_day_zero(monkeypatch):
    raw, calls = _setup_hq_test_db(monkeypatch)
    main._apply_hq_targets([("B1", "Item", "I1", 5)], "first")
    _mark_rollover_done(raw)
    main._apply_hq_targets([("B1", "Item", "I1", 0)], "second")
    assert calls == [("B1", "I1", -5, False)]
    saved = raw.execute("SELECT last_hq_total FROM hq_bonus_log WHERE branch_code='B1' AND item_code='I1'").fetchone()
    assert saved["last_hq_total"] == 0

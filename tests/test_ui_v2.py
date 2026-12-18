import ui_v2


def test_ui_v2_defaults_on(monkeypatch):
    monkeypatch.delenv("UI_V2_MODE", raising=False)
    assert ui_v2.mode_kind() == "on"
    assert ui_v2.ui_v2_enabled() is True


def test_ui_v2_off_mode_is_emergency_escape(monkeypatch):
    monkeypatch.setenv("UI_V2_MODE", "off")
    assert ui_v2.mode_kind() == "off"
    assert ui_v2.ui_v2_enabled() is False


def test_ui_v2_css_contains_responsive_navigation_and_table_rules():
    css = ui_v2.full_css()
    assert ".bottomnav button[data-submenu-trigger]" in css
    assert ".closing-notify-grid" in css
    assert "backdrop-filter:blur(18px)" in css
    assert "@media (max-width:768px)" in css
    assert css.count("{") == css.count("}")

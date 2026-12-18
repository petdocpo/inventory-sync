import sqlite3

from pii import payment_row_customer_key, sanitize_payment_row


def test_payment_row_customer_key_accepts_sqlite_row():
    conn = sqlite3.connect(":memory:")
    conn.row_factory = sqlite3.Row
    conn.execute("create table t (customer_name text, customer_name_hash text)")
    conn.execute("insert into t values (null, 'abc123')")
    row = conn.execute("select * from t").fetchone()
    assert payment_row_customer_key(row) == "H:abc123"


def test_sanitize_payment_row_accepts_sqlite_row(monkeypatch):
    monkeypatch.setenv("PII_HMAC_KEY", "test-pii-key")
    conn = sqlite3.connect(":memory:")
    conn.row_factory = sqlite3.Row
    conn.execute("create table t (customer_name text, amount integer)")
    conn.execute("insert into t values ('홍길동', 1000)")
    row = conn.execute("select * from t").fetchone()
    clean = sanitize_payment_row(row)
    assert clean["amount"] == 1000
    assert clean["customer_name"] == ""
    assert clean["customer_name_hash"]

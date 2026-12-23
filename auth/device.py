"""등록 기기 기반 2단계 인증(비밀번호 + 신뢰 기기).

- 마스터가 계정별 6자리 1회용 등록코드를 발급한다.
- 사용자는 비밀번호 확인 후 코드와 기기 접속자명을 입력해 현재 브라우저를 등록한다.
- 등록된 브라우저는 이후 기기 토큰으로 자동 접속하고, 접속 이력에는 계정과 접속자명이 함께 남는다.
- 기기 토큰은 쿠키에만 저장하고 DB에는 HMAC 해시만 저장한다.
- QR 스캔 경로는 애초에 로그인 대상이 아니며 이 모듈과 무관하게 계속 무로그인으로 동작한다.
"""
import hashlib
import hmac
import os
import secrets
from datetime import datetime, timedelta
from typing import Optional, Dict, List

from db import get_conn, pk_column

DEVICE_COOKIE_NAME = "device_token"
DEVICE_TOKEN_DAYS = 180
DEVICE_CODE_TTL_MINUTES = 48 * 60
PENDING_TTL_MINUTES = 15
MAX_CODE_ATTEMPTS = 8


def _now() -> datetime:
    # 서버리스/로컬 PC의 시스템 시간대가 달라도 비교가 어긋나지 않도록 UTC naive로 통일한다.
    from datetime import timezone
    return datetime.now(timezone.utc).replace(tzinfo=None)


def _iso(dt: datetime) -> str:
    return dt.isoformat()


def _auth_secret() -> str:
    return (os.getenv("DEVICE_AUTH_SECRET", "").strip()
            or os.getenv("CRON_SECRET", "").strip()
            or "local-device-auth-dev-only")


def _hmac_text(kind: str, value: str) -> str:
    msg = ("device-auth-v1|" + kind + "|" + str(value or "")).encode("utf-8")
    return hmac.new(_auth_secret().encode("utf-8"), msg, hashlib.sha256).hexdigest()


def device_token_hash(token: str) -> str:
    return _hmac_text("device", token)


def device_code_hash(code: str) -> str:
    return _hmac_text("registration-code", str(code or "").strip())


def init_device_auth_db():
    conn = get_conn()
    pk = pk_column()
    conn.execute(f"""
        CREATE TABLE IF NOT EXISTS trusted_devices (
            {pk},
            device_hash TEXT NOT NULL UNIQUE,
            login_id TEXT NOT NULL,
            role TEXT,
            branch_code TEXT,
            device_branch_code TEXT,
            device_branch_name TEXT,
            device_kind TEXT,
            device_name TEXT,
            user_agent TEXT,
            created_at TEXT,
            last_used_at TEXT,
            last_ip TEXT,
            expires_at TEXT,
            revoked_at TEXT
        )
    """)
    conn.execute(f"""
        CREATE TABLE IF NOT EXISTS device_registration_codes (
            {pk},
            login_id TEXT NOT NULL,
            code_hash TEXT NOT NULL,
            created_by TEXT,
            created_at TEXT,
            expires_at TEXT,
            used_at TEXT,
            used_ip TEXT,
            attempts INTEGER DEFAULT 0
        )
    """)
    conn.execute(f"""
        CREATE TABLE IF NOT EXISTS device_auth_pending (
            pending_token TEXT PRIMARY KEY,
            login_id TEXT NOT NULL,
            role TEXT,
            branch_code TEXT,
            branch_type TEXT,
            client_ip TEXT,
            user_agent TEXT,
            created_at TEXT,
            expires_at TEXT,
            attempts INTEGER DEFAULT 0
        )
    """)
    # sessions/login_history는 auth/login.py가 먼저 만든다. additive 컬럼만 보강한다.
    for table, col, ddl in (
        ("sessions", "device_id", "INTEGER"),
        ("login_history", "device_id", "INTEGER"),
        ("login_history", "auth_method", "TEXT"),
        ("trusted_devices", "device_user_name", "TEXT"),
        ("trusted_devices", "device_branch_code", "TEXT"),
        ("trusted_devices", "device_branch_name", "TEXT"),
        ("trusted_devices", "device_kind", "TEXT"),
        ("login_history", "device_user_name", "TEXT"),
        ("login_history", "device_branch_code", "TEXT"),
        ("login_history", "device_branch_name", "TEXT"),
        ("login_history", "device_kind", "TEXT"),
    ):
        try:
            conn.execute(f"ALTER TABLE {table} ADD COLUMN IF NOT EXISTS {col} {ddl}")
        except Exception:
            try:
                conn.execute(f"ALTER TABLE {table} ADD COLUMN {col} {ddl}")
            except Exception:
                try:
                    conn.rollback()
                except Exception:
                    pass
    conn.execute("CREATE INDEX IF NOT EXISTS idx_trusted_devices_login ON trusted_devices(login_id, revoked_at)")
    conn.execute("CREATE INDEX IF NOT EXISTS idx_device_reg_codes_login ON device_registration_codes(login_id, used_at, expires_at)")
    conn.commit()
    conn.close()


def create_registration_code(login_id: str, created_by: str, ttl_minutes: int = DEVICE_CODE_TTL_MINUTES) -> str:
    """계정별 6자리 1회용 등록코드 발급. 평문은 반환 시 한 번만 보여주고 DB에는 해시만 저장."""
    code = f"{secrets.randbelow(900000) + 100000:06d}"
    now = _now()
    conn = get_conn()
    conn.execute(
        "DELETE FROM device_registration_codes WHERE login_id=? AND used_at IS NULL",
        (login_id,)
    )
    conn.execute(
        "INSERT INTO device_registration_codes (login_id, code_hash, created_by, created_at, expires_at, attempts) "
        "VALUES (?, ?, ?, ?, ?, 0)",
        (login_id, device_code_hash(code), created_by or "", _iso(now), _iso(now + timedelta(minutes=ttl_minutes)))
    )
    conn.commit()
    conn.close()
    return code


def verify_registration_code(login_id: str, code: str, used_ip: str = "") -> bool:
    now_s = _iso(_now())
    digest = device_code_hash(code)
    conn = get_conn()
    # 초기 세팅 기간 운영 방침(2026-12-23): 코드는 만료 전까지 같은 계정의 여러 기기에 재사용할 수 있다.
    # 지점마다 카운터 PC+폰 등 2대 이상 등록해야 해서, 1회 사용 소진 대신 48시간 만료만으로 제한한다.
    row = conn.execute(
        "SELECT id, attempts FROM device_registration_codes "
        "WHERE login_id=? AND code_hash=? AND expires_at>=? "
        "ORDER BY id DESC LIMIT 1",
        (login_id, digest, now_s)
    ).fetchone()
    if not row:
        # 해당 계정의 미사용 코드 시도 횟수를 올려 온라인 추측을 제한한다.
        rows = conn.execute(
            "SELECT id, attempts FROM device_registration_codes WHERE login_id=? AND expires_at>=?",
            (login_id, now_s)
        ).fetchall()
        for r in rows:
            if int(r["attempts"] or 0) < MAX_CODE_ATTEMPTS:
                conn.execute("UPDATE device_registration_codes SET attempts=attempts+1 WHERE id=?", (r["id"],))
        conn.commit()
        conn.close()
        return False
    if int(row["attempts"] or 0) >= MAX_CODE_ATTEMPTS:
        conn.close()
        return False
    # 최초 사용 시각만 기록(재사용 허용) — used_at은 더 이상 소진 표시가 아니라 최초 사용 로그다.
    conn.execute(
        "UPDATE device_registration_codes SET used_at=COALESCE(used_at, ?), used_ip=COALESCE(NULLIF(used_ip, ''), ?) WHERE id=?",
        (now_s, used_ip or "", row["id"])
    )
    conn.commit()
    conn.close()
    return True


def create_trusted_device(login_id: str, role: str = "", branch_code: str = "",
                          device_name: str = "", user_agent: str = "", client_ip: str = "",
                          device_user_name: str = "", device_branch_code: str = "",
                          device_branch_name: str = "", device_kind: str = "personal") -> tuple:
    """(평문 기기토큰, device_id) 반환. 평문은 쿠키에만 저장한다."""
    token = secrets.token_urlsafe(42)
    now = _now()
    expires = now + timedelta(days=DEVICE_TOKEN_DAYS)
    kind = "shared" if str(device_kind or "").strip().lower() == "shared" else "personal"
    conn = get_conn()
    conn.execute(
        "INSERT INTO trusted_devices (device_hash, login_id, role, branch_code, device_branch_code, device_branch_name, device_kind, "
        "device_name, device_user_name, user_agent, created_at, last_used_at, last_ip, expires_at, revoked_at) "
        "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, NULL)",
        (device_token_hash(token), login_id, role or "", branch_code or "", (device_branch_code or "")[:80],
         (device_branch_name or "")[:120], kind, (device_name or "")[:120], (device_user_name or "")[:80],
         (user_agent or "")[:500], _iso(now), _iso(now), client_ip or "", _iso(expires))
    )
    conn.commit()
    row = conn.execute("SELECT id FROM trusted_devices WHERE device_hash=?", (device_token_hash(token),)).fetchone()
    conn.close()
    return token, int(row["id"])


def get_device_by_token(token: str, login_id: str = "") -> Optional[Dict]:
    if not token or len(token) > 200:
        return None
    conn = get_conn()
    row = conn.execute(
        "SELECT * FROM trusted_devices WHERE device_hash=? AND revoked_at IS NULL AND expires_at>=?",
        (device_token_hash(token), _iso(_now()))
    ).fetchone()
    conn.close()
    if not row:
        return None
    out = dict(row)
    if login_id and out.get("login_id") != login_id:
        return None
    return out


def touch_device(device_id: int, client_ip: str = ""):
    if not device_id:
        return
    conn = get_conn()
    conn.execute(
        "UPDATE trusted_devices SET last_used_at=?, last_ip=? WHERE id=?",
        (_iso(_now()), client_ip or "", int(device_id))
    )
    conn.commit()
    conn.close()


def active_device_count(login_id: str) -> int:
    conn = get_conn()
    row = conn.execute(
        "SELECT COUNT(*) AS c FROM trusted_devices WHERE login_id=? AND revoked_at IS NULL AND expires_at>=?",
        (login_id, _iso(_now()))
    ).fetchone()
    conn.close()
    return int((row["c"] if row else 0) or 0)


def device_counts_by_login() -> Dict[str, Dict[str, int]]:
    """계정별 등록기기 수를 정확히 계산한다. active는 미폐기·미만료 기준."""
    now_s = _iso(_now())
    conn = get_conn()
    rows = conn.execute("SELECT login_id, revoked_at, expires_at FROM trusted_devices").fetchall()
    conn.close()
    counts: Dict[str, Dict[str, int]] = {}
    for row in rows:
        d = dict(row)
        login_id = str(d.get("login_id") or "")
        item = counts.setdefault(login_id, {"total": 0, "active": 0, "revoked": 0, "expired": 0})
        item["total"] += 1
        if d.get("revoked_at"):
            item["revoked"] += 1
        elif str(d.get("expires_at") or "") >= now_s:
            item["active"] += 1
        else:
            item["expired"] += 1
    return counts


def list_devices() -> List[Dict]:
    conn = get_conn()
    rows = conn.execute(
        "SELECT * FROM trusted_devices ORDER BY revoked_at IS NOT NULL, last_used_at DESC LIMIT 300"
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def revoke_device(device_id: int, revoked_by: str = "") -> bool:
    conn = get_conn()
    now_s = _iso(_now())
    conn.execute(
        "UPDATE trusted_devices SET revoked_at=? WHERE id=? AND revoked_at IS NULL",
        (now_s, int(device_id))
    )
    conn.execute("DELETE FROM sessions WHERE device_id=?", (int(device_id),))
    conn.commit()
    conn.close()
    return True


def create_pending_login(login_id: str, role: str, branch_code: str = "", branch_type: str = "",
                         client_ip: str = "", user_agent: str = "") -> str:
    token = secrets.token_urlsafe(32)
    now = _now()
    conn = get_conn()
    conn.execute(
        "INSERT INTO device_auth_pending (pending_token, login_id, role, branch_code, branch_type, client_ip, user_agent, created_at, expires_at, attempts) "
        "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 0)",
        (token, login_id, role or "", branch_code or "", branch_type or "", client_ip or "", (user_agent or "")[:500],
         _iso(now), _iso(now + timedelta(minutes=PENDING_TTL_MINUTES)))
    )
    conn.commit()
    conn.close()
    return token


def get_pending_login(token: str) -> Optional[Dict]:
    if not token or len(token) > 200:
        return None
    conn = get_conn()
    row = conn.execute(
        "SELECT * FROM device_auth_pending WHERE pending_token=? AND expires_at>=?",
        (token, _iso(_now()))
    ).fetchone()
    conn.close()
    return dict(row) if row else None


def consume_pending_login(token: str):
    conn = get_conn()
    conn.execute("DELETE FROM device_auth_pending WHERE pending_token=?", (token or "",))
    conn.commit()
    conn.close()


def increment_pending_attempt(token: str):
    conn = get_conn()
    conn.execute("UPDATE device_auth_pending SET attempts=attempts+1 WHERE pending_token=?", (token or "",))
    conn.commit()
    conn.close()

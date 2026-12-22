"""
로그인 및 세션 관리 모듈.
지점 계정(자기 지점만 접근) + 마스터 계정(전체 접근) 구분.
SQLite / Supabase(PostgreSQL) 겸용 — db.py의 get_conn() 사용.
지점 목록은 accounts 테이블 기준으로 동적 조회 (마스터가 지점 추가/삭제 가능).
"""
import secrets
from datetime import datetime, timedelta, timezone
from typing import Optional, Dict, List

from db import get_conn, pk_column, upsert_suffix, USE_POSTGRES

# 초기 시딩용 지점 목록 (최초 1회만 사용, 이후로는 accounts 테이블이 정본)
_INITIAL_BRANCHES = [
    {"branch_code": "경기김포점",   "branch_name": "경기 김포점",   "login_id": "경기김포점"},
    {"branch_code": "경기광주점",   "branch_name": "경기 광주점",   "login_id": "경기광주점"},
    {"branch_code": "경기양주점",   "branch_name": "경기 양주점",   "login_id": "경기양주점"},
    {"branch_code": "경기화성1호점", "branch_name": "경기 화성1호점", "login_id": "경기화성1호점"},
    {"branch_code": "경기화성2호점", "branch_name": "경기 화성2호점", "login_id": "경기화성2호점"},
    {"branch_code": "경기용인점",   "branch_name": "경기 용인점",   "login_id": "경기용인점"},
    {"branch_code": "김해점",       "branch_name": "김해점",        "login_id": "김해점"},
    {"branch_code": "경기일산점",   "branch_name": "경기 일산점",   "login_id": "경기일산점"},
    {"branch_code": "부산점",       "branch_name": "부산점",        "login_id": "부산점"},
    {"branch_code": "세종점",       "branch_name": "세종점",        "login_id": "세종점"},
]

DEFAULT_BRANCH_PASSWORD = "1234"

def _hash_password(password: str, salt: str = "") -> str:
    """pbkdf2-sha256 해시 (솔트 내장 저장). 표준 라이브러리만 사용."""
    import hashlib as _hl
    salt = salt or secrets.token_hex(16)
    dk = _hl.pbkdf2_hmac("sha256", (password or "").encode("utf-8"), bytes.fromhex(salt), 60000)
    return f"pbkdf2${salt}${dk.hex()}"


def _verify_password(stored: str, given: str) -> bool:
    """저장값이 해시면 해시 비교, 레거시 평문이면 평문 비교 (마이그레이션 과도기)."""
    import hmac as _hm
    if (stored or "").startswith("pbkdf2$"):
        try:
            _, salt, _h = stored.split("$", 2)
            return _hm.compare_digest(_hash_password(given, salt), stored)
        except Exception:
            return False
    return _hm.compare_digest(stored or "", given or "")


MASTER_ID = "admin_hq"
MASTER_PASSWORD = "1234"


def init_auth_db():
    """계정/세션/자동로그인 토큰 테이블 생성 + 초기 계정 시딩."""
    conn = get_conn()
    pk = pk_column()

    conn.execute(f"""
        CREATE TABLE IF NOT EXISTS accounts (
            {pk},
            login_id TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL,
            branch_code TEXT,
            branch_name TEXT,
            branch_type TEXT DEFAULT 'branch',
            team TEXT
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS sessions (
            session_token TEXT PRIMARY KEY,
            login_id TEXT NOT NULL,
            role TEXT NOT NULL,
            branch_code TEXT,
            expires_at TEXT NOT NULL
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS auto_login_tokens (
            token TEXT PRIMARY KEY,
            branch_code TEXT NOT NULL,
            login_id TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)
    conn.execute(
        "CREATE TABLE IF NOT EXISTS login_security ("
        " login_id TEXT NOT NULL, client_ip TEXT NOT NULL, fail_count INTEGER DEFAULT 0,"
        " locked_until TEXT, updated_at TEXT, PRIMARY KEY (login_id, client_ip))")
    conn.commit()

    # ── 마이그레이션: accounts.branch_type/team 컬럼 보장 ──
    for _col, _ddl in (("branch_type", "TEXT DEFAULT 'branch'"), ("team", "TEXT")):
        try:
            if USE_POSTGRES:
                conn.execute(f"ALTER TABLE accounts ADD COLUMN IF NOT EXISTS {_col} {_ddl}")
            else:
                conn.execute(f"ALTER TABLE accounts ADD COLUMN {_col} {_ddl}")
            conn.commit()
        except Exception:
            try:
                conn.rollback()
            except Exception:
                pass

    # ── 마이그레이션: sessions.branch_type 컬럼이 없으면 추가 ──
    try:
        conn.execute("ALTER TABLE sessions ADD COLUMN IF NOT EXISTS branch_type TEXT")
        conn.commit()
    except Exception:
        try:
            conn.execute("ALTER TABLE sessions ADD COLUMN branch_type TEXT")
            conn.commit()
        except Exception:
            pass

    # ── 마이그레이션: sessions.view_branch_code 컬럼이 없으면 추가 (지점 화면 보기) ──
    try:
        conn.execute("ALTER TABLE sessions ADD COLUMN IF NOT EXISTS view_branch_code TEXT")
        conn.commit()
    except Exception:
        try:
            conn.execute("ALTER TABLE sessions ADD COLUMN view_branch_code TEXT")
            conn.commit()
        except Exception:
            pass

    existing = conn.execute("SELECT id FROM accounts WHERE login_id=?", (MASTER_ID,)).fetchone()
    if not existing:
        conn.execute(
            "INSERT INTO accounts (login_id, password, role, branch_code, branch_name) VALUES (?, ?, 'master', NULL, NULL)",
            (MASTER_ID, MASTER_PASSWORD)
        )

    for b in _INITIAL_BRANCHES:
        existing = conn.execute("SELECT id FROM accounts WHERE login_id=?", (b["login_id"],)).fetchone()
        if not existing:
            conn.execute(
                "INSERT INTO accounts (login_id, password, role, branch_code, branch_name) VALUES (?, ?, 'branch', ?, ?)",
                (b["login_id"], DEFAULT_BRANCH_PASSWORD, b["branch_code"], b["branch_name"])
            )

    conn.commit()
    conn.close()


def get_branches(branch_type: Optional[str] = "branch", team: Optional[str] = None) -> List[Dict]:
    """현재 등록된 지점/본사 계정 목록을 DB에서 동적으로 조회 (BRANCHES 하드코딩 대체).
    branch_type 기본값은 'branch'(일반 지점)만 반환 — 본사(hq) 계정은 실제 지점이 아니므로
    재고실사/발주/설문/드롭다운 등 대부분의 기능에서 자동 제외됨.
    본사 계정도 포함해서 전체를 봐야 하는 경우(로그인 페이지, 지점관리 화면, Teams 채널 대상 등)에는
    호출부에서 명시적으로 get_branches(branch_type=None)을 사용해야 함.
    team을 지정하면 해당 팀 소속만 추가 필터링."""
    conn = get_conn()
    query = "SELECT branch_code, branch_name, login_id, password, branch_type, team FROM accounts WHERE role='branch'"
    params = []
    if branch_type:
        query += " AND branch_type=?"
        params.append(branch_type)
    if team:
        query += " AND team=?"
        params.append(team)
    query += " ORDER BY branch_name"
    rows = conn.execute(query, params).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def add_branch(branch_code: str, branch_name: str, login_id: str, password: str, branch_type: str = "branch", team: Optional[str] = None) -> Optional[str]:
    """새 지점 계정 추가. branch_type: 'branch'(일반지점) 또는 'hq'(본사팀). team: '1팀'/'2팀'/'3팀'/None. 성공 시 None, 실패 시 에러 메시지 반환.
    본사 계정은 지점 매칭이 필요 없으므로 branch_code/branch_name을 login_id로 대체해 저장하되(기존 조회 로직과의 호환을 위한 내부 식별자 역할),
    화면 목록에서는 branch_type='hq'인 행을 렌더링 시 '-'로 표시하도록 처리한다 (main.py의 렌더링 로직 참고)."""
    branch_code = (branch_code or "").strip()
    branch_name = (branch_name or "").strip()
    if branch_type == "hq":
        # 본사 계정은 지점 매칭이 필요 없음 — 내부 식별자(고유키)로만 login_id를 재사용
        branch_code = branch_code or login_id
        branch_name = branch_name or login_id
    if not branch_code or not login_id:
        return "로그인 ID가 필요합니다."

    conn = get_conn()
    existing = conn.execute("SELECT id FROM accounts WHERE login_id=?", (login_id,)).fetchone()
    if existing:
        conn.close()
        return "이미 존재하는 로그인 ID입니다."
    conn.execute(
        "INSERT INTO accounts (login_id, password, role, branch_code, branch_name, branch_type, team) VALUES (?, ?, 'branch', ?, ?, ?, ?)",
        (login_id, _hash_password(password), branch_code, branch_name, branch_type, team)
    )
    conn.commit()
    conn.close()
    return None


def update_branch_account(branch_code: str, branch_name: str, login_id: str, password: str, branch_type: str, team: Optional[str] = None) -> Optional[str]:
    """기존 지점 계정 정보 수정 (지점명/로그인ID/비밀번호/역할/팀). 성공 시 None, 실패 시 에러 메시지 반환."""
    branch_name = (branch_name or "").strip()
    login_id = (login_id or "").strip()

    if branch_type == "hq":
        # 본사 계정: 지점명이 비어있으면 로그인ID로 자동 대체 (사용자가 실수로 이전 값이 남는 것 방지 위해 매번 재확인)
        if not branch_name:
            branch_name = login_id
    else:
        if not branch_name:
            return "지점명을 입력하세요."

    if not login_id:
        return "로그인 ID를 입력하세요."

    conn = get_conn()
    existing = conn.execute("SELECT id FROM accounts WHERE branch_code=? AND role='branch'", (branch_code,)).fetchone()
    if not existing:
        conn.close()
        return "해당 지점 계정을 찾을 수 없습니다."

    dup = conn.execute(
        "SELECT id FROM accounts WHERE login_id=? AND branch_code!=?", (login_id, branch_code)
    ).fetchone()
    if dup:
        conn.close()
        return "이미 사용 중인 로그인 ID입니다."

    if (password or "").strip():
        conn.execute(
            "UPDATE accounts SET branch_name=?, login_id=?, password=?, branch_type=?, team=? WHERE branch_code=? AND role='branch'",
            (branch_name, login_id, _hash_password(password.strip()), branch_type, team, branch_code)
        )
    else:
        conn.execute(
            "UPDATE accounts SET branch_name=?, login_id=?, branch_type=?, team=? WHERE branch_code=? AND role='branch'",
            (branch_name, login_id, branch_type, team, branch_code)
        )
    conn.commit()
    conn.close()
    return None


def delete_branch(branch_code: str) -> Optional[str]:
    """지점 계정 삭제. 성공 시 None, 실패 시 에러 메시지 반환."""
    conn = get_conn()
    existing = conn.execute("SELECT id FROM accounts WHERE branch_code=? AND role='branch'", (branch_code,)).fetchone()
    if not existing:
        conn.close()
        return "해당 지점 계정을 찾을 수 없습니다."
    conn.execute("DELETE FROM accounts WHERE branch_code=? AND role='branch'", (branch_code,))
    conn.commit()
    conn.close()
    return None


# ── 지점 계정 IP 접속 제한 (2026-12-15 사용자 제공 목록) ──
# role='branch' 계정 중 아래 등록된 지점은 해당 매장 IP에서만 로그인 가능.
# 미등록 지점/운영 계정(admin_op*, 테스트용지점)과 master/hq 역할은 제한 없음.
# 주의: 매장 IP가 유동IP로 바뀌면 해당 지점 로그인이 막히므로 사용자 확인 후 갱신한다.
BRANCH_IP_ALLOWLIST = {
    "경기 김포점": {"220.126.6.62", "121.143.161.104"},
    "경기 광주점": {"221.153.233.90"},
    "경기 화성1호점": {"220.78.2.169"},
    "경기 화성2호점": {"220.88.91.163", "59.13.52.56"},
    "경기 양주점": {"119.193.178.101", "222.101.18.148"},
    "경기 용인점": {"211.54.84.67"},
    "경기 일산점": {"218.148.173.53", "218.148.255.224"},
    "세종점": {"118.42.86.185", "59.27.65.249"},
    "김해점": {"222.97.62.118"},
    "부산점": {"14.42.133.235"},
}


def branch_ip_blocked(role, branch_name, client_ip) -> bool:
    """지점 계정의 IP 차단 여부 — 제한 대상이 아니면 False."""
    if role != "branch":
        return False
    allowed = BRANCH_IP_ALLOWLIST.get((branch_name or "").strip())
    if not allowed:
        return False
    return (client_ip or "") not in allowed


def authenticate(login_id: str, password: str, client_ip: str = "", allow_ip_bypass: bool = False) -> Optional[Dict]:
    conn = get_conn()
    # ── 무차별 대응: 같은 계정+IP에서 5회 연속 실패 시 15분 잠금.
    # 계정+IP 조합이라 공격자가 잠궈도 다른 네트워크의 정상 사용자는 로그인 가능.
    # 테이블은 init_auth_db에서 생성한다 — 로그인마다 DDL을 실행하지 않는다.
    now_s = datetime.now().isoformat()
    ipk = client_ip or "-"
    sec = conn.execute(
        "SELECT fail_count, locked_until FROM login_security WHERE login_id=? AND client_ip=?",
        (login_id, ipk)).fetchone()
    if sec and sec["locked_until"] and str(sec["locked_until"]) > now_s:
        conn.close()
        return None
    row = conn.execute(
        "SELECT * FROM accounts WHERE login_id=?",
        (login_id,)
    ).fetchone()
    if row is not None and not hasattr(row, "get"):
        # sqlite3.Row는 .get이 없다 — postgres RealDictRow와 동일하게 쓰기 위해 dict로 변환
        row = {k: row[k] for k in row.keys()}
    if not row or not _verify_password(row["password"], password):
        try:
            fc = (sec["fail_count"] if sec else 0) + 1
            locked = (datetime.now() + timedelta(minutes=15)).isoformat() if fc >= 5 else None
            if locked:
                fc = 0
            conn.execute("DELETE FROM login_security WHERE login_id=? AND client_ip=?", (login_id, ipk))
            conn.execute(
                "INSERT INTO login_security (login_id, client_ip, fail_count, locked_until, updated_at) VALUES (?, ?, ?, ?, ?)",
                (login_id, ipk, fc, locked, now_s))
            conn.commit()
        except Exception:
            pass
        conn.close()
        return None
    # 성공 — 실패 카운트 초기화
    try:
        conn.execute("DELETE FROM login_security WHERE login_id=? AND client_ip=?", (login_id, ipk))
        conn.commit()
    except Exception:
        pass
    # 비밀번호는 맞지만 등록된 매장 IP가 아니면 차단 (센티넬 — login_submit에서 별도 안내)
    if branch_ip_blocked(row.get("role"), row.get("branch_name"), client_ip) and not allow_ip_bypass:
        try:
            conn.execute(
                "INSERT INTO login_security (login_id, client_ip, fail_count, locked_until, updated_at) VALUES (?, ?, ?, ?, ?)",
                (login_id, ipk, 0, None, now_s))
            conn.commit()
        except Exception:
            pass
        conn.close()
        return {"_ip_blocked": True, "branch_name": row.get("branch_name")}
    # 레거시 평문 저장분은 로그인 성공 시점에 해시로 자동 업그레이드
    if not (row["password"] or "").startswith("pbkdf2$"):
        try:
            conn.execute("UPDATE accounts SET password=? WHERE login_id=?", (_hash_password(password), login_id))
            conn.commit()
        except Exception:
            pass
    conn.close()
    return dict(row)


def create_session(login_id: str, role: str, branch_code: Optional[str], device_info: str = "", client_ip: str = "", branch_type: Optional[str] = None, device_id: Optional[int] = None, auth_method: str = "password", device_user_name: str = "", device_branch_code: str = "", device_branch_name: str = "", device_kind: str = "") -> str:
    token = secrets.token_urlsafe(32)
    expires = (datetime.now() + timedelta(days=7)).isoformat()
    conn = get_conn()
    conn.execute(
        "INSERT INTO sessions (session_token, login_id, role, branch_code, expires_at, branch_type, device_id) VALUES (?, ?, ?, ?, ?, ?, ?)",
        (token, login_id, role, branch_code, expires, branch_type, device_id)
    )
    conn.execute(
        "INSERT INTO login_history (login_id, role, branch_code, device_info, client_ip, logged_in_at, device_id, auth_method, device_user_name, device_branch_code, device_branch_name, device_kind) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        (login_id, role, branch_code, device_info, client_ip, datetime.now().isoformat(), device_id, auth_method or "password", (device_user_name or "")[:80], (device_branch_code or "")[:80], (device_branch_name or "")[:120], (device_kind or "")[:20])
    )
    conn.commit()
    conn.close()
    return token


def get_session(token: str) -> Optional[Dict]:
    if not token:
        return None
    conn = get_conn()
    row = conn.execute("SELECT * FROM sessions WHERE session_token=?", (token,)).fetchone()
    conn.close()
    if not row:
        return None
    if datetime.fromisoformat(row["expires_at"]) < datetime.now():
        return None
    # 기기 인증이 연결된 세션은 기기가 폐기되는 즉시 무효화한다.
    try:
        did = row["device_id"] if "device_id" in row.keys() else None
    except Exception:
        try:
            did = row.get("device_id")
        except Exception:
            did = None
    device_user_name = ""
    device_kind = ""
    if did:
        conn2 = get_conn()
        dev = conn2.execute(
            "SELECT id, device_user_name, device_kind FROM trusted_devices WHERE id=? AND revoked_at IS NULL AND expires_at>=?",
            (did, datetime.now(timezone.utc).replace(tzinfo=None).isoformat())
        ).fetchone()
        conn2.close()
        if not dev:
            return None
        try:
            device_user_name = str(dev["device_user_name"] or "")
            device_kind = str(dev["device_kind"] or "")
        except Exception:
            pass
    user = dict(row)
    # 기기 인증 세션은 기기 사용자명(유한서 핸드폰 등)을 싣는다 — 실사 presence/담당자 기본값에 사용
    user["device_user_name"] = device_user_name
    user["device_kind"] = device_kind
    # 지점 화면 보기(view-as): 마스터/본사가 지점 계정 화면을 읽기 전용으로 조회.
    # role/branch_code/login_id를 해당 지점 계정으로 바꿔 모든 페이지가 지점 화면처럼 동작하게 한다.
    view_bc = user.get("view_branch_code")
    if view_bc:
        conn = get_conn()
        acc = conn.execute(
            "SELECT * FROM accounts WHERE branch_code=? AND role='branch'",
            (view_bc,)
        ).fetchone()
        conn.close()
        if acc:
            a = dict(acc)
            orig_login_id = user.get("login_id")
            orig_role = user.get("role")
            user.update({
                "login_id": a.get("login_id") or user.get("login_id"),
                "role": "branch",
                "branch_code": a.get("branch_code") or view_bc,
                "branch_name": a.get("branch_name"),
                "branch_type": a.get("branch_type"),
                "team": a.get("team"),
                "_view_as": True,
                "_view_login_id": orig_login_id,
                "_view_role": orig_role,
            })
    return user


def delete_session(token: str):
    conn = get_conn()
    conn.execute("DELETE FROM sessions WHERE session_token=?", (token,))
    conn.commit()
    conn.close()


def create_auto_login_token(branch_code: str, login_id: str) -> str:
    """지점 자동로그인 토큰 발급 — 지점당 유효 토큰은 1개뿐.
    재발급 시 기존 토큰은 전부 폐기된다(rotation). 사용 시점에는 main.py의
    /auto-login 핸들러가 매장 IP 락을 추가로 적용한다."""
    token = secrets.token_urlsafe(16)
    conn = get_conn()
    conn.execute("DELETE FROM auto_login_tokens WHERE branch_code=?", (branch_code,))
    conn.execute(
        "INSERT INTO auto_login_tokens (token, branch_code, login_id, created_at) VALUES (?, ?, ?, ?)",
        (token, branch_code, login_id, datetime.now().isoformat())
    )
    conn.commit()
    conn.close()
    return token


def get_auto_login_info(token: str) -> Optional[Dict]:
    conn = get_conn()
    row = conn.execute("SELECT * FROM auto_login_tokens WHERE token=?", (token,)).fetchone()
    conn.close()
    return dict(row) if row else None

def has_menu_permission(login_id: str, menu_key: str) -> bool:
    """계정의 특정 메뉴 접근 권한 확인. row가 없으면 기본 허용(True)."""
    conn = get_conn()
    row = conn.execute(
        "SELECT enabled FROM menu_permission WHERE login_id=? AND menu_key=?",
        (login_id, menu_key)
    ).fetchone()
    conn.close()
    if row is None:
        return True
    return bool(row["enabled"])


def get_menu_permissions(login_id: str) -> Dict[str, bool]:
    """계정의 모든 메뉴 권한을 dict로 반환 (꺼진 것만 실제 row가 있고, 나머지는 True로 채움)."""
    conn = get_conn()
    rows = conn.execute(
        "SELECT menu_key, enabled FROM menu_permission WHERE login_id=?",
        (login_id,)
    ).fetchall()
    conn.close()
    return {r["menu_key"]: bool(r["enabled"]) for r in rows}


def set_menu_permission(login_id: str, menu_key: str, enabled: bool):
    """계정의 특정 메뉴 권한을 설정 (upsert)."""
    conn = get_conn()
    conn.execute(f"""
        INSERT INTO menu_permission (login_id, menu_key, enabled)
        VALUES (?, ?, ?)
        {upsert_suffix('login_id, menu_key', 'enabled=EXCLUDED.enabled, updated_at=NOW()')}
    """, (login_id, menu_key, enabled))
    conn.commit()
    conn.close()

def get_permission_templates() -> List[Dict]:
    """저장된 모든 권한 템플릿 목록 반환."""
    conn = get_conn()
    rows = conn.execute(
        "SELECT id, template_name FROM permission_template ORDER BY template_name"
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_template_items(template_id: int) -> Dict[str, bool]:
    """특정 템플릿의 메뉴별 on/off 값을 dict로 반환."""
    conn = get_conn()
    rows = conn.execute(
        "SELECT menu_key, enabled FROM permission_template_item WHERE template_id=?",
        (template_id,)
    ).fetchall()
    conn.close()
    return {r["menu_key"]: bool(r["enabled"]) for r in rows}


def save_permission_template(template_name: str, permissions: Dict[str, bool]) -> Optional[str]:
    """현재 권한 세트를 새 템플릿으로 저장 (이름 중복 시 덮어쓰기). 성공 시 None, 실패 시 에러 메시지."""
    conn = get_conn()
    existing = conn.execute(
        "SELECT id FROM permission_template WHERE template_name=?", (template_name,)
    ).fetchone()
    if existing:
        template_id = existing["id"]
        conn.execute("DELETE FROM permission_template_item WHERE template_id=?", (template_id,))
    else:
        conn.execute("INSERT INTO permission_template (template_name) VALUES (?)", (template_name,))
        new_row = conn.execute(
            "SELECT id FROM permission_template WHERE template_name=?", (template_name,)
        ).fetchone()
        template_id = new_row["id"]

    for menu_key, enabled in permissions.items():
        conn.execute(
            "INSERT INTO permission_template_item (template_id, menu_key, enabled) VALUES (?, ?, ?)",
            (template_id, menu_key, enabled)
        )
    conn.commit()
    conn.close()
    return None
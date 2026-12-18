"""개인정보(고객명) HMAC-SHA256 해시 유틸리티.

고객명은 동일성 비교만 필요하므로 복호화 가능하게 저장하지 않고 HMAC으로 저장한다.
PII_HMAC_KEY가 없는 로컬/테스트 환경에서는 기존 평문 입력을 깨지 않도록 폴백하되,
운영 환경에서는 반드시 키를 설정해야 한다.
"""
import hashlib
import hmac
import os
import unicodedata
from typing import Any, Dict, Tuple

_PII_DOMAIN = "pii-customer-name-v1|"


def pii_key_configured() -> bool:
    return bool(os.getenv("PII_HMAC_KEY", "").strip())


def normalize_customer_name(name: Any) -> str:
    """동일성 비교용 정규화: 양끝 공백 제거 + Unicode NFC."""
    return unicodedata.normalize("NFC", str(name or "").strip())


def customer_hmac(name: Any) -> str:
    """고객명 HMAC-SHA256(hex). 이름이나 키가 없으면 빈 문자열."""
    norm = normalize_customer_name(name)
    key = os.getenv("PII_HMAC_KEY", "").strip()
    if not norm or not key:
        return ""
    return hmac.new(key.encode("utf-8"), (_PII_DOMAIN + norm).encode("utf-8"), hashlib.sha256).hexdigest()


def customer_storage_values(name: Any) -> Tuple[str, str]:
    """DB 저장용 (customer_name, customer_name_hash).

    키가 설정돼 있으면 평문 컬럼은 비우고 해시만 저장한다(전환기 규칙).
    키가 없으면 과거 동작과의 호환을 위해 평문을 그대로 둔다.
    """
    norm = normalize_customer_name(name)
    digest = customer_hmac(norm)
    if digest:
        return "", digest
    return norm, ""


def effective_customer_key(name: Any = "", name_hash: Any = "") -> str:
    """평문/해시 혼재 데이터의 동일성 키.

    운영 키가 있으면 legacy 평문도 같은 HMAC 값으로 환산되어,
    마이그레이션 전후 스냅샷과 신규 적재본을 동일하게 비교할 수 있다.
    """
    hv = str(name_hash or "").strip()
    if hv:
        return "H:" + hv
    norm = normalize_customer_name(name)
    if not norm:
        return ""
    digest = customer_hmac(norm)
    if digest:
        return "H:" + digest
    return "P:" + norm


def payment_row_customer_key(row: Dict[str, Any]) -> str:
    row = dict(row or {})
    return effective_customer_key(row.get("customer_name"), row.get("customer_name_hash"))


def sanitize_payment_row(row: Dict[str, Any]) -> Dict[str, Any]:
    """JSON 스냅샷/로그 저장용 결제행 사본 — 고객명 평문을 제거하고 해시만 남긴다."""
    out = dict(row or {})
    digest = str(out.get("customer_name_hash") or "").strip() or customer_hmac(out.get("customer_name"))
    if digest:
        out["customer_name_hash"] = digest
        out["customer_name"] = ""
    return out


def sanitize_payment_rows(rows) -> list:
    return [sanitize_payment_row(r) for r in (rows or [])]


def sanitize_customer_in_obj(obj: Any) -> Any:
    """diff_json 등 중첩 객체 안의 customer_name 값을 재귀적으로 해시/마스킹한다."""
    if isinstance(obj, list):
        return [sanitize_customer_in_obj(v) for v in obj]
    if isinstance(obj, dict):
        out = {}
        for k, v in obj.items():
            if k == "customer_name":
                hv = obj.get("customer_name_hash") or customer_hmac(v)
                out[k] = ""
                if hv and "customer_name_hash" not in out:
                    out["customer_name_hash"] = hv
            elif k in ("before", "after") and obj.get("field") == "customer_name":
                out[k] = "(해시됨)" if v else ""
            else:
                out[k] = sanitize_customer_in_obj(v)
        return out
    return obj

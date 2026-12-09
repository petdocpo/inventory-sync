"""
order_mail_parse.py — 발주 메일 파싱 (Apps Script 이관)

기존 Google Apps Script가 하던 일:
  Gmail 보낸편지함에서 '발주' 제목 메일 검색 → 수신자로 거래처 식별
  → 본문 '지점 / 상품명 / 수량' 줄 파싱 → purchase_history insert

이 모듈은 동일한 로직을 IMAP으로 재구현한다.
- 메일 접근: imap.gmail.com (GMAIL_SENDER_ADDRESS / GMAIL_APP_PASSWORD)
- 중복 방지: parsed_order_mails 테이블 (RFC822 Message-ID 기준)
- 앱스크립트 시절 처리된 메일은 '발주발송완료' 라벨이 붙어 있어 이관 시 중복을 피할 수 있다.
"""
import imaplib
import email
import os
import re
import uuid
import hashlib
from datetime import datetime, timezone, timedelta
from email.header import decode_header
from email.utils import parsedate_to_datetime, parseaddr

KST = timezone(timedelta(hours=9))

IMAP_HOST = "imap.gmail.com"
IMAP_PORT = 993

ORDER_KEYWORD = "발주"
SKIP_SUBJECT_MARKS = ("Delivery Status", "Undelivered", "[발주 자동화")
# 앱스크립트가 처리 완료 후 붙이던 라벨 — 이관 overlap 보호용
LEGACY_DONE_LABEL = "발주발송완료"

# ── 수신자 이메일 → 거래처 (앱스크립트 MAPPING 그대로) ──
MAIL_VENDOR_MAPPING = {
    "gb.printing01@gmail.com": "건부(#011)",
    "ks88@taragrp.co.kr": "타라그래픽스(#009)",
    "happy@monolike.com": "모노라이크(#007)",
    "ohohyesi@hanmail.net": "블루어(#001)",
    "soomee0212@gmail.com": "숨의(#003)",
    "hayannarae7@daum.net": "하얀나래",
    "kjwoo@ntw.co.kr": "뉴텍월드",
    "mjkim@ntw.co.kr": "뉴텍월드",
    "petnest@naver.com": "펫네스트",
    "yjsylove@hanmail.net": "화이트로드",
    "dlqoduss@nate.com": "강원기업사(#005)",
    "tong_shop@naver.com": "통샵(#004)",
    "amoripet11@gmail.com": "아모리펫(#012)",
    "hs.yu@petdoc.co.kr": "본사발주(#014)",
    "mjcy68@naver.com": "씨엘(#013)",
    "fourpaws_po@petdoc.co.kr": "본사발주(#015)",
    "0117911423@hanmail.net": "고메코리아(#016)",
}

# ── purchase_history 저장용 거래처 표시명 (앱스크립트 SUPABASE_VENDOR_DISPLAY_NAME) ──
VENDOR_DISPLAY_NAME = {
    "건부(#011)": "건부(GB인쇄)",
    "타라그래픽스(#009)": "타라그래픽스",
    "모노라이크(#007)": "모노라이크",
    "블루어(#001)": "블루어",
    "숨의(#003)": "숨의",
    "하얀나래": "하얀나래",
    "뉴텍월드": "뉴텍월드",
    "펫네스트": "펫네스트(디자인주권)",
    "화이트로드": "화이트로드",
    "강원기업사(#005)": "강원기업사",
    "통샵(#004)": "통샵",
    "아모리펫(#012)": "아모리펫",
    "본사발주(#014)": "박스몰",
    "본사발주(#015)": "건부(GB인쇄)",
    "씨엘(#013)": "CIEL",
    "고메코리아(#016)": "고메코리아",
}

_SUFFIX_ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def _decode_str(s):
    if not s:
        return ""
    out = ""
    for text, enc in decode_header(s):
        if isinstance(text, bytes):
            out += text.decode(enc or "utf-8", "replace")
        else:
            out += text
    return out


def _html_to_text(html: str) -> str:
    """발주 메일 HTML → 텍스트. <br>을 개행으로 바꾸고 태그 제거."""
    import html as html_mod
    t = re.sub(r"(?i)<br\s*/?>", "\n", html)
    t = re.sub(r"(?i)</(p|div|tr|li|h\d)>", "\n", t)
    t = re.sub(r"<[^>]+>", "", t)
    return html_mod.unescape(t)


def _extract_body_text(msg) -> str:
    """text/plain 우선, 없으면 text/html 변환."""
    plain, html = "", ""
    if msg.is_multipart():
        for part in msg.walk():
            if part.get_content_disposition() == "attachment":
                continue
            ctype = part.get_content_type()
            if ctype == "text/plain" and not plain:
                payload = part.get_payload(decode=True)
                if payload:
                    plain = payload.decode(part.get_content_charset() or "utf-8", "replace")
            elif ctype == "text/html" and not html:
                payload = part.get_payload(decode=True)
                if payload:
                    html = payload.decode(part.get_content_charset() or "utf-8", "replace")
    else:
        payload = msg.get_payload(decode=True)
        if payload:
            text = payload.decode(msg.get_content_charset() or "utf-8", "replace")
            if msg.get_content_type() == "text/html":
                html = text
            else:
                plain = text
    if plain.strip():
        return plain
    return _html_to_text(html) if html else ""


def parse_order_lines(body_text: str):
    """본문에서 '지점 / 상품명 / 수량' 줄을 파싱.

    앱스크립트 parseOrderText와 동일한 규칙:
    - '/'로 정확히 3등분되는 줄만 대상
    - 첫 항목이 '지점'이면 헤더로 스킵
    - 수량이 숫자가 아니면 skipped에 기록
    반환: (rows, skipped) — rows: [{branch, product, quantity}]
    """
    rows, skipped = [], []
    for raw in body_text.split("\n"):
        line = raw.strip()
        if not line or "/" not in line:
            continue
        parts = [p.strip() for p in line.split("/")]
        if len(parts) != 3:
            continue
        if parts[0] == "지점":
            continue
        qty_raw = parts[2].replace(",", "")
        try:
            qty = float(qty_raw)
        except ValueError:
            skipped.append(line)
            continue
        if qty == int(qty):
            qty = int(qty)
        rows.append({"branch": parts[0], "product": parts[1], "quantity": qty})
    return rows, skipped


def parse_order_message(raw_bytes: bytes, sender_email: str):
    """메일 원문 → 파싱 결과 dict 또는 None(발주 메일 아님).

    반환 dict: message_id, msg_date(datetime), subject, to, vendor(매핑명),
               rows, skipped, order_date(YYYY-MM-DD, KST)
    """
    msg = email.message_from_bytes(raw_bytes)
    subject = _decode_str(msg.get("Subject"))

    if any(mark in subject for mark in SKIP_SUBJECT_MARKS):
        return None
    if ORDER_KEYWORD not in subject:
        return None

    from_addr = parseaddr(msg.get("From") or "")[1].lower()
    if sender_email.lower() not in from_addr:
        return None

    # 수신자에서 거래처 매핑 (첫 번째 매칭만 — 앱스크립트와 동일)
    to_raw = _decode_str(msg.get("To") or "")
    vendor = None
    for piece in to_raw.lower().replace(" ", "").split(","):
        m = re.search(r"[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}", piece)
        if m and m.group(0) in MAIL_VENDOR_MAPPING:
            vendor = MAIL_VENDOR_MAPPING[m.group(0)]
            break

    message_id = (msg.get("Message-ID") or "").strip().strip("<>")
    if not message_id:
        fallback_src = "|".join([msg.get("Date") or "", msg.get("From") or "",
                                 msg.get("To") or "", subject])
        message_id = "hash-" + hashlib.sha256(fallback_src.encode("utf-8")).hexdigest()[:32]

    try:
        msg_date = parsedate_to_datetime(msg.get("Date"))
        if msg_date.tzinfo is None:
            msg_date = msg_date.replace(tzinfo=timezone.utc)
    except Exception:
        msg_date = datetime.now(timezone.utc)

    order_date = msg_date.astimezone(KST).strftime("%Y-%m-%d")

    body = _extract_body_text(msg)
    rows, skipped = parse_order_lines(body)

    return {
        "message_id": message_id,
        "msg_date": msg_date,
        "order_date": order_date,
        "subject": subject,
        "to": to_raw,
        "vendor": vendor,
        "rows": rows,
        "skipped": skipped,
    }


def derive_order_id(base_id: str, idx: int) -> str:
    suffix = _SUFFIX_ALPHABET[idx] if idx < 26 else str(idx)
    return f"{base_id}-{suffix}"


def build_purchase_rows(parsed: dict):
    """파싱 결과 → purchase_history insert용 row 목록 (앱스크립트와 동일한 형태)."""
    base_id = str(uuid.uuid4())
    vendor = VENDOR_DISPLAY_NAME.get(parsed["vendor"], parsed["vendor"] or "")
    registered_at = datetime.now(KST).isoformat()
    y, mo, d = (int(x) for x in parsed["order_date"].split("-"))
    order_dt = datetime(y, mo, d, tzinfo=timezone.utc).isoformat()
    out = []
    for idx, r in enumerate(parsed["rows"]):
        out.append({
            "order_id": derive_order_id(base_id, idx),
            "registered_at": registered_at,
            "order_datetime": order_dt,
            "vendor": vendor,
            "branch": r["branch"],
            "product_name": r["product"],
            "quantity": r["quantity"],
            "send_status": "완료",
        })
    return out


def _imap_login():
    user = os.environ.get("GMAIL_SENDER_ADDRESS", "")
    pw = os.environ.get("GMAIL_APP_PASSWORD", "")
    if not user or not pw:
        raise RuntimeError("GMAIL_SENDER_ADDRESS / GMAIL_APP_PASSWORD 환경변수가 없습니다.")
    imap = imaplib.IMAP4_SSL(IMAP_HOST, IMAP_PORT, timeout=30)
    imap.login(user, pw)
    return imap, user


def _find_sent_folder(imap) -> str:
    """\\Sent 속성이 붙은 메일함 이름을 찾는다 (인코딩된 이름 그대로 반환)."""
    typ, boxes = imap.list()
    if typ != "OK" or not boxes:
        raise RuntimeError("메일함 목록 조회 실패")
    for b in boxes:
        line = b.decode("utf-8", "replace") if isinstance(b, bytes) else str(b)
        if "\\Sent" in line:
            # 마지막 따옴표 묶음이 메일함 이름
            m = re.search(r'"([^"]+)"\s*$', line)
            if m:
                return m.group(1)
    raise RuntimeError("보낸편지함(\\Sent)을 찾지 못했습니다.")


def scan_order_mails(days: int = 2, dry_run: bool = False, insert_rows=None,
                     is_processed=None, mark_processed=None,
                     activated_at=None, rows_exist=None):
    """보낸편지함에서 발주 메일을 스캔해 purchase_history rows를 만든다.

    insert_rows(rows) / is_processed(message_id) / mark_processed(info) 는
    main.py에서 DB 접근을 주입받는 콜백. dry_run이면 쓰기 없이 분석만.
    activated_at + rows_exist(rows): 활성화 이전 메일(앱스크립트 담당 시기)에 대해
    내용이 이미 purchase_history에 있으면 'legacy'로 기록만 하고 삽입하지 않는다.
    활성화 이후 메일은 항상 삽입한다 (동일 품목 재발주도 정상 반영).
    반환: 통계 dict.
    """
    stats = {"scanned": 0, "order_mails": 0, "inserted_rows": 0, "inserted_mails": 0,
             "dup_skipped": 0, "legacy_skipped": 0, "no_vendor": 0, "no_rows": 0,
             "foreign_or_filtered": 0, "parse_skipped_lines": 0, "errors": [],
             "detail": []}

    imap, user = _imap_login()
    try:
        sent = _find_sent_folder(imap)
        typ, _ = imap.select(f'"{sent}"', readonly=True)
        if typ != "OK":
            raise RuntimeError(f"보낸편지함 열기 실패: {sent}")

        since = (datetime.now() - timedelta(days=days)).strftime("%d-%b-%Y")
        typ, data = imap.search(None, f"(SINCE {since})")
        if typ != "OK":
            raise RuntimeError("메일 검색 실패")
        ids = data[0].split() if data and data[0] else []
        stats["scanned"] = len(ids)

        for mid in ids:
            try:
                typ, msg_data = imap.fetch(mid, "(BODY.PEEK[] X-GM-LABELS)")
                if typ != "OK" or not msg_data:
                    continue
                raw = None
                labels_raw = ""
                for part in msg_data:
                    if isinstance(part, tuple):
                        head = part[0].decode("utf-8", "replace") if isinstance(part[0], bytes) else str(part[0])
                        labels_raw += " " + head
                        if isinstance(part[1], bytes) and len(part[1]) > 100:
                            raw = part[1]
                    elif isinstance(part, bytes):
                        labels_raw += " " + part.decode("utf-8", "replace")
                if raw is None:
                    continue

                parsed = parse_order_message(raw, user)
                if not parsed:
                    stats["foreign_or_filtered"] += 1
                    continue
                stats["order_mails"] += 1

                if is_processed and is_processed(parsed["message_id"]):
                    stats["dup_skipped"] += 1
                    continue

                if not parsed["vendor"]:
                    stats["no_vendor"] += 1
                    if mark_processed and not dry_run:
                        mark_processed(parsed, "no_vendor", 0)
                    stats["detail"].append({"subject": parsed["subject"][:40], "status": "no_vendor", "to": parsed["to"][:60]})
                    continue

                if not parsed["rows"]:
                    stats["no_rows"] += 1
                    if mark_processed and not dry_run:
                        mark_processed(parsed, "no_rows", 0)
                    stats["detail"].append({"subject": parsed["subject"][:40], "status": "no_rows"})
                    continue

                rows = build_purchase_rows(parsed)
                stats["parse_skipped_lines"] += len(parsed["skipped"])

                # 활성화 이전 메일: 내용이 이미 purchase_history에 있으면 앱스크립트 처리분으로 간주
                pre_activation = (activated_at is not None and parsed["msg_date"] < activated_at)
                if pre_activation and rows_exist is not None and rows_exist(rows):
                    stats["legacy_skipped"] += 1
                    if mark_processed and not dry_run:
                        mark_processed(parsed, "legacy", 0)
                    stats["detail"].append({
                        "subject": parsed["subject"][:40], "status": "legacy",
                        "vendor": parsed["vendor"], "items": len(rows), "date": parsed["order_date"]})
                    continue

                if not dry_run and insert_rows:
                    insert_rows(rows)
                    if mark_processed:
                        mark_processed(parsed, "inserted", len(rows))

                stats["inserted_rows"] += len(rows)
                stats["inserted_mails"] += 1
                stats["detail"].append({
                    "subject": parsed["subject"][:40], "status": "dry_run" if dry_run else "inserted",
                    "vendor": parsed["vendor"], "items": len(rows),
                    "date": parsed["order_date"],
                })
            except Exception as e:
                stats["errors"].append(f"msg {mid.decode() if isinstance(mid, bytes) else mid}: {str(e)[:200]}")
    finally:
        try:
            imap.logout()
        except Exception:
            pass
    return stats

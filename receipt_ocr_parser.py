"""영수증 OCR 결과를 마감 입력값으로 변환하는 순수 파서.

외부 API를 쓰지 않고, 로컬 OCR 엔진이 만든 텍스트/좌표만 입력받는다.
인식 결과가 애매하면 값을 채우지 않고 warnings에 남기는 것을 원칙으로 한다.
"""
import re
from statistics import median

CLOSING_CASH_GROUP = "현금성(계좌·현금·소득공제)"
COMPARE_LABELS = (
    "KB국민카드", "신한카드", "현대카드", "삼성카드", "BC카드", "하나카드",
    "NH농협카드", "롯데카드", "우리카드", "기타(해외)카드", CLOSING_CASH_GROUP, "카드명 누락",
)

LABEL_ALIASES = {
    "KB국민카드": ("kb국민카드", "kb국민", "국민카드", "kb카드"),
    "신한카드": ("신한카드", "신한"),
    "현대카드": ("현대카드", "현대"),
    "삼성카드": ("삼성카드", "삼성"),
    "BC카드": ("bc카드", "비씨카드", "bc"),
    "하나카드": ("하나카드", "하나"),
    "NH농협카드": ("nh농협카드", "농협카드", "nh카드", "농협"),
    "롯데카드": ("롯데카드", "롯데"),
    "우리카드": ("우리카드", "우리"),
    "기타(해외)카드": ("기타해외카드", "해외카드", "기타카드"),
    CLOSING_CASH_GROUP: ("현금성", "계좌이체", "계좌", "현금", "소비자소득공제", "소득공제", "사업자지출증빙", "지출증빙"),
    "카드명 누락": ("카드명누락", "카드없음"),
}

_NUM_RE = re.compile(r"(?<!\d)(\d{1,3}(?:,\d{3})+|\d+)(?!\d)")
_TOTAL_WORDS = ("합계", "총계", "전체")


def _norm_text(text):
    return re.sub(r"[^0-9a-zA-Z가-힣]", "", str(text or "")).lower()


def mask_sensitive_text(text):
    """디버깅용 OCR 원문에서 카드번호/전화번호처럼 보이는 긴 숫자를 마스킹."""
    s = str(text or "")
    s = re.sub(r"(\d{2,4})[- ]?(\d{3,4})[- ]?(\d{4})[- ]?(\d{4})", lambda m: m.group(1) + "-****-****-" + m.group(4), s)
    s = re.sub(r"(01[016789])[- ]?(\d{3,4})[- ]?(\d{4})", r"\1-****-\3", s)
    return s


def _box_xy(box):
    try:
        pts = [[float(p[0]), float(p[1])] for p in box]
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        return min(xs), sum(ys) / len(ys), max(ys) - min(ys)
    except Exception:
        return 0.0, 0.0, 0.0


def group_ocr_lines(items, y_tolerance=None):
    """OCR 토큰/라인을 y좌표 기준으로 묶는다.

    입력은 문자열 목록 또는 {text,score,box} dict 목록.
    반환: [{text, score, y, tokens}]
    """
    if isinstance(items, str):
        items = [x for x in items.splitlines() if x.strip()]
    tokens = []
    for i, item in enumerate(items or []):
        if isinstance(item, str):
            text = item.strip()
            if text:
                tokens.append({"text": text, "score": None, "x": 0.0, "y": float(i * 20), "h": 12.0})
        elif isinstance(item, dict):
            text = str(item.get("text") or "").strip()
            if not text:
                continue
            x, y, h = _box_xy(item.get("box") or [])
            tokens.append({"text": text, "score": item.get("score"), "x": x, "y": y, "h": h or 12.0})
    if not tokens:
        return []
    tokens.sort(key=lambda t: (t["y"], t["x"]))
    heights = [t["h"] for t in tokens if t["h"] > 0]
    tol = y_tolerance if y_tolerance is not None else max(8.0, (median(heights) if heights else 12.0) * 0.65)
    lines = []
    for tok in tokens:
        if lines and abs(tok["y"] - lines[-1]["y"]) <= tol:
            lines[-1]["tokens"].append(tok)
            ys = [t["y"] for t in lines[-1]["tokens"]]
            lines[-1]["y"] = sum(ys) / len(ys)
        else:
            lines.append({"y": tok["y"], "tokens": [tok]})
    out = []
    for line in lines:
        ts = sorted(line["tokens"], key=lambda t: t["x"])
        scores = [float(t["score"]) for t in ts if t.get("score") is not None]
        out.append({
            "text": " ".join(t["text"] for t in ts),
            "score": (sum(scores) / len(scores)) if scores else None,
            "y": line["y"],
            "tokens": ts,
        })
    return out


def _numbers(text):
    out = []
    for m in _NUM_RE.finditer(str(text or "")):
        raw = m.group(0)
        try:
            out.append({"raw": raw, "value": int(raw.replace(",", "")), "comma": "," in raw, "start": m.start()})
        except Exception:
            pass
    return out


def _looks_count(num):
    return (not num["comma"]) and 0 <= num["value"] <= 500


def _looks_amount(num):
    return num["comma"] or num["value"] >= 100


def _interpret_numbers(nums):
    """숫자열을 승인/취소 건수·금액으로 해석. 애매하면 None."""
    if len(nums) < 2:
        return None
    # 표 형태: 승인건수 승인금액 취소건수 취소금액
    if len(nums) >= 4 and _looks_count(nums[0]) and _looks_amount(nums[1]) and _looks_count(nums[2]) and _looks_amount(nums[3]):
        ac, aa, cc, ca = [n["value"] for n in nums[:4]]
        return {"approve_cnt": ac, "approve_amt": aa, "cancel_cnt": cc, "cancel_amt": ca,
                "count": ac - cc, "amount": aa - ca, "shape": "approval-cancel-table"}
    # 순건수/순금액 두 값
    if _looks_count(nums[0]) and _looks_amount(nums[1]):
        return {"approve_cnt": nums[0]["value"], "approve_amt": nums[1]["value"], "cancel_cnt": 0, "cancel_amt": 0,
                "count": nums[0]["value"], "amount": nums[1]["value"], "shape": "net-count-amount"}
    # 건수/승인금액/취소금액 형태의 축약
    if len(nums) >= 3 and _looks_count(nums[0]) and _looks_amount(nums[1]) and _looks_amount(nums[2]):
        return {"approve_cnt": nums[0]["value"], "approve_amt": nums[1]["value"], "cancel_cnt": 0, "cancel_amt": nums[2]["value"],
                "count": nums[0]["value"], "amount": nums[1]["value"] - nums[2]["value"], "shape": "count-approve-cancel-amount"}
    return None


def _find_label(line_text):
    compact = _norm_text(line_text)
    best = None
    for label, aliases in LABEL_ALIASES.items():
        for alias in aliases:
            pos = compact.find(alias)
            if pos >= 0 and (best is None or pos < best[1] or len(alias) > len(best[2])):
                best = (label, pos, alias)
    return best


def _line_after_label(line_text):
    """라벨 이후 숫자만 추출한다. 행 번호/날짜처럼 라벨 앞의 숫자는 버린다."""
    best = _find_label(line_text)
    if not best:
        return None, []
    label, pos, alias = best
    src = str(line_text or "")
    compact_chars = []
    positions = []
    for idx, ch in enumerate(src):
        if re.match(r"[0-9a-zA-Z가-힣]", ch):
            compact_chars.append(ch.lower())
            positions.append(idx)
    end_compact = pos + len(alias)
    if end_compact <= len(positions):
        start_orig = positions[end_compact - 1] + 1
        return label, _numbers(src[start_orig:])
    return label, _numbers(src)


def parse_receipt_ocr(items, min_confidence=0.45):
    """OCR 결과를 비교표 입력값으로 파싱한다.

    반환 fields는 {비교구분: {count, amount, approve_cnt, approve_amt, cancel_cnt, cancel_amt, confidence, evidence}}.
    """
    lines = group_ocr_lines(items)
    fields = {}
    warnings = []
    total_seen = None
    low_seen = False

    for line in lines:
        text = line["text"]
        compact = _norm_text(text)
        nums = _numbers(text)
        if any(w in compact for w in _TOTAL_WORDS) and len(nums) >= 2:
            total_seen = nums
            continue
        label, nums2 = _line_after_label(text)
        if not label:
            continue
        parsed = _interpret_numbers(nums2)
        if not parsed:
            warnings.append("숫자 배치를 해석하지 못해 건너뜀: " + mask_sensitive_text(text)[:120])
            continue
        conf = line.get("score")
        if conf is None:
            conf = 0.6
        if parsed["shape"] != "approval-cancel-table":
            conf *= 0.9
        if conf < min_confidence:
            low_seen = True
            warnings.append("신뢰도가 낮아 자동 입력 후보에서 제외: " + mask_sensitive_text(text)[:120])
            continue
        row = dict(parsed)
        row["confidence"] = round(float(conf), 4)
        row["evidence"] = mask_sensitive_text(text)[:300]
        if label in fields:
            # 같은 값이 중복 인식된 경우는 두 번 세지 않고, 다른 값은 별도 매장 단말기/현금 구성일 수 있어 합산한다.
            old = fields[label]
            same = (old["count"] == row["count"] and old["amount"] == row["amount"])
            if same:
                old["confidence"] = max(old["confidence"], row["confidence"])
                continue
            warnings.append(label + " 행이 여러 개 인식되어 금액을 합산했습니다. 원본 사진 확인이 필요합니다.")
            for k in ("count", "amount", "approve_cnt", "approve_amt", "cancel_cnt", "cancel_amt"):
                old[k] = int(old.get(k, 0)) + int(row.get(k, 0))
            old["confidence"] = min(old["confidence"], row["confidence"])
            old["evidence"] = (old.get("evidence", "") + " / " + row["evidence"])[:300]
        else:
            fields[label] = row

    if total_seen and len(total_seen) >= 2 and fields:
        total_cnt, total_amt = total_seen[0]["value"], total_seen[1]["value"]
        calc_cnt = sum(int(v.get("count", 0)) for v in fields.values())
        calc_amt = sum(int(v.get("amount", 0)) for v in fields.values())
        if total_cnt != calc_cnt or total_amt != calc_amt:
            warnings.append(f"합계 검증 불일치: 인식 합계 {total_cnt}건/{total_amt}원, 행 합산 {calc_cnt}건/{calc_amt}원")

    confs = [v["confidence"] for v in fields.values()]
    return {
        "fields": fields,
        "confidence": round(sum(confs) / len(confs), 4) if confs else 0.0,
        "warnings": warnings,
        "lines": [mask_sensitive_text(l["text"]) for l in lines],
        "low_confidence_seen": low_seen,
    }

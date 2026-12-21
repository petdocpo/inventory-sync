"""로컬 영수증 OCR 워커.

외부 OCR API를 호출하지 않는다. RapidOCR/PP-OCRv5 Korean ONNX 모델을 이 PC에 내려받아(기본 v5, OCR_REC_VERSION=v4로 롤백 가능)
CPU에서 직접 실행하고, 인식 결과만 inventory-sync 서버로 보낸다.

실행 예:
  set INVENTORY_SYNC_URL=https://<배포도메인>
  set CRON_SECRET=<서버와 동일한 값>
  python ocr_agent.py --once --backfill-days 3

반복 실행:
  python ocr_agent.py --interval 60
"""
import argparse
import os
import sys
import tempfile
import time
from pathlib import Path

import httpx

from receipt_ocr_parser import parse_receipt_ocr, mask_sensitive_text


def load_local_env():
    env_path = Path(__file__).with_name(".env")
    if not env_path.exists():
        return
    for line in env_path.read_text(encoding="utf-8", errors="ignore").splitlines():
        if not line or line.lstrip().startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def build_engine():
    try:
        from rapidocr import EngineType, ModelType, OCRVersion, RapidOCR
    except ImportError as exc:
        raise RuntimeError(
            "rapidocr가 없습니다. 먼저 `python -m pip install -r requirements-ocr.txt`를 실행하세요."
        ) from exc
    rec_version = OCRVersion.PPOCRV4 if os.environ.get("OCR_REC_VERSION", "v5").lower() in ("v4", "4") else OCRVersion.PPOCRV5
    det_version = OCRVersion.PPOCRV5 if rec_version == OCRVersion.PPOCRV5 else OCRVersion.PPOCRV4
    return RapidOCR(params={
        "Det.engine_type": EngineType.ONNXRUNTIME,
        "Det.lang_type": "ch",
        "Det.model_type": ModelType.MOBILE,
        "Det.ocr_version": det_version,
        "Rec.engine_type": EngineType.ONNXRUNTIME,
        "Rec.lang_type": "korean",
        "Rec.model_type": ModelType.MOBILE,
        "Rec.ocr_version": rec_version,
    })


def normalize_ocr_result(result):
    """RapidOCR v3 dataclass와 구형 tuple 반환을 공통 dict 목록으로 변환."""
    boxes = getattr(result, "boxes", None)
    txts = getattr(result, "txts", None)
    scores = getattr(result, "scores", None)
    items = []
    if boxes is not None and txts is not None:
        for i, box in enumerate(boxes):
            text = txts[i] if i < len(txts) else ""
            if isinstance(text, (tuple, list)) and text:
                text = text[0]
            score = scores[i] if scores is not None and i < len(scores) else None
            try:
                box_out = [[float(p[0]), float(p[1])] for p in box]
            except Exception:
                box_out = []
            items.append({"text": str(text), "score": score, "box": box_out})
        return items

    # rapidocr_onnxruntime 1.x 형태: (result, elapse), result는 [box,text,score]
    if isinstance(result, tuple) and result:
        result = result[0]
    for row in result or []:
        try:
            box, text, score = row[0], row[1], row[2]
            box_out = [[float(p[0]), float(p[1])] for p in box]
            items.append({"text": str(text), "score": score, "box": box_out})
        except Exception:
            continue
    return items


def post_json(client, url, payload):
    resp = client.post(url, json=payload, timeout=30)
    if resp.status_code >= 300:
        raise RuntimeError(f"server {resp.status_code}: {resp.text[:160]}")
    return resp.json()


def process_once(client, base_url, secret, engine, worker_id, limit, backfill_days=0):
    headers = {"Authorization": "Bearer " + secret}
    client.headers.update(headers)
    claim = post_json(client, base_url + "/api/ocr/receipt/claim", {
        "worker_id": worker_id, "limit": limit, "backfill_days": backfill_days,
    })
    jobs = claim.get("jobs") or []
    if claim.get("backfilled"):
        print(f"backfilled {claim['backfilled']} jobs")
    if not jobs:
        return 0

    done = 0
    for job in jobs:
        job_id = int(job["id"])
        try:
            resp = client.get(base_url + "/api/ocr/receipt/image", params={"job_id": job_id}, timeout=30)
            if resp.status_code != 200:
                raise RuntimeError(f"image download failed: {resp.status_code}")
            suffix = ".jpg"
            ctype = resp.headers.get("content-type", "")
            if "png" in ctype:
                suffix = ".png"
            elif "webp" in ctype:
                suffix = ".webp"
            with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as fp:
                fp.write(resp.content)
                tmp_path = fp.name
            try:
                raw_result = engine(tmp_path)
            finally:
                try:
                    os.unlink(tmp_path)
                except Exception:
                    pass
            items = normalize_ocr_result(raw_result)
            parsed = parse_receipt_ocr(items)
            post_json(client, base_url + "/api/ocr/receipt/result", {
                "job_id": job_id,
                "ok": True,
                "engine": "rapidocr-local/pp-ocr-korean-onnx/" + os.environ.get("OCR_REC_VERSION", "v5"),
                "confidence": parsed.get("confidence", 0),
                "fields": parsed.get("fields") or {},
                "warnings": parsed.get("warnings") or [],
                "lines": parsed.get("lines") or [],
            })
            print(f"job {job_id}: done, fields={len(parsed.get('fields') or {})}, conf={parsed.get('confidence', 0):.2f}")
            done += 1
        except Exception as exc:
            err = mask_sensitive_text(str(exc))[:400]
            try:
                post_json(client, base_url + "/api/ocr/receipt/result", {
                    "job_id": job_id, "ok": False, "error": err,
                })
            except Exception as post_exc:
                print(f"job {job_id}: result post failed: {post_exc}")
            print(f"job {job_id}: failed: {err}")
    return done


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url", default=os.environ.get("INVENTORY_SYNC_URL", ""))
    parser.add_argument("--worker-id", default=os.environ.get("OCR_WORKER_ID", "pc-local-ocr"))
    parser.add_argument("--limit", type=int, default=2)
    parser.add_argument("--interval", type=int, default=0, help="반복 실행 간격(초). 0이면 한 번만 실행")
    parser.add_argument("--once", action="store_true")
    parser.add_argument("--backfill-days", type=int, default=0)
    parser.add_argument("--image", default="", help="서버 연결 없이 로컬 이미지 1장만 OCR/파싱 테스트")
    args = parser.parse_args()

    load_local_env()
    base_url = (args.base_url or os.environ.get("INVENTORY_SYNC_URL", "")).rstrip("/")
    secret = os.environ.get("CRON_SECRET", "")
    if not args.image:
        if not base_url:
            raise SystemExit("INVENTORY_SYNC_URL 또는 --base-url이 필요합니다.")
        if not secret:
            raise SystemExit("CRON_SECRET이 필요합니다.")

    print("로컬 OCR 모델을 준비합니다. 첫 실행은 모델 다운로드로 시간이 걸릴 수 있습니다.")
    engine = build_engine()
    if args.image:
        import json
        raw_result = engine(args.image)
        parsed = parse_receipt_ocr(normalize_ocr_result(raw_result))
        print(json.dumps(parsed, ensure_ascii=False, indent=2))
        return
    with httpx.Client(timeout=30) as client:
        while True:
            count = process_once(client, base_url, secret, engine, args.worker_id, args.limit, args.backfill_days)
            args.backfill_days = 0
            if args.once or args.interval <= 0:
                break
            if count == 0:
                time.sleep(args.interval)


if __name__ == "__main__":
    main()

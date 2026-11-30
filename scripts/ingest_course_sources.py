#!/usr/bin/env python3
"""Download CMU 11-768 slide PDFs (into /tmp/cmu_11768_pdfs), extract clean text, and record SHA-256 provenance."""
from __future__ import annotations

import hashlib
import json
import urllib.request
from pathlib import Path
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "raw-material" / "course-site" / "syllabus-manifest.json"
PDF_CACHE = Path("/tmp/cmu_11768_pdfs")
TEXT_DIR = ROOT / "raw-material" / "slides" / "text"
INDEX_OUT = ROOT / "raw-material" / "slides" / "slides-index.json"
BASE_URL = "https://www.cmu-agents.com"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> int:
    PDF_CACHE.mkdir(parents=True, exist_ok=True)
    TEXT_DIR.mkdir(parents=True, exist_ok=True)
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))

    records = []
    for idx, session in enumerate(manifest["schedule"], 1):
        slides = session.get("slides")
        if not slides or not slides.get("url"):
            continue
        rel_url = slides["url"]
        full_url = rel_url if rel_url.startswith("http") else f"{BASE_URL}{rel_url}"
        filename = Path(rel_url).name
        stem = Path(rel_url).stem
        pdf_path = PDF_CACHE / filename
        txt_path = TEXT_DIR / f"{stem}.txt"

        if not pdf_path.exists():
            req = urllib.request.Request(full_url, headers={"User-Agent": "cmu-11768-research-ingestor/1.0"})
            with urllib.request.urlopen(req, timeout=45) as resp:
                pdf_bytes = resp.read()
            pdf_path.write_bytes(pdf_bytes)
        else:
            pdf_bytes = pdf_path.read_bytes()

        pdf_sha = sha256_bytes(pdf_bytes)
        reader = PdfReader(str(pdf_path))
        pages_out = []
        for pno, page in enumerate(reader.pages, 1):
            try:
                txt = (page.extract_text() or "").strip()
            except Exception as exc:
                txt = f"[extraction error: {exc}]"
            pages_out.append(f"--- PAGE {pno} ---\n{txt}")

        full_text = "\n\n".join(pages_out).strip() + "\n"
        txt_path.write_text(full_text, encoding="utf-8")
        txt_sha = sha256_bytes(full_text.encode("utf-8"))

        rec = {
            "session_index": idx,
            "code": session.get("code"),
            "date": session.get("date"),
            "module": session.get("module"),
            "title": session.get("title"),
            "slide_url": full_url,
            "pdf_bytes": len(pdf_bytes),
            "pdf_sha256": pdf_sha,
            "page_count": len(reader.pages),
            "text_path": str(txt_path.relative_to(ROOT)),
            "text_chars": len(full_text),
            "text_sha256": txt_sha,
            "recording_url": (session.get("recording") or {}).get("url"),
            "readings_count": len(session.get("readings") or []),
        }
        records.append(rec)
        print(f"[{len(records):2d}] {stem:42s} | {len(reader.pages):3d} pages | {len(full_text):6d} chars | sha={pdf_sha[:12]}")

    INDEX_OUT.write_text(json.dumps({
        "course": manifest["course"],
        "slides_ingested": len(records),
        "total_pages": sum(r["page_count"] for r in records),
        "total_chars": sum(r["text_chars"] for r in records),
        "slides": records,
    }, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"\nIngested {len(records)} slide decks -> {INDEX_OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

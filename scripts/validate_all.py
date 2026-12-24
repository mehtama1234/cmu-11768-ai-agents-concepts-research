#!/usr/bin/env python3
"""Run end-to-end verification for cmu-11768-ai-agents-concepts-research."""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run_step(cmd: list[str]) -> None:
    print(f"==> {' '.join(cmd)}")
    res = subprocess.run(cmd, cwd=ROOT)
    if res.returncode != 0:
        raise SystemExit(res.returncode)


def verify_site() -> None:
    site = ROOT / "site"
    manifest = json.loads((site / "manifest.json").read_text(encoding="utf-8"))
    errors: list[str] = []
    for rel, expected_sha in manifest["files"].items():
        p = site / rel
        if not p.is_file():
            errors.append(f"missing HTML file: {rel}")
            continue
        actual_sha = hashlib.sha256(p.read_bytes()).hexdigest()
        if actual_sha != expected_sha:
            errors.append(f"SHA mismatch on {rel}")
        text = p.read_text(encoding="utf-8")
        if re.search(r"https?://(cdn\.|unpkg\.|fonts\.googleapis\.|cdnjs\.)", text):
            errors.append(f"external CDN reference found in {rel}")
        for href in re.findall(r'href="([^"]+)"', text):
            if href.startswith(("http://", "https://", "#", "mailto:")):
                continue
            path_part = href.split("#", 1)[0].split("?", 1)[0]
            if not path_part:
                continue
            target = (p.parent / path_part).resolve()
            if not target.exists():
                errors.append(f"broken local link in {rel}: {href}")
    if errors:
        for e in errors:
            print("FAIL:", e, file=sys.stderr)
        raise SystemExit(1)
    print(f"OK: verified {len(manifest['files'])} HTML pages (SHA-256, zero CDN, zero broken local links).")


def main() -> int:
    run_step([sys.executable, "experiments/run_all.py"])
    run_step([sys.executable, "scripts/why_ladder.py", "validate-all", "analysis/why-ladder"])
    run_step([sys.executable, "scripts/why_ladder.py", "audit", "analysis/why-ladder"])
    run_step([sys.executable, "scripts/build_site.py"])
    verify_site()
    print("\nALL CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

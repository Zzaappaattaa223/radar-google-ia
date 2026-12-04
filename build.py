#!/usr/bin/env python3
"""Injects news-data.json into template.html without regenerating any UI code."""
from pathlib import Path
import json
import sys

BASE = Path(__file__).resolve().parent
TEMPLATE = BASE / "template.html"
DATA = BASE / "news-data.json"
DEFAULT_OUT = BASE / "radar-google-ia.html"

def build(out_path: Path = DEFAULT_OUT) -> Path:
    html = TEMPLATE.read_text(encoding="utf-8")
    payload = json.loads(DATA.read_text(encoding="utf-8"))
    serialized = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    marker = "/*__RADAR_DATA_JSON__*/"
    if marker not in html:
        raise RuntimeError(f"Marker {marker} not found in {TEMPLATE}")
    out_html = html.replace(marker, serialized, 1)
    out_path.write_text(out_html, encoding="utf-8")
    return out_path

if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_OUT
    result = build(target)
    print(f"Built {result} ({result.stat().st_size} bytes)")

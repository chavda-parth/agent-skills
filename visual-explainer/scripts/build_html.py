#!/usr/bin/env python3
"""Build a self-contained interactive HTML visual from a JSON payload."""

import argparse
import html
import json
import sys
from pathlib import Path

TEMPLATE_PATH = Path(__file__).resolve().parent.parent / "resources" / "html-template.html"

SAMPLE_PAYLOAD = {
    "title": "Visual Overview: Sample Execution Spec",
    "source_file": "Execution_Spec.md",
    "eli5_summary": [
        "Adds an async job queue so heavy exports do not block API requests.",
        "API returns 202 Accepted immediately and workers process jobs in the background.",
    ],
    "risks": [
        {
            "level": "warning",
            "title": "Queue Backpressure",
            "detail": "Needs dead-letter queue and max retry limits to avoid silent drops.",
        }
    ],
    "diagrams": {
        "architecture": 'flowchart TD\n  client["Client"] --> api["API Server"]\n  api --> queue["Job Queue"]\n  queue --> worker["Worker"]\n  worker --> db[("Database")]',
        "execution_flow": "sequenceDiagram\n  participant C as Client\n  participant A as API\n  participant W as Worker\n  C->>A: POST /export\n  A-->>C: 202 Accepted\n  A->>W: Enqueue job",
        "dependencies": 'flowchart LR\n  classDef critical fill:#fee2e2,stroke:#dc2626,color:#7f1d1d\n  t1["1. Queue Setup"]:::critical --> t2["2. Worker"]:::critical\n  t2 --> t3["3. API Wiring"]:::critical',
    },
    "blast_radius": [
        {
            "area": "Export Endpoint",
            "before": "Synchronous 30s request",
            "after": "Async 202 + status polling",
            "impact": "High",
        }
    ],
}


def build_html(payload: dict, template_path: Path = TEMPLATE_PATH) -> str:
    """Inject payload fields into the HTML template safely."""
    template = template_path.read_text(encoding="utf-8")
    safe_json = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
    rendered = (
        template.replace("{{TITLE}}", html.escape(str(payload.get("title", "Visual Overview"))))
        .replace("{{SOURCE_FILE}}", html.escape(str(payload.get("source_file", "Artifact"))))
        .replace("{{CONTENT_JSON}}", safe_json)
    )
    return rendered


def main() -> int:
    parser = argparse.ArgumentParser(description="Build interactive visual HTML from JSON.")
    parser.add_argument("--input", "-i", help="Path to JSON payload (or '-' for stdin).")
    parser.add_argument("--output", "-o", required=True, help="Output HTML file path.")
    parser.add_argument("--test", action="store_true", help="Use built-in sample payload.")
    args = parser.parse_args()

    if args.test:
        payload = SAMPLE_PAYLOAD
    elif args.input == "-":
        payload = json.load(sys.stdin)
    elif args.input:
        payload = json.loads(Path(args.input).read_text(encoding="utf-8"))
    else:
        parser.error("Either --input or --test is required.")

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    rendered = build_html(payload)
    output_path.write_text(rendered, encoding="utf-8")

    for token in ("{{TITLE}}", "{{SOURCE_FILE}}", "{{CONTENT_JSON}}"):
        if token in rendered:
            print(f"ERROR: Unreplaced template token: {token}", file=sys.stderr)
            return 1

    print(f"Generated: {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

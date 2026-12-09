#!/usr/bin/env bash
# Rebuild docs/pitch-alkalurops-2027-bundle.md from Google Docs JSON dumps.
# Prereq: Cursor Google Docs MCP on david@alkalurops.org; save read_document JSON under:
#   ~/.cursor/projects/.../agent-tools/  (or set AGENT_TOOLS_DIR below)
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
AGENT_TOOLS_DIR="${AGENT_TOOLS_DIR:-$HOME/.cursor/projects/Users-david-github-ixamal-ix/agent-tools}"
exec python3 - "$ROOT" "$AGENT_TOOLS_DIR" << 'PY'
import json, sys
from pathlib import Path

root, agent_dir = Path(sys.argv[1]), Path(sys.argv[2])
out = root / "docs/pitch-alkalurops-2027-bundle.md"

# Update file names after re-fetching read_document (write_to_file) from Cursor.
DOCS = [
    ("DMX prototype", "1bGbIFAIGGIv37YGlm0wGjarBI-5f9RfL6DAz5456obk", "71e15522-f46a-4c8e-a5bd-19ac07516be7.txt"),
    ("STEMIT", "1f5yxygod1ciwsr7FEIk8cf8ifUGLsRs1k0rgbeFH2zY", "a6489354-527f-47d1-9375-7fa5f1b554a3.txt"),
    ("Bizdev", "1-fyR1uESAW1EoKdktgz37V_jf8j5xLHTVU18TmqGo8o", "92c351c9-1651-4689-94ee-c1165964b122.txt"),
    ("Lighting prototype (emc²)", "1qT0UQWdj_IOSDBoQxaIKBwZbG0ES3TcCnXmNBHQtOPM", "8c64b165-f6e9-4da7-b2c9-82ce3684b844.txt"),
    ("DJ software setup", "1q0-lRn4IqbL74T3MG0EB6mLaXQp0yH9sWnuFfq2ywxM", "b15e9314-0ac6-46dc-abf1-f4b073f0cdf6.txt"),
    ("Who we are", "1Aba566mpOjB-J9p4gHofwhyOzHnS8Vre7w5jKePxrOs", "41d89777-7ffc-4f52-8b76-697105cd88e5.txt"),
]
MISSING = [
    ("Biz competition", "1fesyFG6p0XEdStoJnJm6ZcphVYaHeY5i6C1h8K7ix0",
     "https://docs.google.com/document/d/1fesyFG6p0XEdStoJnJm6ZcphVYaHeY5i6C1h8K7ix0/edit"),
]

def doc_url(i): return f"https://docs.google.com/document/d/{i}/edit"

def elements_to_text(data):
    title = data.get("title") or "Untitled"
    parts = [title, ""]
    for el in data.get("elements") or []:
        text = (el.get("text") or "").replace("\r", "")
        if not text.strip():
            parts.append("")
            continue
        parts.append(text)
    return "\n".join(parts).strip() + "\n"

header = (root / "docs/pitch-alkalurops-2027-bundle.md").read_text().split("# PART 2")[0]
chunks = [header]
for label, doc_id, fname in DOCS:
    p = agent_dir / fname
    chunks.append(f"\n\n---\n\n## {label}\n\nDoc: {doc_url(doc_id)}\n\n")
    if not p.exists():
        chunks.append(f"*Missing export: {fname}*\n")
        continue
    chunks.append(elements_to_text(json.loads(p.read_text())))
for label, doc_id, url in MISSING:
    chunks.append(f"\n\n---\n\n## {label}\n\nDoc: {url}\n\n*Paste content here if MCP could not read.*\n")

out.write_text("".join(chunks))
print(f"Wrote {out}")
PY
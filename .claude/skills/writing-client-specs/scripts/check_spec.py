"""Check a SPEC.md: no template placeholders left, required sections present, every
criterion testable in EARS form.

Usage: python3 check_spec.py SPEC.md      Exit 0 = pass, 1 = problems (listed on stdout).
"""

import re
import sys
from pathlib import Path

REQUIRED = [
    "Goal",
    "Users",
    "Scope",
    "Assumptions",
    "Acceptance criteria",
    "Open questions",
]
VAGUE = ["properly", "quickly", "user-friendly", "robust", "fast"]
# Vague only as verbs ("SHALL support X", "supports X"), not as nouns ("customer support").
VAGUE_VERBS = ["handle", "support"]

text = Path(sys.argv[1] if len(sys.argv) > 1 else "SPEC.md").read_text()
problems = []

# Template placeholders look like <trigger> or <…>. Not placeholders: "x < 5 and y > 3",
# and Markdown autolinks such as <https://example.com> or <dana@example.com>.
LINK = re.compile(r"[A-Za-z][A-Za-z0-9+.-]*:\S+|[^\s@]+@[^\s@]+")
placeholders = [
    p for p in re.findall(r"<(?:…|[A-Za-z][^<>\n]*)>", text) if not LINK.fullmatch(p[1:-1])
]
if placeholders:
    shown = ", ".join(dict.fromkeys(placeholders[:5]))
    problems.append(f"{len(placeholders)} template placeholder(s) still to fill in, e.g. {shown}")

headings = [h.strip() for h in re.findall(r"^## (.+)$", text, flags=re.M)]
for section in REQUIRED:
    if not any(h.startswith(section) for h in headings):
        problems.append(f"Missing section: ## {section}")

criteria = re.findall(r"^- (AC-\d+)\.\s*(.+)$", text, flags=re.M)
if not criteria:
    problems.append("No acceptance criteria found. Write them as '- AC-1. WHEN ... SHALL ...'")

for ac_id, body in criteria:
    if "SHALL" not in body:
        problems.append(f"{ac_id}: no SHALL. Say exactly what the system must do.")
    if not re.match(r"(WHEN|IF|WHILE|WHERE|The )", body):
        problems.append(f"{ac_id}: start with WHEN, IF, WHILE, WHERE or 'The <system> SHALL'.")
    if body.startswith("IF") and "THEN" not in body:
        problems.append(f"{ac_id}: an IF criterion needs a THEN.")
    for word in VAGUE:
        if re.search(rf"\b{word}\b", body, flags=re.I):
            problems.append(f"{ac_id}: '{word}' can't be tested. Replace it with a value.")
    for word in VAGUE_VERBS:
        as_verb = (
            rf"\bSHALL\s+(?:(?:NOT|also|correctly|gracefully|be\s+able\s+to)\s+)*{word}\b"
            rf"|\band\s+{word}\b|\b{word}(?:s|d|ed|ing)\b"
        )
        if re.search(as_verb, body, flags=re.I):
            problems.append(f"{ac_id}: '{word}' can't be tested. Say exactly what happens.")

if problems:
    print("SPEC check failed:")
    for p in problems:
        print(f"  - {p}")
    sys.exit(1)

print(f"SPEC check passed: {len(criteria)} criteria, all sections present.")

#!/usr/bin/env python3
"""Check a requirement brief against the rules of ba-write-brief.

Usage:
    python3 verify_brief.py <brief.md>

Exit codes:
    0  the brief passes every check
    1  the brief fails at least one check
    2  the file could not be read, or no argument was given

The check is deliberately mechanical. It cannot tell whether a requirement is
true, only whether the brief states it in a form someone can test.
"""

import re
import sys

REQUIRED_SECTIONS = [
    "Purpose",
    "Scope",
    "Out of scope",
    "Stakeholders",
    "Requirements",
    "Acceptance criteria",
    "Priority",
    "Risks",
    "Open questions",
]

HEADER_FIELDS = ["Version", "Date", "Decider", "Status"]

VAGUE = [
    "fast", "quick", "quickly", "easy", "easily", "simple", "simply",
    "user friendly", "user-friendly", "intuitive", "optimal", "robust",
    "seamless", "efficient", "better", "modern", "flexible", "scalable",
    "nice", "good", "appropriate", "various", "improve", "enhance",
    "as needed", "etc",
]

PLACEHOLDERS = ["tbd", "todo", "xxx", "<name>", "<date>", "lorem ipsum"]

OUT_REASON = re.compile(r"\((later|never|not ours|unknown)\b", re.I)

PRIORITY_WORDS = ("must", "should", "could", "won't", "wont")

REQ_LINE = re.compile(r"^\s*[-*]\s*(R-\d{3})\s*:\s*(.*)$")
AC_LINE = re.compile(r"^\s*[-*]\s*(AC-\d{3})\s*:\s*(.*)$")
COVERS = re.compile(r"covers\s+((?:R-\d{3}[\s,and]*)+)", re.I)


def split_sections(lines):
    """Return {heading: [(line_no, text), ...]} and the header lines."""
    sections = {}
    current = None
    header = []
    for i, raw in enumerate(lines, 1):
        line = raw.rstrip("\n")
        m = re.match(r"^##\s+(.+?)\s*$", line)
        if m:
            current = m.group(1).strip()
            sections.setdefault(current, [])
            continue
        if current is None:
            header.append((i, line))
        else:
            sections[current].append((i, line))
    return header, sections


def body_lines(entries):
    return [(n, t) for n, t in entries if t.strip()]


def word_hits(text):
    hits = []
    low = text.lower()
    for word in VAGUE:
        if re.search(r"(?<![a-z])" + re.escape(word) + r"(?![a-z])", low):
            hits.append(word)
    return hits


def main(argv):
    if len(argv) != 2:
        print("usage: python3 verify_brief.py <brief.md>", file=sys.stderr)
        return 2
    path = argv[1]
    try:
        with open(path, encoding="utf-8") as handle:
            text = handle.read()
    except OSError as error:
        print(f"cannot read {path}: {error}", file=sys.stderr)
        return 2

    lines = text.splitlines()
    header, sections = split_sections(lines)
    problems = []

    def fail(kind, line_no, message):
        problems.append((kind, line_no, message))

    # 1. Header fields.
    header_text = "\n".join(t for _, t in header)
    values = {}
    for field in HEADER_FIELDS:
        m = re.search(r"^[-*]?\s*" + field + r"\s*:\s*(.+)$", header_text, re.M)
        if not m:
            fail("header", 0, f"missing header field: {field}")
        else:
            values[field] = m.group(1).strip()
    if "Status" in values and values["Status"].lower() not in ("draft", "approved"):
        fail("header", 0, f"status must be draft or approved, found {values['Status']!r}")
    if "Decider" in values and len(values["Decider"]) < 3:
        fail("header", 0, "decider is empty or a placeholder")
    if "Version" in values and not re.fullmatch(r"\d+", values["Version"]):
        fail("header", 0, f"version must be a number, found {values['Version']!r}")

    # 2. Required sections.
    for section in REQUIRED_SECTIONS:
        if section not in sections:
            fail("section", 0, f"missing section: ## {section}")
        elif not body_lines(sections[section]) and section not in ("Out of scope", "Risks"):
            fail("section", 0, f"section is empty: ## {section}")

    # 3. Placeholders and vague words, anywhere in the file.
    for i, line in enumerate(lines, 1):
        low = line.lower()
        for word in PLACEHOLDERS:
            if word in low:
                fail("placeholder", i, f"placeholder text: {word}")
        for word in word_hits(line):
            fail("vague", i, f"'{word}' cannot be tested; state the value")

    # 4. Requirements.
    reqs = {}
    for n, line in body_lines(sections.get("Requirements", [])):
        m = REQ_LINE.match(line)
        if not m:
            if line.strip().startswith(("-", "*")):
                fail("requirement", n, "requirement line has no id; use - R-001: text")
            continue
        rid, body = m.group(1), m.group(2).strip()
        if rid in reqs:
            fail("requirement", n, f"duplicate id {rid}")
        if len(body) < 25:
            fail("requirement", n, f"{rid} is too short to be a requirement")
        if not body.endswith((".", "!", "?")):
            fail("requirement", n, f"{rid} is not a sentence; end it with a period")
        reqs[rid] = (n, body)
    if not reqs:
        fail("requirement", 0, "no requirements found; use - R-001: text")

    # 5. Acceptance criteria.
    criteria = {}
    covered = {}
    for n, line in body_lines(sections.get("Acceptance criteria", [])):
        m = AC_LINE.match(line)
        if not m:
            if line.strip().startswith(("-", "*")):
                fail("criterion", n, "criterion line has no id; use - AC-001: ...")
            continue
        cid, body = m.group(1), m.group(2).strip()
        if cid in criteria:
            fail("criterion", n, f"duplicate id {cid}")
        criteria[cid] = (n, body)
        low = body.lower()
        for part in ("given", "when", "then"):
            if part not in low:
                fail("criterion", n, f"{cid} has no '{part}' part; use given, when, then")
        links = []
        for group in COVERS.findall(body):
            links.extend(re.findall(r"R-\d{3}", group))
        if not links:
            fail("criterion", n, f"{cid} covers no requirement; add 'Covers R-001.'")
        for rid in links:
            if rid not in reqs:
                fail("criterion", n, f"{cid} covers {rid}, which is not in the brief")
            covered.setdefault(rid, []).append(cid)
        if not re.search(r"\d", body):
            fail("criterion", n, f"{cid} states no value; a criterion without a value cannot fail")
    if not criteria:
        fail("criterion", 0, "no acceptance criteria found; use - AC-001: Given ..., when ..., then ...")

    # 6. Every requirement is covered.
    for rid in reqs:
        if rid not in covered:
            fail("coverage", reqs[rid][0], f"{rid} has no acceptance criterion")

    # 7. Out of scope needs a reason per line.
    for n, line in body_lines(sections.get("Out of scope", [])):
        if not line.strip().startswith(("-", "*")):
            continue
        low = line.lower()
        if not OUT_REASON.search(line):
            fail("scope", n, "out of scope line has no reason: (later), (never), (not ours) or (unknown")

    # 8. Priority needs one of the four words.
    for n, line in body_lines(sections.get("Priority", [])):
        if not line.strip().startswith(("-", "*")):
            continue
        low = line.lower().lstrip("-* ")
        if not low.startswith(PRIORITY_WORDS):
            fail("priority", n, "priority line must start with must, should, could or won't")

    # 9. Open questions need an owner.
    for n, line in body_lines(sections.get("Open questions", [])):
        if not line.strip().startswith(("-", "*")):
            continue
        if not re.search(r"owner\s*:\s*\S", line, re.I):
            fail("question", n, "open question has no owner; add 'owner: <name>'")

    # Report.
    print(f"brief: {path}")
    print(f"sections: {len(sections)}  requirements: {len(reqs)}  criteria: {len(criteria)}")
    if problems:
        for kind, n, message in problems:
            where = f"line {n}" if n else "file"
            print(f"  FAIL [{kind}] {where}: {message}")
        print(f"{len(problems)} problem(s). This brief is not ready.")
        return 1
    print(f"  ok: every requirement has a criterion, every criterion has a value and a link")
    print("0 problems. This brief passes.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

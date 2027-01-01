#!/usr/bin/env python3
"""Asserts site/index.html has a heading, a two-sentence bio, and a list of links."""
import re
import sys
from pathlib import Path

INDEX_PATH = Path(__file__).resolve().parent.parent / "site" / "index.html"


def main():
    html = INDEX_PATH.read_text()

    headings = re.findall(r"<h1\b[^>]*>(.*?)</h1>", html, re.S)
    bios = re.findall(r'<p\b[^>]*class="[^"]*\bbio\b[^"]*"[^>]*>(.*?)</p>', html, re.S)
    links = re.findall(r'<ul\b[^>]*class="[^"]*\blinks\b[^"]*"[^>]*>(.*?)</ul>', html, re.S)

    checks = []

    checks.append((f"exactly one h1 (found {len(headings)})", len(headings) == 1))

    heading_text = headings[0].strip() if headings else ""
    checks.append((f"the h1 has non-empty text (found {heading_text!r})", bool(heading_text)))

    bio_text = bios[0] if bios else ""
    sentences = [s for s in re.split(r"[.!?]", bio_text) if s.strip()]
    checks.append((f"bio has exactly two sentences (found {len(sentences)})", len(sentences) == 2))

    link_count = len(re.findall(r"<a\b[^>]*\bhref=", links[0])) if links else 0
    checks.append((f"link list has at least 2 links (found {link_count})", link_count >= 2))

    for name, ok in checks:
        print(f"{'PASS' if ok else 'FAIL'}: {name}")

    if any(not ok for _, ok in checks):
        sys.exit(1)


if __name__ == "__main__":
    main()

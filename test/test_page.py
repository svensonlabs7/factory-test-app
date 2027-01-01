#!/usr/bin/env python3
"""Asserts index.html has a heading, a two-sentence bio, and a list of links."""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

INDEX_PATH = Path(__file__).resolve().parent.parent / "index.html"


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_h1 = False
        self.in_bio = False
        self.in_links = False
        self.h1_text = ""
        self.bio_text = ""
        self.link_count = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "h1":
            self.in_h1 = True
        elif tag == "p" and attrs.get("class") == "bio":
            self.in_bio = True
        elif tag == "ul" and attrs.get("class") == "links":
            self.in_links = True
        elif tag == "a" and self.in_links and attrs.get("href"):
            self.link_count += 1

    def handle_endtag(self, tag):
        if tag == "h1":
            self.in_h1 = False
        elif tag == "p":
            self.in_bio = False
        elif tag == "ul":
            self.in_links = False

    def handle_data(self, data):
        if self.in_h1:
            self.h1_text += data
        if self.in_bio:
            self.bio_text += data


def main():
    html = INDEX_PATH.read_text()
    page = PageParser()
    page.feed(html)

    checks = []

    heading = page.h1_text.strip()
    checks.append(("heading is present", bool(heading)))

    sentences = [s for s in re.split(r"[.!?]", page.bio_text) if s.strip()]
    checks.append((f"bio has exactly two sentences (found {len(sentences)})", len(sentences) == 2))

    checks.append((f"link list has at least 2 links (found {page.link_count})", page.link_count >= 2))

    failed = [name for name, ok in checks if not ok]
    for name, ok in checks:
        print(f"{'PASS' if ok else 'FAIL'}: {name}")

    if failed:
        sys.exit(1)


if __name__ == "__main__":
    main()

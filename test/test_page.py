#!/usr/bin/env python3
"""Asserts site/index.html has a heading, a two-sentence bio, and a list of links."""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

INDEX_PATH = Path(__file__).resolve().parent.parent / "site" / "index.html"

REGIONS = {("h1", None): "heading", ("p", "bio"): "bio", ("ul", "links"): "links"}


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.region = None
        self.text = {"heading": "", "bio": ""}
        self.h1_count = 0
        self.link_count = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "h1":
            self.h1_count += 1
        if tag == "a" and self.region == "links" and attrs.get("href"):
            self.link_count += 1
        region = REGIONS.get((tag, attrs.get("class")))
        if region:
            self.region = region

    def handle_endtag(self, tag):
        if tag in ("h1", "p", "ul"):
            self.region = None

    def handle_data(self, data):
        if self.region in self.text:
            self.text[self.region] += data


def main():
    html = INDEX_PATH.read_text()
    page = PageParser()
    page.feed(html)

    checks = []

    heading = page.text["heading"].strip()
    checks.append((f"exactly one h1 with non-empty text (found {page.h1_count})", page.h1_count == 1 and bool(heading)))

    sentences = [s for s in re.split(r"[.!?]", page.text["bio"]) if s.strip()]
    checks.append((f"bio has exactly two sentences (found {len(sentences)})", len(sentences) == 2))

    checks.append((f"link list has at least 2 links (found {page.link_count})", page.link_count >= 2))

    for name, ok in checks:
        print(f"{'PASS' if ok else 'FAIL'}: {name}")

    if any(not ok for _, ok in checks):
        sys.exit(1)


if __name__ == "__main__":
    main()

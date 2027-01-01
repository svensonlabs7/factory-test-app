"""Assert index.html has a heading, a two-sentence bio, and a list of links."""
import pathlib
import re
import sys
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parent.parent


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.h1_text = []
        self.bio_text = []
        self.link_hrefs = []
        self._in_h1 = False
        self._in_bio = False
        self._in_links = False
        self._link_depth = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "h1":
            self._in_h1 = True
        elif tag == "p" and attrs.get("class") == "bio":
            self._in_bio = True
        elif tag == "ul" and attrs.get("class") == "links":
            self._in_links = True
        elif tag == "a" and self._in_links:
            href = attrs.get("href", "").strip()
            self.link_hrefs.append(href)

    def handle_endtag(self, tag):
        if tag == "h1":
            self._in_h1 = False
        elif tag == "p":
            self._in_bio = False
        elif tag == "ul":
            self._in_links = False

    def handle_data(self, data):
        if self._in_h1:
            self.h1_text.append(data)
        if self._in_bio:
            self.bio_text.append(data)


def main():
    html = (ROOT / "index.html").read_text()
    page = PageParser()
    page.feed(html)

    heading = "".join(page.h1_text).strip()
    assert heading, "expected a non-empty <h1> heading"

    bio = "".join(page.bio_text).strip()
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", bio) if s]
    assert len(sentences) == 2, f"expected a two-sentence bio, got {sentences!r}"

    assert len(page.link_hrefs) >= 1, "expected at least one link in ul.links"
    assert all(href for href in page.link_hrefs), "every link needs a non-empty href"

    print(f"OK: heading={heading!r}, bio sentences={len(sentences)}, links={len(page.link_hrefs)}")


if __name__ == "__main__":
    try:
        main()
    except AssertionError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)

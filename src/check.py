#!/usr/bin/env python3
"""Validate topic fragments: python3 src/check.py src/<slug>/parts/3-2.html [...]"""
import re
import sys
import os
import xml.etree.ElementTree as ET
from html.parser import HTMLParser

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from roadmaps import ICON_IDS as ICONS, all_topic_ids  # noqa: E402

ALL_TOPICS = all_topic_ids()

MARKERS = {"ah", "ah-hl", "ah-bad", "ah-s"}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
EMOJI = re.compile("[\U0001F300-\U0001FAFF\U00002600-\U000026FF\U00002700-\U000027BF\U0001F000-\U0001F2FF️]")


class Tags(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.errors, self.words = [], [], 0
        self.in_svg = 0

    def handle_starttag(self, tag, attrs):
        if tag in VOID:
            return
        self.stack.append((tag, self.getpos()[0]))

    def handle_startendtag(self, tag, attrs):
        pass

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if not self.stack:
            self.errors.append("line %d: stray </%s>" % (self.getpos()[0], tag))
            return
        top, line = self.stack[-1]
        if top == tag:
            self.stack.pop()
            return
        names = [t for t, _ in self.stack]
        if tag in names:
            while self.stack and self.stack[-1][0] != tag:
                t, l = self.stack.pop()
                if t not in ("p", "li", "dd", "dt", "td", "th", "tr"):
                    self.errors.append("line %d: <%s> not closed before </%s>" % (l, t, tag))
            self.stack.pop()
        else:
            self.errors.append("line %d: </%s> without opening (open: <%s> line %d)" % (self.getpos()[0], tag, top, line))

    def handle_data(self, data):
        self.words += len(data.split())


def check(path):
    errs, warns = [], []
    src = open(path, encoding="utf-8").read()
    tid = os.path.basename(path)[:-5]
    slug = os.path.basename(os.path.dirname(os.path.dirname(os.path.abspath(path))))
    if slug not in ALL_TOPICS:
        return ["path must be src/<slug>/parts/<id>.html with slug in %s" % sorted(ALL_TOPICS)], [], 0, 0
    TOPICS = ALL_TOPICS[slug]
    if tid not in TOPICS:
        errs.append("file name %s is not a topic id of %s" % (tid, slug))
    if not re.search(r'<section class="topic" id="t-%s">' % re.escape(tid), src):
        errs.append('missing <section class="topic" id="t-%s">' % tid)
    p = Tags()
    p.feed(src)
    p.close()
    errs += p.errors
    for t, l in p.stack:
        if t not in ("p", "li", "dd", "dt", "td", "th", "tr"):
            errs.append("line %d: <%s> never closed" % (l, t))
    for need in ['class="t-head"', 'class="t-num"', 'class="t-goal"', 'class="why"', 'class="problem"',
                 'class="callout warn"', 'class="callout tip"', 'class="keys"', 'class="quiz"',
                 'class="dg"', 'class="ans"', 'class="pill"'] + (
                     [] if slug == "system-design" else ['class="callout lab"']):
        if need not in src:
            errs.append("missing block %s" % need)
    for bad, msg in [(r"\sstyle=", "style= attribute"), (r"<script", "<script>"), (r"<style", "<style>"),
                     (r"<img", "<img>"), (r"<h[12][\s>]", "h1/h2"),
                     (r'(fill|stroke)="(?!none)[^"]*"', "hard-coded fill/stroke colour"),
                     (r'(fill|stroke):\s*#', "hard-coded colour")]:
        for m in re.finditer(bad, src):
            errs.append("line %d: forbidden %s" % (src.count("\n", 0, m.start()) + 1, msg))
    for m in EMOJI.finditer(src):
        errs.append("line %d: emoji/symbol char %r" % (src.count("\n", 0, m.start()) + 1, m.group()))
    for m in re.finditer(r'href="#([^"]+)"', src):
        ref = m.group(1)
        if ref.startswith("i-"):
            if ref[2:] not in ICONS:
                errs.append("unknown icon #%s" % ref)
        elif ref.startswith("t-"):
            if ref[2:] not in TOPICS:
                errs.append("link to unknown topic #%s" % ref)
        else:
            errs.append("unknown fragment link #%s" % ref)
    for m in re.finditer(r'href="(?!#)([^"]*)"', src):
        ref = m.group(1)
        x = re.fullmatch(r"\.\./([a-z-]+)/index\.html#t-(\d+-\d+)", ref)
        if not x:
            errs.append('bad link href="%s" (use #t-x-y or ../<slug>/index.html#t-x-y)' % ref)
        elif x.group(1) not in ALL_TOPICS or x.group(2) not in ALL_TOPICS[x.group(1)]:
            errs.append("link to unknown topic %s" % ref)
        elif x.group(1) == slug:
            errs.append("same-roadmap link %s: use #t-%s" % (ref, x.group(2)))
    for m in re.finditer(r'url\(#([^)]+)\)', src):
        if m.group(1) not in MARKERS:
            errs.append("unknown marker #%s" % m.group(1))
    for i, m in enumerate(re.finditer(r"<svg\b(?![^>]*class=\"ic\").*?</svg>", src, re.S)):
        frag = m.group(0)
        frag = frag.replace('href="', 'data-href="')
        try:
            ET.fromstring(frag)
        except ET.ParseError as e:
            line = src.count("\n", 0, m.start()) + 1
            errs.append("svg #%d (line %d) is not well-formed XML: %s" % (i + 1, line, e))
        if 'role="img"' not in m.group(0) or "aria-label=" not in m.group(0):
            errs.append("svg #%d missing role=img / aria-label" % (i + 1))
        if "viewBox=" not in m.group(0):
            errs.append("svg #%d missing viewBox" % (i + 1))
    for m in re.finditer(r"<pre><code>(.*?)</code></pre>", src, re.S):
        body = m.group(1)
        if re.search(r"<(?!/?(b|i|em|strong|span)\b)", body):
            errs.append("line %d: unescaped < inside <pre><code>" % (src.count("\n", 0, m.start()) + 1))
    nq = len(re.findall(r'class="ans"', src))
    if nq < 3:
        warns.append("quiz has %d answers (want 3-5)" % nq)
    nfig = src.count('class="dg"')
    case = 'pill case' in src
    if p.words < (1500 if case else 900):
        warns.append("only ~%d words (target %s)" % (p.words, "1800-2800" if case else "1000-1800"))
    return errs, warns, p.words, nfig


def main():
    ok = True
    for path in sys.argv[1:]:
        errs, warns, words, nfig = check(path)
        name = os.path.basename(path)
        if errs:
            ok = False
            print("FAIL %s" % name)
            for e in errs:
                print("  - " + e)
        else:
            print("OK   %s  (~%d words, %d diagrams)" % (name, words, nfig))
        for w in warns:
            print("  ! " + w)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()

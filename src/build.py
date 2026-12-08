#!/usr/bin/env python3
"""Build every roadmap: src/shell.html + src/<slug>/parts/*.html -> <slug>/index.html, and the hub -> index.html.

Usage: python3 src/build.py            (all)
       python3 src/build.py backend    (one roadmap + hub)
"""
import html
import json
import os
import re
import sys

from roadmaps import HERE, ICONS, ROADMAPS, load_topics

ROOT = os.path.dirname(HERE)


def esc(s):
    return html.escape(s, quote=True)


def ic(name, cls="ic"):
    return '<svg class="%s" aria-hidden="true"><use href="#i-%s"/></svg>' % (cls, name)


def read(path, default=""):
    return open(path, encoding="utf-8").read() if os.path.exists(path) else default


def load(rm):
    topics = []
    for tid, title, _owner in load_topics(rm["slug"]):
        d = int(tid.split("-")[0])
        src = read(os.path.join(HERE, rm["slug"], "parts", tid + ".html")).strip()
        m = re.search(r"<h3>(.*?)</h3>", src, re.S)
        if m:
            title = html.unescape(re.sub(r"<[^>]+>", "", m.group(1)).strip())
        mins = re.search(r'class="pill">\s*(\d+)\s*phút', src)
        case = 'pill case' in src or title.startswith(("Case", "Dự án"))
        topics.append(dict(id=tid, day=d, num=tid.replace("-", "."), title=title, src=src,
                           mins=int(mins.group(1)) if mins else (75 if case else 50)))
    return topics


def decorate(t, prev, nxt):
    src = t["src"]
    if not src:
        src = ('<section class="topic" id="t-%s"><header class="t-head"><p class="t-num">%s</p><h3>%s</h3></header>'
               '<p class="draft">Mục này đang được viết.</p></section>') % (t["id"], t["num"], esc(t["title"]))
    mark = ('<button class="mark" type="button" data-id="%s" aria-pressed="false">%s<span>Đánh dấu đã học</span></button>'
            % (t["id"], ic("check")))
    src = src.replace("</header>", mark + "</header>", 1)
    pn = '<nav class="pn" aria-label="Chuyển mục">'
    if prev:
        pn += '<a href="#t-%s"><span>Mục trước</span>%s %s</a>' % (prev["id"], prev["num"], esc(prev["title"]))
    if nxt:
        pn += '<a class="nx" href="#t-%s"><span>Mục sau</span>%s %s</a>' % (nxt["id"], nxt["num"], esc(nxt["title"]))
    pn += "</nav>"
    i = src.rfind("</section>")
    return src[:i] + pn + src[i:]


def topbar(current):
    items = "".join('<li><a href="../%s/index.html"%s>%s</a></li>'
                    % (r["slug"], ' aria-current="page"' if r["slug"] == current else "", esc(r["name"]))
                    for r in ROADMAPS)
    return ('<nav class="band topbar" aria-label="Các lộ trình"><div class="in">'
            '<a class="home" href="../index.html">Developer Roadmaps</a><ul>%s</ul></div></nav>' % items)


def hours_str(mins):
    h = "%.1f" % (mins / 60)
    return h.replace(".0", "").replace(".", ",")


def card_info(rm, topics):
    return dict(slug=rm["slug"], name=rm["name"], key=rm["key"], card=rm["card"],
                floors=[(f[0], [t["id"] for t in topics if t["day"] == f[0]]) for f in rm["floors"]],
                count=len(topics), hours=round(sum(t["mins"] for t in topics) / 60),
                written=sum(1 for t in topics if t["src"]))


def build_roadmap(rm, shell):
    topics = load(rm)
    unit, unitl = rm["unit"], rm["unit"].lower()
    floors_cfg = rm["floors"]
    by_day = {f[0]: [t for t in topics if t["day"] == f[0]] for f in floors_cfg}

    floors = []
    for d, name, short, summ, out in reversed(floors_cfg):
        ts = by_day[d]
        rooms = "".join('<a class="room" data-t="%s" href="#t-%s" title="%s %s"><span>%s</span></a>'
                        % (t["id"], t["id"], t["num"], esc(t["title"]), t["num"]) for t in ts)
        if d == 1:
            floors.append('    <div class="ground"></div>')
        floors.append(('    <div class="fl%s"><a class="fl-l" href="#d-%d"><b>%s %d <span class="nm">· %s</span></b>'
                       '<span data-day-prog="%d">0/%d</span></a><div class="rooms" style="--n:%d">%s</div></div>')
                      % (" base" if d == 1 else "", d, unit, d, esc(short), d, len(ts), len(ts), rooms))

    nav, sched, content = [], [], []
    for d, name, short, summ, out in floors_cfg:
        ts = by_day[d]
        hours = hours_str(sum(t["mins"] for t in ts))
        nav.append('      <div class="grp"><p class="grp-h"><a href="#d-%d">%s %d · %s</a><span data-day-prog="%d">0/%d</span></p><ol>%s</ol></div>'
                   % (d, unit, d, esc(short), d, len(ts), "".join(
                       '<li data-t="%s"><a href="#t-%s"><span>%s</span><span>%s</span>%s</a></li>'
                       % (t["id"], t["id"], t["num"], esc(t["title"]), ic("check", "ic ok")) for t in ts)))
        sched.append('          <tr><td>%s %d</td><td>%s</td><td>%d</td><td>~%s giờ</td><td>%s%s</td></tr>'
                     % (unit, d, esc(name), len(ts), hours, esc(out), rm["sched_note"].get(d, "")))
        content.append('<section class="day" id="d-%d"><p class="day-n">%s %d</p><h2>%s</h2><p class="sum">%s</p>'
                       '<p class="day-meta"><span><b>%d mục</b></span><span>khoảng %s giờ</span><span>Cuối %s: %s</span></p></section>'
                       % (d, unit, d, esc(name), esc(summ), len(ts), hours, unitl, esc(out)))
        for t in ts:
            k = topics.index(t)
            content.append(decorate(t, topics[k - 1] if k else None, topics[k + 1] if k + 1 < len(topics) else None))

    icons = "\n".join('      <li>%s<span>%s</span><code>%s</code></li>' % (ic(n), esc(m), n) for n, m in ICONS)
    total_h = round(sum(t["mins"] for t in topics) / 60)
    what = "một ngày" if rm["slug"] == "system-design" else "một chặng"
    cap = ("Mỗi tầng là %s, mỗi ô là một mục. Học từ móng lên mái; ô tô vàng là mục đã học, chấm đen là "
           "mục nên học tiếp. Bấm vào ô để đi tới mục đó." % what)
    sub = {
        "TITLE": esc(rm["title"]), "LEDE": esc(rm["lede"]), "HOWTO_H": esc(rm["howto_h"]), "UNIT": unit, "UNITL": unitl,
        "FLOORS": str(len(floors_cfg)), "BLD_CAP": cap, "END_ID": rm["end_id"], "END_N": esc(rm["end_n"]),
        "KEY": rm["key"], "TOPBAR": topbar(rm["slug"]),
        "HOWTO": read(os.path.join(HERE, rm["slug"], "howto.html")).rstrip(),
        "END": read(os.path.join(HERE, rm["slug"], "end.html")).rstrip(),
        "BUILDING": "\n".join(floors), "NAV": "\n".join(nav), "SCHEDULE": "\n".join(sched),
        "CONTENT": "\n".join(content), "ICONS": icons, "COUNT": str(len(topics)), "HOURS": str(total_h),
    }
    out = re.sub(r"\{\{([A-Z_]+)\}\}", lambda m: sub[m.group(1)], shell)
    os.makedirs(os.path.join(ROOT, rm["slug"]), exist_ok=True)
    path = os.path.join(ROOT, rm["slug"], "index.html")
    open(path, "w", encoding="utf-8").write(out)
    info = card_info(rm, topics)
    print("built %-28s %3d/%-3d topics, ~%d h, %d KB" % (rm["slug"] + "/index.html", info["written"], len(topics),
                                                          total_h, len(out.encode()) // 1024))
    return info


def build_hub(shell, info):
    sprite = re.search(r'<svg class="sprite".*?</svg>', shell, re.S).group(0)
    css = re.search(r"<style>(.*?)</style>", shell, re.S).group(1)
    blds = []
    for r in info:
        rows = []
        for d, ids in reversed(r["floors"]):
            rooms = "".join('<i data-t="%s"></i>' % i for i in ids)
            rows.append('<div class="hf%s" style="--n:%d">%s</div>' % (" base" if d == 1 else "", len(ids), rooms))
        wip = ('<p class="wip">Đã đủ nội dung</p>' if r["written"] == r["count"]
               else '<p class="wip">Đang viết: %d/%d mục</p>' % (r["written"], r["count"]))
        blds.append(
            '      <li class="lot" data-key="%s" data-n="%d"><a href="%s/index.html">'
            '<div class="tower" aria-hidden="true"><div class="cap"></div>%s<div class="gnd"></div></div>'
            '<h3>%s</h3><p class="desc">%s</p><p class="meta"><span>%d mục · %d tầng · ~%d giờ</span><b data-pct>0%%</b></p>'
            '%s</a></li>'
            % (r["key"], r["count"], r["slug"], "".join(rows), esc(r["name"]), esc(r["card"]), r["count"],
               len(r["floors"]), r["hours"], wip))
    sub = {"CSS": css, "SPRITE": sprite, "CITY": "\n".join(blds), "TOTAL": str(sum(r["count"] for r in info)),
           "HOURS": str(sum(r["hours"] for r in info)), "N": str(len(info))}
    out = re.sub(r"\{\{([A-Z_]+)\}\}", lambda m: sub[m.group(1)], read(os.path.join(HERE, "hub.html")))
    open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(out)
    print("built index.html (hub): %d roadmaps, %s topics" % (len(info), sub["TOTAL"]))


def main():
    shell = read(os.path.join(HERE, "shell.html"))
    only = set(sys.argv[1:])
    info = []
    for rm in ROADMAPS:
        if only and rm["slug"] not in only:
            info.append(card_info(rm, load(rm)))
        else:
            info.append(build_roadmap(rm, shell))
    build_hub(shell, info)


if __name__ == "__main__":
    main()

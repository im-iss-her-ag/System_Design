#!/usr/bin/env python3
"""Assemble src/shell.html + src/parts/*.html into ../index.html."""
import html
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "index.html")

DAYS = [
    (1, "Nền móng", "Nền móng",
     "Mạng, ước lượng bằng con số, database và replication. Mọi thứ phía trên đều đứng trên tầng này.",
     "Ước lượng được QPS, dung lượng và chọn được database cho một ứng dụng."),
    (2, "Hệ phân tán", "Hệ phân tán",
     "Khi dữ liệu nằm trên nhiều máy: chia nhỏ, giữ nhất quán, đồng thuận, thứ tự và giao dịch xuyên service.",
     "Giải thích được vì sao dữ liệu lệch nhau và cách giữ cho đúng."),
    (3, "Khối xây dựng", "Khối xây dựng",
     "Bảy viên gạch có mặt trong hầu hết hệ thống: load balancer, cache, queue, object storage, search, realtime, API.",
     "Vẽ được đường đi của request qua từng khối và biết khi nào cần khối nào."),
    (4, "Kiểu kiến trúc", "Kiểu kiến trúc",
     "Cách ghép các khối lại với nhau: monolith hay microservices, event-driven, kiến trúc trong code, DDD, hạ tầng và dữ liệu.",
     "Chọn và bảo vệ được kiểu kiến trúc phù hợp với một team cụ thể."),
    (5, "Độ tin cậy và vận hành", "Độ tin cậy",
     "Hệ thống chạy thật sẽ hỏng: đo thế nào, chịu lỗi ra sao, triển khai an toàn và phục hồi sau sự cố.",
     "Tính được availability và thiết kế để một phần hỏng không kéo sập cả hệ thống."),
    (6, "Bảo mật, chi phí và phi chức năng", "Bảo mật, chi phí",
     "Những yêu cầu không ai ghi trong spec nhưng làm hỏng dự án nếu bỏ qua.",
     "Threat model được một tính năng và ước được chi phí hạ tầng mỗi tháng."),
    (7, "Ra quyết định và thực chiến", "Thực chiến",
     "Quy trình thiết kế, ghi lại quyết định, cải tạo hệ thống cũ, kỹ năng của architect và sáu bài toán trọn vẹn.",
     "Tự thiết kế trọn một hệ thống trong 45 phút và ghi lại bằng C4 và ADR."),
]
COUNTS = {1: 6, 2: 5, 3: 7, 4: 6, 5: 6, 6: 5, 7: 10}
TITLES = {}
for line in open(os.path.join(os.path.dirname(HERE), "CONVENTIONS.md"), encoding="utf-8"):
    m = re.match(r"- (\d-\d+) (.+?)(?: \([ABC]\))?$", line.strip())
    if m:
        TITLES[m.group(1)] = m.group(2).strip()

ICONS = [
    ("user", "Người dùng"), ("users", "Nhiều người, team"), ("client", "Web client"), ("mobile", "App di động"),
    ("server", "Server, API"), ("db", "Database"), ("cache", "Cache"), ("queue", "Message queue"),
    ("log", "Event stream, log"), ("lb", "Load balancer"), ("gateway", "API gateway, proxy"), ("cdn", "CDN, Internet"),
    ("cloud", "Cloud, region"), ("storage", "Object storage"), ("worker", "Worker, job"), ("search", "Tìm kiếm"),
    ("lock", "Khóa, mã hóa"), ("key", "Key, token"), ("shield", "Bảo mật"), ("service", "Service, module"),
    ("event", "Event, pub/sub"), ("clock", "Thời gian, TTL"), ("chart", "Metrics"), ("doc", "Tài liệu, file"),
    ("bell", "Thông báo"), ("mail", "Email, SMS"), ("pin", "Vị trí, bản đồ"), ("layers", "Tầng, layer"),
    ("branch", "Git, phiên bản"), ("calendar", "Lịch"), ("coin", "Chi phí, thanh toán"), ("code", "Code, function"),
    ("warn", "Cảnh báo, cạm bẫy"), ("check", "Đúng, thành công"), ("x", "Sai, thất bại"), ("bulb", "Mẹo"),
    ("target", "Mục tiêu"), ("clipboard", "Bài toán"), ("book", "Ghi chú, đọc thêm"), ("help", "Câu hỏi"),
]


def esc(s):
    return html.escape(s, quote=True)


def ic(name, cls="ic"):
    return '<svg class="%s" aria-hidden="true"><use href="#i-%s"/></svg>' % (cls, name)


def load():
    topics = []
    for d, *_ in DAYS:
        for i in range(1, COUNTS[d] + 1):
            tid = "%d-%d" % (d, i)
            path = os.path.join(HERE, "parts", tid + ".html")
            src = open(path, encoding="utf-8").read().strip() if os.path.exists(path) else ""
            m = re.search(r"<h3>(.*?)</h3>", src, re.S)
            title = re.sub(r"<[^>]+>", "", m.group(1)).strip() if m else TITLES.get(tid, tid)
            mins = re.search(r'class="pill">\s*(\d+)\s*phút', src)
            topics.append(dict(id=tid, day=d, num=tid.replace("-", "."), title=html.unescape(title),
                               src=src, mins=int(mins.group(1)) if mins else (75 if d == 7 and i > 4 else 45)))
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


def main():
    shell = open(os.path.join(HERE, "shell.html"), encoding="utf-8").read()
    topics = load()
    by_day = {d: [t for t in topics if t["day"] == d] for d, *_ in DAYS}

    floors = []
    for d, name, short, summ, out in reversed(DAYS):
        ts = by_day[d]
        rooms = "".join('<a class="room" data-t="%s" href="#t-%s" title="%s %s"><span>%s</span></a>'
                        % (t["id"], t["id"], t["num"], esc(t["title"]), t["num"]) for t in ts)
        base = " base" if d == 1 else ""
        if d == 1:
            floors.append('    <div class="ground"></div>')
        floors.append(('    <div class="fl%s"><a class="fl-l" href="#d-%d"><b>Ngày %d <span class="nm">· %s</span></b>'
                       '<span data-day-prog="%d">0/%d</span></a><div class="rooms" style="--n:%d">%s</div></div>')
                      % (base, d, d, esc(short), d, len(ts), len(ts), rooms))

    nav, sched, content = [], [], []
    flat = topics
    for d, name, short, summ, out in DAYS:
        ts = by_day[d]
        mins = sum(t["mins"] for t in ts)
        hours = "%.1f" % (mins / 60)
        hours = hours.replace(".0", "").replace(".", ",")
        nav.append('      <div class="grp"><p class="grp-h"><a href="#d-%d">Ngày %d · %s</a><span data-day-prog="%d">0/%d</span></p><ol>%s</ol></div>'
                   % (d, d, esc(short), d, len(ts), "".join(
                       '<li data-t="%s"><a href="#t-%s"><span>%s</span><span>%s</span>%s</a></li>'
                       % (t["id"], t["id"], t["num"], esc(t["title"]), ic("check", "ic ok")) for t in ts)))
        note = " Học 7.1–7.4 và hai case; các case còn lại để tuần 2." if d == 7 else ""
        sched.append('          <tr><td>Ngày %d</td><td>%s</td><td>%d</td><td>~%s giờ</td><td>%s%s</td></tr>'
                     % (d, esc(name), len(ts), hours, esc(out), note))
        content.append('<section class="day" id="d-%d"><p class="day-n">Ngày %d</p><h2>%s</h2><p class="sum">%s</p>'
                       '<p class="day-meta"><span><b>%d mục</b></span><span>khoảng %s giờ</span><span>Cuối ngày: %s</span></p></section>'
                       % (d, d, esc(name), esc(summ), len(ts), hours, esc(out)))
        for t in ts:
            k = flat.index(t)
            content.append(decorate(t, flat[k - 1] if k else None, flat[k + 1] if k + 1 < len(flat) else None))

    icons = "\n".join('      <li>%s<span>%s</span><code>%s</code></li>' % (ic(n), esc(m), n) for n, m in ICONS)
    total_h = round(sum(t["mins"] for t in topics) / 60)
    out = (shell.replace("{{BUILDING}}", "\n".join(floors)).replace("{{NAV}}", "\n".join(nav))
           .replace("{{SCHEDULE}}", "\n".join(sched)).replace("{{CONTENT}}", "\n".join(content))
           .replace("{{ICONS}}", icons).replace("{{COUNT}}", str(len(topics))).replace("{{HOURS}}", str(total_h)))
    open(OUT, "w", encoding="utf-8").write(out)
    written = sum(1 for t in topics if t["src"])
    print("built %s: %d/%d topics written, ~%d hours, %d KB" % (OUT, written, len(topics), total_h, len(out.encode()) // 1024))


if __name__ == "__main__":
    main()

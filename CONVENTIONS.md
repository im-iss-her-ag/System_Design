# Developer Roadmaps: quy ước viết nội dung

Bộ trang học tiếng Việt gồm 8 roadmap: System Design, Backend, DevOps, Security, Embedded, Data Engineering, AI Engineering, Tech Lead. Chất lượng đủ để public cho developer Việt Nam.
Mỗi mục là một file HTML fragment `src/<slug>/parts/<id>.html` (ví dụ `src/backend/parts/2-3.html`). `src/build.py` ghép thành `<slug>/index.html`.

Trước khi viết, đọc theo thứ tự:
1. File này (quy ước chung cho mọi roadmap).
2. `src/<slug>/brief.md` của roadmap bạn được giao: người đọc, ngôn ngữ code, bối cảnh ví dụ xuyên suốt, **quy tắc riêng** (bắt buộc, ưu tiên hơn file này nếu khác), và đề cương từng mục.
3. Một mục mẫu đã hoàn chỉnh để nắm giọng văn và mật độ: `src/system-design/parts/3-2.html`.

Bạn CHỈ ghi vào các file mục được giao. Không sửa file khác (kể cả brief, CONVENTIONS, build, check).

## 1. Ngôn ngữ và giọng văn
- Tiếng Việt có dấu đầy đủ, rõ ràng, như một senior giỏi giảng cho đồng nghiệp. Thuật ngữ giữ tiếng Anh, lần đầu xuất hiện thì giải thích tiếng Việt: "replication (sao chép dữ liệu)".
- Câu ngắn. Không sáo rỗng, không slogan, không emoji (cấm hoàn toàn ký tự emoji).
- Chính xác kỹ thuật là ưu tiên số 1. Không bịa số liệu, phiên bản, tên lệnh, flag, API hay kiến trúc nội bộ của công ty thật. Không chắc thì viết chung hơn hoặc chỉ tới tài liệu gốc ("xem bảng ... trong datasheet", "xem tài liệu chính thức của Kubernetes"). Số ước lượng ghi "khoảng". Không ghi giá dịch vụ hay mức lương cụ thể.
- Ví dụ ưu tiên bối cảnh Việt Nam và bối cảnh xuyên suốt ghi trong brief.md.
- Mỗi mục phải trả lời được: cái này là gì, vì sao cần, hoạt động thế nào (có sơ đồ), áp vào bài toán thật ra sao (có số), tự tay làm thế nào (lab), đánh đổi gì, khi nào KHÔNG dùng, phỏng vấn hay hỏi gì.
- Cách đọc đề cương trong brief.md: **Cốt lõi** là nội dung phải có (phần khái niệm và "hoạt động thế nào"); **Bài toán** thành khối `problem`; **Sơ đồ** thành `figure.dg`; **Thực hành** thành `callout lab`; **Liên kết** thành thẻ `a` trong bài. Được thêm ý đúng và cần thiết, nhưng không bỏ ý trong Cốt lõi.
- Mục trùng chủ đề với roadmap khác (ví dụ Backend 4-1 và Security 2-6): đi theo góc nhìn của roadmap mình, phần còn lại link sang thay vì viết lại.

## 2. Khung của MỘT mục (bắt buộc, đúng thứ tự)

```html
<section class="topic" id="t-3-2">
  <header class="t-head">
    <p class="t-num">3.2</p>
    <h3>Caching toàn tập</h3>
    <p class="t-goal">Sau mục này bạn sẽ: chọn đúng chiến lược cache, biết cách vô hiệu hóa cache và chống cache stampede.</p>
    <p class="t-meta"><span class="pill">50 phút</span><span class="pill core">Cốt lõi</span></p>
  </header>

  <p class="why">1–3 câu: vì sao chủ đề này quan trọng trong thực tế.</p>

  <h4>Khái niệm cốt lõi</h4>
  <p>...</p>
  <dl class="terms">
    <dt>Cache hit ratio</dt><dd>Tỷ lệ request lấy được dữ liệu từ cache...</dd>
  </dl>

  <figure class="dg"> ...sơ đồ (xem mục 4)... </figure>

  <h4>Hoạt động thế nào</h4>   <!-- tiêu đề h4 tùy nội dung, có thể nhiều h4 -->
  <p>...</p>

  <div class="scroll"><table>
    <thead><tr><th>Chiến lược</th><th>Ưu</th><th>Nhược</th><th>Dùng khi</th></tr></thead>
    <tbody><tr><td>...</td><td>...</td><td>...</td><td>...</td></tr></tbody>
  </table></div>

  <div class="problem">
    <h4><svg class="ic" aria-hidden="true"><use href="#i-clipboard"/></svg>Bài toán ví dụ</h4>
    <p class="ask">Đề bài cụ thể, có số liệu: số người dùng, QPS, dung lượng, yêu cầu...</p>
    <ol class="steps">
      <li><b>Làm rõ yêu cầu:</b> ...</li>
      <li><b>Ước lượng:</b> ... (có phép tính)</li>
      <li><b>Thiết kế:</b> ...</li>
      <li><b>Đánh đổi:</b> ...</li>
    </ol>
    <p class="result"><b>Kết luận:</b> ...</p>
  </div>

  <div class="callout lab">
    <p class="co-h"><svg class="ic" aria-hidden="true"><use href="#i-terminal"/></svg>Thực hành</p>
    <p>Cần: Node 20, Docker (hoặc linh kiện cụ thể với embedded). Khoảng 30–60 phút.</p>
    <ol>
      <li>Bước làm cụ thể, có lệnh hoặc code chạy được.</li>
      <li>...</li>
      <li><b>Kết quả mong đợi:</b> người học thấy gì khi làm đúng (output, số đo, hành vi).</li>
    </ol>
  </div>

  <div class="callout warn">
    <p class="co-h"><svg class="ic" aria-hidden="true"><use href="#i-warn"/></svg>Cạm bẫy thường gặp</p>
    <ul><li>...</li></ul>
  </div>
  <div class="callout tip">
    <p class="co-h"><svg class="ic" aria-hidden="true"><use href="#i-bulb"/></svg>Khi nào KHÔNG nên dùng</p>
    <ul><li>...</li></ul>
  </div>

  <div class="keys">
    <h4>Ghi nhớ</h4>
    <ul><li>3–5 ý cốt lõi, mỗi ý một câu.</li></ul>
  </div>

  <details class="quiz">
    <summary>Tự kiểm tra · 4 câu</summary>
    <ol>
      <li><p>Câu hỏi?</p><details class="ans"><summary>Xem đáp án</summary><p>Đáp án đầy đủ, có lý do.</p></details></li>
    </ol>
  </details>
</section>
```

Quy tắc:
- `id` của section là `t-` + id file, dấu chấm đổi thành gạch: file `3-2.html` có `id="t-3-2"`, số hiển thị `3.2`.
- Pill thời lượng: "NN phút" (thời gian đọc và làm lab; lý thuyết thường 45–70, case 75–100). Nếu brief.md có dòng "Thời lượng" cho mục thì dùng đúng số đó. Pill loại: `<span class="pill core">Cốt lõi</span>`, `<span class="pill adv">Nâng cao</span>`, hoặc `<span class="pill case">Thực chiến</span>` (cho case study).
- Callout có 4 loại: `warn` (cạm bẫy), `tip` (mẹo, khi nào không dùng), `note` (ghi chú, dùng icon `i-book`), `lab` (thực hành). Phải có ít nhất một `warn` và một `tip`.
- Khối `callout lab` "Thực hành" BẮT BUỘC ở mọi roadmap trừ System Design. Đặt sau khối `problem`. Icon `i-terminal` (Embedded dùng `i-chip`, Tech Lead dùng `i-target`). Gồm: dòng "Cần: ..." (công cụ, phiên bản, linh kiện, thời gian), 3–7 bước đánh số chạy được thật trên laptop hoặc board, và bước cuối là kết quả mong đợi. Lệnh dài đặt trong `<pre><code>` ngay trong `li`. Nếu bước có thể gây hại (xóa dữ liệu, tấn công) thì ghi rõ chỉ làm trên máy hoặc lab của mình.
- Quiz có 3–5 câu, trong đó ít nhất 1 câu dạng phỏng vấn ("Phỏng vấn: ...").
- Bảng luôn bọc trong `<div class="scroll">`. Tối đa khoảng 5 cột.
- Code bọc trong `<pre><code>`. PHẢI escape `<` `>` `&` thành `&lt;` `&gt;` `&amp;` (kể cả `#include &lt;stdint.h&gt;`, `1 &lt;&lt; 5`, `a &amp;&amp; b`, `2&gt;&amp;1`). Code ngắn, tối đa khoảng 25 dòng. Ngôn ngữ theo brief.md của roadmap. Code phải chạy được hoặc đúng cú pháp; không bịa tên hàm, flag hay API không tồn tại.
- Liên kết trong cùng roadmap: `<a href="#t-2-5">2.5 Transaction</a>`. Liên kết sang roadmap khác: `<a href="../system-design/index.html#t-3-2">System Design 3.2 Caching</a>`. Slug hợp lệ: `system-design`, `backend`, `devops`, `security`, `embedded`, `data-engineering`, `ai-engineering`, `tech-lead`. Chỉ dùng id có trong `src/<slug>/brief.md`. KHÔNG link ra ngoài Internet: tên tài liệu, trang web, sách ghi dạng chữ (ví dụ "PortSwigger Web Security Academy", "RM0390").
- Icon trong chữ: `<svg class="ic" aria-hidden="true"><use href="#i-db"/></svg>`. Chỉ dùng icon trong danh sách ở mục 3.
- KHÔNG dùng: thuộc tính `style=`, thẻ `<script>`, `<style>`, `<img>`, màu tự đặt (`fill="#..."`, `stroke="red"`...), emoji, h1/h2 (trang dùng h1/h2; mục dùng h3/h4/h5).
- Độ dài: mục lý thuyết khoảng 1.000–1.800 từ, 1–2 sơ đồ. Case study / dự án (pill `case`) khoảng 1.800–2.800 từ, 2–3 sơ đồ. Đừng độn chữ để đủ số: thà ngắn mà chính xác.
- Riêng ba roadmap Data Engineering, AI Engineering, Tech Lead (người đọc đã có nghề, mục dài hơn): mục lý thuyết khoảng 1.500–2.500 từ và đúng 2 sơ đồ; dự án và case khoảng 2.400–3.600 từ và 2–3 sơ đồ. Mục 90 phút trở lên nên có thêm một khối `callout note` "Đi sâu hơn" (icon `i-book`) nêu 2–3 tài liệu gốc để đọc tiếp (ghi tên bằng chữ, không link).
- Đánh dấu ý chính bằng `<mark>`: mỗi mục bọc 4–8 cụm hoặc câu quan trọng nhất (định nghĩa cốt lõi, quy tắc ngón tay cái, con số cần nhớ, điều hay bị hiểu sai) trong `<mark>...</mark>`. Chỉ đặt trong `p`, `li`, `dd`, `td`; không đặt trong tiêu đề, `pre`, SVG, khối `keys` hay quiz. Mỗi mark ngắn, tối đa khoảng 25 từ. Người đọc thấy chúng như chỗ tác giả đã tô sẵn.

## 3. Bộ icon (DUY NHẤT được dùng, đã có sẵn trong trang)
Nét đơn, 24x24, cùng một phong cách. Dùng bằng `<use href="#i-TÊN"/>`.

| id | nghĩa |
|---|---|
| i-user | Người dùng |
| i-users | Nhiều người, team |
| i-client | Web client |
| i-mobile | App di động |
| i-server | Server, API |
| i-db | Database |
| i-cache | Cache |
| i-queue | Message queue |
| i-log | Event stream, log |
| i-lb | Load balancer |
| i-gateway | API gateway, proxy |
| i-cdn | CDN, Internet |
| i-cloud | Cloud, region |
| i-storage | Object storage |
| i-worker | Worker, job |
| i-search | Tìm kiếm |
| i-lock | Khóa, mã hóa |
| i-key | Key, token |
| i-shield | Bảo mật |
| i-service | Service, module |
| i-event | Event, pub/sub |
| i-clock | Thời gian, TTL |
| i-chart | Metrics |
| i-doc | Tài liệu, file |
| i-bell | Thông báo |
| i-mail | Email, SMS |
| i-pin | Vị trí, bản đồ |
| i-layers | Tầng, layer |
| i-branch | Git, phiên bản |
| i-calendar | Lịch |
| i-coin | Chi phí, thanh toán |
| i-code | Code, function |
| i-warn | Cảnh báo, cạm bẫy |
| i-check | Đúng, thành công |
| i-x | Sai, thất bại |
| i-bulb | Mẹo |
| i-target | Mục tiêu |
| i-clipboard | Bài toán |
| i-book | Ghi chú, đọc thêm |
| i-help | Câu hỏi |
| i-terminal | Shell, dòng lệnh |
| i-container | Container |
| i-package | Artifact, gói |
| i-tag | Tag, version |
| i-pipeline | Pipeline CI/CD |
| i-test | Kiểm thử |
| i-bug | Lỗi, lỗ hổng |
| i-eye | Giám sát, phát hiện |
| i-network | Mạng, topology |
| i-config | Cấu hình |
| i-flag | Feature flag |
| i-id | Danh tính |
| i-wrench | Vận hành, sửa chữa |
| i-chip | Vi điều khiển, chip |
| i-memory | RAM, flash |
| i-wave | Tín hiệu, xung |
| i-antenna | Không dây, radio |
| i-battery | Pin, năng lượng |
| i-sensor | Cảm biến |
| i-bus | Bus truyền thông |
| i-power | Nguồn điện |
| i-car | Ô tô, ECU |
| i-model | Model AI, LLM |
| i-vector | Embedding, vector |
| i-table | Bảng dữ liệu |
| i-warehouse | Kho dữ liệu, lakehouse |
| i-chat | Hội thoại, trao đổi |
| i-compass | Định hướng, chiến lược |

## 4. Sơ đồ (inline SVG, phong cách thống nhất)

Màu do CSS của trang quyết định. Bạn chỉ gắn class. Mẫu:

```html
<figure class="dg">
  <div class="scroll">
  <svg viewBox="0 0 720 240" role="img" aria-label="Cache-aside: API đọc Redis trước, trượt thì đọc DB rồi ghi lại cache">
    <rect class="zone" x="300" y="20" width="400" height="200" rx="14"/>
    <text class="zl" x="316" y="44">Tầng dữ liệu</text>

    <g class="n" transform="translate(20,94)">
      <rect width="130" height="52" rx="10"/>
      <use href="#i-client" x="12" y="14" width="24" height="24"/>
      <text x="44" y="31">Client</text>
    </g>
    <g class="n" transform="translate(170,94)">
      <rect width="110" height="52" rx="10"/>
      <use href="#i-server" x="12" y="14" width="24" height="24"/>
      <text x="44" y="31">API</text>
    </g>
    <g class="n hl" transform="translate(340,60)">
      <rect width="140" height="52" rx="10"/>
      <use href="#i-cache" x="12" y="14" width="24" height="24"/>
      <text x="44" y="27">Redis</text>
      <text class="sub" x="44" y="42">TTL 5 phút</text>
    </g>
    <g class="n" transform="translate(340,150)">
      <rect width="140" height="52" rx="10"/>
      <use href="#i-db" x="12" y="14" width="24" height="24"/>
      <text x="44" y="31">PostgreSQL</text>
    </g>

    <path class="e" d="M150 120 H170" marker-end="url(#ah)"/>
    <path class="e hl" d="M280 110 L340 86" marker-end="url(#ah-hl)"/>
    <text class="el" x="300" y="88">1. đọc</text>
    <path class="e dash" d="M280 130 L340 176" marker-end="url(#ah)"/>
    <text class="el" x="292" y="170">2. trượt</text>

    <g class="badge" transform="translate(520,86)"><circle r="11"/><text y="4">1</text></g>
  </svg>
  </div>
  <figcaption>Cache-aside: đọc cache trước; khi trượt mới đọc DB và nạp lại cache.</figcaption>
</figure>
```

Các class được phép:
- Node: `g.n` (thường), `g.n.hl` (thành phần chính đang nói tới, nền vàng; tối đa 1–2 node mỗi sơ đồ), `g.n.alt` (nền xám bê tông: hạ tầng phụ, bên thứ ba), `g.n.bad` (thành phần lỗi, bị sập, sai: viền đỏ). Bên trong luôn là `rect`, `use` icon 24x24 ở x=12, sau đó `text` (13px) và tùy chọn `text.sub` (11px, dòng 2). Icon cách mép trái 12, chữ bắt đầu ở x=44.
- Chiều rộng node tối thiểu bằng khoảng 7,5px × số ký tự của nhãn dài nhất + 56. Nhãn tối đa khoảng 18 ký tự. Chiều cao node 52 (một dòng chữ y=31; hai dòng y=27 và y=42).
- Node không có icon (ví dụ ô dữ liệu, ô bảng, shard): `g.n` với `rect` và `text` có `text-anchor="middle"` đặt giữa.
- Cạnh: `path.e` (thường), `path.e.hl` (đường chính, nét đậm), `path.e.dash` (bất đồng bộ, tùy chọn), `path.e.bad` (luồng lỗi, đỏ). Mũi tên: `marker-end="url(#ah)"`, `url(#ah-hl)` cho `.hl`, `url(#ah-bad)` cho `.bad`. Hai chiều thì thêm `marker-start="url(#ah-s)"`.
- Nhãn cạnh: `text.el` (12px), đặt ở chỗ trống, không đè lên đường hay node. Nhãn ngắn, 1–3 từ.
- Vùng: `rect.zone` (nền xám nhạt, viền nét đứt) và nhãn `text.zl` ở góc trên trái của vùng. Vẽ zone TRƯỚC node để nằm dưới.
- Số bước: `g.badge` gồm `circle r="11"` và `text` (đã căn giữa sẵn, đặt y="4").
- Biểu đồ số liệu đơn giản: `line.axis`, `rect.bar`, `rect.bar.hl`, `polyline.line`, `polyline.line.hl`, `text.tick` (11px).
- Dạng sóng tín hiệu (Embedded: GPIO, PWM, UART, I2C, SPI, CAN): mỗi tín hiệu một hàng, nhãn tên tín hiệu bên trái bằng `text` (x khoảng 20), trục thời gian `line.axis` ở dưới, sóng vuông vẽ bằng `polyline.line` (tín hiệu chính dùng `polyline.line.hl`) với các đoạn thẳng đứng/ngang, mức cao và thấp cách nhau khoảng 28px, hàng cách nhau khoảng 56px. Mốc thời gian và bit dùng `text.tick`. Vùng cần chú ý (start bit, ACK) dùng `rect.zone`.
- Timeline (pipeline CI/CD, sự cố, event loop): trục ngang `line.axis`, các khối `g.n` không icon hoặc `rect.bar` đặt theo thời gian, mốc `text.tick`.
- Chữ thường không có class trong SVG sẽ là 13px màu mực. Có thể dùng `text-anchor="middle"` hoặc `"end"`.
- `viewBox` rộng 720 (tối đa 760), cao tùy nội dung. Bố cục trái sang phải cho luồng, trên xuống dưới cho tầng. Căn lưới: khoảng cách đều, node cùng hàng cùng y.
- Bên trong SVG: KHÔNG dùng entity có tên (`&nbsp;`, `&rarr;`...). Chỉ dùng `&amp;` `&lt;` `&gt;`. Ký tự tiếng Việt, mũi tên Unicode (→) viết trực tiếp được.
- Mỗi sơ đồ chứng minh một ý, ghi trong `figcaption` (một câu) và `aria-label`.
- Có thể vẽ so sánh hai phương án cạnh nhau trong một SVG, chia bằng hai `zone`.
- Kiểm tra va chạm: tính tọa độ để nhãn không đè lên nhau, mũi tên dừng ở mép node.

## 5. Kiểm tra trước khi xong
Chạy cho mỗi file bạn viết, rồi sửa đến khi báo OK:

```
python3 /mnt/sda1/hieubm/sysart/src/check.py /mnt/sda1/hieubm/sysart/src/<slug>/parts/<id>.html
```

Script kiểm tra thẻ đóng mở, SVG hợp lệ (role, aria-label, viewBox), icon, liên kết (cùng roadmap và sang roadmap khác), các khối bắt buộc (gồm `callout lab` với roadmap mới), emoji, style cấm, `<` chưa escape trong code. Cảnh báo `!` về số từ là gợi ý, không phải lỗi.

Sau khi check OK, tự đọc lại một lượt: số liệu trong bài toán tính lại có khớp không, lệnh trong lab có đúng cú pháp không, sơ đồ có nhãn đè nhau hay mũi tên xuyên qua node không.

## 6. Danh sách mục
Danh sách mục, người viết (A/B/C/D) và đề cương chi tiết nằm trong `src/<slug>/brief.md`, dòng dạng `### 2-3 Tiêu đề (B)`. Mục nằm ở tầng cuối có ghi pill `case` là case study / dự án: đi theo cấu trúc brief mô tả, khối `problem` là phần mở rộng để người đọc tự làm.
Muốn link sang roadmap khác thì tra id trong brief.md của roadmap đó (System Design: `src/system-design/brief.md`).

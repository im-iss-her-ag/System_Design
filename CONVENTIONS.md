# System Architect Roadmap: quy ước viết nội dung

Trang học System Architecture bằng tiếng Việt, đủ chất lượng để public cho developer Việt Nam.
Người đọc chính: developer có 1–3 năm kinh nghiệm (đã làm FE/BE/deploy), muốn học kiến trúc hệ thống trong 7 ngày rồi ôn tiếp.
Mỗi mục là một file HTML fragment trong `src/parts/<id>.html` (ví dụ `src/parts/3-2.html`). `src/build.py` ghép tất cả vào `index.html`.
Bạn CHỈ ghi vào các file mục được giao. Không sửa file khác.

## 1. Ngôn ngữ và giọng văn
- Tiếng Việt có dấu đầy đủ, rõ ràng, như một senior giỏi giảng cho đồng nghiệp. Thuật ngữ giữ tiếng Anh, lần đầu xuất hiện thì giải thích tiếng Việt: "replication (sao chép dữ liệu)".
- Câu ngắn. Không sáo rỗng, không slogan, không emoji (cấm hoàn toàn ký tự emoji).
- Chính xác kỹ thuật là ưu tiên số 1. Không bịa số liệu, không bịa kiến trúc nội bộ của công ty thật. Có thể dùng "một ứng dụng kiểu Grab/Shopee", nhưng không khẳng định họ làm như vậy. Số ước lượng ghi "khoảng". Con số kinh điển (latency numbers, số 9 availability) thì ghi đúng.
- Ví dụ ưu tiên bối cảnh Việt Nam: thương mại điện tử, giao đồ ăn, ngân hàng, đặt lịch, ví điện tử, giờ cao điểm 11h–13h, flash sale 12/12, Tết.
- Mỗi mục phải trả lời được: cái này là gì, vì sao cần, hoạt động thế nào (có sơ đồ), áp vào bài toán thật ra sao (có số), đánh đổi gì, khi nào KHÔNG dùng, phỏng vấn hay hỏi gì.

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
- Pill thời lượng: "NN phút". Pill loại: `<span class="pill core">Cốt lõi</span>`, `<span class="pill adv">Nâng cao</span>`, hoặc `<span class="pill case">Thực chiến</span>` (cho case study).
- Callout có 3 loại: `warn` (cạm bẫy), `tip` (mẹo, khi nào không dùng), `note` (ghi chú, dùng icon `i-book`). Phải có ít nhất một `warn` và một `tip`.
- Quiz có 3–5 câu, trong đó ít nhất 1 câu dạng phỏng vấn ("Phỏng vấn: ...").
- Bảng luôn bọc trong `<div class="scroll">`. Tối đa khoảng 5 cột.
- Code bọc trong `<pre><code>`. PHẢI escape `<` `>` `&` thành `&lt;` `&gt;` `&amp;`. Code ngắn, tối đa khoảng 25 dòng. Dùng SQL, pseudo-code hoặc JS/TS.
- Liên kết sang mục khác: `<a href="#t-2-5">2.5 Giao dịch phân tán</a>`. Chỉ dùng id có trong danh sách mục ở cuối file này.
- Icon trong chữ: `<svg class="ic" aria-hidden="true"><use href="#i-db"/></svg>`. Chỉ dùng icon trong danh sách ở mục 3.
- KHÔNG dùng: thuộc tính `style=`, thẻ `<script>`, `<style>`, `<img>`, màu tự đặt (`fill="#..."`, `stroke="red"`...), emoji, h1/h2 (trang dùng h1/h2; mục dùng h3/h4/h5).
- Độ dài: mục lý thuyết khoảng 1.000–1.800 từ, 1–2 sơ đồ. Case study khoảng 1.800–2.800 từ, 2–3 sơ đồ.

## 3. Bộ icon (DUY NHẤT được dùng, đã có sẵn trong trang)
Nét đơn, 24x24, cùng một phong cách. Dùng bằng `<use href="#i-TÊN"/>`.

| id | nghĩa |
|---|---|
| i-user | một người dùng |
| i-users | nhiều người dùng, team |
| i-client | web client, trình duyệt, laptop |
| i-mobile | app di động |
| i-server | server, app server, API server |
| i-db | database |
| i-cache | cache (Redis, Memcached) |
| i-queue | message queue (RabbitMQ, SQS) |
| i-log | log / event stream (Kafka), commit log |
| i-lb | load balancer |
| i-gateway | API gateway, reverse proxy |
| i-cdn | CDN, Internet, toàn cầu |
| i-cloud | cloud, region |
| i-storage | object storage (S3), file storage |
| i-worker | worker, background job, consumer |
| i-search | search engine, tìm kiếm |
| i-lock | khóa, lock, mã hóa |
| i-key | key, token, secret |
| i-shield | bảo mật, firewall, WAF |
| i-service | một service hoặc module |
| i-event | event, pub/sub, broadcast |
| i-clock | thời gian, TTL, scheduler, cron |
| i-chart | metrics, monitoring, dashboard |
| i-doc | tài liệu, file, ADR, log file |
| i-bell | notification |
| i-mail | email, SMS |
| i-pin | vị trí, bản đồ, geo |
| i-layers | tầng, layer |
| i-branch | git, nhánh, version, deploy |
| i-calendar | lịch, đặt lịch, batch theo ngày |
| i-coin | chi phí, tiền, thanh toán |
| i-code | code, function, serverless |
| i-warn | cảnh báo, cạm bẫy, lỗi |
| i-check | đúng, thành công |
| i-x | sai, thất bại, bị chặn |
| i-bulb | mẹo, ý tưởng |
| i-target | mục tiêu |
| i-clipboard | bài toán, đề bài |
| i-book | ghi chú, đọc thêm |
| i-help | câu hỏi |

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
- Chữ thường không có class trong SVG sẽ là 13px màu mực. Có thể dùng `text-anchor="middle"` hoặc `"end"`.
- `viewBox` rộng 720 (tối đa 760), cao tùy nội dung. Bố cục trái sang phải cho luồng, trên xuống dưới cho tầng. Căn lưới: khoảng cách đều, node cùng hàng cùng y.
- Bên trong SVG: KHÔNG dùng entity có tên (`&nbsp;`, `&rarr;`...). Chỉ dùng `&amp;` `&lt;` `&gt;`. Ký tự tiếng Việt, mũi tên Unicode (→) viết trực tiếp được.
- Mỗi sơ đồ chứng minh một ý, ghi trong `figcaption` (một câu) và `aria-label`.
- Có thể vẽ so sánh hai phương án cạnh nhau trong một SVG, chia bằng hai `zone`.
- Kiểm tra va chạm: tính tọa độ để nhãn không đè lên nhau, mũi tên dừng ở mép node.

## 5. Kiểm tra trước khi xong
Chạy `python3 /mnt/sda1/hieubm/sysart/src/check.py /mnt/sda1/hieubm/sysart/src/parts/<id>.html` cho mỗi file bạn viết, rồi sửa đến khi báo OK. Script kiểm tra thẻ đóng mở, SVG hợp lệ, icon, liên kết, các khối bắt buộc, emoji và style cấm.

## 6. Danh sách mục (id · tiêu đề · người viết)

Ngày 1. Nền móng (A)
- 1-1 Kiến trúc hệ thống là gì và tư duy đánh đổi
- 1-2 Mạng máy tính cho người làm kiến trúc
- 1-3 Ước lượng nhanh bằng con số
- 1-4 Bên trong database: index, transaction, isolation
- 1-5 Chọn database và mô hình hóa dữ liệu
- 1-6 Replication: sao chép dữ liệu

Ngày 2. Hệ phân tán (A)
- 2-1 Partitioning và sharding
- 2-2 CAP, PACELC và các mô hình nhất quán
- 2-3 Đồng thuận, bầu leader và distributed lock
- 2-4 Thời gian, thứ tự và idempotency
- 2-5 Giao dịch phân tán: 2PC, Saga, Outbox, CDC

Ngày 3. Khối xây dựng (B)
- 3-1 Load balancer, reverse proxy, API gateway
- 3-2 Caching toàn tập
- 3-3 Message queue và event streaming
- 3-4 Lưu trữ file và object storage
- 3-5 Tìm kiếm và dữ liệu địa lý
- 3-6 Thời gian thực: polling, SSE, WebSocket
- 3-7 Thiết kế API và rate limiting

Ngày 4. Kiểu kiến trúc (B)
- 4-1 Monolith, Modular Monolith, Microservices
- 4-2 Event-driven, CQRS và Event Sourcing
- 4-3 Kiến trúc bên trong code: Layered, Clean, Hexagonal
- 4-4 Domain-Driven Design
- 4-5 Cloud-native: container, Kubernetes, serverless
- 4-6 Xử lý dữ liệu: batch, stream, OLTP và OLAP

Ngày 5. Độ tin cậy và vận hành (C)
- 5-1 Tính sẵn sàng: SLA, SLO, SLI và error budget
- 5-2 Mẫu chịu lỗi: timeout, retry, circuit breaker, bulkhead
- 5-3 Observability: logs, metrics, traces
- 5-4 Triển khai an toàn: CI/CD, canary, feature flag, migration
- 5-5 Backup, Disaster Recovery và multi-region
- 5-6 Hiệu năng và mở rộng

Ngày 6. Bảo mật, chi phí, phi chức năng (C)
- 6-1 Xác thực và phân quyền
- 6-2 Kiến trúc bảo mật và threat modeling
- 6-3 Chi phí và FinOps
- 6-4 Dữ liệu cá nhân, tuân thủ và audit
- 6-5 Multi-tenancy cho SaaS

Ngày 7. Ra quyết định và thực chiến
- 7-1 Quy trình thiết kế hệ thống 5 bước (C)
- 7-2 Ghi lại kiến trúc: C4 model và ADR (C)
- 7-3 Cải tạo hệ thống cũ: Strangler Fig và Anti-corruption Layer (C)
- 7-4 Kỹ năng của architect: stakeholder, build vs buy, Conway (C)
- 7-5 Case: Rút gọn link (URL shortener) (A)
- 7-6 Case: Đặt lịch cho chuỗi spa / phòng khám (A)
- 7-7 Case: Chat thời gian thực (B)
- 7-8 Case: Flash sale thương mại điện tử (B)
- 7-9 Case: Theo dõi vị trí xe giao hàng (A)
- 7-10 Case: News feed và hệ thống thông báo (C)

Case study theo đúng 5 bước của mục 7-1: (1) làm rõ yêu cầu chức năng và phi chức năng, (2) ước lượng số, (3) thiết kế tổng thể có sơ đồ, (4) đi sâu 2–3 điểm khó, (5) đánh đổi, điểm nghẽn và cách mở rộng khi tăng 10 lần. Phần `problem` của case study là một biến thể hoặc câu hỏi mở rộng để người đọc tự làm.

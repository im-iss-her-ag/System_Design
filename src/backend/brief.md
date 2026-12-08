# Backend Roadmap: đề cương

Người đọc: developer Việt Nam 1–3 năm kinh nghiệm, nhiều người đi lên từ frontend, đã từng gọi API nhưng chưa làm backend bài bản. Mục tiêu: đủ để làm backend developer vững ở công ty sản phẩm hoặc tự làm phần mềm cho doanh nghiệp nhỏ.
Ngôn ngữ code: TypeScript trên Node.js và SQL PostgreSQL. Khi một khái niệm khác hẳn ở ngôn ngữ khác (thread trong Java, goroutine trong Go) thì nói ngắn gọn một câu.
Bối cảnh ví dụ xuyên suốt: phần mềm bán hàng cho chuỗi cửa hàng nhỏ (sản phẩm, tồn kho, đơn hàng, khách hàng, thanh toán, đặt lịch).
Roadmap System Design đã có sẵn phần kiến trúc. Mục này đi vào mức code và vận hành của một service; khi cần lý thuyết kiến trúc thì link sang thay vì viết lại.
Mỗi mục có thêm khối `callout lab` "Thực hành" (xem CONVENTIONS mục 2).

Ký hiệu trong đề cương: Cốt lõi = phải có; Bài toán = gợi ý cho khối problem (có số); Sơ đồ = gợi ý 1–2 sơ đồ; Thực hành = gợi ý khối lab; Liên kết = mục nên link (SD = System Design, href `../system-design/index.html#t-x-y`).

## Tầng 1. Nền tảng web và runtime

### 1-1 Backend làm gì: đường đi của một request (A)
- Cốt lõi: từ click trên trình duyệt qua DNS, TCP, TLS, reverse proxy, app server, middleware, handler, database hoặc cache rồi quay về. Backend chịu trách nhiệm gì: dữ liệu đúng, phân quyền, hiệu năng, tích hợp bên ngoài, vận hành được. Ranh giới FE, BE, DevOps, DBA. Bản đồ của roadmap này và quan hệ với roadmap System Design.
- Bài toán: một trang chậm 1,2 s. Chia thời gian theo từng chặng (DNS, TLS, chờ server, tải nội dung; trong server: 3 query DB, gọi API ngoài) và chỉ ra chỗ tối ưu đáng nhất.
- Sơ đồ: đường đi request có đánh số chặng; chuỗi middleware trong app.
- Thực hành: đo các chặng bằng `curl -w` với các biến time_namelookup, time_connect, time_appconnect, time_starttransfer, time_total; viết server HTTP 20 dòng bằng module `node:http` không dùng framework.
- Liên kết: SD 1-2.

### 1-2 HTTP cho backend developer (A)
- Cốt lõi: cấu trúc request/response; method an toàn và idempotent; status code dùng đúng (200, 201, 204, 301, 302, 304, 400, 401, 403, 404, 409, 422, 429, 500, 502, 503, 504) và phân biệt 401/403, 400/422, 502/504; header quan trọng (Content-Type, Authorization, Cache-Control, ETag, If-None-Match, Location, Retry-After); cookie với HttpOnly, Secure, SameSite; CORS và preflight (vì sao FE thấy lỗi CORS trong khi server vẫn nhận request; CORS không chặn được curl); nén gzip/br; keep-alive; HTTP/1.1, 2, 3 ở mức backend cần biết.
- Bài toán: API danh sách sản phẩm trả 2 MB JSON, 300 req/s, phần lớn không đổi. Dùng nén và ETag/304, tính băng thông trước và sau.
- Sơ đồ: luồng CORS preflight; luồng ETag và 304.
- Thực hành: viết endpoint trả ETag, kiểm tra 304 bằng `curl -H 'If-None-Match: ...'`.
- Liên kết: SD 1-2, SD 3-7.

### 1-3 Mô hình đồng thời: thread, event loop, async (A)
- Cốt lõi: CPU-bound và I/O-bound; process và thread; thread-per-request (Java truyền thống), event loop (Node.js), goroutine (Go), virtual thread (Java 21); vì sao code chặn trong Node làm treo mọi request; async/await thực chất là gì; worker_threads; race condition trong một process và giữa nhiều instance; Little's Law L = λ × W để tính số request đồng thời.
- Bài toán: endpoint resize ảnh tốn khoảng 200 ms CPU trong Node, 50 req/s. Tính tải, chỉ ra event loop bị chặn, đề xuất worker pool hoặc đưa vào queue; dùng Little's Law tính số request đang chờ.
- Sơ đồ: thread-per-request đặt cạnh event loop; timeline event loop bị một tác vụ CPU chặn.
- Thực hành: viết endpoint chặn event loop bằng vòng lặp, đo latency của một endpoint khác bằng autocannon hoặc k6.
- Liên kết: SD 1-3.

### 1-4 Cấu trúc một dự án backend (A)
- Cốt lõi: tổ chức theo layer (controller, service, repository) và theo tính năng (module); dependency injection thực dụng, không cần framework nặng; config theo môi trường, validate config khi khởi động và chết sớm nếu thiếu; tách logic nghiệp vụ khỏi framework và database; cây thư mục mẫu cho dự án TypeScript (Fastify hoặc NestJS); quy ước đặt tên; monorepo hay không.
- Bài toán: dự án 40 endpoint, 3 dev, controller dài 800 dòng gọi thẳng SQL. Kế hoạch tái cấu trúc thành module theo tính năng, làm dần từng phần mà không dừng phát triển tính năng.
- Sơ đồ: phụ thuộc giữa các layer (mũi tên chỉ vào lõi nghiệp vụ); so sánh hai cây thư mục.
- Thực hành: tạo khung dự án có module `orders` và `products`, config validate bằng zod.
- Liên kết: SD 4-3, SD 4-1.

## Tầng 2. Database quan hệ trong code

### 2-1 SQL thực chiến (A)
- Cốt lõi: JOIN (inner, left, anti-join bằng NOT EXISTS), GROUP BY và HAVING, subquery và CTE, window function (ROW_NUMBER, RANK, SUM OVER, LAG), UPSERT bằng INSERT ... ON CONFLICT, RETURNING; NULL và các bẫy (NOT IN gặp NULL, COUNT(*) khác COUNT(cột), so sánh = NULL).
- Bài toán: báo cáo cho chuỗi cửa hàng: doanh thu theo ngày, top 3 sản phẩm mỗi danh mục, khách quay lại trong 30 ngày. Viết từng câu SQL và giải thích.
- Sơ đồ: minh họa JOIN bằng hai bảng nhỏ; minh họa window function chia partition.
- Thực hành: chạy PostgreSQL bằng Docker, nạp dữ liệu mẫu bằng generate_series, viết 5 truy vấn.
- Liên kết: 2-3.

### 2-2 Thiết kế schema (A)
- Cốt lõi: khóa chính (bigint identity hay UUID, nhắc UUIDv7 sắp theo thời gian); khóa ngoại; ràng buộc NOT NULL, UNIQUE, CHECK là tuyến phòng thủ cuối; chuẩn hóa đến 3NF và khi nào phi chuẩn hóa; kiểu dữ liệu: tiền dùng numeric hoặc bigint theo đồng (VND không có phần lẻ), thời gian dùng timestamptz và lưu UTC, enum hay bảng tra cứu; soft delete và hệ quả với UNIQUE (partial unique index); quan hệ nhiều-nhiều; lưu giá tại thời điểm mua trong dòng đơn hàng (snapshot).
- Bài toán: thiết kế schema bán hàng: products, product_variants (size, màu), stores, inventory, orders, order_items, customers. Giải thích vì sao order_items lưu giá và tên sản phẩm tại thời điểm mua.
- Sơ đồ: ERD của bài toán (node không icon cho bảng, cạnh cho khóa ngoại).
- Thực hành: viết DDL và thử vi phạm từng ràng buộc.
- Liên kết: SD 1-5.

### 2-3 Index và EXPLAIN: chữa query chậm (A)
- Cốt lõi: B-tree; index nhiều cột và thứ tự cột (tiền tố trái); covering index với INCLUDE; partial index; index cho LIKE 'abc%' và vì sao '%abc%' không dùng được B-tree (pg_trgm); đọc EXPLAIN ANALYZE (Seq Scan, Index Scan, Index Only Scan, Bitmap Heap Scan, Nested Loop, Hash Join, rows ước lượng và thực tế); chi phí ghi của index; pg_stat_statements để tìm query tốn nhất.
- Bài toán: bảng orders 20 triệu dòng, query lọc theo store_id và status, sắp xếp created_at desc, lấy 20 dòng, mất 3 s. Chọn index, giải thích thứ tự cột, ước kích thước index.
- Sơ đồ: index nhiều cột dạng cây; plan trước và sau.
- Thực hành: tạo 1 triệu dòng bằng generate_series, đo EXPLAIN ANALYZE trước và sau khi thêm index.
- Liên kết: SD 1-4.

### 2-4 Transaction trong code ứng dụng (A)
- Cốt lõi: BEGIN/COMMIT trong code (mọi câu lệnh phải chạy trên cùng một connection lấy từ pool); isolation mặc định của PostgreSQL là Read Committed; lost update và ba cách chống: UPDATE nguyên tử `SET stock = stock - 1 WHERE id = $1 AND stock >= 1`, SELECT ... FOR UPDATE, optimistic locking bằng cột version; deadlock và khóa theo thứ tự cố định; không gọi API ngoài bên trong transaction; transaction dài gây hại gì (giữ khóa, chặn vacuum).
- Bài toán: bán 100 áo, 2.000 người bấm mua gần như cùng lúc. So sánh 3 cách trừ kho; chỉ ra cách "đọc rồi ghi" gây bán âm và tính xem có thể bán vượt bao nhiêu.
- Sơ đồ: timeline hai transaction gây lost update; cùng timeline với FOR UPDATE.
- Thực hành: script bắn 50 request song song vào endpoint trừ kho, chứng minh lỗi rồi sửa.
- Liên kết: SD 1-4, SD 7-8.

### 2-5 ORM, N+1 và connection pool (A)
- Cốt lõi: ORM (Prisma, TypeORM, Drizzle; ngôn ngữ khác có Hibernate, GORM), query builder (Knex, Kysely) và SQL thuần: đánh đổi; N+1 query, cách phát hiện bằng log query, cách sửa (include/join hoặc truy vấn theo lô với IN); connection pool: vì sao cần, chọn kích thước (công thức gợi ý trên wiki PostgreSQL chỉ là điểm khởi đầu, phải đo), max_connections của PostgreSQL, PgBouncer khi có nhiều instance hoặc serverless.
- Bài toán: trang danh sách 50 đơn, mỗi đơn lấy khách và các dòng hàng thành 101 query. Đồng thời 10 instance × pool 20 = 200 connection vượt max_connections 100. Tính và sửa cả hai.
- Sơ đồ: N+1 đặt cạnh 2 query; nhiều instance qua PgBouncer vào PostgreSQL.
- Thực hành: bật log query của ORM, tìm một chỗ N+1 và sửa.
- Liên kết: 2-3.

### 2-6 Migration schema an toàn (A)
- Cốt lõi: migration có version (Prisma Migrate, Flyway, golang-migrate, node-pg-migrate) chạy trong CI/CD; nguyên tắc expand, migrate, contract; thao tác nguy hiểm trên bảng lớn: thêm cột có DEFAULT (từ PostgreSQL 11 không còn ghi lại cả bảng với default hằng), CREATE INDEX CONCURRENTLY, đổi tên cột làm vỡ bản đang chạy; lock_timeout để không treo cả hệ thống khi chờ khóa; backfill theo lô; rollback migration thực tế khó thế nào.
- Bài toán: tách cột phone trong bảng customers (5 triệu dòng) ra bảng customer_phones (một khách nhiều số) mà không dừng hệ thống. Liệt kê các bước, số lần deploy, thời gian backfill theo lô 5.000 dòng.
- Sơ đồ: dòng thời gian expand/contract qua 3 lần deploy.
- Thực hành: viết migration thêm index concurrently và script backfill theo lô.
- Liên kết: SD 5-4.

## Tầng 3. Thiết kế API

### 3-1 REST đúng cách (B)
- Cốt lõi: đặt tên resource, mức lồng nhau vừa phải; phân trang offset và cursor (keyset); lọc, sắp xếp, chọn trường; định dạng lỗi theo RFC 9457 (problem+json); versioning qua URL hay header và giữ tương thích ngược; 201 kèm Location, 202 cho việc chạy nền; thao tác hàng loạt.
- Bài toán: API danh sách đơn hàng 5 triệu dòng cho app mobile cuộn vô hạn. Vì sao OFFSET 100000 chậm (DB vẫn phải đọc và bỏ qua 100.000 dòng); thiết kế cursor theo cặp (created_at, id) và mã hóa cursor.
- Sơ đồ: offset và cursor quét dữ liệu khác nhau thế nào.
- Thực hành: viết endpoint cursor pagination và đo với dữ liệu 1 triệu dòng.
- Liên kết: SD 3-7.

### 3-2 Validation, serialization và hợp đồng API (B)
- Cốt lõi: không tin input: validate ở biên (zod, JSON Schema); chỉ nhận các trường cho phép (chống mass assignment); DTO tách khỏi entity database; OpenAPI làm hợp đồng, sinh type cho FE, kiểm tra breaking change trong CI; số lớn và tiền trong JSON (bigint chuyển thành string), ngày giờ ISO 8601 có múi giờ; thêm trường thì an toàn, bỏ hoặc đổi nghĩa trường thì không.
- Bài toán: FE và BE lệch kiểu dữ liệu gây lỗi production 3 lần một tháng. Đề xuất quy trình schema-first với OpenAPI và CI phát hiện breaking change.
- Sơ đồ: OpenAPI sinh type cho FE và validator cho BE, CI kiểm tra.
- Thực hành: viết OpenAPI cho 2 endpoint, sinh type TypeScript bằng openapi-typescript.
- Liên kết: 3-1.

### 3-3 GraphQL và gRPC: khi nào thay REST (B)
- Cốt lõi: GraphQL (schema, resolver, N+1 và DataLoader, giới hạn độ sâu và độ phức tạp query, cache HTTP khó hơn); gRPC (protobuf, HTTP/2, streaming, sinh code, hợp giao tiếp giữa các service); BFF (backend for frontend); bảng so sánh ba lựa chọn.
- Bài toán: app mobile mỗi màn hình gọi 7 API REST, mạng 4G chậm. So sánh BFF REST và GraphQL; chọn và nêu đánh đổi.
- Sơ đồ: ba kiểu giao tiếp đặt cạnh nhau.
- Thực hành: viết schema GraphQL nhỏ có DataLoader, đếm số query trước và sau.
- Liên kết: SD 3-7.

### 3-4 Idempotency, retry và webhook (B)
- Cốt lõi: idempotency key cho POST (lưu key cùng kết quả, gặp lại thì trả kết quả cũ, xử lý hai request cùng key đến song song); retry phía client với exponential backoff và jitter; nhận webhook: xác minh chữ ký HMAC, so sánh constant-time, chống replay bằng timestamp, trả 2xx nhanh rồi xử lý nền, chống xử lý trùng; gửi webhook cho đối tác: ký, retry, nhật ký gửi.
- Bài toán: cổng thanh toán gửi webhook "đã thanh toán" 3 lần cho cùng một đơn, có lần đến trước khi người dùng quay lại trang. Thiết kế bảng processed_events và luồng xử lý.
- Sơ đồ: luồng webhook có xác minh chữ ký và chống trùng.
- Thực hành: viết handler webhook xác minh HMAC SHA-256 bằng `crypto.timingSafeEqual`.
- Liên kết: SD 2-4.

### 3-5 File: upload, xuất báo cáo lớn và streaming (B)
- Cốt lõi: upload qua server và upload thẳng lên object storage bằng presigned URL; giới hạn kích thước, kiểm tra loại file bằng magic bytes thay vì đuôi file; xử lý ảnh ở nền; xuất CSV/Excel lớn bằng streaming thay vì dồn vào RAM, chạy nền rồi gửi link có hạn; tải file có tiếp tục (header Range).
- Bài toán: xuất báo cáo 1 triệu dòng đơn hàng. Tính RAM nếu dồn cả vào bộ nhớ; thiết kế job nền, đọc bằng cursor, stream lên object storage, gửi presigned link hết hạn sau 24 giờ.
- Sơ đồ: upload bằng presigned URL; job xuất báo cáo.
- Thực hành: stream CSV từ cursor PostgreSQL ra HTTP response và đo bộ nhớ tiến trình.
- Liên kết: SD 3-4.

## Tầng 4. Xác thực, phân quyền và bảo mật

### 4-1 Mật khẩu, session và JWT (B)
- Cốt lõi: hash mật khẩu bằng Argon2id hoặc bcrypt, không dùng SHA-256 thuần; salt và pepper; session cookie (lưu phía server) so với JWT (không trạng thái, khó thu hồi); access token ngắn hạn cùng refresh token xoay vòng và phát hiện dùng lại; FE lưu token ở đâu (cookie HttpOnly hay localStorage và rủi ro XSS); đăng xuất mọi thiết bị; chống dò mật khẩu bằng rate limit và khóa tạm.
- Bài toán: app 200.000 người dùng cần "đăng xuất khỏi mọi thiết bị" và vô hiệu phiên khi đổi mật khẩu. Thiết kế với access token 15 phút và refresh token lưu trong DB; tính số lần đọc DB mỗi giờ.
- Sơ đồ: luồng access token và refresh token.
- Thực hành: đăng ký và đăng nhập với Argon2id, refresh token rotation.
- Liên kết: SD 6-1, Security 1-5.

### 4-2 OAuth 2.0 và OpenID Connect trong thực tế (B)
- Cốt lõi: các vai trò (resource owner, client, authorization server, resource server); Authorization Code kèm PKCE; OIDC và id_token; tham số state và nonce; scope; dùng IdP có sẵn (Keycloak, Auth0, Cognito) thay vì tự viết; client credentials cho giao tiếp máy với máy; liên kết tài khoản mạng xã hội với tài khoản email đã có.
- Bài toán: thêm "Đăng nhập bằng Google" cho app web và mobile, người dùng cũ đã có tài khoản bằng email. Các bước và bẫy khi tự động liên kết tài khoản (chỉ liên kết khi email đã xác minh).
- Sơ đồ: Authorization Code kèm PKCE.
- Thực hành: chạy Keycloak bằng Docker, tạo client, đăng nhập từ app mẫu.
- Liên kết: SD 6-1.

### 4-3 Phân quyền: RBAC, ABAC và lỗi IDOR (B)
- Cốt lõi: authentication khác authorization; RBAC, ABAC, ReBAC (mô hình kiểu Google Zanzibar, các công cụ như OpenFGA); kiểm tra quyền trên từng đối tượng chứ không chỉ theo route; IDOR; đặt logic phân quyền ở đâu (middleware kiểm tra vai trò, policy trong service kiểm tra đối tượng); lọc dữ liệu theo quyền ngay trong query; ghi audit.
- Bài toán: chuỗi cửa hàng có chủ, quản lý chi nhánh, thu ngân; quản lý chỉ xem đơn của chi nhánh mình. Thiết kế bảng và hàm kiểm tra quyền; chỉ ra lỗi IDOR ở GET /orders/:id và sửa.
- Sơ đồ: mô hình user, role, permission, resource.
- Thực hành: viết hàm policy và test cho 3 vai trò.
- Liên kết: SD 6-1, Security 2-4.

### 4-4 Checklist bảo mật cho backend developer (B)
- Cốt lõi: những gì dev phải làm trong code: parameterized query chống SQL injection; chặn SSRF khi server gọi URL do người dùng nhập; chống mass assignment; path traversal; deserialization không an toàn; không lộ stack trace; rate limit; header bảo mật; secret không nằm trong code; cập nhật dependency; log không chứa mật khẩu hay token. Phần tấn công chi tiết nằm ở roadmap Security.
- Bài toán: review đoạn code tính năng "lấy ảnh đại diện từ URL" và "cập nhật hồ sơ". Tìm 5 lỗ hổng và sửa từng cái.
- Sơ đồ: SSRF đi từ app vào địa chỉ metadata của cloud và mạng nội bộ.
- Thực hành: chạy `npm audit` và osv-scanner trên dự án của mình.
- Liên kết: Security 2-1, Security 2-5.

## Tầng 5. Hiệu năng và dữ liệu ngoài SQL

### 5-1 Redis trong code (B)
- Cốt lõi: các cấu trúc dữ liệu (string, hash, list, set, sorted set, stream) và bài toán hợp với từng loại; cache-aside trong code với TTL có jitter; lưu session; rate limit cửa sổ trượt; bảng xếp hạng; khóa đơn giản bằng SET NX PX và giới hạn của nó; đặt tên key; bộ nhớ và chính sách eviction; pipeline; không dùng KEYS trong production (dùng SCAN).
- Bài toán: bảng xếp hạng 1 triệu người chơi, 5.000 lần cập nhật điểm mỗi giây. Dùng sorted set, ước bộ nhớ, lấy top 100 và hạng của một người, độ phức tạp từng thao tác.
- Sơ đồ: cache-aside trong code; sorted set.
- Thực hành: viết rate limiter bằng Redis kèm test.
- Liên kết: SD 3-2, SD 2-3.

### 5-2 Background job, queue và lịch chạy (B)
- Cốt lõi: vì sao tách việc chậm ra nền; thư viện job queue (BullMQ cho Node, Celery cho Python, Sidekiq cho Ruby); retry có backoff, dead-letter queue, job phải idempotent; job định kỳ và tránh chạy trùng khi có nhiều instance; outbox để chỉ tạo job sau khi transaction commit; theo dõi độ dài hàng đợi và tuổi job cũ nhất.
- Bài toán: ngày 12/12 cần gửi email xác nhận cho 50.000 đơn, nhà cung cấp email giới hạn 100 email/giây. Tính thời gian, thiết kế queue có giới hạn tốc độ và retry khi nhà cung cấp trả 429.
- Sơ đồ: producer, queue, worker, DLQ.
- Thực hành: BullMQ với retry, backoff và DLQ.
- Liên kết: SD 3-3, SD 2-5.

### 5-3 NoSQL thực chiến: MongoDB và khi nào dùng (B)
- Cốt lõi: mô hình document; embed hay reference; thiết kế theo truy vấn; index trong MongoDB; transaction nhiều document (có từ 4.0) nhưng tốn; schema validation; khi nào MongoDB hợp (catalog thuộc tính đa dạng, nội dung, log) và khi nào không (quan hệ chặt, tiền); JSONB của PostgreSQL là lựa chọn ở giữa.
- Bài toán: catalog 200 loại sản phẩm với thuộc tính khác nhau (điện thoại có RAM, áo có size và chất liệu). So sánh EAV, JSONB và MongoDB theo truy vấn lọc, ràng buộc, công vận hành.
- Sơ đồ: embed và reference đặt cạnh nhau.
- Thực hành: lưu thuộc tính trong JSONB với GIN index, lọc theo thuộc tính.
- Liên kết: SD 1-5.

### 5-4 Tìm kiếm full-text trong ứng dụng (C)
- Cốt lõi: LIKE '%x%' và giới hạn; full-text search của PostgreSQL (tsvector, GIN) cùng unaccent cho tiếng Việt; pg_trgm cho gõ sai và tìm gần đúng; khi nào cần Elasticsearch, OpenSearch hoặc Meilisearch; đồng bộ DB sang search (ghi kép và CDC); xử lý tiếng Việt có dấu và không dấu, chữ "đ".
- Bài toán: tìm trong 300.000 sản phẩm, người dùng gõ "ao khoac nu" không dấu. Thiết kế bằng PostgreSQL unaccent và trigram; ngưỡng nào thì chuyển sang search engine riêng.
- Sơ đồ: đồng bộ database sang search index.
- Thực hành: tạo index unaccent và pg_trgm, so sánh thời gian với LIKE.
- Liên kết: SD 3-5.

### 5-5 Đo và tối ưu hiệu năng (C)
- Cốt lõi: đo trước khi tối ưu; p50, p95, p99; load test bằng k6 (virtual user, arrival rate, ramp); profiling CPU (flame graph, `node --cpu-prof`), rò rỉ bộ nhớ (heap snapshot); nguyên nhân phổ biến: query chậm, N+1, JSON quá lớn, gọi mạng tuần tự (gộp bằng Promise.all), thiếu cache, pool cạn; tối ưu theo thứ tự lợi ích chia công sức.
- Bài toán: API có p95 1,8 s ở 200 RPS; trace cho thấy 3 lời gọi tuần tự mỗi cái 300 ms, một query 600 ms, JSON 2 MB. Lập kế hoạch và ước p95 sau từng bước.
- Sơ đồ: biểu đồ cột thời gian trước và sau từng bước tối ưu.
- Thực hành: viết script k6 cho một endpoint, đọc kết quả p95 và tỷ lệ lỗi.
- Liên kết: SD 5-6.

## Tầng 6. Chất lượng code và kiểm thử

### 6-1 Chiến lược kiểm thử cho backend (C)
- Cốt lõi: kim tự tháp test (unit, integration, e2e) và mô hình "testing trophy"; test hành vi thay vì chi tiết cài đặt; mock gì và không mock gì (tránh mock database của chính mình khi chạy được bản thật); dữ liệu biên; coverage không phải mục tiêu; test phải nhanh để chạy mỗi commit.
- Bài toán: dự án chưa có test nào, 60 endpoint, sắp sửa luồng thanh toán. Chọn 20 test đầu tiên đáng viết nhất và giải thích tiêu chí.
- Sơ đồ: kim tự tháp với tốc độ và chi phí mỗi tầng.
- Thực hành: viết unit test bằng Vitest cho hàm tính tổng đơn có khuyến mãi.
- Liên kết: 6-2.

### 6-2 Integration test với database thật và test API (C)
- Cốt lõi: Testcontainers dựng PostgreSQL và Redis thật; quản lý dữ liệu test (factory, rollback transaction sau mỗi test, truncate); test HTTP bằng supertest hoặc inject của Fastify; contract test giữa FE và BE hoặc giữa các service; test migration; chạy trong CI.
- Bài toán: viết test chứng minh luồng trừ kho không bán âm khi 50 request đến song song.
- Sơ đồ: test runner, container database, app.
- Thực hành: một integration test với Testcontainers.
- Liên kết: 2-4, DevOps 3-1.

### 6-3 Xử lý lỗi và log có cấu trúc (C)
- Cốt lõi: phân loại lỗi (lỗi người dùng 4xx, lỗi hệ thống 5xx, lỗi phụ thuộc bên ngoài); lớp lỗi có mã; không nuốt lỗi; middleware xử lý lỗi tập trung; log JSON có cấu trúc (pino), log level, request id và correlation id; không log dữ liệu nhạy cảm; unhandledRejection và để tiến trình chết an toàn.
- Bài toán: khách báo "thanh toán lỗi" lúc 14:32, hệ thống có 3 service. Dùng request id để truy vết; thiết kế format log thống nhất.
- Sơ đồ: request id đi qua các service và vào log.
- Thực hành: thêm pino và middleware request id.
- Liên kết: SD 5-3.

### 6-4 Thiết kế code dễ thay đổi (C)
- Cốt lõi: SOLID thực dụng với ví dụ cụ thể; ưu tiên composition hơn kế thừa; các pattern hay gặp ở backend: Repository, Strategy, Adapter, Factory, middleware (Decorator), domain event (Observer); dấu hiệu code khó đổi; refactor an toàn khi có test; YAGNI và KISS.
- Bài toán: hàm tính phí giao hàng 300 dòng if/else cho 4 hãng vận chuyển (gọi là hãng A, B, C, D), sắp thêm hãng thứ 5. Refactor bằng Strategy và Adapter, giữ hành vi bằng test.
- Sơ đồ: trước và sau refactor.
- Thực hành: refactor ví dụ trên, test vẫn xanh.
- Liên kết: SD 4-3.

## Tầng 7. Đưa lên production

### 7-1 Sẵn sàng production: config, health check, graceful shutdown (C)
- Cốt lõi: 12-factor (config qua biến môi trường, tiến trình không trạng thái, log ra stdout); liveness và readiness; graceful shutdown khi nhận SIGTERM (ngừng nhận request mới, chờ request đang chạy, đóng pool); Nginx làm reverse proxy phía trước (TLS, timeout, giới hạn body, nén); timeout cho mọi lời gọi ra ngoài; Dockerfile cơ bản (chi tiết ở roadmap DevOps).
- Bài toán: mỗi lần deploy có khoảng 0,5% request lỗi 502. Phân tích nguyên nhân (không graceful shutdown, readiness sai) và sửa; tính số request lỗi mỗi lần deploy ở 300 RPS.
- Sơ đồ: dòng thời gian SIGTERM, readiness chuyển false, xả request, thoát.
- Thực hành: viết graceful shutdown cùng /healthz và /readyz, kiểm tra bằng load test trong lúc restart.
- Liên kết: DevOps 2-2, DevOps 4-2.

### 7-2 Observability từ trong code (C)
- Cốt lõi: RED metrics (rate, errors, duration) cho mỗi endpoint; histogram cho latency; OpenTelemetry SDK với auto-instrumentation và span tự thêm; trace context (header traceparent); log gắn trace id; đặt tên metric và cardinality (không đưa user_id vào label); dashboard tối thiểu cho một service.
- Bài toán: một endpoint thỉnh thoảng chậm 5 s. Dùng trace tìm ra lời gọi API của hãng vận chuyển; thêm timeout, retry giới hạn và metric riêng cho phụ thuộc này.
- Sơ đồ: app gửi dữ liệu qua OTel Collector tới Prometheus, Tempo hoặc Jaeger, Loki, rồi Grafana.
- Thực hành: thêm OpenTelemetry vào app Node, xem trace trong Jaeger chạy bằng Docker.
- Liên kết: SD 5-3, DevOps 6-1.

### 7-3 Realtime trong code: WebSocket và SSE (C)
- Cốt lõi: chọn SSE hay WebSocket; xác thực kết nối WebSocket; heartbeat; kết nối lại và gửi bù sự kiện bị lỡ (Last-Event-ID); chạy nhiều instance bằng Redis pub/sub hoặc broker; sticky session; giới hạn kết nối mỗi instance (file descriptor, RAM).
- Bài toán: màn hình bếp nhận đơn realtime cho 2.000 cửa hàng, mỗi cửa hàng 3 màn hình. Tính số kết nối, bộ nhớ ước tính, thiết kế pub/sub theo kênh từng cửa hàng.
- Sơ đồ: nhiều instance WebSocket nối qua Redis pub/sub.
- Thực hành: endpoint SSE có hỗ trợ Last-Event-ID.
- Liên kết: SD 3-6.

## Tầng 8. Dự án thực chiến
Các mục dự án dùng pill `case`, dài 1.800–2.800 từ, 2–3 sơ đồ. Thứ tự trình bày: yêu cầu, schema, danh sách API, đi sâu 2–3 điểm khó có code, kiểm thử, triển khai, mở rộng. Khối problem là phần mở rộng để người đọc tự làm.

### 8-1 Dự án: API bán hàng cho cửa hàng nhỏ (A)
- Yêu cầu: sản phẩm có biến thể, tồn kho theo chi nhánh, đơn tại quầy và online, báo cáo cuối ngày, vai trò chủ và thu ngân.
- Nội dung: cấu trúc module (link 1-4), schema (link 2-2), danh sách endpoint, transaction tạo đơn và trừ kho (link 2-4), phân quyền (link 4-3), báo cáo SQL (link 2-1), test (link 6-2).
- Sơ đồ: kiến trúc module; ERD; luồng tạo đơn.
- Problem: thêm tính năng trả hàng và hoàn kho.

### 8-2 Dự án: Thanh toán online và đối soát (A)
- Nội dung: máy trạng thái đơn hàng (chờ thanh toán, đã thanh toán, đang giao, hoàn tất, đã hủy, đã hoàn tiền); tích hợp cổng thanh toán nội địa theo mô hình chung (redirect người dùng, nhận IPN/webhook, truy vấn trạng thái), không bịa API cụ thể của nhà cung cấp nào; idempotency; job hủy đơn chưa thanh toán sau 15 phút và trả kho; đối soát cuối ngày với file của cổng; sổ cái chỉ thêm không sửa; tiền lưu số nguyên.
- Sơ đồ: máy trạng thái; luồng thanh toán theo thứ tự thời gian; đối soát.
- Problem: IPN báo đã thanh toán đến sau khi đơn đã bị hủy vì hết hạn.
- Liên kết: 3-4, 5-2, SD 2-5.

### 8-3 Dự án: Đặt lịch hẹn và nhắc lịch (C)
- Nội dung: chống đặt trùng bằng exclusion constraint (tstzrange và btree_gist); múi giờ; giờ làm việc và tìm slot trống bằng SQL; nhắc lịch trước 2 giờ bằng job hẹn giờ; gửi tin qua nhà cung cấp SMS hoặc tin nhắn OTT; hủy và đổi lịch. Khác SD 7-6 ở chỗ đi vào code và SQL.
- Sơ đồ: schema; luồng đặt lịch và nhắc lịch.
- Problem: thêm đặt cọc giữ chỗ.
- Liên kết: SD 7-6, 5-2.

### 8-4 Dự án: Biến app thành SaaS cho nhiều cửa hàng (C)
- Nội dung: tenant_id trong mọi bảng; Row-Level Security của PostgreSQL; đưa tenant vào context của request; subdomain theo tenant; gói cước và giới hạn sử dụng; thanh toán hằng tháng; tạo tenant mới; xuất và sao lưu dữ liệu theo tenant; noisy neighbor.
- Sơ đồ: luồng request mang tenant; các mức cô lập.
- Problem: một khách lớn đòi database riêng.
- Liên kết: SD 6-5.

### 8-5 Phỏng vấn backend và lộ trình nghề (C)
- Nội dung: các nhóm câu hỏi hay gặp (database, API, concurrency, bảo mật, system design cỡ nhỏ) và cách trả lời có cấu trúc; bài live coding thường gặp; portfolio dựng từ 8-1 đến 8-4; bậc junior, mid, senior và kỹ năng mỗi bậc; với người chuyển từ FE: lợi thế mang theo. Không ghi mức lương cụ thể.
- Bài toán: kế hoạch 8 tuần chuyển từ FE sang BE: tuần nào học mục nào, ra sản phẩm gì.
- Sơ đồ: thang bậc kỹ năng.
- Dùng pill `core` (không phải case), độ dài như mục lý thuyết.

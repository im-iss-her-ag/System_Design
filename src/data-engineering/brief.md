# Data Engineering Roadmap: đề cương

Người đọc: developer hoặc data analyst Việt Nam 1–4 năm kinh nghiệm, đã viết SQL hằng ngày, biết Python cơ bản, muốn trở thành data engineer. Mục tiêu: đủ để xây và vận hành nền tảng dữ liệu của một công ty sản phẩm cỡ vừa: lấy dữ liệu từ hệ thống nguồn, mô hình hóa, biến đổi, điều phối, bảo đảm chất lượng, phục vụ báo cáo và AI, với chi phí hợp lý.
Ngôn ngữ code: SQL (PostgreSQL cho hệ nguồn, DuckDB và cú pháp warehouse phổ biến cho phân tích), Python 3.12, PySpark. Công cụ mã nguồn mở chạy được bằng Docker trên laptop: PostgreSQL, DuckDB, MinIO (S3 tương thích), dbt-core, Apache Airflow hoặc Dagster, Apache Spark, Apache Kafka (hoặc Redpanda), Debezium, Apache Iceberg, Trino, Metabase hoặc Apache Superset. Khi nói tới dịch vụ cloud (BigQuery, Snowflake, Redshift, Databricks) thì nói ở mức khái niệm và tương đương.
Bối cảnh ví dụ xuyên suốt: một sàn thương mại điện tử cỡ vừa ở Việt Nam, khoảng 2 triệu đơn mỗi tháng, 40.000 người bán, app và web sinh khoảng 50 triệu sự kiện clickstream mỗi ngày. Hệ nguồn: PostgreSQL đơn hàng và thanh toán, MongoDB danh mục sản phẩm, API của các đối tác giao vận và cổng thanh toán, dữ liệu quảng cáo từ các nền tảng marketing, file Excel từ phòng kế toán.
Roadmap này dựa trên System Design (replication, partitioning, queue, batch và stream ở mức kiến trúc: SD 4-6) và Backend (SQL, schema). Khi cần thì link sang thay vì viết lại.

## Quy tắc riêng (bắt buộc, ưu tiên hơn CONVENTIONS nếu khác)
- Mỗi con số về dung lượng và thời gian phải tính ra được từ giả định ghi trong bài (số dòng, byte mỗi dòng, tỉ lệ nén). Tỉ lệ nén và tốc độ ghi "khoảng" và khuyến khích người học tự đo.
- Không ghi giá dịch vụ cloud. Chi phí nói bằng đơn vị tương đối (TB quét, giờ máy, số node) và công thức.
- Lệnh và cấu hình công cụ phải đúng cú pháp của bản ổn định gần đây; không chắc tham số nào thì chỉ tới tài liệu chính thức. Không bịa tên tham số cấu hình của Spark, Kafka, Airflow.
- Lab chạy trên laptop 16 GB RAM bằng Docker Compose, dữ liệu sinh bằng script (Python Faker với locale `vi_VN` hoặc `generate_series`). Ghi rõ quy mô dữ liệu lab (ví dụ 1–5 triệu dòng) để chạy được trong vài phút.
- Thống nhất mô hình dữ liệu mẫu: bảng nguồn `orders`, `order_items`, `payments`, `shipments`, `users`, `sellers`, `products`; sự kiện `page_view`, `add_to_cart`, `checkout`. Kho dữ liệu: `fct_orders`, `fct_order_items`, `dim_customer`, `dim_seller`, `dim_product`, `dim_date`.
- Icon khối lab: `i-terminal`. Icon gợi ý cho sơ đồ: `i-table` (bảng), `i-warehouse` (warehouse, lakehouse), `i-db` (database nguồn), `i-storage` (object storage), `i-log` (event stream), `i-pipeline` (pipeline), `i-worker` (job, Spark executor), `i-chart` (BI).

Ký hiệu: Cốt lõi = phải có; Bài toán = gợi ý cho khối problem (có số); Sơ đồ = gợi ý 1–2 sơ đồ; Thực hành = gợi ý khối lab; Liên kết = mục nên link; Thời lượng = giá trị ghi vào pill. Viết tắt roadmap khác: SD = system-design, BE = backend, DO = devops, SEC = security, AI = ai-engineering, TL = tech-lead. Href dạng `../system-design/index.html#t-4-6`.

## Tầng 1. Nền tảng ngành

### 1-1 Data engineer làm gì: vòng đời dữ liệu (B)
- Thời lượng: 60 phút.
- Cốt lõi: vòng đời dữ liệu: sinh ra, thu thập, lưu trữ, biến đổi, phục vụ; các mối lo xuyên suốt: bảo mật, quản trị, chất lượng, điều phối, chi phí; vai trò data engineer, analytics engineer, data analyst, data scientist, ML engineer và ranh giới; người dùng dữ liệu trong công ty (ban giám đốc, marketing, tài chính, sản phẩm, AI); khác biệt giữa làm backend và làm data (dữ liệu sai lặng lẽ, tác động chậm); bản đồ roadmap.
- Bài toán: CEO muốn "dashboard doanh thu theo giờ, đúng với kế toán". Liệt kê nguồn dữ liệu cần, chỗ con số dễ lệch (đơn hủy, hoàn tiền, múi giờ, phí vận chuyển), và các câu hỏi phải hỏi lại trước khi làm.
- Sơ đồ: vòng đời dữ liệu với các mối lo xuyên suốt; các vai trò dọc theo vòng đời.
- Thực hành: dựng Docker Compose có PostgreSQL, sinh dữ liệu 100.000 đơn hàng bằng script Python Faker `vi_VN`; đây là hệ nguồn dùng cho cả roadmap.
- Liên kết: SD 4-6, AI 1-1.

### 1-2 SQL phân tích nâng cao (B)
- Thời lượng: 120 phút.
- Cốt lõi: window function (ROW_NUMBER, RANK, LAG, LEAD, SUM OVER với khung ROWS và RANGE); CTE và CTE đệ quy; GROUPING SETS, ROLLUP, CUBE; QUALIFY ở các engine có hỗ trợ; khử trùng lặp lấy bản ghi mới nhất; phân tích phễu (funnel), giữ chân theo cohort, sessionization (gom sự kiện thành phiên theo khoảng nghỉ 30 phút); xử lý NULL và chia cho 0; đọc plan cơ bản.
- Bài toán: từ bảng sự kiện 50 triệu dòng/ngày, tính phễu xem sản phẩm, thêm giỏ, thanh toán theo ngày và nền tảng; tính tỉ lệ giữ chân tháng 1, tháng 2 của cohort khách mua lần đầu. Viết từng câu SQL và giải thích.
- Sơ đồ: minh họa sessionization trên trục thời gian; bảng cohort hình tam giác.
- Thực hành: dùng DuckDB đọc file Parquet sự kiện sinh sẵn 5 triệu dòng, viết truy vấn phễu, cohort, session; đo thời gian chạy.
- Liên kết: BE 2-1, 2-2.

### 1-3 Python cho data engineer (B)
- Thời lượng: 90 phút.
- Cốt lõi: pandas và Polars: khi nào dùng cái nào, lazy evaluation của Polars; đọc file lớn theo từng phần; generator và iterator; kiểu dữ liệu và bộ nhớ (category, kiểu số đúng); gọi API có phân trang, retry; viết hàm thuần dễ test; pytest cho hàm biến đổi; đóng gói dự án bằng `uv`, cấu hình qua biến môi trường; logging có cấu trúc; viết code idempotent: chạy lại không làm trùng dữ liệu.
- Bài toán: file CSV xuất từ kế toán 3 GB, máy có 8 GB RAM, pandas đọc bị tràn bộ nhớ. Tính bộ nhớ ước lượng, so ba cách: đọc theo chunk, Polars lazy, DuckDB đọc thẳng CSV; chọn cách và giải thích.
- Sơ đồ: xử lý toàn bộ trong RAM so với xử lý theo luồng chunk.
- Thực hành: viết script làm sạch file giao dịch (chuẩn hóa số điện thoại, ngày giờ về UTC, tiền về số nguyên đồng) bằng Polars, có test pytest cho 5 trường hợp bẩn.
- Liên kết: BE 6-1, AI 1-2.

### 1-4 Linux, Docker và Git cho data engineer (B)
- Thời lượng: 60 phút.
- Cốt lõi: những gì data engineer dùng hằng ngày: dòng lệnh xử lý file (head, wc, awk, jq, split), cron, quyền file; Docker và Compose để dựng stack dữ liệu local; mount volume cho dữ liệu; Git cho code SQL và pipeline, review SQL qua pull request; không commit dữ liệu và secret; Makefile hoặc `just` để gom lệnh. Mục này ngắn, link sang DevOps cho chi tiết.
- Bài toán: một job cron lúc 2 giờ sáng thỉnh thoảng chạy trùng hai lần do lần trước chưa xong. Chỉ ra hậu quả với dữ liệu, đề xuất khóa (flock) và thiết kế idempotent.
- Sơ đồ: stack Compose local của roadmap (PostgreSQL, MinIO, DuckDB, Airflow).
- Thực hành: viết `docker-compose.yml` có PostgreSQL và MinIO, Makefile với các lệnh `up`, `seed`, `down`; tạo bucket bằng `mc`.
- Liên kết: DO 1-2, DO 1-3, DO 2-3, DO 1-5.

### 1-5 Định dạng file và lưu trữ cột (B)
- Thời lượng: 90 phút.
- Cốt lõi: CSV và JSON: tiện nhưng không có kiểu, khó tách, tốn chỗ; Avro: theo hàng, có schema, hợp cho truyền tin; Parquet và ORC: lưu theo cột; vì sao lưu cột nhanh cho phân tích (đọc ít cột, nén tốt vì cùng kiểu); cấu trúc Parquet: row group, column chunk, page, thống kê min/max cho predicate pushdown; mã hóa dictionary, run-length; nén Snappy, Zstd, Gzip đánh đổi tốc độ và tỉ lệ; kích thước file hợp lý và vấn đề file nhỏ.
- Bài toán: bảng sự kiện 50 triệu dòng/ngày, mỗi dòng khoảng 400 byte ở JSON. Tính dung lượng mỗi ngày và mỗi năm ở JSON, ước lượng ở Parquet với tỉ lệ nén giả định; tính lượng dữ liệu phải đọc khi truy vấn chỉ 3 trong 25 cột.
- Sơ đồ: cùng một bảng lưu theo hàng và theo cột; cấu trúc file Parquet.
- Thực hành: ghi cùng 2 triệu dòng ra CSV, JSON, Parquet với Snappy và Zstd bằng Polars hoặc PyArrow; so dung lượng và thời gian truy vấn bằng DuckDB; xem metadata Parquet bằng `parquet_metadata`.
- Liên kết: 5-1, 4-2.

### 1-6 Hệ phân tán cho người làm dữ liệu (B)
- Thời lượng: 90 phút.
- Cốt lõi: vì sao cần nhiều máy (dữ liệu, tính toán); chia dữ liệu theo partition và hash; shuffle là chuyển dữ liệu qua mạng và vì sao đắt; data locality; tính toán song song kiểu MapReduce ở mức ý tưởng; lỗi một phần: máy chết giữa chừng, retry task; at-most-once, at-least-once, exactly-once và vì sao idempotency là chìa khóa thực tế; đồng hồ và thứ tự sự kiện; skew dữ liệu. Liên kết sang System Design cho phần sâu.
- Bài toán: đếm đơn theo người bán trên 200 triệu dòng chia 100 partition; một người bán lớn chiếm 8% đơn. Tính dữ liệu mỗi partition sau shuffle theo seller_id, chỉ ra skew và cách giải (salting, gộp hai bước).
- Sơ đồ: map, shuffle, reduce; partition bị skew.
- Thực hành: mô phỏng shuffle bằng Python multiprocessing trên 4 tiến trình, đo thời gian khi dữ liệu đều và khi lệch.
- Liên kết: SD 2-1, SD 2-4, SD 3-3, 4-4.

## Tầng 2. Mô hình hóa dữ liệu

### 2-1 OLTP, OLAP và kiến trúc kho dữ liệu (B)
- Thời lượng: 90 phút.
- Cốt lõi: OLTP và OLAP khác nhau ở mẫu truy vấn, khối lượng, độ trễ; vì sao không chạy báo cáo nặng trên database production; data warehouse (lưu cột, MPP, tách lưu trữ và tính toán), data lake (file trên object storage), lakehouse (table format trên lake); data mart; ETL và ELT và vì sao ELT phổ biến; kiến trúc tham chiếu: nguồn, ingestion, lưu trữ thô, biến đổi, phục vụ; các lựa chọn: warehouse cloud, lakehouse mã nguồn mở, PostgreSQL hoặc DuckDB cho quy mô nhỏ.
- Bài toán: sàn có 6 nguồn dữ liệu, 30 người dùng phân tích, dữ liệu tăng khoảng 2 TB/năm sau nén. So ba kiến trúc (PostgreSQL replica làm báo cáo, warehouse cloud, lakehouse tự vận hành) theo chi phí vận hành, kỹ năng cần, độ linh hoạt; chọn cho năm đầu.
- Sơ đồ: kiến trúc tham chiếu từ nguồn tới BI; warehouse, lake, lakehouse cạnh nhau.
- Thực hành: chạy cùng một truy vấn tổng hợp doanh thu theo tháng trên PostgreSQL (lưu hàng) và DuckDB (lưu cột) với 5 triệu dòng; so thời gian.
- Liên kết: SD 4-6, SD 1-5, 5-2.

### 2-2 Mô hình chiều: fact, dimension và grain (B)
- Thời lượng: 120 phút.
- Cốt lõi: phương pháp Kimball: chọn quy trình nghiệp vụ, khai báo grain, chọn dimension, chọn fact; fact bảng giao dịch, snapshot định kỳ, snapshot tích lũy; measure cộng được, nửa cộng được, không cộng được; dimension và thuộc tính mô tả; surrogate key và natural key; star schema và snowflake; dim_date; conformed dimension dùng chung giữa nhiều fact; degenerate dimension; fact không có measure; lỗi hay gặp: trộn grain, đếm trùng khi join.
- Bài toán: thiết kế mô hình cho đơn hàng: grain là dòng hàng hay đơn; phí vận chuyển và voucher cấp đơn phân bổ xuống dòng hàng thế nào; tính số dòng fact mỗi năm với 2 triệu đơn/tháng, trung bình 2,3 dòng mỗi đơn.
- Sơ đồ: star schema `fct_order_items` với các dim; ví dụ đếm trùng khi join hai fact khác grain.
- Thực hành: viết DDL star schema trong DuckDB, nạp từ dữ liệu nguồn bằng SQL, viết 3 truy vấn báo cáo; cố ý join sai grain để thấy doanh thu bị nhân đôi.
- Liên kết: BE 2-2, 2-3.

### 2-3 Slowly Changing Dimension và dữ liệu lịch sử (B)
- Thời lượng: 90 phút.
- Cốt lõi: thuộc tính thay đổi theo thời gian (người bán đổi hạng, sản phẩm đổi danh mục); SCD loại 1 (ghi đè), loại 2 (thêm dòng với valid_from, valid_to, is_current), loại 3 và các loại khác ở mức biết; join fact với dim loại 2 theo thời điểm; snapshot hằng ngày; dbt snapshot; báo cáo "như hiện tại" và "như lúc đó"; chi phí lưu trữ của lịch sử.
- Bài toán: người bán đổi từ "thường" lên "mall" giữa tháng. Báo cáo doanh thu theo hạng người bán tháng đó khác nhau thế nào giữa SCD1 và SCD2; tính số dòng dim_seller sau 2 năm nếu mỗi tháng 3% người bán đổi thuộc tính.
- Sơ đồ: timeline các phiên bản của một người bán; join fact với dim theo khoảng thời gian.
- Thực hành: cài SCD2 bằng SQL MERGE (hoặc INSERT và UPDATE) trên DuckDB hoặc PostgreSQL cho `dim_seller`, chạy 3 lần với dữ liệu đổi, truy vấn "như lúc đó".
- Liên kết: 2-2, 4-1.

### 2-4 Data Vault, One Big Table và kiến trúc medallion (B)
- Thời lượng: 75 phút.
- Cốt lõi: các phương pháp khác và khi nào chọn: Data Vault (hub, link, satellite; hợp khi nhiều nguồn, cần lưu vết, đổi nhiều); One Big Table (bảng rộng phi chuẩn hóa cho engine cột, dễ dùng, khó bảo trì); kiến trúc medallion (bronze thô, silver sạch, gold phục vụ) là cách tổ chức tầng chứ không phải phương pháp mô hình hóa; tầng staging, intermediate, mart trong dbt; quy ước đặt tên và tài liệu.
- Bài toán: sàn sáp nhập thêm một công ty logistics có hệ thống riêng. So mô hình chiều và Data Vault cho việc tích hợp; chọn tổ chức tầng bronze, silver, gold cho cả hai nguồn.
- Sơ đồ: ba tầng medallion với ví dụ bảng; hub, link, satellite.
- Thực hành: tổ chức lại dự án DuckDB thành ba schema bronze, silver, gold; tạo một bảng gold rộng cho dashboard từ star schema ở 2-2.
- Liên kết: 2-2, 4-1, 5-2.

## Tầng 3. Thu thập và tích hợp dữ liệu

### 3-1 Ingestion theo lô từ database (B)
- Thời lượng: 90 phút.
- Cốt lõi: full load và incremental load; cột watermark (updated_at) và các bẫy (cập nhật không đổi updated_at, xóa cứng, đồng hồ lệch, giao dịch commit muộn); đọc từ read replica; phân trang theo khóa thay vì OFFSET; giới hạn tải lên database nguồn; ghi vào tầng thô theo partition ngày nạp; idempotency: ghi đè partition thay vì append; kiểm tra số dòng nguồn và đích; công cụ: script tự viết, Airbyte, dlt.
- Bài toán: bảng `orders` 50 triệu dòng, mỗi ngày thêm 70.000 và sửa 200.000. So full load hằng đêm và incremental theo updated_at về thời gian và tải lên nguồn; thiết kế cách bắt bản ghi bị xóa.
- Sơ đồ: luồng incremental với watermark; giao dịch commit muộn bị bỏ sót.
- Thực hành: viết job Python đọc incremental từ PostgreSQL theo `updated_at` với khoảng chồng lấn 10 phút, ghi Parquet theo partition ngày vào MinIO, chạy hai lần để chứng minh không trùng.
- Liên kết: BE 2-3, SD 1-6.

### 3-2 Change Data Capture (B)
- Thời lượng: 100 phút.
- Cốt lõi: CDC dựa trên log (WAL của PostgreSQL, binlog của MySQL) so với dựa trên truy vấn; bắt được xóa và mọi thay đổi; Debezium và Kafka Connect; logical replication slot và rủi ro slot làm đầy ổ đĩa nguồn; snapshot ban đầu; thứ tự và khóa của sự kiện; thay đổi schema; outbox pattern khi cần sự kiện nghiệp vụ thay vì thay đổi bảng; áp CDC vào kho: merge theo khóa, giữ lịch sử.
- Bài toán: bảng `payments` cần đồng bộ về kho trong vòng 1 phút. Tính lượng sự kiện mỗi giây lúc cao điểm (cho số liệu), dung lượng WAL bị giữ nếu consumer dừng 6 giờ, và ngưỡng cảnh báo.
- Sơ đồ: PostgreSQL WAL qua Debezium vào Kafka rồi vào kho; so sánh query-based và log-based.
- Thực hành: Docker Compose với PostgreSQL (wal_level=logical), Kafka hoặc Redpanda, Debezium; tạo connector, sửa và xóa một đơn, đọc sự kiện bằng console consumer.
- Liên kết: SD 2-5, SD 3-3, 6-1.

### 3-3 Lấy dữ liệu từ API và SaaS (B)
- Thời lượng: 75 phút.
- Cốt lõi: kiểu API nguồn (REST có phân trang cursor hoặc offset, file export, webhook); rate limit và backoff; nạp tăng dần theo thời gian cập nhật; schema thay đổi không báo trước (schema drift) và cách phát hiện; lưu phản hồi thô trước khi biến đổi; secret và token hết hạn; công cụ: Airbyte, dlt, Singer ở mức biết; khi nào tự viết; dữ liệu Excel từ phòng ban và cách kiểm soát.
- Bài toán: lấy trạng thái vận đơn từ API đối tác giao vận: 60.000 vận đơn/ngày, API giới hạn 10 request/s, mỗi request lấy 100 vận đơn. Tính thời gian đồng bộ, thiết kế chỉ lấy vận đơn chưa hoàn tất, xử lý khi API trả thiếu trang.
- Sơ đồ: luồng lấy dữ liệu có phân trang, retry và lưu thô.
- Thực hành: viết pipeline `dlt` (hoặc script Python) lấy dữ liệu từ một API công khai có phân trang, nạp vào DuckDB, chạy lại để thấy incremental.
- Liên kết: BE 3-4, 7-2.

### 3-4 Tracking sự kiện và clickstream (B)
- Thời lượng: 75 phút.
- Cốt lõi: tracking plan: danh sách sự kiện, thuộc tính, người sở hữu; đặt tên sự kiện nhất quán; thuộc tính chung (user_id, anonymous_id, session_id, thời gian thiết bị và thời gian server, nền tảng, phiên bản app); collector và hàng đợi; sự kiện trễ và thiết bị lệch giờ; trùng sự kiện và event_id; ghép người dùng ẩn danh với đăng nhập; quyền riêng tư và đồng ý của người dùng; công cụ (Snowplow, RudderStack và tương tự) ở mức biết.
- Bài toán: 50 triệu sự kiện/ngày, đỉnh gấp 4 lần trung bình lúc 21 giờ; app gửi theo lô mỗi 30 s và có thể gửi lại khi mất mạng. Tính throughput đỉnh mỗi giây, thiết kế khử trùng, tính tỉ lệ sự kiện đến trễ hơn 1 giờ chấp nhận được.
- Sơ đồ: đường đi sự kiện từ app qua collector, queue, tới lake; timeline thời gian thiết bị và thời gian server.
- Thực hành: viết tracking plan cho 6 sự kiện dạng YAML và JSON Schema, viết collector FastAPI nhỏ validate sự kiện, ghi vào file JSONL theo giờ; gửi lặp sự kiện và khử trùng theo event_id.
- Liên kết: SD 3-3, 6-2, 7-4.

## Tầng 4. Biến đổi và xử lý theo lô

### 4-1 ELT với dbt (B)
- Thời lượng: 120 phút.
- Cốt lõi: dbt là gì: SQL có `ref`, phụ thuộc, test, tài liệu; cấu trúc dự án (sources, staging, intermediate, marts); materialization: view, table, incremental, ephemeral; model incremental với `is_incremental()` và `unique_key`; test có sẵn (unique, not_null, accepted_values, relationships) và test tự viết; macro và Jinja vừa đủ; seeds; snapshots; tài liệu và lineage tự sinh; chạy theo selector; quy ước đặt tên.
- Bài toán: model `fct_orders` rebuild toàn bộ mất 40 phút trên 500 triệu dòng. Chuyển sang incremental: chọn khóa, xử lý đơn được cập nhật muộn tới 7 ngày (lookback), tính lượng dữ liệu xử lý mỗi ngày trước và sau.
- Sơ đồ: DAG model dbt từ source tới mart; model incremental với cửa sổ lookback.
- Thực hành: tạo dự án dbt với adapter DuckDB (`dbt-duckdb`), viết staging, `dim_customer`, `fct_orders` incremental, thêm test và chạy `dbt build`, mở `dbt docs`.
- Liên kết: 2-2, 2-3, 7-2.

### 4-2 Tối ưu truy vấn trên warehouse (B)
- Thời lượng: 90 phút.
- Cốt lõi: engine cột và MPP chia việc thế nào; partition (theo ngày) và clustering hoặc sort key; partition pruning và predicate pushdown; tránh SELECT *; join lớn: broadcast và shuffle join; thứ tự join và thống kê; materialized view và bảng tổng hợp trước; approximate (HyperLogLog cho đếm phân biệt); chi phí theo dữ liệu quét hoặc theo thời gian tính toán; đọc query profile; những anti-pattern tốn tiền.
- Bài toán: dashboard chạy truy vấn quét 3 năm dữ liệu sự kiện (khoảng 20 TB) mỗi lần mở, 200 lần mỗi ngày. Tính dữ liệu quét mỗi tháng; đề xuất partition, bảng tổng hợp theo ngày và giới hạn thời gian mặc định; tính lại sau tối ưu.
- Sơ đồ: pruning theo partition ngày; broadcast join so với shuffle join.
- Thực hành: trong DuckDB, so thời gian và lượng dữ liệu đọc khi truy vấn Parquet có và không có partition theo ngày (hive partitioning), có và không có lọc; dùng `EXPLAIN ANALYZE`.
- Liên kết: 1-5, BE 2-3, 7-5.

### 4-3 Apache Spark: kiến trúc và mô hình tính toán (B)
- Thời lượng: 120 phút.
- Cốt lõi: khi nào cần Spark và khi nào không; driver, executor, cluster manager; DataFrame API và Spark SQL; lazy evaluation, transformation và action; DAG, stage, task; narrow và wide transformation, shuffle tạo ranh giới stage; partition và số task; đọc Spark UI; ghi Parquet có partition; chế độ local để học.
- Bài toán: xử lý 2 TB log mỗi ngày trên cluster 10 executor, mỗi executor 4 core. Tính số task với kích thước partition 128 MB, số "đợt" task, ước lượng thời gian nếu mỗi task mất 40 s; tác động khi tăng lên 20 executor.
- Sơ đồ: driver và executor; một job chia thành stage tại chỗ shuffle.
- Thực hành: chạy PySpark local (Docker image chính thức hoặc `pip install pyspark`), đọc dữ liệu sự kiện Parquet, tính phễu theo ngày, mở Spark UI và chỉ ra stage có shuffle.
- Liên kết: 1-6, 4-5.

### 4-4 Tối ưu Spark (B)
- Thời lượng: 100 phút.
- Cốt lõi: các nguồn chậm chính: shuffle, skew, spill ra đĩa, file nhỏ, UDF Python; broadcast join cho bảng nhỏ; Adaptive Query Execution (gộp partition, xử lý skew join) ở mức khái niệm; salting cho khóa lệch; số partition shuffle; cache và persist khi dùng lại; tránh `collect` về driver; UDF Python so với hàm có sẵn; ghi ra đúng số file; bộ nhớ executor ở mức khái niệm, đọc lỗi OOM.
- Bài toán: join `fct_order_items` (3 tỉ dòng) với `dim_seller`; một người bán chiếm 10% dòng làm một task chạy 50 phút trong khi các task khác 2 phút. Phân tích qua số liệu Spark UI cho sẵn, đề xuất broadcast hoặc salting, ước lượng thời gian sau sửa.
- Sơ đồ: task lệch trên timeline; salting chia khóa nóng.
- Thực hành: tạo dữ liệu lệch có chủ đích trong PySpark local, đo thời gian join thường, broadcast join và salting; ghi kết quả vào bảng.
- Liên kết: 1-6, 4-3.

### 4-5 DuckDB và xử lý trên một máy (B)
- Thời lượng: 60 phút.
- Cốt lõi: máy đơn ngày nay đủ mạnh cho rất nhiều bài toán; DuckDB: engine cột nhúng, đọc thẳng Parquet và CSV trên local hoặc S3, chạy SQL đầy đủ; Polars; khi nào một máy là đủ (dữ liệu làm việc vài trăm GB) và khi nào phải phân tán; chi phí và độ phức tạp vận hành của cluster; DuckDB trong pipeline (dbt-duckdb, notebook, kiểm thử).
- Bài toán: nhóm phân tích cần chạy báo cáo trên 300 GB Parquet. So một máy 64 GB RAM với DuckDB và cluster Spark 5 node về thời gian dựng, chi phí tương đối, độ phức tạp; chọn và nêu ngưỡng thì đổi.
- Sơ đồ: phổ quy mô dữ liệu và công cụ phù hợp.
- Thực hành: dùng DuckDB đọc Parquet trực tiếp trên MinIO qua extension `httpfs`, chạy truy vấn phễu như ở 4-3 và so thời gian với PySpark local.
- Liên kết: 4-3, 1-5.

## Tầng 5. Lakehouse

### 5-1 Object storage và data lake (C)
- Thời lượng: 75 phút.
- Cốt lõi: object storage (S3 và tương thích): bucket, key, không có thư mục thật, ghi nguyên object; độ bền và chi phí; bố cục data lake: vùng raw, staging, curated; partition kiểu Hive (`dt=2026-12-01/`); vấn đề file nhỏ; lớp lưu trữ nóng lạnh và lifecycle; vì sao lake thuần dễ thành "đầm lầy dữ liệu": không có giao dịch, ghi dở dang, không biết schema hiện tại, liệt kê file chậm.
- Bài toán: pipeline ghi mỗi 5 phút một file 2 MB cho mỗi trong 20 loại sự kiện. Tính số file mỗi ngày và mỗi năm, tác động lên thời gian truy vấn; đề xuất compaction và kích thước file mục tiêu.
- Sơ đồ: cây bố cục lake theo vùng và partition; nhiều file nhỏ so với ít file vừa.
- Thực hành: ghi dữ liệu sự kiện vào MinIO theo partition ngày và giờ bằng Polars hoặc PyArrow; viết job compaction gộp file nhỏ thành file khoảng 128 MB; đo thời gian truy vấn trước và sau bằng DuckDB.
- Liên kết: SD 3-4, 1-5.

### 5-2 Table format: Iceberg, Delta và Hudi (C)
- Thời lượng: 120 phút.
- Cốt lõi: table format thêm lớp metadata lên file Parquet để có bảng thật trên lake; Apache Iceberg: metadata file, manifest list, manifest, data file; snapshot và giao dịch ACID bằng thay con trỏ nguyên tử qua catalog; time travel; schema evolution an toàn; partition ẩn (hidden partitioning) và đổi partition; ghi đồng thời và optimistic concurrency; copy-on-write và merge-on-read; delete file; so Delta Lake và Hudi ở mức chọn lựa; vì sao Iceberg được nhiều engine hỗ trợ.
- Bài toán: bảng `orders` trên lake cần cập nhật trạng thái 200.000 đơn mỗi ngày. So copy-on-write và merge-on-read về lượng dữ liệu ghi lại (file 256 MB, mỗi file chứa khoảng 1 triệu dòng, cập nhật rải đều) và chi phí đọc; chọn chiến lược.
- Sơ đồ: cây metadata Iceberg từ catalog tới data file; hai snapshot chia sẻ file.
- Thực hành: chạy Spark với Iceberg và catalog REST hoặc JDBC trên MinIO (Docker Compose theo hướng dẫn quickstart chính thức của Iceberg), tạo bảng, ghi, MERGE, xem bảng metadata `snapshots`, truy vấn time travel, thêm cột.
- Liên kết: 5-1, 5-3, SD 1-4.

### 5-3 Catalog, query engine và bảo trì lakehouse (C)
- Thời lượng: 90 phút.
- Cốt lõi: catalog giữ con trỏ tới metadata hiện tại (Hive Metastore, REST catalog, các catalog mã nguồn mở và của cloud); một bảng, nhiều engine: Spark ghi, Trino và DuckDB đọc; Trino: coordinator, worker, connector; bảo trì: compaction, expire snapshots, xóa file mồ côi, rewrite manifest; quyền truy cập ở tầng catalog; khi nào lakehouse tự vận hành đáng công và khi nào dùng dịch vụ quản lý.
- Bài toán: sau 6 tháng, bảng sự kiện có 180.000 snapshot và 4 triệu file nhỏ, truy vấn chậm dần. Lập lịch bảo trì (tần suất compaction, giữ snapshot 7 ngày), ước lượng dung lượng giải phóng.
- Sơ đồ: catalog ở giữa, engine ghi và engine đọc xung quanh; vòng đời snapshot và dọn dẹp.
- Thực hành: thêm Trino vào stack 5-2, cấu hình connector Iceberg, truy vấn bảng do Spark ghi; chạy procedure `rewrite_data_files` và `expire_snapshots` trong Spark, so số file trước và sau.
- Liên kết: 5-2, 7-4.

## Tầng 6. Xử lý dòng (streaming)

### 6-1 Kafka cho data engineer (C)
- Thời lượng: 100 phút.
- Cốt lõi: log phân tán: topic, partition, offset, retention; producer: khóa và phân partition, acks, idempotent producer; consumer group, rebalance, commit offset; thứ tự chỉ trong một partition; chọn số partition; compacted topic; Schema Registry với Avro hoặc Protobuf và tương thích schema; Kafka Connect source và sink; giám sát consumer lag. Liên kết System Design cho phần so sánh queue.
- Bài toán: 50 triệu sự kiện/ngày, đỉnh gấp 4 lần, mỗi sự kiện 1 KB, giữ 7 ngày, replication factor 3. Tính throughput đỉnh MB/s, dung lượng đĩa toàn cluster, số partition cần nếu mỗi consumer xử lý 5.000 sự kiện/s.
- Sơ đồ: topic nhiều partition với consumer group; offset và lag.
- Thực hành: chạy Kafka hoặc Redpanda bằng Docker, tạo topic 6 partition, viết producer Python (`confluent-kafka`) gửi sự kiện có khóa user_id, chạy 2 consumer cùng group, xem phân chia partition và lag.
- Liên kết: SD 3-3, 3-2, 3-4.

### 6-2 Xử lý dòng: thời gian, cửa sổ và trạng thái (C)
- Thời lượng: 120 phút.
- Cốt lõi: event time và processing time; sự kiện đến trễ và không theo thứ tự; cửa sổ tumbling, sliding, session; watermark và độ trễ cho phép; trạng thái (state) và checkpoint; join hai luồng và join luồng với bảng; engine: Apache Flink, Spark Structured Streaming, và các lựa chọn nhẹ hơn; khi nào micro-batch đủ dùng; bài toán "doanh thu theo phút" thật ra khó ở đâu.
- Bài toán: tính số đơn mỗi 5 phút theo tỉnh để phát hiện bất thường; 2% sự kiện đến trễ hơn 2 phút, 0,1% trễ hơn 30 phút. Chọn watermark, chính sách với dữ liệu trễ, tính kích thước state (34 tỉnh, thành; số cửa sổ giữ lại).
- Sơ đồ: trục event time và processing time với watermark; ba loại cửa sổ.
- Thực hành: viết job Spark Structured Streaming (hoặc PyFlink) đọc topic Kafka từ 6-1, đếm sự kiện theo cửa sổ 1 phút với watermark 2 phút, ghi console; gửi một sự kiện trễ có chủ đích và quan sát.
- Liên kết: SD 2-4, 6-1.

### 6-3 Exactly-once, dữ liệu trễ và streaming vào lakehouse (C)
- Thời lượng: 90 phút.
- Cốt lõi: exactly-once đầu cuối thật ra là gì: nguồn phát lại được, xử lý có checkpoint, đích idempotent hoặc có giao dịch; Kafka transactions ở mức khái niệm; sink idempotent bằng upsert theo khóa; streaming vào Iceberg và vấn đề file nhỏ; kiến trúc Lambda và Kappa; khi nào cần streaming thật và khi nào batch mỗi 15 phút là đủ; chi phí vận hành của streaming.
- Bài toán: dashboard đơn hàng yêu cầu độ trễ dưới 1 phút; khi job restart, số liệu bị đếm trùng 0,3%. Phân tích nguyên nhân, thiết kế lại với checkpoint và upsert theo order_id; so với phương án micro-batch 5 phút.
- Sơ đồ: chuỗi nguồn, xử lý, đích với các điểm có thể trùng; Lambda và Kappa.
- Thực hành: ghi kết quả streaming từ 6-2 vào bảng PostgreSQL bằng upsert theo khóa cửa sổ, kill job giữa chừng rồi chạy lại để chứng minh không trùng.
- Liên kết: SD 2-4, SD 2-5, 5-2.

## Tầng 7. Điều phối, chất lượng và vận hành

### 7-1 Điều phối pipeline: Airflow và Dagster (C)
- Thời lượng: 120 phút.
- Cốt lõi: vì sao cron không đủ (phụ thuộc, retry, backfill, giám sát); Airflow: DAG, task, operator, sensor, schedule, logical date (data interval), backfill, catchup, pool, XCom chỉ cho dữ liệu nhỏ; Dagster: software-defined asset, partition, lineage; nguyên tắc: task idempotent, xử lý theo partition thời gian, không để logic nặng trong file DAG; gọi dbt từ orchestrator; alert khi lỗi; SLA.
- Bài toán: pipeline hằng ngày gồm ingest 6 nguồn, dbt build, cập nhật dashboard. Một nguồn API lỗi 3 ngày. Thiết kế DAG để các nhánh khác vẫn chạy, cách backfill 3 ngày khi nguồn sống lại, và tính thời gian chạy tổng với thời lượng từng task cho sẵn.
- Sơ đồ: DAG với các nhánh song song; logical date và thời điểm chạy thật.
- Thực hành: chạy Airflow bằng Docker Compose chính thức (hoặc Dagster), viết DAG gọi job ingest từ 3-1 và `dbt build` từ 4-1, chạy backfill cho 3 ngày trước.
- Liên kết: 3-1, 4-1, BE 5-2.

### 7-2 Chất lượng dữ liệu và data contract (C)
- Thời lượng: 90 phút.
- Cốt lõi: các chiều chất lượng: đầy đủ, đúng, nhất quán, kịp thời, duy nhất, hợp lệ; test ở đâu: tại nguồn, khi nạp, sau biến đổi; dbt test, Great Expectations hoặc Soda ở mức dùng được; test theo ngưỡng (số dòng không giảm quá 30%) và phát hiện bất thường; data contract: thỏa thuận schema và ý nghĩa giữa đội sản phẩm và đội dữ liệu, kiểm tra trong CI của đội nguồn; xử lý khi test lỗi: dừng, cảnh báo, cách ly; đối soát với hệ thống tài chính.
- Bài toán: đội backend đổi trạng thái đơn từ `cancelled` thành `canceled`, doanh thu thuần trên dashboard tăng 4% sau một đêm. Truy nguyên, chỉ ra test nào lẽ ra bắt được và đề xuất data contract.
- Sơ đồ: các điểm đặt kiểm tra dọc pipeline; data contract giữa đội nguồn và đội dữ liệu.
- Thực hành: thêm vào dự án dbt: test `accepted_values`, test số dòng theo ngưỡng (gói `dbt_utils` hoặc test tự viết), test freshness của source; cố ý đưa dữ liệu sai để test fail.
- Liên kết: 4-1, 7-3, BE 3-2.

### 7-3 Observability, lineage và sự cố dữ liệu (C)
- Thời lượng: 75 phút.
- Cốt lõi: năm tín hiệu sức khỏe dữ liệu: độ tươi, khối lượng, schema, phân phối, lineage; lineage cấp bảng và cấp cột; OpenLineage ở mức khái niệm; SLA, SLO cho bảng dữ liệu quan trọng; quy trình xử lý sự cố dữ liệu: phát hiện, đánh giá ảnh hưởng (dashboard và người dùng nào), thông báo, sửa, backfill, postmortem; thông báo cho người dùng trên dashboard khi dữ liệu đang sai.
- Bài toán: bảng `fct_orders` trễ 5 giờ do job ingest treo. Dùng sơ đồ lineage cho sẵn để liệt kê 6 dashboard và 2 mô hình bị ảnh hưởng, viết thông báo sự cố và chọn thứ tự backfill.
- Sơ đồ: đồ thị lineage từ nguồn tới dashboard với nút lỗi lan xuống.
- Thực hành: dùng lineage của dbt docs để tìm phụ thuộc xuôi của một model; viết script kiểm tra độ tươi và khối lượng của 5 bảng, gửi cảnh báo ra console hoặc webhook.
- Liên kết: SD 5-3, DO 6-3, DO 6-4.

### 7-4 Quản trị dữ liệu, bảo mật và dữ liệu cá nhân (C)
- Thời lượng: 90 phút.
- Cốt lõi: data catalog và chủ sở hữu dữ liệu; phân loại dữ liệu (công khai, nội bộ, nhạy cảm, dữ liệu cá nhân); phân quyền theo vai trò, theo cột và theo dòng; che dữ liệu (masking), mã hóa bằng hash có salt, token hóa; tầng dữ liệu cá nhân tách riêng; lưu giữ và xóa (quyền yêu cầu xóa dữ liệu); quy định bảo vệ dữ liệu cá nhân của Việt Nam ở mức nguyên tắc (đồng ý, mục đích, tối thiểu, chuyển dữ liệu ra nước ngoài; người học tự tra văn bản hiện hành); audit log truy cập.
- Bài toán: 25 nhà phân tích cần phân tích hành vi mua nhưng không được thấy số điện thoại và địa chỉ; đội CSKH cần thấy đủ. Thiết kế phân loại, view che dữ liệu, nhóm quyền; xử lý yêu cầu xóa dữ liệu của một khách trên lakehouse có time travel.
- Sơ đồ: các vai trò truy cập cùng một bảng qua các view khác nhau.
- Thực hành: trong PostgreSQL hoặc Trino, tạo role phân tích và role CSKH, view che số điện thoại (giữ 3 số cuối) và hash email có salt; kiểm tra quyền bằng từng role.
- Liên kết: SD 6-4, SEC 4-4, AI 8-4.

### 7-5 Chi phí và hiệu năng của nền tảng dữ liệu (C)
- Thời lượng: 75 phút.
- Cốt lõi: chi phí nằm ở đâu: lưu trữ, tính toán, truyền dữ liệu, công cụ; mô hình tính tiền theo dữ liệu quét và theo thời gian máy; gán chi phí theo team và theo pipeline bằng tag; truy vấn và dashboard tốn nhất; tắt cụm khi rảnh, tự co giãn; lifecycle lưu trữ; bảng tổng hợp sẵn; kiểm tra pipeline không còn ai dùng; nói chuyện chi phí với lãnh đạo bằng chi phí trên mỗi đơn hàng.
- Bài toán: hóa đơn nền tảng dữ liệu tăng 60% trong 6 tháng trong khi số đơn tăng 15%. Với bảng phân rã chi phí cho sẵn (theo pipeline và người dùng), tìm 3 nguyên nhân lớn nhất và đề xuất cắt giảm, tính chi phí trên mỗi nghìn đơn trước và sau.
- Sơ đồ: biểu đồ cột chi phí theo hạng mục; chi phí trên đơn hàng theo tháng.
- Thực hành: dùng `query_log` hoặc profiling của DuckDB (hoặc `pg_stat_statements` trên PostgreSQL) để tìm 5 truy vấn tốn nhất trong dự án, tối ưu 2 truy vấn và ghi lại lượng dữ liệu đọc trước và sau.
- Liên kết: SD 6-3, DO 7-4, 4-2.

### 7-6 CI/CD và kiểm thử cho pipeline dữ liệu (C)
- Thời lượng: 75 phút.
- Cốt lõi: môi trường dev, staging, prod cho dữ liệu; dữ liệu mẫu cho dev; unit test cho hàm biến đổi và cho model dbt (unit test của dbt); CI chạy `dbt build` trên tập con dữ liệu; slim CI chỉ build model thay đổi; so sánh dữ liệu trước và sau thay đổi (data diff); triển khai blue-green cho bảng (xây bảng mới rồi đổi view); hạ tầng dữ liệu bằng Terraform; review SQL.
- Bài toán: một PR đổi logic phân bổ voucher trong `fct_order_items`. Thiết kế CI để phát hiện thay đổi doanh thu bất thường trước khi merge; ước lượng thời gian CI khi chạy trên 1% dữ liệu.
- Sơ đồ: pipeline CI cho dự án dbt; triển khai blue-green cho bảng.
- Thực hành: viết GitHub Actions chạy `dbt build` với DuckDB trên dữ liệu seed nhỏ cho mỗi PR; viết một unit test dbt cho logic phân bổ voucher.
- Liên kết: DO 3-1, DO 5-3, 4-1.

## Tầng 8. Phục vụ dữ liệu

### 8-1 Semantic layer, metric và BI (C)
- Thời lượng: 75 phút.
- Cốt lõi: vì sao cùng chữ "doanh thu" mà mỗi phòng một số; định nghĩa metric một chỗ (semantic layer, dbt semantic layer hoặc tương đương, hoặc mart có tài liệu); metric gộp được và không gộp được (tỉ lệ, đếm phân biệt); công cụ BI: Metabase, Superset, và công cụ thương mại ở mức chọn; thiết kế dashboard trả lời câu hỏi, không trưng mọi biểu đồ; cache dashboard; quyền xem; self-service và giới hạn của nó.
- Bài toán: ba phòng báo ba con số doanh thu tháng 11 khác nhau. Với bảng định nghĩa của từng phòng (gộp hay không gộp phí vận chuyển, voucher, đơn hoàn), viết định nghĩa chung và các metric phái sinh; tính lại ba con số từ dữ liệu cho sẵn.
- Sơ đồ: nhiều dashboard đọc qua một lớp định nghĩa metric.
- Thực hành: chạy Metabase (hoặc Superset) bằng Docker trỏ vào DuckDB hoặc PostgreSQL chứa mart, dựng dashboard 4 biểu đồ: doanh thu thuần theo ngày, phễu, cohort, top người bán.
- Liên kết: 2-2, 1-2.

### 8-2 Dữ liệu cho sản phẩm: reverse ETL, phân tích thời gian thực và feature store (C)
- Thời lượng: 90 phút.
- Cốt lõi: dữ liệu quay ngược về hệ thống vận hành (reverse ETL): phân khúc khách gửi về CRM, điểm người bán về app; database phân tích thời gian thực (ClickHouse, Apache Pinot, Druid) cho dashboard trong sản phẩm có nhiều người xem; feature store ở mức khái niệm: cùng một feature cho huấn luyện và cho phục vụ online, tránh lệch; API phục vụ dữ liệu và cache; SLA khi dữ liệu trở thành tính năng sản phẩm.
- Bài toán: 40.000 người bán cần xem dashboard doanh số của họ cập nhật trong 1 phút, đỉnh 2.000 người xem cùng lúc. So phục vụ từ warehouse, từ PostgreSQL bảng tổng hợp, và từ ClickHouse; tính số truy vấn mỗi giây và chọn.
- Sơ đồ: luồng dữ liệu từ kho quay về hệ thống vận hành; kiến trúc dashboard cho người bán.
- Thực hành: chạy ClickHouse bằng Docker, nạp 10 triệu dòng đơn hàng, tạo materialized view tổng hợp theo người bán và giờ, đo latency truy vấn của một người bán.
- Liên kết: SD 3-2, SD 4-6, 6-3.

### 8-3 Dữ liệu cho AI (C)
- Thời lượng: 75 phút.
- Cốt lõi: data engineer trong dự án AI: pipeline tài liệu cho RAG (nạp, làm sạch, cắt đoạn, nhúng, cập nhật tăng dần) là pipeline dữ liệu; lưu embedding (vector store, cột vector trong lakehouse); dữ liệu huấn luyện và đánh giá: version dữ liệu, tách tập, chống rò rỉ, lineage tới model; gán nhãn và chất lượng nhãn; dữ liệu phi cấu trúc trong lake; dữ liệu cá nhân trong dữ liệu huấn luyện; LLM hỗ trợ biến đổi dữ liệu (phân loại, trích xuất) chạy theo lô.
- Bài toán: đội AI cần index 3.000 tài liệu và 2 triệu đánh giá sản phẩm để làm RAG, cập nhật hằng ngày. Thiết kế pipeline trên orchestrator, tính số đoạn và số lần gọi embedding cho lần đầu và mỗi ngày (tỉ lệ thay đổi cho sẵn).
- Sơ đồ: pipeline tài liệu cho RAG trên nền tảng dữ liệu; lineage từ dữ liệu tới model.
- Thực hành: viết asset Dagster hoặc task Airflow đọc bảng đánh giá sản phẩm, nhúng bằng embedding model local cho các dòng mới (theo hash), ghi vào pgvector.
- Liên kết: AI 4-2, AI 4-3, AI 7-1.

## Tầng 9. Dự án và nghề

### 9-1 Dự án: Kho dữ liệu bán hàng từ đầu đến dashboard (C)
- Thời lượng: 240 phút.
- Cấu trúc: đề bài (hệ nguồn PostgreSQL với 1 triệu đơn sinh sẵn, file Excel chi phí marketing), kiến trúc (ingest incremental vào MinIO, dbt trên DuckDB theo bronze, silver, gold, Airflow điều phối, Metabase), mô hình chiều có SCD2 người bán, test chất lượng, dashboard 4 câu hỏi kinh doanh, README như case study.
- Cốt lõi: ghép 2-2, 2-3, 3-1, 4-1, 7-1, 7-2, 8-1.
- Bài toán (khối problem để người đọc tự làm): mở rộng thêm nguồn đánh giá sản phẩm từ MongoDB; thay đổi gì ở mô hình và pipeline.
- Sơ đồ: kiến trúc dự án; DAG pipeline.
- Thực hành: lab là toàn bộ dự án, chia 6–7 bước có lệnh và kết quả mong đợi.
- Liên kết: 2-2, 4-1, 7-1.

### 9-2 Dự án: Lakehouse Iceberg với Spark và Trino (C)
- Thời lượng: 240 phút.
- Cấu trúc: đề bài (dữ liệu sự kiện 20 triệu dòng), MinIO, catalog Iceberg, job Spark nạp và MERGE, partition ẩn theo ngày, Trino cho truy vấn, bảo trì (compaction, expire snapshots) chạy theo lịch, đo hiệu năng trước và sau bảo trì, time travel để khôi phục sau lần ghi sai.
- Cốt lõi: ghép 5-1 đến 5-3, 4-3, 4-4.
- Bài toán: tăng lên 500 triệu sự kiện/ngày; ước lượng số file, tài nguyên Spark, lịch bảo trì.
- Sơ đồ: kiến trúc lakehouse dự án.
- Thực hành: toàn bộ dự án theo bước.
- Liên kết: 5-2, 5-3, 4-4.

### 9-3 Dự án: Dashboard đơn hàng thời gian thực với CDC và Kafka (C)
- Thời lượng: 240 phút.
- Cấu trúc: PostgreSQL đơn hàng, Debezium, Kafka, job streaming tính đơn và doanh thu theo phút và theo tỉnh với watermark, ghi vào ClickHouse hoặc PostgreSQL bằng upsert, dashboard tự làm mới, mô phỏng sự cố (kill job, sự kiện trễ) và kiểm tra số liệu khớp với truy vấn batch đối chiếu.
- Cốt lõi: ghép 3-2, 6-1 đến 6-3, 8-2.
- Bài toán: thêm cảnh báo khi số đơn của một tỉnh giảm 50% so với cùng giờ tuần trước.
- Sơ đồ: kiến trúc streaming dự án.
- Thực hành: toàn bộ dự án theo bước.
- Liên kết: 3-2, 6-2, 6-3.

### 9-4 Case: Thiết kế nền tảng dữ liệu cho sàn thương mại điện tử (C)
- Thời lượng: 120 phút.
- Cấu trúc: case study thiết kế (không cần code): yêu cầu từ 6 nhóm người dùng, quy mô (2 triệu đơn/tháng, 50 triệu sự kiện/ngày, 40.000 người bán), ràng buộc (đội 4 data engineer, ngân sách có hạn, dữ liệu cá nhân), các quyết định lớn ghi dạng ADR (warehouse hay lakehouse, batch hay streaming cho từng nhu cầu, công cụ điều phối, mô hình dữ liệu), lộ trình 3 giai đoạn trong 12 tháng, rủi ro.
- Cốt lõi: ghép toàn roadmap; cách trình bày một thiết kế nền tảng dữ liệu cho lãnh đạo.
- Bài toán: ngân sách bị cắt 40% ở giai đoạn 2; bỏ gì, giữ gì.
- Sơ đồ: kiến trúc mục tiêu; lộ trình 3 giai đoạn.
- Thực hành: viết 3 ADR cho 3 quyết định lớn theo mẫu ở SD 7-2.
- Liên kết: SD 7-2, 2-1, 7-5.

### 9-5 Phỏng vấn data engineer và lộ trình nghề (C)
- Thời lượng: 75 phút.
- Cốt lõi: các vòng phỏng vấn (SQL trực tiếp, Python, mô hình hóa dữ liệu, thiết kế pipeline, kinh nghiệm dự án); 10 câu hỏi kiến thức hay gặp kèm ý trả lời; khung trả lời bài thiết kế pipeline (nguồn, khối lượng, độ trễ, mô hình, chất lượng, điều phối, chi phí, giám sát); portfolio: dự án có dữ liệu thật quy mô vừa, có test và tài liệu; hướng đi: analytics engineer, data platform engineer, streaming engineer, ML data engineer; thị trường Việt Nam (ngân hàng, thương mại điện tử, viễn thông, công ty outsource dữ liệu) nói ở mức xu hướng, không ghi lương.
- Bài toán: đề phỏng vấn "thiết kế pipeline tính bảng xếp hạng người bán mỗi giờ" trong 45 phút: dàn ý và con số ước lượng.
- Sơ đồ: bản đồ nghề và các nhánh; khung trả lời thiết kế pipeline.
- Thực hành: viết README case study cho một dự án tầng 9 và giải một bài SQL phỏng vấn (khách mua liên tiếp 3 tháng) trong 20 phút có bấm giờ.
- Liên kết: SD 7-1, BE 8-5, TL 8-6.

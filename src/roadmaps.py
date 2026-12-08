"""Shared configuration for every roadmap: floors, icons, page copy.

Topic ids and titles live in src/<slug>/brief.md (lines "### 1-2 Title (A)").
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))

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
    ("terminal", "Shell, dòng lệnh"), ("container", "Container"), ("package", "Artifact, gói"), ("tag", "Tag, version"),
    ("pipeline", "Pipeline CI/CD"), ("test", "Kiểm thử"), ("bug", "Lỗi, lỗ hổng"), ("eye", "Giám sát, phát hiện"),
    ("network", "Mạng, topology"), ("config", "Cấu hình"), ("flag", "Feature flag"), ("id", "Danh tính"),
    ("wrench", "Vận hành, sửa chữa"), ("chip", "Vi điều khiển, chip"), ("memory", "RAM, flash"), ("wave", "Tín hiệu, xung"),
    ("antenna", "Không dây, radio"), ("battery", "Pin, năng lượng"), ("sensor", "Cảm biến"), ("bus", "Bus truyền thông"),
    ("power", "Nguồn điện"), ("car", "Ô tô, ECU"),
    ("model", "Model AI, LLM"), ("vector", "Embedding, vector"), ("table", "Bảng dữ liệu"),
    ("warehouse", "Kho dữ liệu, lakehouse"), ("chat", "Hội thoại, trao đổi"), ("compass", "Định hướng, chiến lược"),
]
ICON_IDS = [n for n, _ in ICONS]

# (number, full name, short name, summary, deliverable)
SD_FLOORS = [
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

BE_FLOORS = [
    (1, "Nền tảng web và runtime", "Nền tảng",
     "Request đi qua những đâu, HTTP dùng cho đúng, mô hình đồng thời của runtime và cách dựng khung một dự án.",
     "Giải thích được thời gian của một request đi đâu và dựng được khung dự án sạch."),
    (2, "Database quan hệ trong code", "Database",
     "SQL thật, thiết kế schema, index, transaction, ORM và migration: nơi phần lớn lỗi backend sinh ra.",
     "Viết được SQL báo cáo, chữa được query chậm và trừ kho không bị bán âm."),
    (3, "Thiết kế API", "API",
     "REST đúng cách, hợp đồng API, GraphQL và gRPC, idempotency, webhook và xử lý file lớn.",
     "Thiết kế được API có phân trang, lỗi chuẩn, chống trùng và tài liệu OpenAPI."),
    (4, "Xác thực, phân quyền và bảo mật", "Bảo mật",
     "Mật khẩu, session, JWT, OAuth, phân quyền trên từng đối tượng và checklist bảo mật của backend dev.",
     "Làm được đăng nhập an toàn và chặn được lỗi IDOR."),
    (5, "Hiệu năng và dữ liệu ngoài SQL", "Hiệu năng",
     "Redis, job nền, NoSQL, tìm kiếm và cách đo rồi tối ưu hiệu năng có phương pháp.",
     "Đưa việc chậm ra nền, cache đúng chỗ và chứng minh tối ưu bằng số đo."),
    (6, "Chất lượng code và kiểm thử", "Chất lượng",
     "Test cái gì và bằng cách nào, xử lý lỗi, log có cấu trúc và thiết kế code dễ thay đổi.",
     "Có bộ test chạy trong CI và code sửa được mà không sợ vỡ."),
    (7, "Đưa lên production", "Production",
     "Config, health check, graceful shutdown, observability từ trong code và realtime.",
     "Deploy không rơi request và tìm ra request chậm bằng trace."),
    (8, "Dự án thực chiến", "Dự án",
     "Bốn dự án ghép mọi thứ lại, xoay quanh phần mềm cho cửa hàng nhỏ, và phần chuẩn bị phỏng vấn.",
     "Có portfolio backend đủ để đi phỏng vấn."),
]

DO_FLOORS = [
    (1, "Linux và nền tảng", "Linux",
     "DevOps là gì, Linux, shell, mạng và Git: bộ công cụ dùng hằng ngày.",
     "Tự gỡ lỗi được một server Linux và một sự cố kết nối."),
    (2, "Container", "Container",
     "Container hoạt động thế nào, Dockerfile tốt, Compose và quản lý artifact.",
     "Đóng gói được ứng dụng thành image nhỏ, an toàn, có version rõ ràng."),
    (3, "CI/CD", "CI/CD",
     "Tích hợp liên tục, chiến lược release, GitOps và bảo mật pipeline.",
     "Có pipeline tự build, test và deploy với rollback trong vài phút."),
    (4, "Kubernetes", "Kubernetes",
     "Kiến trúc, workload, mạng, cấu hình, lưu trữ, đóng gói và tự co giãn.",
     "Chạy được ứng dụng trên Kubernetes với probe, tài nguyên và autoscaling đúng."),
    (5, "Cloud và Infrastructure as Code", "Cloud, IaC",
     "Mạng cloud, dịch vụ cốt lõi, Terraform, quản lý cấu hình và IAM.",
     "Dựng hạ tầng cloud bằng code và cấp quyền tối thiểu."),
    (6, "Vận hành", "Vận hành",
     "Monitoring, logging, alerting, xử lý sự cố, backup và khôi phục.",
     "Biết hệ thống đang khỏe hay không và khôi phục được khi hỏng."),
    (7, "Dự án thực chiến", "Dự án",
     "Ba hạ tầng hoàn chỉnh theo ba cỡ công ty, cùng platform engineering và nghề DevOps.",
     "Tự dựng hạ tầng cho một sản phẩm thật từ đầu đến cuối."),
]

SEC_FLOORS = [
    (1, "Nền tảng bảo mật", "Nền tảng",
     "Nghề bảo mật, mạng, hệ điều hành, mật mã học và danh tính dưới góc nhìn người phòng thủ.",
     "Nói được một hệ thống có bề mặt tấn công nào và mật mã nào dùng cho việc gì."),
    (2, "Bảo mật ứng dụng web", "Web",
     "Các lớp lỗ hổng web và API phổ biến nhất: cơ chế, cách kiểm thử trên lab và cách sửa trong code.",
     "Tìm và sửa được lỗi injection, XSS, phân quyền và SSRF trên lab."),
    (3, "Bảo mật trong quy trình phát triển", "Quy trình",
     "Threat modeling, công cụ quét tự động, chuỗi cung ứng phần mềm và review code bảo mật.",
     "Đưa được bảo mật vào pipeline mà không làm team chậm lại."),
    (4, "Hạ tầng và cloud", "Hạ tầng",
     "Hardening server, cấu hình cloud, container và Kubernetes, quản lý secret và mã hóa.",
     "Khóa chặt được một VPS và một tài khoản cloud."),
    (5, "Phòng thủ và phát hiện", "Phòng thủ",
     "Log bảo mật, phát hiện xâm nhập, ứng cứu sự cố, malware, phishing và quản lý lỗ hổng.",
     "Phát hiện được dấu hiệu tấn công và xử lý sự cố theo quy trình."),
    (6, "Kiểm thử xâm nhập có ủy quyền", "Pentest",
     "Quy trình pentest, trinh sát và leo thang đặc quyền: hiểu kẻ tấn công để phòng thủ tốt hơn.",
     "Lập được kế hoạch và viết được báo cáo pentest đúng chuẩn."),
    (7, "Thực chiến và nghề", "Thực chiến",
     "Ba tình huống trọn vẹn và lộ trình nghề bảo mật cho developer.",
     "Đánh giá được bảo mật của một sản phẩm và có kế hoạch nghề rõ ràng."),
]

EM_FLOORS = [
    (1, "Điện tử và nền tảng", "Nền tảng",
     "Hệ nhúng là gì, điện cơ bản, đọc datasheet, đồ nghề đo và số học máy.",
     "Nối mạch đơn giản không làm cháy board và đọc được datasheet."),
    (2, "C cho embedded", "Ngôn ngữ C",
     "C ở mức thanh ghi: kiểu dữ liệu, bộ nhớ, linker, toolchain, debug và viết code an toàn.",
     "Build, nạp và debug firmware bằng công cụ dòng lệnh."),
    (3, "Ngoại vi vi điều khiển", "Ngoại vi",
     "Cortex-M, clock, GPIO, ngắt, timer, PWM, ADC, DMA, watchdog và tiết kiệm năng lượng.",
     "Điều khiển được ngoại vi bằng thanh ghi và tính được tần số, độ phân giải, tuổi thọ pin."),
    (4, "Giao tiếp", "Giao tiếp",
     "UART, I2C, SPI, CAN, không dây và giao thức IoT.",
     "Đọc được cảm biến qua bus và gửi dữ liệu lên server."),
    (5, "RTOS và kiến trúc firmware", "RTOS",
     "Máy trạng thái, FreeRTOS, đồng bộ giữa task và cập nhật firmware an toàn.",
     "Thiết kế được firmware nhiều task không race condition và cập nhật được từ xa."),
    (6, "Nâng cao và chuyên ngành", "Chuyên ngành",
     "Embedded Linux, ô tô, test firmware, bảo mật thiết bị và đưa prototype thành sản phẩm.",
     "Biết hướng chuyên sâu nào hợp với mình và nó đòi hỏi gì."),
    (7, "Dự án thực chiến", "Dự án",
     "Ba dự án phần cứng thật và lộ trình nghề embedded ở Việt Nam.",
     "Có ba dự án kèm video và mã nguồn trên GitHub để đi phỏng vấn."),
]

AI_FLOORS = [
    (1, "Nền tảng ngành: toán, ML và deep learning", "Nền tảng",
     "Python cho AI, vector và xác suất, machine learning, mạng nơ-ron và NLP trước thời LLM: phần móng để hiểu model thay vì chỉ gọi API.",
     "Tính được cosine, softmax, precision và recall bằng tay và train được một model nhỏ bằng PyTorch."),
    (2, "Bên trong LLM", "Bên trong LLM",
     "Transformer và attention, token và context, LLM được huấn luyện thế nào, sinh văn bản ra sao và cách chọn model.",
     "Giải thích được vì sao model ảo giác, vì sao chậm và vì sao đắt."),
    (3, "Xây ứng dụng với LLM API", "LLM API",
     "Gọi model trong production, prompt có hệ thống, structured output, đa phương thức và kiểm soát chi phí.",
     "Có module gọi model chạy được với API lẫn model local, trả JSON hợp lệ và đo được token."),
    (4, "Retrieval và RAG", "RAG",
     "Embedding, vector search, pipeline RAG, xử lý tài liệu tiếng Việt, tìm kiếm lai và rerank.",
     "Dựng được RAG có trích dẫn và đo recall bằng số."),
    (5, "Agent và tool use", "Agent",
     "Vòng lặp agent, các mẫu workflow, MCP, quản lý context và con người trong vòng lặp.",
     "Viết được agent dùng tool an toàn, biết khi nào workflow là đủ."),
    (6, "Đánh giá và chất lượng", "Eval",
     "Error analysis, golden set, LLM-as-judge, đánh giá RAG và agent, eval trong CI.",
     "Mọi thay đổi prompt hay model đều có số đo trước và sau."),
    (7, "Tùy biến và tự chạy model", "Fine-tune",
     "Khi nào fine-tune, LoRA và QLoRA, dữ liệu tổng hợp, lượng tử hóa và serving model mở.",
     "Fine-tune được model nhỏ và tính được GPU cần để phục vụ nó."),
    (8, "Production, bảo mật và sản phẩm", "Production",
     "Kiến trúc production, tracing, prompt injection, guardrail, dữ liệu cá nhân và UX cho sản phẩm AI.",
     "Đưa được tính năng AI lên production có giám sát, có phòng thủ và có đường lui."),
    (9, "Dự án và nghề", "Dự án",
     "Bốn dự án trọn vẹn quanh chuỗi bán lẻ điện máy và phần chuẩn bị phỏng vấn AI engineer.",
     "Có portfolio với eval, số đo và chi phí, đủ để đi phỏng vấn."),
]

DE_FLOORS = [
    (1, "Nền tảng ngành", "Nền tảng",
     "Vòng đời dữ liệu, SQL phân tích, Python cho dữ liệu, định dạng file cột và hệ phân tán dưới góc nhìn người làm dữ liệu.",
     "Viết được SQL phễu và cohort, chọn đúng định dạng file và giải thích được shuffle."),
    (2, "Mô hình hóa dữ liệu", "Mô hình",
     "OLTP và OLAP, kiến trúc kho dữ liệu, mô hình chiều, dữ liệu lịch sử và các phương pháp khác.",
     "Thiết kế được star schema đúng grain có SCD2."),
    (3, "Thu thập dữ liệu", "Ingestion",
     "Nạp theo lô, CDC, lấy dữ liệu từ API và thiết kế tracking sự kiện.",
     "Nạp tăng dần không trùng không sót và bắt được cả bản ghi bị xóa."),
    (4, "Biến đổi và xử lý theo lô", "Batch",
     "dbt, tối ưu truy vấn warehouse, Spark và tối ưu Spark, và khi nào một máy là đủ.",
     "Có dự án dbt incremental có test và chữa được job Spark bị skew."),
    (5, "Lakehouse", "Lakehouse",
     "Object storage, table format Iceberg, catalog, query engine và bảo trì.",
     "Dựng được bảng Iceberg có MERGE, time travel và lịch bảo trì."),
    (6, "Xử lý dòng", "Streaming",
     "Kafka, thời gian sự kiện, cửa sổ, watermark và exactly-once trong thực tế.",
     "Tính được số liệu theo cửa sổ thời gian đúng khi có sự kiện trễ và job restart."),
    (7, "Điều phối, chất lượng và vận hành", "Vận hành",
     "Airflow và Dagster, chất lượng dữ liệu, lineage, quản trị, chi phí và CI/CD cho pipeline.",
     "Pipeline tự chạy, tự báo lỗi, backfill được và không ai thấy dữ liệu không được phép thấy."),
    (8, "Phục vụ dữ liệu", "Phục vụ",
     "Metric thống nhất và BI, dữ liệu cho sản phẩm và dữ liệu cho AI.",
     "Mọi phòng ban dùng chung một định nghĩa doanh thu."),
    (9, "Dự án và nghề", "Dự án",
     "Ba dự án trọn vẹn, một case thiết kế nền tảng dữ liệu và phần chuẩn bị phỏng vấn.",
     "Có portfolio data engineering với kiến trúc, test và tài liệu."),
]

TL_FLOORS = [
    (1, "Từ senior lên tech lead", "Chuyển vai",
     "Tech lead là ai, đổi cách đo bản thân, nền kỹ thuật cần giữ và hiểu business.",
     "Có bản mô tả vai trò thống nhất với sếp và bản đồ hệ thống của team."),
    (2, "Định hướng kỹ thuật", "Định hướng",
     "Design doc, ra quyết định, chiến lược, nợ kỹ thuật, migration lớn và build hay buy.",
     "Viết được design doc và chiến lược kỹ thuật một trang mà team đồng ý."),
    (3, "Chất lượng và thực hành engineering", "Chất lượng",
     "Code review, tiêu chuẩn của team, on-call và postmortem, đo năng suất đúng cách và trải nghiệm developer.",
     "Đo được bốn chỉ số DORA của team và có kế hoạch cải thiện một chỉ số."),
    (4, "Giao hàng", "Giao hàng",
     "Ước lượng và dự báo, quy trình, rủi ro và phụ thuộc, phạm vi và ngày hạn, ra mắt.",
     "Đưa ra ngày hạn kèm mức tin cậy và giữ được lời hứa đó."),
    (5, "Con người", "Con người",
     "1-1, ủy quyền, feedback, tuyển dụng, phát triển sự nghiệp, động lực và giữ người.",
     "Mỗi người trong team có một mục tiêu phát triển và bạn không còn là điểm nghẽn."),
    (6, "Giao tiếp và ảnh hưởng", "Giao tiếp",
     "Viết cho người bận, trình bày và thuyết phục, stakeholder, xung đột và làm việc với khách hàng.",
     "Thuyết phục được người không báo cáo cho mình bằng số và bằng quan hệ."),
    (7, "Tổ chức và chiến lược", "Tổ chức",
     "Thiết kế team, business case, dẫn dắt trong khủng hoảng và trách nhiệm bảo mật của team.",
     "Viết được business case và dẫn được một sự cố lớn."),
    (8, "Thực chiến và con đường tiếp theo", "Thực chiến",
     "Năm tình huống trọn vẹn và lựa chọn giữa staff engineer và engineering manager.",
     "Có kế hoạch 90 ngày và câu chuyện lãnh đạo cho cấp tiếp theo."),
]


def load_topics(slug):
    """Return [(id, title, owner)] from src/<slug>/brief.md."""
    out = []
    path = os.path.join(HERE, slug, "brief.md")
    for line in open(path, encoding="utf-8"):
        m = re.match(r"### (\d-\d+) (.+?) \(([A-D])\)\s*$", line)
        if m:
            out.append((m.group(1), m.group(2).strip(), m.group(3)))
    return out


ROADMAPS = [
    dict(slug="system-design", title="System Architect Roadmap", name="System Design",
         key="sar-done-v1", unit="Ngày", floors=SD_FLOORS,
         lede="Lộ trình 7 ngày học kiến trúc hệ thống, từ móng đến mái. Mỗi mục có cơ chế hoạt động, sơ đồ, "
              "một bài toán có số liệu thật, cạm bẫy và câu hỏi tự kiểm tra.",
         card="Thiết kế hệ thống phân tán: database, cache, queue, microservices, độ tin cậy và sáu case study.",
         howto_h="Cách học trong 7 ngày", end_n="Sau 7 ngày", end_id="sau-7-ngay",
         sched_note={7: " Học 7.1–7.4 và hai case; các case còn lại để tuần 2."}),
    dict(slug="backend", title="Backend Roadmap", name="Backend",
         key="rm-backend-v1", unit="Tầng", floors=BE_FLOORS,
         lede="Lộ trình trở thành backend developer vững nghề: database, API, bảo mật, hiệu năng, kiểm thử và đưa lên "
              "production. Mỗi mục có sơ đồ, bài toán có số liệu, phần thực hành và câu hỏi tự kiểm tra.",
         card="Từ HTTP và SQL tới API, xác thực, Redis, job nền, kiểm thử và production, kết thúc bằng bốn dự án.",
         howto_h="Cách học", end_n="Sau lộ trình", end_id="di-tiep", sched_note={}),
    dict(slug="devops", title="DevOps Roadmap", name="DevOps",
         key="rm-devops-v1", unit="Tầng", floors=DO_FLOORS,
         lede="Lộ trình DevOps từ Linux tới Kubernetes, Terraform và vận hành production. Mỗi mục có sơ đồ, "
              "bài toán có số liệu, phần thực hành chạy được trên máy cá nhân và câu hỏi tự kiểm tra.",
         card="Linux, container, CI/CD, Kubernetes, cloud, Terraform, monitoring và xử lý sự cố.",
         howto_h="Cách học", end_n="Sau lộ trình", end_id="di-tiep", sched_note={}),
    dict(slug="security", title="Security Roadmap", name="Security",
         key="rm-security-v1", unit="Tầng", floors=SEC_FLOORS,
         lede="Lộ trình bảo mật cho developer: hiểu cách hệ thống bị tấn công để xây và phòng thủ tốt hơn. "
              "Mọi bài thực hành chỉ làm trên lab hợp pháp hoặc hệ thống của chính bạn.",
         card="Mật mã, lỗ hổng web và API, bảo mật trong pipeline, cloud, phát hiện xâm nhập và pentest có ủy quyền.",
         howto_h="Cách học", end_n="Sau lộ trình", end_id="di-tiep", sched_note={}),
    dict(slug="embedded", title="Embedded Roadmap", name="Embedded",
         key="rm-embedded-v1", unit="Tầng", floors=EM_FLOORS,
         lede="Lộ trình lập trình nhúng cho người đi từ phần mềm sang: điện cơ bản, C, vi điều khiển STM32, "
              "giao tiếp, RTOS và dự án phần cứng thật.",
         card="Điện cơ bản, C cho vi điều khiển, ngoại vi STM32, UART, I2C, SPI, CAN, FreeRTOS và ba dự án phần cứng.",
         howto_h="Cách học", end_n="Sau lộ trình", end_id="di-tiep", sched_note={}),
    dict(slug="data-engineering", title="Data Engineering Roadmap", name="Data Engineering",
         key="rm-data-v1", unit="Tầng", floors=DE_FLOORS,
         lede="Lộ trình data engineer từ SQL phân tích và mô hình hóa tới dbt, Spark, lakehouse Iceberg, Kafka "
              "và vận hành nền tảng dữ liệu. Mỗi mục có sơ đồ, bài toán có số liệu, thực hành bằng Docker và câu hỏi tự kiểm tra.",
         card="Mô hình hóa dữ liệu, ingestion và CDC, dbt, Spark, lakehouse Iceberg, Kafka streaming, Airflow và chất lượng dữ liệu.",
         howto_h="Cách học", end_n="Sau lộ trình", end_id="di-tiep", sched_note={}),
    dict(slug="ai-engineering", title="AI Engineering Roadmap", name="AI Engineering",
         key="rm-ai-v1", unit="Tầng", floors=AI_FLOORS,
         lede="Lộ trình AI engineer từ nền toán và deep learning tới RAG, agent, eval, fine-tune và đưa ứng dụng LLM lên "
              "production an toàn. Mỗi mục có sơ đồ, bài toán có số liệu, thực hành chạy được trên laptop và câu hỏi tự kiểm tra.",
         card="Toán và deep learning, bên trong LLM, RAG, agent và MCP, eval, fine-tune, serving và bảo mật ứng dụng LLM.",
         howto_h="Cách học", end_n="Sau lộ trình", end_id="di-tiep", sched_note={}),
    dict(slug="tech-lead", title="Tech Lead Roadmap", name="Tech Lead",
         key="rm-lead-v1", unit="Tầng", floors=TL_FLOORS,
         lede="Lộ trình cho senior developer lên tech lead: định hướng kỹ thuật, giao hàng đúng hẹn, dẫn dắt con người "
              "và ảnh hưởng không cần quyền lực. Mỗi mục có tình huống có số liệu, mẫu tài liệu và bài tập trên chính team của bạn.",
         card="Design doc, quyết định và chiến lược kỹ thuật, ước lượng, 1-1, feedback, tuyển dụng, stakeholder và năm tình huống thực chiến.",
         howto_h="Cách học", end_n="Sau lộ trình", end_id="di-tiep", sched_note={}),
]
BY_SLUG = {r["slug"]: r for r in ROADMAPS}


def all_topic_ids():
    """{slug: set(ids)} for every roadmap that has a brief."""
    out = {}
    for r in ROADMAPS:
        try:
            out[r["slug"]] = {t[0] for t in load_topics(r["slug"])}
        except FileNotFoundError:
            out[r["slug"]] = set()
    return out

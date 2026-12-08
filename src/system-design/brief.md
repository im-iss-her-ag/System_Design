# System Design Roadmap: danh sách mục

Đã viết xong. File này chỉ giữ id và tiêu đề để build và kiểm tra liên kết.


## Ngày 1. Nền móng
### 1-1 Kiến trúc hệ thống là gì và tư duy đánh đổi (A)
### 1-2 Mạng máy tính cho người làm kiến trúc (A)
### 1-3 Ước lượng nhanh bằng con số (A)
### 1-4 Bên trong database: index, transaction, isolation (A)
### 1-5 Chọn database và mô hình hóa dữ liệu (A)
### 1-6 Replication: sao chép dữ liệu (A)

## Ngày 2. Hệ phân tán
### 2-1 Partitioning và sharding (A)
### 2-2 CAP, PACELC và các mô hình nhất quán (A)
### 2-3 Đồng thuận, bầu leader và distributed lock (A)
### 2-4 Thời gian, thứ tự và idempotency (A)
### 2-5 Giao dịch phân tán: 2PC, Saga, Outbox, CDC (A)

## Ngày 3. Khối xây dựng
### 3-1 Load balancer, reverse proxy, API gateway (B)
### 3-2 Caching toàn tập (B)
### 3-3 Message queue và event streaming (B)
### 3-4 Lưu trữ file và object storage (B)
### 3-5 Tìm kiếm và dữ liệu địa lý (B)
### 3-6 Thời gian thực: polling, SSE, WebSocket (B)
### 3-7 Thiết kế API và rate limiting (B)

## Ngày 4. Kiểu kiến trúc
### 4-1 Monolith, Modular Monolith, Microservices (B)
### 4-2 Event-driven, CQRS và Event Sourcing (B)
### 4-3 Kiến trúc bên trong code: Layered, Clean, Hexagonal (B)
### 4-4 Domain-Driven Design (B)
### 4-5 Cloud-native: container, Kubernetes, serverless (B)
### 4-6 Xử lý dữ liệu: batch, stream, OLTP và OLAP (B)

## Ngày 5. Độ tin cậy và vận hành
### 5-1 Tính sẵn sàng: SLA, SLO, SLI và error budget (C)
### 5-2 Mẫu chịu lỗi: timeout, retry, circuit breaker, bulkhead (C)
### 5-3 Observability: logs, metrics, traces (C)
### 5-4 Triển khai an toàn: CI/CD, canary, feature flag, migration (C)
### 5-5 Backup, Disaster Recovery và multi-region (C)
### 5-6 Hiệu năng và mở rộng (C)

## Ngày 6. Bảo mật, chi phí, phi chức năng
### 6-1 Xác thực và phân quyền (C)
### 6-2 Kiến trúc bảo mật và threat modeling (C)
### 6-3 Chi phí và FinOps (C)
### 6-4 Dữ liệu cá nhân, tuân thủ và audit (C)
### 6-5 Multi-tenancy cho SaaS (C)

## Ngày 7. Ra quyết định và thực chiến
### 7-1 Quy trình thiết kế hệ thống 5 bước (C)
### 7-2 Ghi lại kiến trúc: C4 model và ADR (C)
### 7-3 Cải tạo hệ thống cũ: Strangler Fig và Anti-corruption Layer (C)
### 7-4 Kỹ năng của architect: stakeholder, build vs buy, Conway (C)
### 7-5 Case: Rút gọn link (URL shortener) (A)
### 7-6 Case: Đặt lịch cho chuỗi spa / phòng khám (A)
### 7-7 Case: Chat thời gian thực (B)
### 7-8 Case: Flash sale thương mại điện tử (B)
### 7-9 Case: Theo dõi vị trí xe giao hàng (A)
### 7-10 Case: News feed và hệ thống thông báo (C)

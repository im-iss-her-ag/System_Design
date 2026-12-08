# Security Roadmap: đề cương

Người đọc: developer Việt Nam 1–3 năm kinh nghiệm (web, backend, DevOps) muốn viết code an toàn hơn hoặc chuyển sang nghề bảo mật, trước hết là AppSec.
Mục tiêu: hiểu cách hệ thống bị tấn công để xây dựng và phòng thủ tốt hơn. Đây là tài liệu giáo dục, thiên về phòng thủ.

## Quy tắc riêng cho roadmap này (bắt buộc)
- Đạo đức và pháp luật: mọi thực hành chỉ làm trên lab hợp pháp (PortSwigger Web Security Academy, OWASP Juice Shop, DVWA, crAPI, TryHackMe, Hack The Box) hoặc hệ thống của chính mình hay có văn bản cho phép. Mục 1-1 và 6-1 nói rõ điều này; các mục khác nhắc lại ngắn khi có thực hành tấn công. Có thể nêu: truy cập trái phép vào hệ thống máy tính là hành vi có thể bị xử lý hình sự theo Bộ luật Hình sự (Điều 289 về tội xâm nhập trái phép vào mạng máy tính, mạng viễn thông hoặc phương tiện điện tử của người khác), và Luật An ninh mạng 2018.
- Mức chi tiết: giải thích cơ chế, nguyên nhân gốc, cách phát hiện và cách sửa. Ví dụ payload chỉ dùng loại kinh điển có trong mọi giáo trình (ví dụ `' OR '1'='1`, `<script>alert(1)</script>`). KHÔNG viết mã độc, công cụ khai thác hoàn chỉnh, kỹ thuật né tránh phát hiện, hay hướng dẫn tấn công một sản phẩm hoặc tổ chức có thật.
- Mọi mục về lỗ hổng phải có phần "Cách sửa trong code" với code đúng (TypeScript/Node, SQL, cấu hình) và phần "Cách phát hiện".
- Không nêu tên công ty Việt Nam cụ thể là nạn nhân. Sự cố công khai nổi tiếng thế giới có thể nhắc ngắn khi chắc chắn về sự kiện (Log4Shell 2021, backdoor trong xz-utils 2024 với CVE-2024-3094).
- Chuẩn và phiên bản: OWASP Top 10 dùng bản 2021 làm nền và ghi rằng OWASP đã công bố bản cập nhật 2025, người đọc nên đối chiếu owasp.org; OWASP API Security Top 10 bản 2023; NIST SP 800-61 mô tả các giai đoạn của bản Rev. 2 và ghi chú rằng Rev. 3 (2025) đã sắp xếp lại theo NIST CSF 2.0; CVSS nêu v3.1 và v4.0.
- Không ghi mức lương cụ thể.
Code: TypeScript/Node, SQL, bash, cấu hình Nginx, Kubernetes YAML.
Mỗi mục có khối `callout lab` "Thực hành" (xem CONVENTIONS mục 2).

Ký hiệu: Cốt lõi = phải có; Bài toán = gợi ý cho khối problem (có số hoặc tình huống cụ thể); Sơ đồ = gợi ý; Thực hành = gợi ý khối lab; Liên kết = mục nên link (SD, Backend, DevOps: href `../<slug>/index.html#t-x-y`).

## Tầng 1. Nền tảng bảo mật

### 1-1 Bản đồ nghề bảo mật và tư duy của kẻ tấn công (A)
- Cốt lõi: tam giác CIA (bí mật, toàn vẹn, sẵn sàng), thêm xác thực và chống chối bỏ; rủi ro = khả năng xảy ra × tác động; bề mặt tấn công; phòng thủ nhiều lớp; các mảng nghề (AppSec, pentest và red team, SOC và blue team, cloud security, GRC, điều tra số và ứng cứu sự cố); đạo đức và pháp luật; dựng lab hợp pháp.
- Bài toán: liệt kê bề mặt tấn công của phần mềm bán hàng (web, mobile, API, trang quản trị, VPS, CI, nhân viên) và chấm điểm rủi ro 5 mục theo khả năng × tác động.
- Sơ đồ: bản đồ bề mặt tấn công; các lớp phòng thủ.
- Thực hành: tạo tài khoản PortSwigger Web Security Academy, chạy OWASP Juice Shop bằng Docker.
- Liên kết: SD 6-2.

### 1-2 Mạng dưới góc nhìn bảo mật (A)
- Cốt lõi: mô hình TCP/IP; port và dịch vụ phổ biến; bắt tay TCP và nguyên lý quét cổng; ARP và DNS, các kiểu giả mạo ở mức khái niệm và cách chống; TLS bảo vệ gì và không bảo vệ gì (metadata, SNI, DNS thường); VPN; phân vùng mạng; đọc gói tin bằng Wireshark.
- Bài toán: dùng Wi-Fi quán cà phê. Phân tích người cùng mạng thấy được gì khi bạn dùng HTTP, HTTPS, DNS thường; đề xuất biện pháp.
- Sơ đồ: các tầng mạng và loại tấn công tương ứng.
- Thực hành: bắt gói HTTP và HTTPS bằng Wireshark trên máy mình, so sánh những gì đọc được.
- Liên kết: SD 1-2.

### 1-3 Hệ điều hành cho người làm bảo mật (A)
- Cốt lõi: Linux: user, quyền, SUID, sudo, process, log (/var/log/auth.log, journald), cron; Windows: tài khoản, UAC, Event Log (mã 4624 đăng nhập thành công, 4625 thất bại), khái niệm Active Directory (domain, Kerberos); quyền tối thiểu ở mức hệ điều hành.
- Bài toán: auth.log có 4.000 lần đăng nhập SSH thất bại trong 1 giờ từ 30 IP. Phân tích và các biện pháp theo thứ tự hiệu quả (chỉ cho đăng nhập bằng khóa, fail2ban, giới hạn IP; đổi port chỉ giảm nhiễu).
- Sơ đồ: mô hình quyền user, group, other; luồng xác thực SSH bằng khóa.
- Thực hành: tìm file SUID trên máy, đọc auth.log hoặc journalctl của sshd.
- Liên kết: DevOps 1-2.

### 1-4 Mật mã học ứng dụng (A)
- Cốt lõi: phân biệt encoding, hashing, encryption; hàm băm (SHA-256) và HMAC; mã hóa đối xứng (AES-GCM, nonce không được lặp) và bất đối xứng (RSA, ECC), trao đổi khóa; chữ ký số; chứng chỉ, PKI và chuỗi tin cậy; TLS 1.3 ở mức khái niệm; lưu mật khẩu bằng Argon2id; nguyên tắc không tự chế thuật toán, dùng thư viện chuẩn.
- Bài toán: chọn đúng công cụ cho 5 tình huống: lưu mật khẩu, ký webhook, mã hóa số CCCD trong database, xác minh file tải về, truyền dữ liệu qua mạng.
- Sơ đồ: đối xứng và bất đối xứng; chuỗi chứng chỉ.
- Thực hành: dùng openssl tạo cặp khóa, ký và xác minh một file.
- Liên kết: Backend 4-1.

### 1-5 Xác thực và danh tính (A)
- Cốt lõi: các yếu tố xác thực; chính sách mật khẩu hiện đại theo NIST SP 800-63B (ưu tiên độ dài, kiểm tra mật khẩu đã lộ, không ép đổi định kỳ); MFA (TOTP, push, SMS và điểm yếu chiếm SIM); passkey và WebAuthn chống phishing; SSO với SAML và OIDC; quản lý phiên.
- Bài toán: một ngân hàng nhỏ muốn giảm chiếm đoạt tài khoản. So sánh SMS OTP, TOTP, passkey về khả năng chống phishing, chi phí, trải nghiệm.
- Sơ đồ: đăng ký và đăng nhập bằng WebAuthn.
- Thực hành: thử passkey trên webauthn.io và đọc dữ liệu đăng ký.
- Liên kết: SD 6-1, Backend 4-1.

## Tầng 2. Bảo mật ứng dụng web

### 2-1 Web bị tấn công thế nào: OWASP Top 10 và proxy chặn bắt (A)
- Cốt lõi: OWASP Top 10 (bản 2021 làm nền, ghi chú bản 2025); công cụ proxy chặn bắt (Burp Suite Community, OWASP ZAP); quy trình tìm lỗi trên lab; nguyên tắc không tin client, mọi kiểm soát phải ở server.
- Bài toán: trên lab, sửa giá trong request đặt hàng bằng proxy. Vì sao validate ở FE không đủ; sửa phía server (lấy giá từ database, không nhận giá từ client).
- Sơ đồ: trình duyệt, proxy chặn bắt, server.
- Thực hành: cấu hình Burp hoặc ZAP với trình duyệt, chặn và sửa request trên Juice Shop.
- Liên kết: Backend 4-4.

### 2-2 Injection (A)
- Cốt lõi: SQL injection (cơ chế, ví dụ kinh điển, blind SQLi ở mức khái niệm); phòng chống bằng parameterized query; ORM vẫn có thể bị khi nối chuỗi (raw query); phần không tham số hóa được như tên cột trong ORDER BY thì dùng danh sách cho phép; command injection; NoSQL injection; template injection ở mức khái niệm; nguyên tắc tách dữ liệu khỏi lệnh.
- Bài toán: tìm và sửa SQLi trong đoạn code tìm kiếm sản phẩm có tham số sort do người dùng chọn.
- Sơ đồ: dữ liệu người dùng bị hiểu thành lệnh.
- Thực hành: các lab SQL injection cơ bản của PortSwigger.
- Liên kết: Backend 2-5.

### 2-3 XSS, CSRF và chính sách bảo mật của trình duyệt (A)
- Cốt lõi: Same-Origin Policy; XSS (stored, reflected, DOM-based); vì sao React vẫn có thể bị (dangerouslySetInnerHTML, href bắt đầu bằng javascript:, chèn vào thẻ script); mã hóa đầu ra theo ngữ cảnh và DOMPurify; Content Security Policy; cookie HttpOnly, Secure, SameSite; CSRF và cách chống (SameSite, token); CORS không phải cơ chế chống CSRF; clickjacking và frame-ancestors.
- Bài toán: trang bình luận sản phẩm cho phép định dạng chữ. Thiết kế phòng chống XSS nhiều lớp và viết CSP cụ thể.
- Sơ đồ: luồng stored XSS; luồng CSRF.
- Thực hành: lab XSS của PortSwigger; viết CSP và xem trình duyệt chặn trong console.
- Liên kết: Backend 1-2.

### 2-4 Lỗi kiểm soát truy cập và logic nghiệp vụ (A)
- Cốt lõi: IDOR; leo thang quyền theo chiều dọc và chiều ngang; API quản trị thiếu kiểm tra quyền; lỗi logic (mã giảm giá dùng nhiều lần, số lượng âm, race condition khi đổi điểm hoặc rút tiền); cách kiểm thử bằng hai tài khoản; phòng chống: kiểm tra quyền ở server trên từng đối tượng, mặc định từ chối.
- Bài toán: ví điểm thưởng, người dùng gửi 20 request đổi điểm song song và đổi được gấp đôi số điểm có. Phân tích race condition và sửa bằng câu UPDATE nguyên tử có điều kiện.
- Sơ đồ: IDOR; timeline race condition.
- Thực hành: lab access control của PortSwigger.
- Liên kết: Backend 4-3, Backend 2-4.

### 2-5 SSRF, upload file, path traversal và XXE (B)
- Cốt lõi: SSRF và metadata service của cloud (IMDSv2 giảm rủi ro), chặn theo danh sách cho phép, cẩn thận với redirect và DNS rebinding; upload: kiểm tra loại bằng nội dung, đổi tên, lưu ngoài web root hoặc trên object storage, quét malware, không bao giờ thực thi; path traversal; XXE và tắt external entity.
- Bài toán: tính năng "lấy ảnh đại diện từ URL" chạy trên AWS. Mô tả chuỗi rủi ro SSRF tới metadata và các lớp phòng chống.
- Sơ đồ: SSRF đi từ server vào mạng nội bộ.
- Thực hành: lab SSRF của PortSwigger.
- Liên kết: Backend 4-4, Backend 3-5.

### 2-6 Lỗi xác thực và quản lý phiên (B)
- Cốt lõi: dò mật khẩu và credential stuffing; rate limit và khóa mềm; lộ tài khoản tồn tại qua thông báo lỗi hoặc thời gian phản hồi; quên mật khẩu (token ngẫu nhiên, hết hạn, dùng một lần, lưu dạng hash); JWT dùng sai (chấp nhận alg none, khóa yếu, không kiểm tra exp và aud, nhét dữ liệu nhạy cảm vào payload); session fixation; OAuth cấu hình sai redirect_uri.
- Bài toán: thiết kế lại luồng quên mật khẩu đang gửi mật khẩu mới qua email và dùng token = md5(email).
- Sơ đồ: luồng đặt lại mật khẩu an toàn.
- Thực hành: lab authentication của PortSwigger.
- Liên kết: Backend 4-1, Backend 4-2.

### 2-7 Bảo mật API (B)
- Cốt lõi: OWASP API Security Top 10 bản 2023 (BOLA, broken authentication, BOPLA gồm mass assignment và lộ thuộc tính, tiêu thụ tài nguyên không giới hạn, BFLA, ...); API của app mobile có thể bị dịch ngược; rate limit, giới hạn kích thước trang; API key so với OAuth; GraphQL introspection và query lồng sâu; kiểm kê API (API cũ quên tắt).
- Bài toán: API của app mobile trả nguyên object user (có hash mật khẩu, số dư, cờ admin). Sửa bằng DTO và test chặn hồi quy.
- Sơ đồ: các lớp kiểm soát quanh API.
- Thực hành: chạy crAPI hoặc VAmPI bằng Docker và tìm lỗi BOLA.
- Liên kết: SD 3-7.

## Tầng 3. Bảo mật trong quy trình phát triển

### 3-1 Secure SDLC và threat modeling (B)
- Cốt lõi: đưa bảo mật vào sớm; yêu cầu bảo mật ngay từ spec; threat modeling bằng STRIDE trên sơ đồ luồng dữ liệu có ranh giới tin cậy; đánh giá rủi ro; security champion trong team; OWASP ASVS làm checklist.
- Bài toán: threat model tính năng "chuyển điểm giữa hai ví" bằng STRIDE: liệt kê mối đe dọa và biện pháp cho từng chữ cái.
- Sơ đồ: DFD có ranh giới tin cậy.
- Thực hành: vẽ DFD bằng OWASP Threat Dragon.
- Liên kết: SD 6-2.

### 3-2 Kiểm thử bảo mật tự động: SAST, DAST, SCA, secret scanning (B)
- Cốt lõi: SAST (Semgrep, CodeQL), DAST (ZAP), SCA (Dependabot, osv-scanner, Trivy), quét secret (gitleaks), quét IaC (Checkov, Trivy); đặt mỗi loại ở đâu trong pipeline; xử lý cảnh báo sai; không chặn build vì mọi cảnh báo.
- Bài toán: lần đầu bật SCA ra 340 cảnh báo. Cách ưu tiên (có đường khai thác không, thư viện có thực sự được gọi không, EPSS, danh sách KEV của CISA) và lộ trình xử lý.
- Sơ đồ: pipeline với các cổng kiểm tra.
- Thực hành: chạy semgrep và gitleaks trên repo của chính bạn.
- Liên kết: DevOps 3-4.

### 3-3 An ninh chuỗi cung ứng phần mềm (B)
- Cốt lõi: dependency confusion, typosquatting, gói bị chiếm quyền bảo trì (backdoor trong xz-utils 2024, CVE-2024-3094); lockfile và pin version; SBOM (CycloneDX, SPDX); ký và xác minh artifact (Sigstore cosign); khái niệm SLSA; cập nhật có kiểm soát.
- Bài toán: dự án Node có khoảng 1.200 dependency gián tiếp. Viết chính sách thêm thư viện mới và quy trình cập nhật.
- Sơ đồ: chuỗi từ mã nguồn tới deploy và các điểm có thể bị chèn mã.
- Thực hành: tạo SBOM bằng syft, ký và xác minh image bằng cosign.
- Liên kết: DevOps 2-4.

### 3-4 Review code dưới góc nhìn bảo mật (B)
- Cốt lõi: chỗ cần soi kỹ (dữ liệu vào, chỗ gọi SQL, shell, file, URL, kiểm tra quyền, mật mã, xử lý lỗi, log); checklist theo nhóm; đọc diff theo luồng dữ liệu từ nguồn (source) tới điểm nguy hiểm (sink); viết test chặn lỗi tái diễn; cấu hình mặc định an toàn của framework.
- Bài toán: review một PR khoảng 40 dòng (tự viết đoạn code mẫu có 4 lỗi) và viết nhận xét review cho từng lỗi.
- Sơ đồ: dữ liệu đi từ source tới sink.
- Thực hành: review lại một PR cũ của chính bạn theo checklist.
- Liên kết: 2-2.

## Tầng 4. Hạ tầng và cloud

### 4-1 Hardening server và mạng (B)
- Cốt lõi: SSH chỉ dùng khóa, tắt đăng nhập root, fail2ban; firewall mặc định chặn; tự cập nhật bản vá bảo mật (unattended-upgrades); gỡ dịch vụ thừa; CIS Benchmark; phân vùng mạng; không mở database hay Redis ra internet (các đợt quét hàng loạt tìm Redis, MongoDB, Elasticsearch không mật khẩu); VPN hoặc zero trust cho truy cập quản trị.
- Bài toán: VPS mới thuê có PostgreSQL nghe 0.0.0.0:5432 và Redis không mật khẩu. Kế hoạch hardening trong 1 giờ, theo thứ tự ưu tiên.
- Sơ đồ: trước và sau phân vùng.
- Thực hành: chạy lynis audit system và xử lý 5 cảnh báo đầu.
- Liên kết: DevOps 5-4.

### 4-2 Bảo mật cloud (B)
- Cốt lõi: mô hình trách nhiệm chia sẻ; lỗi cấu hình phổ biến (bucket public, security group mở 0.0.0.0/0, access key dài hạn, root không MFA); IAM quyền tối thiểu; IMDSv2; ghi log (CloudTrail); dịch vụ phát hiện (GuardDuty, Security Hub) ở mức khái niệm; CSPM; tách account.
- Bài toán: phát hiện bucket chứa ảnh CCCD khách hàng đang public. Xử lý ngay và ngăn tái diễn (Block Public Access ở mức account, SCP, quét định kỳ).
- Sơ đồ: trách nhiệm chia sẻ theo IaaS, PaaS, SaaS.
- Thực hành: chạy Prowler trên một tài khoản thử.
- Liên kết: DevOps 5-5.

### 4-3 Bảo mật container và Kubernetes (B)
- Cốt lõi: image tối giản và quét lỗ hổng; chạy non-root, root filesystem chỉ đọc, bỏ capabilities; không privileged, không mount docker.sock; Pod Security Standards; RBAC của Kubernetes; NetworkPolicy; secret; phát hiện lúc chạy (Falco).
- Bài toán: một pod web bị chiếm quyền thực thi lệnh. So sánh thiệt hại khi pod chạy privileged với service account quyền cao và khi pod đã hardening.
- Sơ đồ: các lớp phòng thủ quanh một pod.
- Thực hành: chạy kube-bench hoặc trivy k8s trên cluster kind.
- Liên kết: DevOps 4-2.

### 4-4 Quản lý secret và mã hóa dữ liệu (B)
- Cốt lõi: secret là gì; vòng đời (tạo, phân phối, xoay vòng, thu hồi); Vault, AWS Secrets Manager, KMS; envelope encryption; mã hóa khi lưu, khi truyền, và ở tầng ứng dụng theo từng trường; quản lý khóa; tokenization; xử lý khi secret bị lộ.
- Bài toán: mã hóa cột số CCCD và số tài khoản. Dùng envelope encryption với KMS; vẫn tìm được khách theo CCCD bằng blind index (HMAC).
- Sơ đồ: envelope encryption.
- Thực hành: chạy Vault ở dev mode, cấp credential PostgreSQL động.
- Liên kết: SD 6-4.

## Tầng 5. Phòng thủ và phát hiện

### 5-1 Log bảo mật và SIEM (C)
- Cốt lõi: cần log những gì (đăng nhập, đổi quyền, truy cập dữ liệu nhạy cảm, lỗi phân quyền, thay đổi cấu hình); chuẩn hóa log; SIEM (Wazuh, Elastic Security, Splunk) và luật phát hiện; log chống sửa; đồng bộ thời gian; dung lượng và chi phí.
- Bài toán: viết 3 luật phát hiện: dò mật khẩu; đăng nhập từ nước ngoài ngay sau một lần đăng nhập ở Việt Nam (di chuyển bất khả thi); một tài khoản tải 10.000 bản ghi khách hàng trong 5 phút.
- Sơ đồ: nguồn log, SIEM, cảnh báo, người trực.
- Thực hành: dựng Wazuh bằng Docker và gửi log từ một máy.
- Liên kết: DevOps 6-2.

### 5-2 Phát hiện xâm nhập và MITRE ATT&CK (C)
- Cốt lõi: chuỗi tấn công (kill chain) và MITRE ATT&CK (tactic, technique); IDS và IPS (Suricata), EDR; IOC và TTP; săn mối đe dọa dựa trên giả thuyết; luật Sigma.
- Bài toán: ánh xạ chuỗi sự kiện (email phishing, macro, PowerShell, tạo user mới, RDP sang máy khác) vào ATT&CK và chỉ ra điểm có thể phát hiện ở mỗi bước.
- Sơ đồ: chuỗi tấn công và điểm phát hiện.
- Thực hành: duyệt ATT&CK Navigator, tô các kỹ thuật bạn đã có khả năng phát hiện.
- Liên kết: 5-1.

### 5-3 Ứng cứu sự cố (C)
- Cốt lõi: quy trình theo NIST SP 800-61 (chuẩn bị; phát hiện và phân tích; ngăn chặn, loại bỏ, phục hồi; rút kinh nghiệm) kèm ghi chú về Rev. 3; playbook; giữ bằng chứng (thu theo thứ tự dữ liệu dễ mất trước, băm, ghi nhận chuỗi quản lý bằng chứng); liên lạc nội bộ và bên ngoài; khi nào báo cơ quan chức năng; tránh vô tình xóa dấu vết.
- Bài toán: phát hiện webshell trên server. Các bước theo thứ tự, việc nào phải làm trước, việc nào không được làm (tắt máy ngay, xóa file).
- Sơ đồ: vòng đời ứng cứu sự cố.
- Thực hành: viết playbook cho tình huống "tài khoản admin bị chiếm".
- Liên kết: DevOps 6-4.

### 5-4 Malware, phishing và ransomware (C)
- Cốt lõi: các loại malware ở mức khái niệm; phishing và lừa đảo email doanh nghiệp (giả danh giám đốc yêu cầu chuyển tiền); SPF, DKIM, DMARC; ransomware lây vào thế nào và vì sao backup bất biến là cứu cánh; đào tạo người dùng. Không đi vào cách viết malware.
- Bài toán: kế toán nhận email "giám đốc" yêu cầu chuyển 300 triệu đồng gấp. Thiết kế các lớp phòng chống bằng kỹ thuật và quy trình.
- Sơ đồ: SPF, DKIM, DMARC kiểm tra một email.
- Thực hành: kiểm tra bản ghi SPF và DMARC của một domain bằng dig.
- Liên kết: DevOps 6-5.

### 5-5 Quản lý lỗ hổng (C)
- Cốt lõi: CVE, CWE, CVSS (v3.1 và v4.0) và giới hạn của điểm số; EPSS; danh sách KEV của CISA; quy trình phát hiện, đánh giá, ưu tiên, vá, xác minh; thời hạn vá theo mức độ; kiểm kê tài sản là gốc; chính sách tiếp nhận báo cáo lỗ hổng và file security.txt.
- Bài toán: một CVE nghiêm trọng vừa công bố trong thư viện log phổ biến (như Log4Shell năm 2021). Việc cần làm trong 24 giờ đầu.
- Sơ đồ: vòng đời quản lý lỗ hổng.
- Thực hành: tạo security.txt cho website của bạn.
- Liên kết: 3-2.

## Tầng 6. Kiểm thử xâm nhập có ủy quyền

### 6-1 Quy trình pentest (C)
- Cốt lõi: pentest, quét lỗ hổng, red team, bug bounty khác nhau thế nào; phạm vi và văn bản ủy quyền (rules of engagement); các giai đoạn (trinh sát, quét, khai thác, sau khai thác, báo cáo); phương pháp (OWASP WSTG, PTES); viết báo cáo (tóm tắt cho lãnh đạo, chi tiết kỹ thuật, cách sửa, mức độ); pháp lý.
- Bài toán: soạn phạm vi và kế hoạch pentest 5 ngày cho phần mềm bán hàng (web, API, mobile).
- Sơ đồ: các giai đoạn pentest.
- Thực hành: viết báo cáo mẫu cho một lỗi tìm được trên Juice Shop.
- Liên kết: 1-1.

### 6-2 Trinh sát và quét (C)
- Cốt lõi: trinh sát thụ động (DNS, certificate transparency qua crt.sh, thông tin công khai) và chủ động (nmap: các kiểu quét, phát hiện phiên bản dịch vụ); dò thư mục web ở mức khái niệm; chỉ làm trong phạm vi được phép; góc nhìn phòng thủ: tự trinh sát chính tổ chức mình để thu nhỏ bề mặt tấn công.
- Bài toán: tự trinh sát tên miền công ty bạn (với sự cho phép): tìm subdomain bị quên (staging, admin cũ) và kế hoạch dọn dẹp.
- Sơ đồ: phễu trinh sát từ rộng tới hẹp.
- Thực hành: quét scanme.nmap.org, máy chủ mà Nmap Project cho phép quét để học, hoặc máy lab của bạn.
- Liên kết: 4-1.

### 6-3 Leo thang đặc quyền và di chuyển ngang (C)
- Cốt lõi: ở mức khái niệm, sau khi có chỗ đứng ban đầu kẻ tấn công làm gì; leo thang trên Linux (sudo cấu hình sai, SUID, cron ghi được, kernel cũ) và Windows (dịch vụ sai quyền, mật khẩu trong file); di chuyển ngang (dùng lại credential); phòng thủ: quyền tối thiểu, phân vùng, không dùng chung mật khẩu admin (Windows LAPS), giám sát.
- Bài toán: từ một webshell chạy dưới quyền www-data, liệt kê các đường leo thang có thể có trên một server cấu hình sai và biện pháp chặn từng đường.
- Sơ đồ: đường đi của kẻ tấn công trong mạng và điểm chặn.
- Thực hành: phòng lab Linux privilege escalation trên TryHackMe.
- Liên kết: 1-3.

## Tầng 7. Thực chiến và nghề
Các mục 7-1 đến 7-3 dùng pill `case`, dài 1.800–2.800 từ, 2–3 sơ đồ. Khối problem là phần mở rộng để người đọc tự làm.

### 7-1 Case: Đánh giá bảo mật một ứng dụng thương mại điện tử (A)
- Threat model; kiểm tra theo ASVS; các phát hiện điển hình (IDOR trên đơn hàng, race condition mã giảm giá, upload, XSS ở đánh giá sản phẩm, bucket cấu hình sai); xếp hạng rủi ro; lộ trình khắc phục 30, 60, 90 ngày.
- Sơ đồ: kiến trúc có ranh giới tin cậy; bảng rủi ro.
- Problem: thêm tính năng ví điểm thưởng, tự đánh giá.

### 7-2 Case: Ứng phó vụ lộ dữ liệu khách hàng (C)
- Kịch bản: dữ liệu 500.000 khách hàng bị rao bán. Điều tra (log, tìm nguồn rò rỉ, ví dụ file backup để public), ngăn chặn, thông báo theo quy định về bảo vệ dữ liệu cá nhân (Nghị định 13/2023/NĐ-CP và Luật Bảo vệ dữ liệu cá nhân 2025 có hiệu lực từ 1/1/2026; ghi thời hạn thông báo là 72 giờ theo Nghị định 13 và nhắc đối chiếu văn bản hiện hành), truyền thông, khắc phục, bài học.
- Sơ đồ: dòng thời gian ứng phó; luồng rò rỉ.
- Problem: lập kế hoạch diễn tập.
- Liên kết: SD 6-4, 5-3.

### 7-3 Case: Thiết kế bảo mật cho ví điện tử (C)
- Xác thực nhiều lớp, thiết bị tin cậy, xác nhận giao dịch trên thiết bị, hạn mức giao dịch, phát hiện gian lận theo luật và điểm rủi ro, chống race khi trừ tiền, mã hóa, HSM và KMS, PCI DSS ở mức khái niệm khi xử lý thẻ, nhật ký bất biến, phân tách quyền nội bộ.
- Sơ đồ: kiến trúc có các lớp kiểm soát; luồng một giao dịch.
- Problem: thêm tính năng thanh toán bằng mã QR.

### 7-4 Lộ trình nghề bảo mật cho developer (A)
- Các hướng (AppSec là đường hợp lý nhất cho người đang viết code; SOC; pentest; cloud security); kỹ năng nền; lab, CTF, bug bounty (đọc kỹ chính sách từng chương trình); chứng chỉ (CompTIA Security+, CEH, OSCP, CySA+, AWS Security Specialty) và giá trị thực tế của từng loại; portfolio (writeup, báo cáo mẫu); không ghi lương cụ thể.
- Bài toán: kế hoạch 6 tháng cho dev web 1 năm kinh nghiệm chuyển sang AppSec.
- Sơ đồ: các nhánh nghề và điểm xuất phát.
- Dùng pill `core`, độ dài như mục lý thuyết.

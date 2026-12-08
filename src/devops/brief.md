# DevOps Roadmap: đề cương

Người đọc: developer Việt Nam 1–3 năm kinh nghiệm, đã từng deploy bằng tay (SSH vào server, chạy lệnh), muốn làm DevOps bài bản hoặc chuyển sang DevOps/SRE.
Code và cấu hình: bash, YAML (GitHub Actions, Kubernetes, Compose), Dockerfile, HCL (Terraform), PromQL. Hệ điều hành mẫu: Ubuntu 24.04 LTS. Cloud mẫu: AWS, vì tài liệu nhiều nhất; khi hợp lý thì nhắc rằng cloud trong nước cũng có dịch vụ tương đương. KHÔNG bịa giá: con số chi phí luôn ghi là giả định để minh họa, kèm lời nhắc tra bảng giá hiện hành.
Thực hành phải chạy được trên laptop (Docker, kind hoặc k3d, Terraform với provider local hoặc tài khoản AWS free tier) và nhắc rõ bước nào có thể phát sinh chi phí cloud.
Mỗi mục có khối `callout lab` "Thực hành" (xem CONVENTIONS mục 2).

Ký hiệu: Cốt lõi = phải có; Bài toán = gợi ý cho khối problem (có số); Sơ đồ = gợi ý; Thực hành = gợi ý khối lab; Liên kết = mục nên link (SD = System Design, Backend, Security: dùng href `../<slug>/index.html#t-x-y`).

## Tầng 1. Linux và nền tảng

### 1-1 DevOps là gì và đo bằng gì (A)
- Cốt lõi: vấn đề "dev ném code qua tường cho ops"; văn hóa CALMS (Culture, Automation, Lean, Measurement, Sharing); vòng đời plan, code, build, test, release, deploy, operate, monitor; bốn chỉ số DORA (deployment frequency, lead time for changes, change failure rate, thời gian khôi phục sau sự cố) và cách đo đơn giản; phân biệt DevOps, SRE, platform engineering; bản đồ roadmap.
- Bài toán: team 5 người deploy 2 tuần một lần bằng tay, mỗi lần 3 giờ, cứ 4 lần thì 1 lần lỗi phải sửa gấp. Tính DORA hiện tại và đặt mục tiêu cho 3 tháng tới.
- Sơ đồ: vòng đời DevOps; quy trình trước và sau khi tự động hóa.
- Thực hành: viết lại quy trình deploy hiện tại của chính bạn thành checklist, đánh dấu bước làm tay và bước dễ sai.
- Liên kết: SD 5-4.

### 1-2 Linux cho DevOps (A)
- Cốt lõi: cây thư mục (/etc, /var/log, /opt, /proc, /home); user, group, quyền (chmod, chown, sudo); process (ps, top hoặc htop, kill, signal); systemd (unit file, service, journalctl); quản lý gói (apt); ổ đĩa (df, du, mount, inode); bộ nhớ (free, page cache, OOM killer); giới hạn file descriptor (ulimit); cron và systemd timer.
- Bài toán: server 2 vCPU, 4 GB RAM, app chết mỗi đêm lúc 2 giờ. Đọc journalctl và dmesg thấy OOM killer giết app khi job backup chạy. Tính bộ nhớ và sửa (giới hạn bộ nhớ job, đổi giờ, thêm swap có kiểm soát, MemoryMax trong systemd).
- Sơ đồ: systemd quản lý vòng đời service; phân bổ RAM.
- Thực hành: viết unit systemd cho một app, tự khởi động lại khi crash, xem log bằng journalctl.
- Liên kết: Backend 7-1.

### 1-3 Shell scripting và dòng lệnh (A)
- Cốt lõi: bash: biến, điều kiện, vòng lặp, hàm, exit code, `set -euo pipefail`, trích dẫn biến; pipe và công cụ xử lý văn bản (grep, awk, sed, sort, uniq, cut, xargs); jq cho JSON; ssh (khóa, ~/.ssh/config, agent, tunnel), rsync; khi nào nên chuyển sang Python.
- Bài toán: từ access log Nginx 2 GB, tìm 10 IP gọi nhiều nhất và tỷ lệ lỗi 5xx theo giờ chỉ bằng dòng lệnh; ước thời gian chạy.
- Sơ đồ: chuỗi lệnh nối bằng pipe, dữ liệu thu nhỏ qua từng bước.
- Thực hành: script backup PostgreSQL có giữ lại 7 bản gần nhất và báo lỗi khi thất bại.
- Liên kết: 1-2.

### 1-4 Mạng cho DevOps (A)
- Cốt lõi: IP, subnet, CIDR (tính số địa chỉ), port, NAT; DNS (A, AAAA, CNAME, TXT, TTL, dig); TCP handshake, TIME_WAIT; firewall (ufw, nftables, security group); TLS và chứng chỉ Let's Encrypt; công cụ gỡ lỗi: ping, mtr, curl -v, dig, ss, nc, tcpdump; quy trình gỡ lỗi "không kết nối được" theo từng tầng.
- Bài toán: sau khi chuyển server, app báo timeout khi gọi database. Khoanh vùng theo thứ tự DNS, định tuyến, port, firewall, TLS, ứng dụng; lệnh dùng ở mỗi bước.
- Sơ đồ: cây quyết định gỡ lỗi kết nối.
- Thực hành: chia dải 10.0.0.0/16 thành subnet cho 3 tầng × 2 vùng sẵn sàng, ghi số địa chỉ mỗi subnet.
- Liên kết: SD 1-2.

### 1-5 Git nâng cao và chiến lược nhánh (A)
- Cốt lõi: mô hình dữ liệu của Git (commit, tree, blob, ref); merge và rebase; trunk-based và GitFlow; PR nhỏ và review; tag và semantic versioning; release branch và cherry-pick hotfix; Conventional Commits và tự sinh changelog; monorepo và polyrepo; lỡ commit secret thì làm gì (thu hồi secret trước, rồi mới xóa khỏi lịch sử).
- Bài toán: team 6 dev dùng GitFlow, tuần nào cũng xử lý conflict lớn, release mỗi tháng một lần. Lập kế hoạch chuyển sang trunk-based kèm feature flag.
- Sơ đồ: GitFlow đặt cạnh trunk-based.
- Thực hành: luyện rebase, cherry-pick và revert trên một repo thử.
- Liên kết: 3-1.

## Tầng 2. Container

### 2-1 Container hoạt động thế nào (A)
- Cốt lõi: container so với VM; namespace (pid, net, mnt, uts, ipc, user) và cgroup (giới hạn CPU, RAM); image gồm các layer và overlayfs; chuẩn OCI; containerd và runc; vì sao container không cách ly mạnh như VM.
- Bài toán: một server 8 GB chạy 6 container. Phân bổ RAM bằng giới hạn cgroup; điều gì xảy ra khi một container vượt giới hạn (bị OOMKilled) và khi không đặt giới hạn.
- Sơ đồ: chồng lớp VM và chồng lớp container; image gồm các layer.
- Thực hành: `docker run --memory=128m` với chương trình ăn RAM để thấy OOMKilled; xem namespace bằng `lsns`.
- Liên kết: SD 4-5.

### 2-2 Dockerfile tốt (A)
- Cốt lõi: multi-stage build; thứ tự layer để tận dụng cache (copy file khai báo dependency trước); chọn base image (slim, alpine và musl, distroless); .dockerignore; chạy bằng user không phải root; ENTRYPOINT và CMD, exec form, PID 1 và tín hiệu (tini hoặc `--init`); HEALTHCHECK; pin base image theo digest; quét lỗ hổng bằng Trivy.
- Bài toán: image Node.js nặng 1,2 GB, build mất 6 phút. Tối ưu xuống khoảng 150 MB và build lại có cache dưới 1 phút; giải thích từng bước giảm được bao nhiêu.
- Sơ đồ: multi-stage build.
- Thực hành: viết Dockerfile cho app TypeScript, so sánh kích thước bằng `docker images`.
- Liên kết: Backend 7-1.

### 2-3 Docker Compose cho môi trường dev và server nhỏ (A)
- Cốt lõi: service, network, volume, depends_on kết hợp healthcheck, file env, profiles; môi trường dev giống production; chạy production nhỏ bằng Compose trên VPS và giới hạn của cách này (một máy, không tự co giãn); sao lưu volume.
- Bài toán: dựng app, PostgreSQL, Redis và Nginx cho phần mềm bán hàng trên VPS 2 vCPU, 4 GB. Viết compose file và phân bổ tài nguyên cho từng service.
- Sơ đồ: các container, network và volume.
- Thực hành: viết compose.yaml chạy cả stack, kiểm tra thứ tự khởi động bằng healthcheck.
- Liên kết: 7-1.

### 2-4 Artifact, registry và version (A)
- Cốt lõi: build một lần, deploy nhiều nơi; tag image theo git SHA và semver, không dùng `latest` ở production; registry (Docker Hub, GHCR, ECR, Harbor); tag bất biến; promote cùng một image qua dev, staging, production; dọn image cũ bằng lifecycle policy; SBOM và ký image (giới thiệu, chi tiết ở Security 3-3).
- Bài toán: staging chạy đúng nhưng production lỗi vì `latest` đã trỏ sang bản khác. Thiết kế quy ước tag và luồng promote.
- Sơ đồ: build một lần, registry, ba môi trường.
- Thực hành: push image lên GHCR với tag là git SHA.
- Liên kết: Security 3-3.

## Tầng 3. CI/CD

### 3-1 Continuous Integration (B)
- Cốt lõi: pipeline lint, test, build, quét; GitHub Actions (workflow, job, step, runner, matrix, cache, artifact) và GitLab CI tương đương; quy tắc nhánh main luôn xanh; pipeline dưới 10 phút; chạy test song song; required checks và branch protection.
- Bài toán: pipeline mất 25 phút. Phân tích thời gian từng bước; dùng cache, chạy song song, chỉ chạy phần bị ảnh hưởng để còn khoảng 8 phút.
- Sơ đồ: pipeline có job chạy song song.
- Thực hành: viết workflow GitHub Actions cho app Node: cài, lint, test, build image.
- Liên kết: Backend 6-2.

### 3-2 Continuous Delivery và chiến lược release (B)
- Cốt lõi: continuous delivery và continuous deployment; các môi trường; rolling, blue-green, canary, feature flag; rollback và roll forward; migration database và thứ tự deploy; cổng phê duyệt; "không deploy chiều thứ Sáu" là triệu chứng của quy trình yếu.
- Bài toán: app 10 instance. So sánh chi phí và rủi ro của blue-green với canary; tính số request bị ảnh hưởng nếu bản lỗi chạy ở canary 5% trong 10 phút với 2.000 RPS.
- Sơ đồ: blue-green đặt cạnh canary.
- Thực hành: chuyển blue-green bằng tay với Nginx upstream và reload.
- Liên kết: SD 5-4.

### 3-3 GitOps (B)
- Cốt lõi: Git là nguồn sự thật của trạng thái hạ tầng và ứng dụng; deploy kiểu push và pull; Argo CD và Flux; tách repo cấu hình khỏi repo code; promote bằng PR; phát hiện drift; secret trong GitOps (Sealed Secrets, SOPS, External Secrets Operator).
- Bài toán: 3 môi trường × 8 service, có người sửa thẳng production bằng `kubectl edit`. Thiết kế cấu trúc repo và quy trình để việc đó không còn cần thiết và bị phát hiện.
- Sơ đồ: CI build image, cập nhật repo cấu hình, Argo CD đồng bộ vào cluster.
- Thực hành: cài Argo CD trên kind hoặc k3d, đồng bộ một app từ repo Git.
- Liên kết: 4-5.

### 3-4 Bảo mật pipeline (B)
- Cốt lõi: secret trong CI (không in ra log, giới hạn phạm vi); OIDC từ GitHub Actions sang AWS thay cho access key dài hạn; quyền tối thiểu cho GITHUB_TOKEN; pin action theo commit SHA; PR từ fork; rủi ro của runner tự host; quét secret, dependency và image trong pipeline; ký artifact.
- Bài toán: một access key AWS bị in ra log CI công khai. Các bước phản ứng theo thứ tự, rồi thiết kế lại để không còn key dài hạn.
- Sơ đồ: OIDC federation giữa GitHub Actions và AWS IAM.
- Thực hành: cấu hình IAM role tin OIDC của GitHub cho một repo và một nhánh.
- Liên kết: Security 3-2, Security 3-3.

## Tầng 4. Kubernetes

### 4-1 Kiến trúc Kubernetes (B)
- Cốt lõi: vì sao cần orchestrator; control plane (API server, etcd, scheduler, controller manager) và node (kubelet, kube-proxy, container runtime); mô hình khai báo và vòng lặp reconcile; pod; namespace; kubectl cơ bản; khi nào KHÔNG cần Kubernetes.
- Bài toán: công ty có 4 service trên 6 VM. So sánh công sức và chi phí vận hành Kubernetes managed với Compose; ra quyết định có lý do.
- Sơ đồ: control plane và node; vòng lặp reconcile.
- Thực hành: dựng cluster bằng kind hoặc k3d, chạy và xóa pod để thấy controller tạo lại.
- Liên kết: SD 4-5.

### 4-2 Workload, probe và tài nguyên (B)
- Cốt lõi: Deployment và ReplicaSet, StatefulSet, DaemonSet, Job và CronJob; rolling update (maxSurge, maxUnavailable); liveness, readiness, startup probe; requests và limits, QoS class, CPU throttling, OOMKilled; PodDisruptionBudget; dừng pod êm (terminationGracePeriodSeconds, preStop).
- Bài toán: node 4 vCPU, 16 GB; pod request 500m CPU và 1 GiB. Tính số pod mỗi node sau khi trừ phần dành cho hệ thống, số node cho 30 pod; chuyện gì xảy ra khi limit CPU đặt quá thấp.
- Sơ đồ: rolling update; scheduler xếp pod theo requests.
- Thực hành: viết Deployment có đủ probe và tài nguyên, quan sát rolling update.
- Liên kết: Backend 7-1.

### 4-3 Mạng trong Kubernetes (B)
- Cốt lõi: mạng phẳng giữa các pod, CNI; Service (ClusterIP, NodePort, LoadBalancer) và DNS nội bộ; Ingress và Gateway API; ingress controller (ingress-nginx, Traefik); TLS bằng cert-manager; NetworkPolicy chặn mặc định.
- Bài toán: đưa 3 service ra internet dưới một domain theo path, có TLS; database chỉ nhận kết nối từ app. Viết manifest.
- Sơ đồ: Internet, load balancer, ingress, service, pod.
- Thực hành: cài ingress controller trên kind và định tuyến 2 app.
- Liên kết: SD 3-1.

### 4-4 Cấu hình, secret và lưu trữ (B)
- Cốt lõi: ConfigMap; Secret (base64 không phải mã hóa; bật mã hóa etcd, dùng External Secrets hoặc Vault); PersistentVolume, PersistentVolumeClaim, StorageClass, access mode; StatefulSet cho database và lý do thường nên dùng database managed; sao lưu volume (Velero).
- Bài toán: team 3 người phân vân chạy PostgreSQL trong Kubernetes hay dùng RDS. So sánh công vận hành, rủi ro và chi phí.
- Sơ đồ: pod, PVC, PV, ổ đĩa.
- Thực hành: mount ConfigMap và Secret vào pod, đổi ConfigMap và quan sát.
- Liên kết: Security 4-4.

### 4-5 Helm, Kustomize và tự co giãn (B)
- Cốt lõi: đóng gói manifest bằng Helm (chart, values, release) và Kustomize (base, overlay); HPA theo CPU và metric tùy chỉnh; VPA; Cluster Autoscaler và Karpenter; KEDA cho hàng đợi; scale về 0.
- Bài toán: lưu lượng 11h–13h tăng gấp 5. Thiết kế HPA (min, max, CPU mục tiêu 60%), tính số pod và node lúc cao điểm, thời gian cần để co giãn xong.
- Sơ đồ: HPA và cluster autoscaler phối hợp.
- Thực hành: viết Helm chart cho app, cài HPA, tạo tải và quan sát.
- Liên kết: SD 5-6.

## Tầng 5. Cloud và Infrastructure as Code

### 5-1 Mạng cloud: region, AZ, VPC (C)
- Cốt lõi: region và availability zone; VPC, subnet public và private, route table, internet gateway, NAT gateway và chi phí của nó; security group và NACL; VPC peering và VPC endpoint; bastion so với SSM Session Manager; thiết kế 3 tầng.
- Bài toán: thiết kế VPC cho app web và database trải trên 2 AZ: chia CIDR, bảng route, security group; ước chi phí NAT gateway (đơn giá ghi là giả định) và cách giảm bằng VPC endpoint cho S3.
- Sơ đồ: VPC 2 AZ × 3 tầng subnet.
- Thực hành: vẽ thiết kế trên giấy rồi tạo VPC bằng Terraform hoặc console (nhắc NAT gateway tính tiền theo giờ).
- Liên kết: 1-4.

### 5-2 Dịch vụ cloud cốt lõi và cách chọn (C)
- Cốt lõi: compute (VM, container managed như ECS Fargate, Kubernetes managed như EKS, serverless như Lambda); database managed (RDS); object storage (S3); CDN; DNS; queue (SQS); mô hình giá (on-demand, cam kết dài hạn, spot); cloud quốc tế và cloud trong nước (vị trí lưu dữ liệu, độ trễ, hóa đơn VND, hỗ trợ). Không bịa giá.
- Bài toán: app 5.000 người dùng mỗi ngày. Chọn giữa VPS, ECS Fargate và EKS; lập bảng chi phí theo đơn vị (đơn giá ghi là giả định, hướng dẫn cách tra).
- Sơ đồ: phổ từ tự quản lý đến managed hoàn toàn.
- Thực hành: lập dự toán bằng AWS Pricing Calculator.
- Liên kết: SD 6-3.

### 5-3 Infrastructure as Code với Terraform (C)
- Cốt lõi: vì sao IaC; Terraform: provider, resource, variable, output, state (remote state và khóa state), plan và apply, module, môi trường tách thư mục so với workspace; drift; import tài nguyên có sẵn; OpenTofu; Pulumi và CDK là lựa chọn khác; state có thể chứa secret nên phải bảo vệ.
- Bài toán: 3 môi trường dev, staging, production giống nhau. Thiết kế cấu trúc repo Terraform, module dùng chung, quy trình plan trong PR và apply sau khi duyệt.
- Sơ đồ: code, plan, apply, state và cloud.
- Thực hành: viết Terraform tạo S3 bucket và cấu hình remote state.
- Liên kết: 5-1.

### 5-4 Quản lý cấu hình và hạ tầng bất biến (C)
- Cốt lõi: hạ tầng sửa tại chỗ và hạ tầng bất biến; Ansible (inventory, playbook, tính idempotent, role); cloud-init; dựng image sẵn bằng Packer; "pets và cattle"; khi nào Ansible vẫn đáng dùng (VPS, máy chủ tại chỗ, thiết bị).
- Bài toán: 12 VPS cấu hình bằng tay, sau 2 năm mỗi máy một kiểu. Kế hoạch đưa về Ansible và chuẩn hóa từng bước.
- Sơ đồ: sửa tại chỗ đặt cạnh thay mới.
- Thực hành: playbook cài Nginx, tạo user deploy, bật ufw; chạy hai lần để thấy tính idempotent.
- Liên kết: Security 4-1.

### 5-5 IAM và quyền tối thiểu trên cloud (C)
- Cốt lõi: user, group, role, policy JSON, principal; không dùng tài khoản root, bật MFA; role cho workload (instance profile, IRSA hoặc EKS Pod Identity); quyền tối thiểu và cách thu hẹp dần (IAM Access Analyzer); tách account theo môi trường bằng AWS Organizations; audit bằng CloudTrail.
- Bài toán: app cần đọc một bucket S3 và gửi vào một hàng đợi SQS. Viết policy tối thiểu; chỉ ra 3 vấn đề của policy `"Action": "*"`.
- Sơ đồ: workload assume role để lấy quyền tạm thời.
- Thực hành: viết policy và kiểm tra bằng IAM Policy Simulator.
- Liên kết: Security 4-2.

## Tầng 6. Vận hành

### 6-1 Monitoring với Prometheus và Grafana (C)
- Cốt lõi: mô hình pull, exporter (node_exporter, postgres_exporter); kiểu metric (counter, gauge, histogram, summary); PromQL cơ bản (rate, sum by, histogram_quantile); cardinality; USE cho tài nguyên và RED cho service; dashboard tốt; lưu trữ dài hạn.
- Bài toán: viết PromQL cho tỷ lệ lỗi 5xx và p95 latency theo endpoint; ước số time series với 20 endpoint × 5 status × 10 pod × số bucket histogram.
- Sơ đồ: Prometheus scrape, lưu, Grafana và Alertmanager.
- Thực hành: chạy Prometheus, Grafana và node_exporter bằng Compose, dựng một dashboard.
- Liên kết: SD 5-3, Backend 7-2.

### 6-2 Logging tập trung (C)
- Cốt lõi: thu log từ stdout bằng agent (Fluent Bit, Vector, Grafana Alloy); nơi lưu (Loki, Elasticsearch hoặc OpenSearch); log có cấu trúc; thời gian lưu và chi phí; lấy mẫu; dữ liệu cá nhân trong log; truy vấn.
- Bài toán: 30 pod sinh 50 GB log mỗi ngày. So sánh dung lượng lưu 30 ngày giữa các cách, đề xuất giảm (hạ log level, bỏ log health check, thời gian lưu theo loại log).
- Sơ đồ: đường đi của log từ pod tới nơi truy vấn.
- Thực hành: chạy Loki và Grafana, truy vấn bằng LogQL.
- Liên kết: Backend 6-3.

### 6-3 Alerting và on-call (C)
- Cốt lõi: cảnh báo theo triệu chứng người dùng thấy, không theo nguyên nhân; cảnh báo theo SLO và burn rate; mức độ (gọi người ngay hay tạo ticket); runbook cho mỗi cảnh báo; chống cảnh báo nhiễu (for, grouping, inhibition); lịch trực bền vững.
- Bài toán: team nhận 200 cảnh báo mỗi tuần, 90% không cần làm gì. Kế hoạch cắt giảm; viết 2 cảnh báo burn rate cho SLO 99,9%.
- Sơ đồ: Alertmanager định tuyến cảnh báo.
- Thực hành: viết một alert rule kèm runbook mẫu.
- Liên kết: SD 5-1.

### 6-4 Xử lý sự cố và postmortem (C)
- Cốt lõi: vai trò khi có sự cố (người chỉ huy, người liên lạc, người xử lý); mức nghiêm trọng; giảm thiệt hại trước, tìm nguyên nhân sau (ưu tiên rollback); kênh liên lạc và trang trạng thái; postmortem không đổ lỗi; 5 whys và giới hạn của nó; hành động khắc phục có người chịu trách nhiệm; diễn tập (game day).
- Bài toán: dựng dòng thời gian sự cố database đầy ổ đĩa lúc 20 giờ ngày 11/11 từ log và tin nhắn, tính thời gian phát hiện và khắc phục, viết postmortem.
- Sơ đồ: dòng thời gian sự cố.
- Thực hành: viết mẫu postmortem và tổ chức một buổi diễn tập 30 phút.
- Liên kết: SD 5-1.

### 6-5 Backup, khôi phục và diễn tập (B)
- Cốt lõi: RPO và RTO; quy tắc 3-2-1 (và biến thể 3-2-1-1-0); backup logic (pg_dump) và vật lý (pg_basebackup); WAL archiving và khôi phục về thời điểm (PITR); snapshot volume; backup bất biến chống ransomware (object lock); mã hóa backup; kiểm tra bằng khôi phục thật định kỳ.
- Bài toán: database 200 GB, RPO 15 phút, RTO 2 giờ. Chọn phương án, tính dung lượng lưu 30 ngày và thời gian khôi phục ước tính.
- Sơ đồ: base backup cộng WAL thành khôi phục về thời điểm.
- Thực hành: pg_dump và pg_restore, đo thời gian khôi phục.
- Liên kết: SD 5-5.

## Tầng 7. Dự án thực chiến
Các mục 7-1 đến 7-3 dùng pill `case`, dài 1.800–2.800 từ, 2–3 sơ đồ. Thứ tự: bối cảnh và yêu cầu, sơ đồ tổng thể, dựng từng phần có file cấu hình thật, kiểm tra, vận hành, chi phí, mở rộng. Khối problem là phần mở rộng để người đọc tự làm.

### 7-1 Dự án: Một VPS, Docker Compose, Nginx, TLS và CI/CD (A)
- Bối cảnh công ty nhỏ: VPS Ubuntu, hardening cơ bản, Docker Compose, Nginx reverse proxy và Let's Encrypt, GitHub Actions build image đẩy lên GHCR rồi deploy qua SSH, deploy gần như không gián đoạn, backup database lên object storage, giám sát tối thiểu (Uptime Kuma, node_exporter).
- Sơ đồ: toàn cảnh; luồng deploy.
- Problem: thêm môi trường staging trên cùng VPS.
- Liên kết: 2-3, 3-1, Security 4-1.

### 7-2 Dự án: Đưa ứng dụng lên Kubernetes bằng GitOps (B)
- Cluster managed (EKS hoặc GKE) hoặc k3s tự dựng; namespace theo môi trường; Helm chart; ingress và cert-manager; External Secrets; Argo CD; HPA; kube-prometheus-stack; release canary (giới thiệu Argo Rollouts).
- Sơ đồ: toàn cảnh cluster; luồng từ commit đến production.
- Problem: checklist để thêm một service mới trong 1 giờ.
- Liên kết: Tầng 4, 3-3.

### 7-3 Dự án: Hạ tầng AWS bằng Terraform và ước chi phí (C)
- VPC 2 AZ, ALB, ECS Fargate, RDS Multi-AZ, S3 và CloudFront, Secrets Manager, CloudWatch; module Terraform; pipeline plan và apply; bảng ước chi phí (đơn giá là giả định, cách tra); các bước tối ưu.
- Sơ đồ: kiến trúc AWS; cấu trúc module.
- Problem: giảm chi phí 30% mà không giảm độ tin cậy.
- Liên kết: Tầng 5, SD 6-3.

### 7-4 Platform engineering, FinOps và nghề DevOps/SRE (A)
- Internal developer platform, golden path, self-service (giới thiệu Backstage); FinOps (gắn tag chi phí, báo chi phí cho từng team, chỉnh cỡ tài nguyên); lộ trình nghề từ sysadmin hoặc developer sang DevOps, SRE, platform; chứng chỉ (AWS Solutions Architect Associate, CKA) giúp được gì; câu hỏi phỏng vấn hay gặp. Không ghi mức lương cụ thể.
- Bài toán: kế hoạch 3 tháng xây golden path cho 10 developer.
- Sơ đồ: platform nằm giữa developer và hạ tầng.
- Dùng pill `core`, độ dài như mục lý thuyết.

# Tech Lead Roadmap: đề cương

Người đọc: senior developer Việt Nam 4–8 năm kinh nghiệm, sắp lên hoặc vừa lên tech lead (dẫn dắt kỹ thuật cho một team 4–10 người), cũng hữu ích cho người đang nhắm tới staff engineer hoặc engineering manager. Đã vững kỹ thuật; điều còn thiếu là dẫn dắt người khác, ra quyết định khi không đủ thông tin, giao hàng đúng hẹn và ảnh hưởng tới người không báo cáo cho mình.
Đầu vào tối thiểu: đã từng thiết kế một tính năng lớn, review code thường xuyên, xử lý sự cố production. Nếu còn yếu thì làm bài tự đánh giá ở mục 1-3 trước và học bù ở các roadmap kỹ thuật.
Bối cảnh ví dụ xuyên suốt: một công ty sản phẩm SaaS bán hàng cho cửa hàng nhỏ (cùng bối cảnh với roadmap Backend), khoảng 60 kỹ sư chia 8 team. Người đọc là tech lead của team "Đơn hàng và thanh toán": 7 người (2 senior, 3 mid, 1 junior, 1 QA), làm việc với 1 product manager, 1 designer, và các team Hạ tầng, Dữ liệu, Mobile. Có tình huống phụ ở công ty outsource làm cho khách Nhật và khách Mỹ, vì đây là môi trường của nhiều developer Việt Nam.

## Quy tắc riêng (bắt buộc, ưu tiên hơn CONVENTIONS nếu khác)
- Đây là roadmap về con người và quyết định, nhưng vẫn giữ độ chính xác như các roadmap kỹ thuật: mỗi lời khuyên phải cụ thể đến mức làm được ngay (mẫu câu nói, mẫu tài liệu, checklist, con số), không viết chung chung kiểu "hãy giao tiếp tốt".
- Khối `problem` là một tình huống có số liệu (số người, sprint, tốc độ, số sự cố, ngày hạn, số giờ) và lời giải theo bước: làm rõ, phân tích bằng số, phương án và đánh đổi, quyết định, cách truyền đạt. Ít nhất một bước có phép tính.
- Khối `callout lab` "Thực hành" là bài tập làm trên công việc thật của người học hoặc tình huống mẫu: viết một tài liệu, chuẩn bị một buổi 1-1, đo một chỉ số của team, tập một cuộc nói chuyện khó với bạn đồng nghiệp. Dòng "Cần: ..." ghi thứ cần chuẩn bị (ví dụ: lịch sử Jira 3 tháng, một design doc cũ, 45 phút, một người tập cùng). Icon `i-target`. Bước cuối là kết quả mong đợi (ví dụ: bản nháp 1 trang đã gửi cho 2 người góp ý).
- Thêm khối mẫu khi phù hợp: mẫu câu nói hoặc mẫu tài liệu đặt trong `<pre><code>` (nhớ escape `<`). Mẫu câu viết bằng tiếng Việt tự nhiên, xưng hô công sở ("anh/chị", "mình", "bạn" tùy ngữ cảnh).
- Không bịa nghiên cứu, số liệu khảo sát hay trích dẫn. Khái niệm có tác giả thì ghi tên tác giả và sách (ví dụ: bốn archetype của staff engineer theo Will Larson; DORA metrics từ nhóm nghiên cứu DORA và sách Accelerate; SPACE framework; Team Topologies của Matthew Skelton và Manuel Pais; mô hình SBI của Center for Creative Leadership; Radical Candor của Kim Scott; khung chiến lược của Richard Rumelt). Không ghi lương, không ghi tên công ty Việt Nam cụ thể.
- Văn hóa Việt Nam là bối cảnh thật: ngại nói thẳng, tôn trọng thứ bậc, "dĩ hòa vi quý", sợ mất mặt khi bị góp ý trước đám đông; khách Nhật coi trọng báo cáo, liên lạc, thảo luận (hō-ren-sō) và chất lượng tài liệu; khách Mỹ coi trọng chủ động và nói thẳng. Nói những điều này như xu hướng, tránh định kiến.
- Liên kết sang roadmap kỹ thuật khi nội dung chạm tới kỹ thuật (ADR ở SD 7-2, postmortem ở DO 6-4, chiến lược kiểm thử ở BE 6-1).
- Sơ đồ ở roadmap này hay dùng: ma trận 2×2 (vẽ bằng zone và node), timeline (trục `line.axis`, khối `rect.bar`), sơ đồ người và quan hệ (node icon `i-user`, `i-users`), biểu đồ số liệu (burn-up, cycle time). Icon gợi ý: `i-users`, `i-user`, `i-chat` (trao đổi), `i-compass` (định hướng, chiến lược), `i-target`, `i-calendar`, `i-doc`, `i-chart`, `i-flag`.

Ký hiệu: Cốt lõi = phải có; Bài toán = gợi ý cho khối problem; Sơ đồ = gợi ý 1–2 sơ đồ; Thực hành = gợi ý khối lab; Liên kết = mục nên link; Thời lượng = giá trị ghi vào pill. Viết tắt roadmap khác: SD = system-design, BE = backend, DO = devops, SEC = security, AI = ai-engineering, DE = data-engineering. Href dạng `../system-design/index.html#t-7-2`.

## Tầng 1. Từ senior lên tech lead

### 1-1 Tech lead là ai (D)
- Thời lượng: 75 phút.
- Cốt lõi: tech lead, engineering manager, staff engineer, architect, team lead: trách nhiệm và đầu ra của từng vai trò; tech lead là vai trò chứ không chỉ là chức danh; các trục trách nhiệm: định hướng kỹ thuật, chất lượng, giao hàng, con người, giao tiếp; bốn archetype của staff engineer theo Will Larson (tech lead, architect, solver, right hand) và vì sao vai trò khác nhau theo công ty; tech lead còn code bao nhiêu (thường 30–60% tùy cỡ team) và code gì (việc không chặn người khác); ma trận ai quyết định gì giữa TL, EM, PM (RACI ở mức đơn giản).
- Bài toán: team 7 người, công ty chưa có EM, sếp nói "em làm tech lead nhé". Liệt kê 12 việc đang không ai làm (từ danh sách cho sẵn), phân vào TL, PM, sếp; ước lượng số giờ mỗi tuần TL cần cho các việc đó và còn lại bao nhiêu giờ code.
- Sơ đồ: các vai trò trên hai trục con người và kỹ thuật; phân bổ thời gian tuần của TL.
- Thực hành: viết "bản mô tả vai trò" 1 trang cho vị trí của chính bạn (trách nhiệm, quyền quyết định, chỉ số thành công), gửi sếp để thống nhất.
- Liên kết: SD 7-4, 8-6.

### 1-2 Chuyển đổi tư duy: từ làm giỏi sang làm cho team giỏi (D)
- Thời lượng: 75 phút.
- Cốt lõi: đo bản thân bằng đầu ra của team chứ không bằng số dòng code; cái bẫy "tự làm cho nhanh"; đòn bẩy: việc gì chỉ TL làm được; lịch của maker và lịch của manager, gom họp, giữ khối thời gian tập trung; quản lý sự chú ý: hộp thư, chat, ngắt quãng; 30/60/90 ngày đầu: nghe, hiểu hệ thống và con người, thắng nhỏ, rồi mới đổi lớn; cảm giác mất năng suất và hội chứng kẻ mạo danh là bình thường; tìm người cố vấn.
- Bài toán: tuần đầu làm TL, lịch có 19 giờ họp, 23 tin nhắn cần trả lời mỗi ngày, bạn vẫn nhận 2 ticket lớn. Sắp lại lịch tuần (40 giờ) theo mức đòn bẩy; tính số giờ tập trung còn lại trước và sau.
- Sơ đồ: lịch tuần trước và sau khi sắp lại; đường cong năng suất cá nhân và năng suất team trong 90 ngày.
- Thực hành: ghi lại thời gian của bạn trong 5 ngày theo 6 nhóm việc, phân loại theo đòn bẩy, chọn 3 việc ngừng làm hoặc giao lại.
- Liên kết: 5-2.

### 1-3 Nền kỹ thuật một tech lead phải giữ (D)
- Thời lượng: 90 phút.
- Cốt lõi: tech lead không cần giỏi nhất mọi mảng nhưng phải đủ để: đánh giá thiết kế, review code quan trọng, dẫn xử lý sự cố, ước lượng, nói chuyện với team khác; danh sách năng lực kỹ thuật tối thiểu (thiết kế hệ thống, database, quan sát hệ thống, bảo mật cơ bản, CI/CD, chi phí cloud); bản đồ hệ thống của team (service, dữ liệu, phụ thuộc, điểm yếu); bus factor; giữ tay nghề khi code ít đi (tự làm spike, pair, trực on-call); bài tự đánh giá có link tới các roadmap kỹ thuật.
- Bài toán: hệ thống của team có 9 service; với bảng "ai hiểu service nào" cho sẵn, tính bus factor từng service, chỉ ra 3 service rủi ro nhất và kế hoạch chia sẻ kiến thức trong 2 tháng.
- Sơ đồ: bản đồ hệ thống của team với service, database, phụ thuộc ngoài; ma trận người và service.
- Thực hành: vẽ bản đồ hệ thống của team bạn ở mức C4 container, đánh dấu điểm yếu và người nắm; làm bài tự đánh giá 12 năng lực và chọn 2 mục học bù trong quý.
- Liên kết: SD 7-1, SD 7-2, SD 5-3, DO 6-4, SEC 3-1.

### 1-4 Hiểu business và sản phẩm (D)
- Thời lượng: 90 phút.
- Cốt lõi: công ty kiếm tiền thế nào; chỉ số sản phẩm và kinh doanh (doanh thu định kỳ, tỉ lệ rời bỏ, chi phí có khách, LTV, tỉ lệ chuyển đổi) ở mức hiểu và dùng; liên hệ việc kỹ thuật với chỉ số; đọc roadmap sản phẩm và đặt câu hỏi; làm việc với PM: ai quyết "làm gì", ai quyết "làm thế nào", và vùng chồng lấn; nói chi phí kỹ thuật bằng ngôn ngữ kinh doanh; đề xuất ý tưởng sản phẩm từ hiểu biết kỹ thuật.
- Bài toán: PM muốn làm tính năng mới ước tính 8 tuần; bạn muốn dành 4 tuần sửa lỗi thanh toán đang làm 1,2% giao dịch thất bại. Với giá trị đơn trung bình, số giao dịch tháng và tỉ lệ khách bỏ đi khi lỗi cho sẵn, tính doanh thu mất mỗi tháng và trình bày đề xuất bằng số.
- Sơ đồ: cây chỉ số từ doanh thu xuống các chỉ số kỹ thuật; vùng trách nhiệm của TL và PM.
- Thực hành: vẽ cây chỉ số cho sản phẩm của bạn, gắn 3 việc kỹ thuật đang làm vào nhánh mà chúng tác động; hỏi PM 5 câu về mục tiêu quý.
- Liên kết: 6-3, SD 6-3.

## Tầng 2. Định hướng kỹ thuật

### 2-1 Viết design doc và RFC (D)
- Thời lượng: 100 phút.
- Cốt lõi: vì sao viết: nghĩ rõ, nhận góp ý sớm, lưu lại lý do; khi nào cần (thay đổi khó đảo ngược, ảnh hưởng nhiều team, ước tính trên 2 tuần) và khi nào không; cấu trúc: bối cảnh, mục tiêu và ngoài phạm vi, đề xuất, các phương án đã cân nhắc, đánh đổi, rủi ro, kế hoạch triển khai và rollback, câu hỏi mở; viết cho người đọc bận; quy trình review: ai review, thời hạn, họp review khi nào; nhận góp ý không phòng thủ; giúp người khác viết doc tốt.
- Bài toán: team cần chuyển cách tính phí vận chuyển từ tính trong code sang service riêng. Với yêu cầu và ràng buộc cho sẵn, viết dàn ý doc 1 trang, 3 phương án và bảng đánh đổi; ước lượng thời gian review cần thiết khi có 4 team liên quan.
- Sơ đồ: vòng đời một RFC từ nháp tới quyết định; cấu trúc doc dạng khối.
- Thực hành: lấy một quyết định kỹ thuật sắp tới của team, viết design doc theo mẫu (mẫu trong bài), gửi cho 2 người review với câu hỏi cụ thể bạn muốn họ trả lời.
- Liên kết: SD 7-1, SD 7-2, 2-2.

### 2-2 Ra quyết định kỹ thuật (D)
- Thời lượng: 90 phút.
- Cốt lõi: quyết định cửa một chiều và cửa hai chiều (khó đảo ngược hay dễ đảo ngược) và tốc độ phù hợp; ai quyết: tự quyết, hỏi ý kiến rồi quyết, đồng thuận, bỏ phiếu; ma trận quyết định có trọng số; ghi lại bằng ADR; "không đồng ý nhưng cam kết" (disagree and commit) và văn hóa Việt Nam ngại phản đối; quyết định khi thiếu thông tin: đặt hạn, nêu giả định, điểm xem lại; tránh "phân tích tê liệt"; thiên lệch nhận thức thường gặp (chi phí chìm, mới lạ hấp dẫn, thiên kiến xác nhận).
- Bài toán: chọn hàng đợi cho hệ thống thông báo giữa 3 phương án; dùng ma trận 5 tiêu chí có trọng số với điểm cho sẵn để tính tổng; chỉ ra quyết định đổi thế nào khi trọng số "team đã quen" tăng; phân loại đây là cửa một chiều hay hai chiều.
- Sơ đồ: ma trận 2×2 tác động và khả năng đảo ngược; ma trận quyết định có trọng số.
- Thực hành: viết ADR cho một quyết định team đã làm trong 6 tháng qua (bối cảnh, quyết định, hệ quả), ghi giả định và ngày xem lại.
- Liên kết: SD 7-2, SD 1-1.

### 2-3 Chiến lược và tầm nhìn kỹ thuật (D)
- Thời lượng: 90 phút.
- Cốt lõi: chiến lược khác kế hoạch và khác danh sách mong muốn; khung chiến lược của Richard Rumelt: chẩn đoán, chính sách định hướng, hành động nhất quán; tầm nhìn kỹ thuật 1–2 năm viết ở dạng mô tả trạng thái tương lai; tech radar (áp dụng, thử, đánh giá, ngừng); nguyên tắc kỹ thuật của team; liên kết chiến lược kỹ thuật với mục tiêu kinh doanh; thu thập ý kiến trước khi viết; chiến lược tốt nói "không" với điều gì.
- Bài toán: team có 14 vấn đề kỹ thuật (danh sách cho sẵn, có số sự cố và giờ công mất). Gom nhóm, viết chẩn đoán 3 câu, chọn chính sách định hướng và 4 hành động cho năm; tính phần trăm giờ công mất được giải quyết.
- Sơ đồ: ba phần của chiến lược; tech radar bốn vòng.
- Thực hành: viết bản chiến lược kỹ thuật 1 trang cho team theo khung Rumelt và một tech radar 12 mục; trình bày 10 phút với team và ghi lại phản đối.
- Liên kết: 2-4, 7-1.

### 2-4 Nợ kỹ thuật: đo, ưu tiên và thuyết phục (D)
- Thời lượng: 90 phút.
- Cốt lõi: nợ kỹ thuật theo phép ẩn dụ của Ward Cunningham và các loại nợ (cố ý, vô ý; thận trọng, liều lĩnh); nợ chỉ đáng trả khi nó tính "lãi" (làm chậm tính năng, gây sự cố, làm người mới khó vào); đo lãi: thời gian làm tính năng trong vùng code, số sự cố, thời gian onboarding; sổ nợ kỹ thuật; ưu tiên theo lãi và chi phí trả; các cách trả: ngân sách cố định mỗi sprint, trả kèm tính năng gần đó, dự án riêng; trình bày với PM và lãnh đạo bằng số.
- Bài toán: module thanh toán: 6 sự cố/quý, mỗi sự cố tốn khoảng 10 giờ công; mỗi tính năng chạm vào module tốn gấp 1,8 lần; ước tính tái cấu trúc 6 tuần cho 2 người. Tính thời gian hoàn vốn và viết đề xuất.
- Sơ đồ: biểu đồ cột giờ công mất theo loại nợ; ma trận lãi và chi phí trả.
- Thực hành: lập sổ nợ kỹ thuật 10 mục cho team (mô tả, lãi đo được, chi phí, người chịu ảnh hưởng), chọn 2 mục đề xuất cho quý sau.
- Liên kết: 8-2, BE 6-4.

### 2-5 Thay đổi lớn: migration và kiến trúc tiến hóa (D)
- Thời lượng: 90 phút.
- Cốt lõi: migration là dự án con người nhiều hơn kỹ thuật; các giai đoạn: chứng minh khả thi, làm với một khách hàng nội bộ đầu tiên, làm hàng loạt, dọn dẹp phần cũ; đo tiến độ bằng số phần đã chuyển chứ không bằng cảm giác; strangler fig, chạy song song và so sánh kết quả, feature flag; giữ team khác hợp tác (làm cho họ dễ, cung cấp công cụ, hạn chót có lý do); tránh migration bỏ dở (hai hệ thống cùng sống mãi); quyết định dừng.
- Bài toán: chuyển 120 endpoint từ framework cũ sang mới, team 7 người vẫn phải giao tính năng. Lập kế hoạch 3 giai đoạn, tính tốc độ cần (endpoint/tuần) để xong trong 2 quý với 30% năng lực, chỉ số theo dõi và điều kiện dừng.
- Sơ đồ: biểu đồ burn-down của migration với giai đoạn; strangler fig.
- Thực hành: viết kế hoạch migration 1 trang cho một thay đổi lớn đang hoặc sắp có ở team, gồm chỉ số tiến độ và tiêu chí xong.
- Liên kết: SD 7-3, SD 5-4, 8-3.

### 2-6 Build hay buy, chọn công nghệ và quản lý phụ thuộc (D)
- Thời lượng: 75 phút.
- Cốt lõi: tổng chi phí sở hữu (xây, vận hành, bảo trì, tuyển người); lõi khác biệt của công ty nên tự xây, phần còn lại cân nhắc mua; tiêu chí chọn công nghệ: độ chín, cộng đồng, kỹ năng team, khả năng tuyển ở Việt Nam, giấy phép, bảo mật, lối thoát; "ngân sách đổi mới" (chỉ dùng vài công nghệ mới cùng lúc); proof of concept có tiêu chí; đánh giá nhà cung cấp; quản lý phụ thuộc mã nguồn mở: cập nhật, giấy phép, rủi ro chuỗi cung ứng.
- Bài toán: so tự xây hệ thống gửi thông báo với dùng dịch vụ bên ngoài trong 3 năm: với giờ công xây, vận hành, chi phí dịch vụ tương đối theo số tin nhắn cho sẵn, tính tổng chi phí 3 năm hai phương án và điểm hòa vốn.
- Sơ đồ: biểu đồ đường tổng chi phí tích lũy hai phương án; ma trận khác biệt chiến lược và độ phức tạp.
- Thực hành: viết đánh giá build hay buy 1 trang cho một thành phần trong hệ thống của bạn, có bảng chi phí 3 năm và tiêu chí thoát.
- Liên kết: SD 7-4, SEC 3-3.

## Tầng 3. Chất lượng và thực hành engineering

### 3-1 Code review hiệu quả (D)
- Thời lượng: 75 phút.
- Cốt lõi: mục tiêu của code review: đúng, dễ bảo trì, chia sẻ kiến thức, không phải để thể hiện; PR nhỏ (dưới khoảng 400 dòng thay đổi) và vì sao; mô tả PR tốt; thứ tự review: thiết kế trước, chi tiết sau; viết comment tốt: phân loại (bắt buộc, gợi ý, câu hỏi, khen), hỏi thay vì ra lệnh; tự động hóa phần máy làm được (format, lint); thời gian phản hồi review là chỉ số team; review code do AI sinh; review cho junior như công cụ dạy; xử lý bất đồng trong review.
- Bài toán: thời gian chờ review trung bình 26 giờ, PR trung bình 900 dòng, 30% PR có hơn 20 comment. Với dữ liệu cho sẵn, ước lượng tác động lên cycle time và đề xuất 4 thay đổi có chỉ số đo; tính cycle time mục tiêu.
- Sơ đồ: timeline một PR từ mở tới merge với thời gian chờ; biểu đồ thời gian review theo kích thước PR.
- Thực hành: lấy 20 PR gần nhất của team (qua `gh pr list` và `gh pr view` hoặc giao diện), tính kích thước, thời gian chờ review đầu tiên, số vòng; viết quy ước review 1 trang cho team.
- Liên kết: 3-4, SEC 3-4.

### 3-2 Tiêu chuẩn engineering của team (D)
- Thời lượng: 75 phút.
- Cốt lõi: tiêu chuẩn là thỏa thuận của team, viết ra và tự động hóa được thì tự động hóa; definition of done (code, test, tài liệu, giám sát, feature flag); chiến lược kiểm thử theo rủi ro; quy ước nhánh và release; CI là cổng bắt buộc; tài liệu kỹ thuật tối thiểu (README, runbook, ADR); quy trình thay đổi tiêu chuẩn; áp dụng cho code cũ thế nào; cân bằng giữa chuẩn và tốc độ.
- Bài toán: 3 tháng qua 40% bug production đến từ thiếu test ở tầng tích hợp và 25% từ cấu hình sai. Với bảng phân loại bug cho sẵn, chọn 5 mục cho definition of done có tác động lớn nhất, ước lượng giảm bug.
- Sơ đồ: các cổng chất lượng trên đường từ commit tới production.
- Thực hành: viết definition of done cho team (8–12 mục), đánh dấu mục nào CI kiểm tự động, đem thảo luận và sửa trong buổi retro.
- Liên kết: BE 6-1, DO 3-1, DO 1-5.

### 3-3 Độ tin cậy, on-call và văn hóa postmortem (D)
- Thời lượng: 90 phút.
- Cốt lõi: tech lead chịu trách nhiệm hệ thống của team chạy ổn; SLO cho dịch vụ của team và error budget dùng để thương lượng ưu tiên; tổ chức on-call bền vững (lịch xoay vòng, bù giờ, giới hạn số lần bị gọi mỗi ca); runbook; vai trò khi có sự cố; postmortem không đổ lỗi: tìm nguyên nhân hệ thống, theo dõi hành động sau sự cố tới khi xong; chỉ số: số sự cố, thời gian phát hiện, thời gian khôi phục; giảm việc lặp tay (toil).
- Bài toán: team có 5 người trực, trung bình 14 lần bị gọi ngoài giờ mỗi tuần, 60% là cảnh báo không cần hành động. Tính gánh nặng trên mỗi người, đặt mục tiêu, liệt kê hành động giảm cảnh báo nhiễu và tính số lần còn lại.
- Sơ đồ: vòng đời sự cố từ phát hiện tới hành động sau postmortem; biểu đồ số lần bị gọi theo tuần.
- Thực hành: lấy 4 tuần cảnh báo của team, phân loại cần hành động hay nhiễu, sửa hoặc xóa 3 cảnh báo nhiễu nhất; viết một postmortem mẫu theo khung ở DevOps 6.4.
- Liên kết: SD 5-1, DO 6-3, DO 6-4.

### 3-4 Đo năng suất và hiệu quả của team (D)
- Thời lượng: 90 phút.
- Cốt lõi: vì sao đo sai còn tệ hơn không đo (định luật Goodhart); không đo bằng số dòng code, số commit hay story point giữa các team; DORA metrics (tần suất deploy, thời gian từ commit tới production, tỉ lệ thay đổi gây lỗi, thời gian khôi phục); SPACE framework (hài lòng, hiệu suất, hoạt động, giao tiếp, hiệu quả); cycle time và các chặng của nó; khảo sát trải nghiệm developer; dùng số để hỏi "vì sao" chứ không để chấm điểm cá nhân; báo cáo cho lãnh đạo.
- Bài toán: lãnh đạo yêu cầu "tăng năng suất 30%". Với số liệu cycle time chia theo chặng cho sẵn (code, chờ review, review, chờ deploy, deploy), tìm chặng nghẽn, đề xuất mục tiêu đo được, tính cycle time mới.
- Sơ đồ: cycle time chia chặng dạng thanh xếp chồng; bốn chỉ số DORA.
- Thực hành: tính 4 chỉ số DORA của team cho 3 tháng gần nhất từ lịch sử deploy và sự cố (bảng tính đơn giản), chọn một chỉ số để cải thiện trong quý.
- Liên kết: DO 1-1, 3-1, 3-5.

### 3-5 Trải nghiệm developer và công cụ AI trong team (D)
- Thời lượng: 75 phút.
- Cốt lõi: developer experience: thời gian build, thời gian chạy test, môi trường local, onboarding (từ ngày đầu tới PR đầu tiên); vòng phản hồi ngắn; công cụ AI viết code và agent trong team: dùng vào việc gì, quy định về dữ liệu và mã nguồn gửi đi, review code AI viết, trách nhiệm vẫn là của người merge, đo tác động thật thay vì cảm giác, rủi ro kỹ năng của junior; tài liệu và quy ước giúp AI và người mới cùng hiểu codebase.
- Bài toán: build CI 25 phút, 7 người mỗi người đẩy 6 lần/ngày, 30% lần phải chờ kết quả. Tính giờ chờ mỗi tháng; so hai khoản đầu tư: tăng tốc CI xuống 8 phút và triển khai công cụ AI cho cả team; đề xuất cách đo tác động của từng khoản.
- Sơ đồ: vòng phản hồi của developer với thời gian từng bước.
- Thực hành: đo thời gian onboarding thực tế bằng cách nhờ một người làm lại hướng dẫn cài đặt dự án từ đầu; viết quy định 1 trang về dùng công cụ AI trong team (được làm, không được làm, review).
- Liên kết: AI 8-3, DO 3-1, 3-4.

## Tầng 4. Giao hàng

### 4-1 Ước lượng và lập kế hoạch (D)
- Thời lượng: 100 phút.
- Cốt lõi: ước lượng là phân phối chứ không phải một con số; chia việc nhỏ (1–3 ngày); ước lượng theo khoảng và mức tự tin; nón bất định; dự báo theo dữ liệu quá khứ (throughput) và mô phỏng Monte Carlo; cam kết và dự báo khác nhau; bộ đệm cho việc không lường trước; kế hoạch theo mốc; khi nào lập lại kế hoạch; truyền đạt ngày hạn kèm độ tin cậy ("80% xong trước ngày X").
- Bài toán: dự án còn 46 việc; throughput 10 tuần qua (số việc mỗi tuần, cho sẵn). Chạy Monte Carlo bằng tay đơn giản (lấy mẫu 5 lần) và giải thích cách đọc kết quả mô phỏng 10.000 lần cho sẵn: ngày ở mức 50% và 85%; viết câu trả lời cho PM.
- Sơ đồ: nón bất định; biểu đồ phân phối ngày hoàn thành với các mức phần trăm.
- Thực hành: viết script Python Monte Carlo 30 dòng dùng throughput thật của team bạn, dự báo một dự án đang chạy, so với ngày hạn đã cam kết.
- Liên kết: 4-3, SD 1-3.

### 4-2 Quy trình làm việc: Scrum, Kanban, Shape Up (D)
- Thời lượng: 75 phút.
- Cốt lõi: quy trình phục vụ team chứ không ngược lại; Scrum (sprint, planning, review, retro) hợp khi nào; Kanban và giới hạn WIP, định luật Little (WIP = throughput × cycle time); Shape Up (chu kỳ 6 tuần, định hình việc trước, đặt "ngân sách thời gian" thay vì ước lượng); retro hiệu quả có hành động theo dõi; họp nào bỏ được; quy trình cho team phải làm cả tính năng và hỗ trợ vận hành; thay đổi quy trình từng bước.
- Bài toán: team có 23 việc đang làm dở với 7 người, throughput 9 việc/tuần. Dùng định luật Little tính cycle time trung bình; đặt giới hạn WIP 10 và tính cycle time mới; giải thích vì sao bắt đầu ít việc lại xong nhanh hơn.
- Sơ đồ: bảng Kanban có giới hạn WIP; định luật Little.
- Thực hành: đếm việc đang làm dở của team mỗi ngày trong 2 tuần, đề xuất giới hạn WIP, thử 2 tuần và so cycle time.
- Liên kết: 3-4, 4-1.

### 4-3 Quản lý rủi ro và phụ thuộc giữa các team (D)
- Thời lượng: 90 phút.
- Cốt lõi: rủi ro, giả định, vấn đề, phụ thuộc (RAID log); pre-mortem: tưởng tượng dự án đã thất bại và tìm lý do; xác suất và tác động; làm phần rủi ro nhất trước; đường găng (critical path); phụ thuộc vào team khác: thỏa thuận sớm, đầu mối, mốc trung gian, phương án dự phòng; báo động sớm (đèn vàng) thay vì giấu đến khi đỏ; họp đồng bộ giữa nhiều team.
- Bài toán: tính năng thanh toán trả góp cần team Mobile, Dữ liệu và một đối tác ngân hàng. Với danh sách 8 rủi ro có xác suất và tác động cho sẵn, tính điểm, xếp ưu tiên, chọn 3 rủi ro cần hành động ngay và tìm đường găng của 9 việc có phụ thuộc.
- Sơ đồ: đồ thị phụ thuộc của 9 việc với đường găng tô đậm; ma trận xác suất và tác động.
- Thực hành: tổ chức một buổi pre-mortem 30 phút cho dự án sắp tới của team (mẫu dẫn dắt trong bài), lập RAID log và gán người theo dõi.
- Liên kết: 4-1, 6-3.

### 4-4 Phạm vi, ngày hạn và nghệ thuật nói "không" (D)
- Thời lượng: 75 phút.
- Cốt lõi: tam giác phạm vi, thời gian, chất lượng (và nguồn lực hiếm khi thêm được nhanh; định luật Brooks); cắt phạm vi thông minh: phải có, nên có, có thì tốt (MoSCoW); bản phát hành nhỏ nhất có giá trị; đàm phán với PM và khách bằng phương án thay vì từ chối; mẫu câu nói "không" kèm lựa chọn; ghi lại thỏa thuận; khi bị ép ngày hạn từ trên: trình bày rủi ro bằng số và để người có quyền quyết định chịu trách nhiệm.
- Bài toán: còn 5 tuần tới sự kiện khuyến mãi lớn, phạm vi hiện tại ước tính 8 tuần ở mức 85%. Với danh sách 12 hạng mục có ước tính và giá trị cho sẵn, chọn phạm vi vừa 5 tuần, tính giá trị giữ lại và viết đề xuất gửi PM.
- Sơ đồ: tam giác phạm vi, thời gian, chất lượng; biểu đồ giá trị tích lũy theo hạng mục được chọn.
- Thực hành: lấy một yêu cầu gấp gần đây, viết lại câu trả lời theo mẫu "có, nếu..." với 2 phương án và đánh đổi; tập nói với một đồng nghiệp.
- Liên kết: 6-4, 4-1.

### 4-5 Ra mắt và phát hành lớn (D)
- Thời lượng: 75 phút.
- Cốt lõi: checklist ra mắt (kỹ thuật, vận hành, hỗ trợ khách, pháp lý, truyền thông); kiểm tra sẵn sàng production; phát hành theo từng phần (feature flag, canary, theo nhóm khách); họp go/no-go với tiêu chí rõ; kế hoạch rollback đã tập; trực chiến ngày ra mắt; đo thành công sau ra mắt; ghi nhận team; retro sau ra mắt.
- Bài toán: ra mắt trả góp cho 40.000 cửa hàng. Lập kế hoạch rollout 4 đợt (1%, 10%, 50%, 100%) với tiêu chí chuyển đợt bằng chỉ số (tỉ lệ lỗi, latency, số ticket hỗ trợ); tính số cửa hàng mỗi đợt và thời gian tối thiểu toàn bộ.
- Sơ đồ: timeline rollout theo đợt với cổng go/no-go.
- Thực hành: viết checklist ra mắt cho tính năng tiếp theo của team (20 mục, có người chịu trách nhiệm), và kế hoạch rollback có lệnh hoặc bước cụ thể.
- Liên kết: SD 5-4, DO 3-2, 7-3.

## Tầng 5. Con người

### 5-1 1-1 hiệu quả (D)
- Thời lượng: 75 phút.
- Cốt lõi: 1-1 là thời gian của người kia chứ không phải họp báo cáo tiến độ; tần suất và độ dài; tech lead làm 1-1 khi nào (có EM hay không); chuẩn bị và ghi chú chung; câu hỏi mở hay dùng; lắng nghe chủ động; nhận ra dấu hiệu chán việc, quá tải, muốn nghỉ; bối cảnh Việt Nam: người ít nói về khó khăn, cần thời gian xây lòng tin; theo dõi cam kết sau 1-1; 1-1 với sếp của mình (quản lý ngược).
- Bài toán: team 7 người, 1-1 mỗi tuần 30 phút cho mỗi người tốn bao nhiêu giờ mỗi tháng; so với 2 tuần một lần 45 phút; chọn nhịp cho từng người dựa trên tình huống cho sẵn (người mới, người sắp nghỉ, senior tự chủ).
- Sơ đồ: chu trình 1-1: chuẩn bị, trò chuyện, cam kết, theo dõi.
- Thực hành: chuẩn bị tài liệu 1-1 chung cho 2 người trong team với 10 câu hỏi mở (danh sách mẫu trong bài), thực hiện và ghi lại 1 cam kết của bạn sau mỗi buổi.
- Liên kết: 5-3, 5-6.

### 5-2 Mentoring, coaching và ủy quyền (D)
- Thời lượng: 90 phút.
- Cốt lõi: dạy (mentoring), hỏi để người khác tự tìm (coaching), tài trợ (sponsorship: đưa người vào cơ hội); mức ủy quyền từ "làm theo hướng dẫn" tới "tự quyết, báo sau"; lãnh đạo theo tình huống: kỹ năng và động lực của từng người với từng việc; giao việc vừa sức kéo dài (stretch); để người khác làm sai trong phạm vi an toàn; pair programming và review như công cụ dạy; kế hoạch phát triển cho junior; nhân bản bản thân: không còn là điểm nghẽn duy nhất.
- Bài toán: bạn đang tự làm 5 việc chỉ mình biết (danh sách cho sẵn, có số giờ mỗi tuần). Chọn người nhận cho từng việc theo kỹ năng của team, mức ủy quyền ban đầu, kế hoạch chuyển giao 6 tuần; tính số giờ bạn lấy lại.
- Sơ đồ: thang mức ủy quyền; ma trận kỹ năng và động lực với cách lãnh đạo phù hợp.
- Thực hành: chọn một việc bạn đang giữ, viết kế hoạch chuyển giao (tài liệu, pair, giám sát giảm dần) và bắt đầu tuần này.
- Liên kết: 1-2, 5-5.

### 5-3 Feedback: cho và nhận (D)
- Thời lượng: 75 phút.
- Cốt lõi: feedback càng sớm càng rẻ; mô hình SBI (tình huống, hành vi, tác động) và phần hỏi lại; khen cụ thể; feedback khó: chuẩn bị, riêng tư, tập trung hành vi; Radical Candor của Kim Scott (quan tâm cá nhân và thẳng thắn); bối cảnh Việt Nam: tránh làm mất mặt, không góp ý trước đám đông, nói thẳng nhưng tôn trọng; nhận feedback không phòng thủ; xin feedback chủ động; feedback lên trên cho sếp.
- Bài toán: một senior thường xuyên review PR của người khác bằng giọng gay gắt, 2 người mid than phiền. Viết feedback theo SBI với ví dụ cụ thể, dự đoán 3 phản ứng có thể và cách đáp; đặt lịch theo dõi sau 2 và 6 tuần.
- Sơ đồ: mô hình SBI; ma trận Radical Candor.
- Thực hành: viết 3 feedback theo SBI (1 khen, 1 góp ý, 1 cho sếp) cho tình huống thật trong tháng, nói ít nhất 1 cái trong tuần này và ghi lại phản ứng.
- Liên kết: 5-1, 6-4.

### 5-4 Tuyển dụng và onboarding (D)
- Thời lượng: 100 phút.
- Cốt lõi: xác định cần người như thế nào trước khi viết JD; JD rõ ràng và thật; phỏng vấn có cấu trúc: mỗi vòng đo một năng lực, câu hỏi cố định, rubric chấm trước khi thảo luận; bài kỹ thuật gần với công việc thật; giảm thiên lệch (ấn tượng ban đầu, giống mình); trải nghiệm ứng viên; quyết định tuyển bằng dữ liệu; onboarding 30/60/90 ngày, người kèm cặp (buddy), việc đầu tiên nhỏ và ship được trong tuần đầu.
- Bài toán: cần tuyển 2 backend mid trong 3 tháng. Với tỉ lệ chuyển đổi từng vòng cho sẵn (CV qua lọc, qua vòng kỹ thuật, qua vòng cuối, nhận offer), tính số CV cần, số giờ phỏng vấn của team; thiết kế quy trình 3 vòng và rubric 4 năng lực.
- Sơ đồ: phễu tuyển dụng có số; kế hoạch onboarding 90 ngày.
- Thực hành: viết rubric chấm cho một vòng phỏng vấn kỹ thuật (4 năng lực, mỗi năng lực 4 mức có mô tả hành vi) và kế hoạch onboarding 2 tuần đầu cho vị trí của team.
- Liên kết: 8-6, BE 8-5.

### 5-5 Phát triển sự nghiệp và đánh giá hiệu suất (D)
- Thời lượng: 90 phút.
- Cốt lõi: career ladder và kỳ vọng theo cấp; giúp từng người thấy đường đi của họ; kế hoạch phát triển cá nhân; thu thập bằng chứng suốt kỳ chứ không nhớ lại cuối năm; viết đánh giá công bằng, cụ thể; hiệu chỉnh giữa các team; thăng cấp: chứng minh đã làm ở cấp mới; người làm chưa tốt: phát hiện sớm, kỳ vọng rõ ràng, hỗ trợ, kế hoạch cải thiện có thời hạn, và khi nào phải chia tay; phối hợp với EM và HR (TL thường không là người quyết định cuối).
- Bài toán: một mid developer 4 tháng liền trễ cam kết; dữ liệu cho sẵn (số việc, số lần trễ, mức độ, phản hồi của đồng đội, hoàn cảnh cá nhân). Phân tích nguyên nhân có thể, viết kỳ vọng đo được trong 6 tuần và kế hoạch hỗ trợ.
- Sơ đồ: thang cấp bậc với hai nhánh IC và quản lý; timeline kế hoạch cải thiện.
- Thực hành: với mỗi người trong team, ghi 1 điểm mạnh, 1 mục tiêu phát triển và 1 cơ hội bạn có thể tạo cho họ trong quý; bắt đầu file ghi bằng chứng hằng tuần.
- Liên kết: 5-2, 8-5.

### 5-6 Động lực, tâm lý an toàn và giữ người (D)
- Thời lượng: 75 phút.
- Cốt lõi: động lực nội tại: tự chủ, thành thạo, mục đích; tâm lý an toàn (khái niệm của Amy Edmondson): dám hỏi, dám nhận sai, dám phản đối; hành vi của lead tạo hoặc phá tâm lý an toàn; dấu hiệu burnout và cách giảm tải; công bằng trong phân việc (việc hấp dẫn và việc nhàm); giữ người: phát hiện sớm ý định nghỉ, nói chuyện ở lại (stay interview); khi người giỏi nghỉ: chuyển giao, giữ quan hệ.
- Bài toán: 6 tháng qua team nghỉ 2/7 người; khảo sát cho sẵn có điểm thấp ở "được ghi nhận" và "việc có ý nghĩa". Tính chi phí ước lượng của mỗi người nghỉ (thời gian tuyển, onboarding, năng suất mất, theo giả định cho sẵn) và đề xuất 5 hành động trong 1 quý.
- Sơ đồ: ba yếu tố động lực; biểu đồ năng suất khi một người nghỉ và người mới vào.
- Thực hành: làm stay interview với 2 người trong team bằng 5 câu hỏi mẫu, tổng hợp ẩn danh và chọn 1 thay đổi.
- Liên kết: 5-1, 3-3.

## Tầng 6. Giao tiếp và ảnh hưởng

### 6-1 Viết kỹ thuật cho người bận (D)
- Thời lượng: 75 phút.
- Cốt lõi: tech lead làm việc bằng văn bản nhiều hơn bằng code; kết luận trước (BLUF); một ý mỗi đoạn; viết cho người đọc cụ thể; báo cáo tình hình (status update) theo mẫu: tiến độ, rủi ro, cần hỗ trợ; email và tin nhắn cho lãnh đạo; tóm tắt cuộc họp và quyết định; tài liệu sống so với tài liệu chết; viết tiếng Anh cho khách hoặc team quốc tế: câu ngắn, tránh thành ngữ; dùng AI để sửa văn nhưng không để AI nghĩ thay.
- Bài toán: bản báo cáo tuần dài 900 chữ (cho sẵn tóm tắt nội dung) bị lãnh đạo bỏ qua. Viết lại thành 150 chữ theo mẫu có trạng thái, 3 điểm chính, 1 yêu cầu quyết định; đo thời gian đọc trước và sau.
- Sơ đồ: kim tự tháp ngược (kết luận, lý do, chi tiết).
- Thực hành: viết lại báo cáo tình hình tuần này của team theo mẫu trong bài, gửi và ghi nhận phản hồi; viết lại một tin nhắn dài gần đây thành dạng kết luận trước.
- Liên kết: 2-1, SD 7-2.

### 6-2 Trình bày và thuyết phục (D)
- Thời lượng: 75 phút.
- Cốt lõi: biết khán giả cần gì để quyết định; cấu trúc trình bày đề xuất: vấn đề, vì sao bây giờ, phương án, đánh đổi, đề xuất, cần gì; nói với người không làm kỹ thuật: thay thuật ngữ bằng hậu quả và tiền; số liệu và biểu đồ đơn giản; trả lời câu hỏi khó và "tôi chưa biết, sẽ trả lời trước thứ Sáu"; demo; tập trước; slide ít chữ; thuyết phục từng người trước buổi họp chính.
- Bài toán: cần xin thêm 2 người cho team hạ tầng thanh toán. Với số liệu sự cố, doanh thu bị ảnh hưởng, giờ công trực cho sẵn, dựng dàn ý 5 slide và tính con số chính cho slide "vì sao bây giờ".
- Sơ đồ: cấu trúc một bài trình bày đề xuất; chuyển từ thuật ngữ sang tác động kinh doanh.
- Thực hành: chuẩn bị bài trình bày 5 phút về một đề xuất thật của team, tập trước một người ngoài team kỹ thuật và sửa theo câu hỏi họ hỏi.
- Liên kết: 1-4, 2-4.

### 6-3 Stakeholder và ảnh hưởng không cần quyền lực (D)
- Thời lượng: 90 phút.
- Cốt lõi: liệt kê stakeholder; ma trận quyền lực và mức quan tâm; hiểu điều họ cần và điều họ lo; xây quan hệ trước khi cần; ảnh hưởng không cần quyền lực: uy tín kỹ thuật, giúp đỡ trước, làm việc của người khác dễ hơn, liên minh; quản lý kỳ vọng; quản lý ngược với sếp: không bất ngờ, mang giải pháp kèm vấn đề; nâng cấp vấn đề (escalation) đúng lúc và đúng cách mà không đổ lỗi.
- Bài toán: dự án của bạn cần team Hạ tầng làm một thay đổi nhưng họ ưu tiên thấp. Lập bản đồ 6 stakeholder (cho sẵn vai trò và mức quan tâm), chọn chiến lược cho từng người, kế hoạch 3 tuần, điều kiện để escalation và mẫu tin nhắn escalation.
- Sơ đồ: ma trận quyền lực và mức quan tâm; bản đồ quan hệ stakeholder.
- Thực hành: lập bản đồ stakeholder cho dự án hiện tại, chọn 2 người chưa có quan hệ tốt và hẹn một buổi trò chuyện 30 phút với họ.
- Liên kết: 4-3, SD 7-4.

### 6-4 Xung đột và đàm phán (D)
- Thời lượng: 75 phút.
- Cốt lõi: xung đột về việc thì lành mạnh, về người thì độc hại; tách lập trường và lợi ích (đàm phán theo lợi ích, sách Getting to Yes); phương án thay thế tốt nhất khi không thỏa thuận được; hòa giải hai thành viên tranh cãi kỹ thuật: làm rõ tiêu chí, thử nhỏ, người quyết định; xung đột kỹ thuật với sản phẩm; cuộc nói chuyện khó (chuẩn bị, mở đầu, lắng nghe, chốt); văn hóa "dĩ hòa vi quý" và xung đột ngầm; khi nào cần người thứ ba.
- Bài toán: hai senior tranh cãi 3 tuần giữa giữ monolith hay tách service cho module thông báo, team đứng thành hai phe. Phân tích lập trường và lợi ích của mỗi người (cho sẵn), thiết kế quy trình đi tới quyết định trong 1 tuần với tiêu chí và thử nghiệm nhỏ.
- Sơ đồ: lập trường và lợi ích của hai bên với vùng chung; các bước một cuộc nói chuyện khó.
- Thực hành: chọn một bất đồng đang có (lớn hoặc nhỏ), viết lập trường và lợi ích của hai bên, chuẩn bị câu mở đầu và tiến hành cuộc trò chuyện.
- Liên kết: 2-2, 5-3.

### 6-5 Làm việc với khách hàng và team phân tán (D)
- Thời lượng: 90 phút.
- Cốt lõi: mô hình outsource và offshore phổ biến ở Việt Nam; khác biệt khi làm với khách Nhật (báo cáo, liên lạc, thảo luận thường xuyên; tài liệu chi tiết; vai trò BrSE) và khách Mỹ, châu Âu (chủ động, nói thẳng, quyết nhanh); hợp đồng giá cố định và theo thời gian, ảnh hưởng tới cách quản lý phạm vi; quản lý yêu cầu thay đổi (change request); làm rõ yêu cầu bằng câu hỏi viết; lệch múi giờ và làm việc bất đồng bộ; báo tin xấu cho khách; xây niềm tin để khách giao việc khó hơn.
- Bài toán: dự án giá cố định cho khách, sau 2 tháng khách thêm 14 yêu cầu "nhỏ" (danh sách có ước tính cho sẵn), tổng vượt 35% phạm vi. Phân loại nằm trong hay ngoài phạm vi, tính tác động, viết email đề xuất change request lịch sự và rõ ràng.
- Sơ đồ: luồng yêu cầu thay đổi từ khách tới quyết định; hai múi giờ với khung giờ chồng nhau.
- Thực hành: viết mẫu báo cáo tuần cho khách và mẫu email change request; nếu làm outsource, áp dụng cho dự án hiện tại và xin phản hồi của PM hoặc BrSE.
- Liên kết: 4-4, 6-1.

## Tầng 7. Tổ chức và chiến lược

### 7-1 Thiết kế team và định luật Conway (C)
- Thời lượng: 90 phút.
- Cốt lõi: định luật Conway và "Conway đảo ngược"; Team Topologies (Matthew Skelton, Manuel Pais): bốn loại team (stream-aligned, platform, enabling, complicated-subsystem) và ba kiểu tương tác (collaboration, X-as-a-Service, facilitating); tải nhận thức của team; quyền sở hữu rõ ràng cho service và dữ liệu; cỡ team (khoảng 5–9 người) và khi nào chia; chia team theo luồng giá trị chứ không theo tầng kỹ thuật; tech lead đóng góp vào thiết kế tổ chức thế nào.
- Bài toán: team tăng từ 7 lên 13 người, sở hữu 11 service. Với bảng tần suất thay đổi chung giữa các service cho sẵn, đề xuất chia thành 2 team, gán service, tính số phụ thuộc chéo sau khi chia và chọn kiểu tương tác.
- Sơ đồ: bốn loại team và ba kiểu tương tác; ranh giới service trước và sau khi chia team.
- Thực hành: lập bảng service, chủ sở hữu, tần suất thay đổi của team bạn, đánh dấu chỗ sở hữu mơ hồ và đề xuất chủ sở hữu rõ ràng.
- Liên kết: SD 7-4, SD 4-1, SD 4-4.

### 7-2 Ngân sách, chi phí và business case (C)
- Thời lượng: 75 phút.
- Cốt lõi: chi phí của team: người, hạ tầng, công cụ; chi phí cơ hội; business case cho dự án kỹ thuật: vấn đề, chi phí hiện tại, chi phí giải pháp, lợi ích đo được, thời gian hoàn vốn, rủi ro; ROI và NPV ở mức đơn giản; chi phí cloud của team và trách nhiệm tối ưu; trình bày với tài chính và lãnh đạo; theo dõi lợi ích sau khi làm.
- Bài toán: đề xuất chuyển database tự vận hành sang dịch vụ quản lý. Với chi phí hiện tại (máy, giờ công vận hành, sự cố) và chi phí mới cho sẵn bằng đơn vị tương đối, tính chênh lệch hằng năm, chi phí chuyển đổi, thời gian hoàn vốn; viết business case 1 trang.
- Sơ đồ: dòng tiền tích lũy và điểm hoàn vốn.
- Thực hành: lấy hóa đơn cloud hoặc chi phí hạ tầng của team (hoặc số liệu mẫu), phân bổ theo service, tìm 3 khoản có thể giảm và viết business case cho 1 khoản.
- Liên kết: SD 6-3, DO 7-4, 2-6.

### 7-3 Dẫn dắt trong khủng hoảng (C)
- Thời lượng: 75 phút.
- Cốt lõi: sự cố lớn: vai trò chỉ huy sự cố (incident commander), người xử lý, người liên lạc; tech lead thường không nên vừa chỉ huy vừa gõ lệnh; giao tiếp theo nhịp cố định (mỗi 30 phút) cho lãnh đạo và khách; quyết định nhanh khi thiếu thông tin: ưu tiên dừng thiệt hại; chăm sóc người trong sự cố kéo dài (đổi ca, ăn, ngủ); sau sự cố: postmortem, theo dõi hành động; khủng hoảng không kỹ thuật: người chủ chốt nghỉ đột ngột, dự án bị cắt, tổ chức lại.
- Bài toán: lỗi khiến 3% đơn bị trừ tiền hai lần trong 4 giờ trước khi phát hiện. Với số đơn mỗi giờ và giá trị trung bình cho sẵn, tính số khách và số tiền bị ảnh hưởng, lập kế hoạch 24 giờ đầu (dừng lỗi, hoàn tiền, thông báo khách, báo cáo lãnh đạo) và viết thông báo đầu tiên.
- Sơ đồ: timeline sự cố với các mốc và nhịp thông báo; vai trò trong sự cố.
- Thực hành: viết mẫu thông báo sự cố nội bộ và cho khách, và bảng vai trò sự cố cho team; tổ chức diễn tập 45 phút với một kịch bản giả định.
- Liên kết: DO 6-4, SD 5-5, 8-4.

### 7-4 Bảo mật, tuân thủ và rủi ro ở cấp team (C)
- Thời lượng: 60 phút.
- Cốt lõi: tech lead chịu trách nhiệm bảo mật của những gì team làm ra; threat modeling trong design doc; quản lý quyền truy cập (ai có quyền production, xem lại định kỳ, thu hồi khi nghỉ); xử lý lỗ hổng phụ thuộc theo mức độ và hạn; dữ liệu cá nhân và các yêu cầu tuân thủ (nói ở mức nguyên tắc, người học tra văn bản hiện hành); làm việc với đội bảo mật; văn hóa báo cáo lỗi bảo mật không bị phạt.
- Bài toán: team có 23 tài khoản có quyền production, 6 người đã chuyển team, 48 lỗ hổng phụ thuộc mở (bảng mức độ cho sẵn). Lập kế hoạch 30 ngày: thu hồi quyền, xử lý lỗ hổng theo mức độ và hạn, tính khối lượng việc.
- Sơ đồ: các lớp trách nhiệm bảo mật của team.
- Thực hành: rà danh sách quyền truy cập production và secret của team, lập bảng ai có quyền gì và vì sao, đề xuất thu hồi; thêm phần threat model vào mẫu design doc của team.
- Liên kết: SEC 3-1, SEC 3-3, SEC 5-5.

## Tầng 8. Thực chiến và con đường tiếp theo

### 8-1 Case: 90 ngày đầu với một team đang trễ hạn (C)
- Thời lượng: 120 phút.
- Cấu trúc: tình huống (bạn được bổ nhiệm TL của team 7 người đang trễ 6 tuần với dự án tích hợp thanh toán, tinh thần thấp, 2 người định nghỉ, PM mất niềm tin); dữ liệu cho sẵn (throughput, danh sách việc, số bug, kết quả 1-1 đầu tiên); kế hoạch theo 3 giai đoạn 30 ngày; các quyết định lớn và cách truyền đạt; những sai lầm thường gặp của TL mới trong tình huống này; kết quả đo được sau 90 ngày.
- Cốt lõi: ghép 1-2, 4-1, 4-4, 5-1, 5-6, 6-3.
- Bài toán (khối problem để người đọc tự làm): tuần 5, sếp yêu cầu thêm phạm vi mới; xử lý thế nào.
- Sơ đồ: timeline 90 ngày; biểu đồ dự báo ngày hoàn thành trước và sau khi cắt phạm vi.
- Thực hành: viết kế hoạch 30/60/90 ngày cho vai trò hiện tại hoặc vai trò tiếp theo của bạn.
- Liên kết: 1-2, 4-1, 5-6.

### 8-2 Case: Thuyết phục đầu tư một quý trả nợ kỹ thuật (C)
- Thời lượng: 120 phút.
- Cấu trúc: tình huống (module tồn kho viết 6 năm trước gây 40% sự cố của team, tính năng mới mất gấp đôi thời gian, lãnh đạo chỉ muốn tính năng); thu thập bằng chứng (sự cố, giờ công, cycle time); dựng business case; phương án làm dần hay làm một lần; vận động PM và lãnh đạo; kế hoạch thực hiện và chỉ số; kết quả và bài học.
- Cốt lõi: ghép 2-4, 2-5, 6-2, 7-2.
- Bài toán: lãnh đạo chỉ đồng ý 30% năng lực thay vì 100% trong một quý; lập lại kế hoạch.
- Sơ đồ: dữ liệu sự cố theo module; kế hoạch theo giai đoạn.
- Thực hành: dựng business case cho món nợ lớn nhất trong sổ nợ ở mục 2-4.
- Liên kết: 2-4, 6-2, 7-2.

### 8-3 Case: Tách module khỏi monolith với team 8 người trong 6 tháng (C)
- Thời lượng: 120 phút.
- Cấu trúc: tình huống (module thanh toán trong monolith, cần tách để mở rộng và đáp ứng yêu cầu bảo mật của đối tác ngân hàng); RFC và các phương án; kế hoạch migration có giai đoạn; phối hợp 3 team; rủi ro và pre-mortem; theo dõi tiến độ; một sự cố giữa chừng và cách xử lý; tổng kết.
- Cốt lõi: ghép 2-1, 2-5, 4-3, 4-5, 7-1; link sang kỹ thuật ở System Design.
- Bài toán: tháng thứ 4, tiến độ mới đạt 45%; quyết định tiếp tục, thu hẹp hay dừng.
- Sơ đồ: kiến trúc trước và sau; burn-up của migration.
- Thực hành: viết pre-mortem và RAID log cho một thay đổi kiến trúc trong team bạn.
- Liên kết: SD 7-3, SD 4-1, 2-5.

### 8-4 Case: Sự cố mất dữ liệu và postmortem (C)
- Thời lượng: 120 phút.
- Cấu trúc: tình huống (một migration xóa nhầm dữ liệu 6 giờ của 1.200 cửa hàng; backup có nhưng chưa từng thử khôi phục); timeline sự cố từng phút; quyết định trong giờ đầu; giao tiếp với khách và lãnh đạo; khôi phục và đối soát; postmortem không đổ lỗi đầy đủ; hành động phòng ngừa và theo dõi; chăm sóc người gây ra lỗi.
- Cốt lõi: ghép 3-3, 7-3, liên kết DO 6-4, DO 6-5, BE 2-6.
- Bài toán: viết lại 5 hành động phòng ngừa theo thứ tự tác động, mỗi cái có người chịu trách nhiệm và hạn.
- Sơ đồ: timeline sự cố; chuỗi nguyên nhân dạng cây.
- Thực hành: viết postmortem cho một sự cố thật (hoặc sự cố nhỏ) của team theo mẫu đầy đủ trong bài và chia sẻ với team.
- Liên kết: DO 6-4, DO 6-5, BE 2-6, 7-3.

### 8-5 Case: Thành viên giỏi nhưng gây xung đột, và người làm chưa tốt (C)
- Thời lượng: 100 phút.
- Cấu trúc: hai tình huống con người song song (một senior rất giỏi nhưng gây áp lực, làm 2 người muốn nghỉ; một mid làm chưa tốt kéo dài); thu thập dữ kiện; các cuộc nói chuyện (có kịch bản mẫu); kế hoạch theo dõi; phối hợp với EM và HR; kết cục có thể và tiêu chí quyết định; điều tech lead không nên làm.
- Cốt lõi: ghép 5-3, 5-5, 6-4.
- Bài toán: sau 6 tuần, senior cải thiện một nửa; quyết định bước tiếp theo.
- Sơ đồ: timeline can thiệp và mốc đánh giá cho hai người.
- Thực hành: viết kịch bản cuộc nói chuyện đầu tiên cho một tình huống thật hoặc giả định, tập với một người đóng vai.
- Liên kết: 5-3, 5-5, 6-4.

### 8-6 Con đường tiếp theo: staff engineer hay engineering manager (C)
- Thời lượng: 90 phút.
- Cốt lõi: hai nhánh IC (staff, principal) và quản lý (EM, head of engineering); công việc thật hằng ngày của mỗi nhánh; con lắc giữa hai nhánh (đi qua đi lại là bình thường); tự đánh giá thứ mình thích làm; chuẩn bị bằng chứng cho cấp tiếp theo; phỏng vấn tech lead và staff: thiết kế hệ thống, câu hỏi hành vi theo STAR, tình huống lãnh đạo; 10 câu hỏi hành vi hay gặp với ý trả lời; tìm cố vấn và mạng lưới; tiếp tục học (danh sách sách ở cuối roadmap).
- Bài toán: bạn được mời làm EM của 2 team (14 người) hoặc ở lại làm staff engineer cho mảng thanh toán. Với bảng tự đánh giá cho sẵn (việc bạn thích, điểm mạnh, mục tiêu 3 năm), phân tích và chọn; viết câu hỏi cần hỏi sếp trước khi quyết.
- Sơ đồ: hai nhánh sự nghiệp với các cấp; con lắc IC và quản lý.
- Thực hành: chuẩn bị 5 câu chuyện STAR từ kinh nghiệm của bạn cho 5 năng lực lãnh đạo; tập trả lời có bấm giờ 3 phút mỗi câu.
- Liên kết: 1-1, 5-5, SD 7-4, BE 8-5.

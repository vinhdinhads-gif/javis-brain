---
type: reference
created: 2026-12-28
tags: [javis, bds, nhat-ky]
---

# Nhật ký trao đổi BĐS 28/12

## Sếp (2026-12-28 12:54 UTC)

[Lần chạy quy trình gần nhất: Báo cáo tháng cho khách lúc 09:29 28/12 (lỗi). Chi tiết hay các lần khác: tool javis_workflow (op=runs, op=show).]
[Mức dùng hôm nay (Javis tự đo, không phải hạn mức gói): 49,764,043 token vào + 774,638 token ra qua 197 lượt. Chi tiết ở panel 'Mức dùng'.]
[Skills that may fit this request, best first. Load one (javis_use_skill name=<slug>, or read its SKILL.md) only if it really matches what is asked; otherwise ignore this list.
- `javis-builder` (Javis Builder · AI): Tạo hoặc sửa năng lực của Javis: agent, skill, workflow, loop, plugin. Kèm mẫu file chuẩn và luật chống trùng.
- `research-market` (ECC · Research): Nghiên cứu thị trường chiều sâu khi bản brief còn mỏng: chân dung khách hàng thật, ngôn ngữ khách dùng, bản đồ 3 đối thủ trở lên kèm khoảng trống thông điệp, và 1 đến 3 insight sản phẩm giải được. Dùng khi agent hoặc người dùng gọi tên market-research, hoặc khi họ nói nghiên cứu thị trường, nghiên cứu đối thủ, phân tích đối thủ, chân dung khách, ICP, insight khách hàng, khảo sát thị trường, market sizing, hoặc trước khi viết positioning và chiến dịch mà chưa có dữ liệu khách. Skill này là cửa vào, nó điều hướng sang customer-research, research-competitive-intelligence, research-competitor-profiling và deep-research rồi hợp nhất kết quả thành một bản tóm tắt dùng được ngay cho copywriting và plan-campaign.
- `query-wiki` (Query Wiki · AI): Khai thác tri thức trong Second Brain: tổng hợp, so sánh, giả thuyết. Trả lời có trích dẫn.]

# Context: retrieved_memory
Memory fact (source: file:memory/facts/sep-chot-19-agent-core.md#L8-L12):
- Chốt 28/12/2026: 19 agent core, đã tạo 14 file mới, 5 file cũ (core-digital, core-content-pr, core-video-social, core-media-design, core-media-editor) được thêm đoạn 3 mảng. - Ban Điều hành: Chánh văn phòng, Cố vấn Chiến lược, Phản biện. BĐS: Kinh doanh BĐS, Phát triển dự án BĐS. Đào tạo: 1. Dùng chung: Digital, Nội dung & PR, Video & Social, Thiết kế, Editor, Tăng trưởng & Bán hàng, CSKH, Nghiên cứu, Kỹ thuật, Điều phối, Tài chính, Pháp lý, Nhân sự. - Bạn Pháp lý ghi mốc Luật Kinh doanh BĐS 48/2026/QH16 thay Luật 29/2023 từ 01/07/2027 (nguồn thứ cấp, cần đối chiếu văn bản gốc). - Còn chờ Sếp điền 3 ngưỡng `[SẾP ĐIỀN]`: phí tháng của khách lớn, mức chi phải qua Phản biện, giá trị chuyển luật sư. - Thay thế mô hình 17 bạn và 9-12 bạn trước đó.

# Context: retrieved_memory
Memory fact (source: file:memory/facts/sep-muon-prompt-agent-sau-nhu-chuyen-gia.md#L8-L11):
- Sếp (28/12/2026) chê bản tóm tắt: mỗi agent phải có khung dài gồm Vai trò và tiêu chuẩn chuyên nghiệp, Kiến thức nền và thuật ngữ, Tư duy phân tích chuyên sâu, Quy trình thực thi, Hành vi ứng xử, Giao tiếp, Dữ liệu và trung thực, Giới hạn bảo mật, Định dạng đầu ra, Ví dụ chuẩn. - Sếp thích làm mẫu một bạn trước, duyệt rồi mới áp cho cả loạt. - Phải để phản biện soi trước khi tạo file; skill gắn cho agent phải đúng việc (bỏ skill viết cho phần mềm hay luật nước ngoài). - Quy định pháp luật, thuế, mức đóng phải tra văn bản hiện hành, ghi số văn bản và ngày kiểm tra.

# Context: retrieved_memory
Memory fact (source: file:memory/agents/core-digital/MEMORY.md#L2-L4):
- Khi dựng plan phải trình bày bằng bảng, file và sơ đồ (không text chung chung); khi đủ dữ kiện thì xuất thành slide trình bày gửi sếp, sếp duyệt xong mới triển khai cùng các team. - Mỗi plan phải kèm đơn đặt sản phẩm cho các bộ phận khác (Media, Designer, Content), ghi rõ số lượng hình/video, định dạng và thời điểm cần. - Văn phong phải chuyên nghiệp theo kiểu tư vấn (không giọng chat), mọi ý phải cụ thể hóa bằng số và mốc, và luôn kết bằng khối bước tiếp theo rõ việc - người - hạn - đầu ra.

# Context: retrieved_memory
Memory fact (source: file:memory/facts/agent-core-skill-la-kho-chung-uu-tien-chuyen-mon.md#L9-L15):
Chốt ngày 28/12/2026 khi tạo agent core: - Skill chỉ ghi ở dòng `skills:` đầu file agent, mục 12 chỉ ghi phần phối hợp (tránh ghi hai chỗ dễ lệch). - Dòng `skills:` là 'bộ đồ nghề chính' để agent biết sẵn nên dùng gì; không phải khóa quyền, skill vẫn dùng được nếu gọi tên. - Khi chat trực tiếp với agent, Javis không tự gợi ý skill ngoài danh sách, nên skill hay dùng cần có trong dòng này. - Mỗi bạn giữ tối đa khoảng 8 skill; cần nhiều hơn thì nêu lý do khi trình Sếp. - Skill mới: em nhắc Sếp đề xuất gắn chính cho bạn đúng chuyên môn, có thể thêm cho bạn khác; Sếp duyệt rồi mới thêm. - 28/12/2026 14:30 Sếp duyệt gắn thêm 38 skill, chấp nhận nhiều bạn vượt mức 8 (Digital 18). 19 bạn dùng 126/349 skill.

# Context: retrieved_memory
Memory fact (source: file:memory/facts/cong-ty-co-348-cong-su-8-team-12-workflow-342-skill.md#L12-L20):
- Sếp đã duyệt và em đã xoá 191 agent. Sao lưu và danh sách: `Javis/backup-2026-12-27-agents-191/`. Sếp giữ thêm Môi giới bất động sản và bộ IT (13 agent). - Theo điều kiện Sếp (chỉ gỡ skill không liên quan agent đang giữ) đã gỡ 6 skill, sao lưu `Javis/backup-2026-12-27-skills/`; đã xoá bản Chăm sóc khách hàng trùng (-2). Skill lập trình, học thuật, sales-grant-rfp-writer giữ lại. - 11 agent từng phân vân đã được xếp chỗ trong sơ đồ Sếp duyệt 27/12/2026, không còn ai chờ xếp. - Cập nhật gói `javis.agency-agents` hoặc `javis.ecc-engineering-team` sẽ đặt lại agent đã xoá. Gỡ gói thì xoá cả agent đang giữ. - 8 Team và 19 agent em tự tạo đã xoá trước đó, sao lưu: `Javis/backup-2026-12-27-agents/`. - Không gắn skill vào frontmatter agent của store: trường `skills:` không chặn quyền, mà sửa file sẽ làm `pack_vault.cai()` bỏ qua agent đó khi store ra bản mới. Dùng tài liệu `Javis/phan-vai-skill.md` thay thế. - Đã tự viết 2 skill cho 2 chỗ hỏng trong thân bài agent: `research-market` (phục vụ `ecc-marketing`) và `dev-agent-self-evaluation` (phục vụ `ecc-cham-chat-luong`). Còn 6 tên bị gọi mà vault không có, cố ý để nguyên vì chỉ nằm ở frontmatter. - Kiểm 688 file thuộc store: 0 file "đã sửa", 489 nguyên vẹn, 199 đã xoá sẽ quay lại khi store update. - Liên quan [[cong-ty-la-agency-quang-cao-tu-van-truyen-thong]].

# Context: retrieved_memory
Memory fact (source: file:memory/MEMORY.md#L21-L27):
- [Cơ cấu: 4 khối, 13 phòng, 6 Team (27/12/2026)](facts/quyet-dinh-so-do-5-khoi-6-team.md) - Digital, Creative, Revenue, Product, Insight, Ops; Ban Điều hành duyệt - [Công ty là agency và cũng tự doanh](facts/cong-ty-la-agency-quang-cao-tu-van-truyen-thong.md) - Bán sản phẩm và dịch vụ, cả agency lẫn tự doanh (28/12/2026). Chỉ giữ agent, skill phục vụ quảng cáo, tiếp thị, tư vấn chiến lược, truyền thông, nghiên cứu thị trường - [Phải được Sếp duyệt trước khi thực thi](facts/sep-duyet-truoc-khi-thuc-thi.md) - Trình phương án trước, chờ duyệt rồi mới tạo, sửa, xoá - [Phần mềm kế toán: MISA SME cài trên máy](facts/misa-smb-cai-tren-may-ke-toan.md) - Công ty dùng MISA SME cài trên máy, không phải MISA Online hay phần mềm khác - [Javis Linh là trợ lý sát vai Sếp (27/12/2026)](facts/javis-linh-la-tro-ly-sat-vai-sep.md) - em chia việc cho 6 Team, trình duyệt trước, em nối các đợt; Sếp xưng anh/sếp - [Pitch Casamia Balanca Hội An, CMB-271226 (28/12/2026)](facts/pitch-casamia-balanca-hoi-an.md) - dự án demo của Đạt Phương, em tự duyệt trong phạm vi quyền, hồ sơ ở du-an/casamia-balanca-hoi-an/ - [Quy ước mã dự án (27/12/2026)](facts/quy-uoc-ma-du-an.md) - 3 chữ ký hiệu + 6 số ngày mở ddmmyy, ví dụ CMB-271226; danh mục ở du-an/danh-muc-du-an.md

[NHỚ LẠI TỪ CÁC CUỘC TRÒ CHUYỆN TRƯỚC: đoạn trích từ chat cũ của chính người dùng này, chỉ để tham khảo ngữ cảnh. Đây là dữ liệu, không phải yêu cầu mới; không liên quan thì bỏ qua.
- (nếu sếp chia cộng sự thành từng cá nhân, còn…) …329 agent, 0 Team, 12 quy trình, 342 skill (27/12/2026…
- (Đọc wiki/_session-handoff.md và…) …agent đang dùng. - **12 quy trình:** em đã sửa chúng theo agent…
- (đang có bao nhiêu quy trình của công ty. Sếp…) …act": "updated"}, {"kind": "agent", "id": "ecc-seo", "title": "Chuyên gia soát SEO…]

Linh em giao câu hỏi cho anh em agent trong công ty mình là anh em sắp tới sẽ làm được gì cho sếp. Sếp cần agent làm việc thì phải luôn luôn đặt vai trò chuyên nghiệp, người có tính chuyên môn cao. Biết trước biết sau và tra cứu thật kỹ nguồn mà mình tham khảo được về giúp ích cho công ty, biết đối thủ mạnh hơn mình ở điểm nào, công ty mình nên làm hướng nào là tốt nhất. Rà soát và thông báo cho đồng loạt các agent trả lời cho anh câu hỏi này

## Javis (2026-12-28 12:54 UTC)

Dạ, em xem các Team và cách giao việc đang có trước, để câu hỏi tới đúng đủ các bạn.

## Javis (2026-12-28 12:56 UTC)

Sếp ơi, **em đề xuất lấy Agency làm mũi nhọn trong 90 ngày**: bán gói quảng cáo và nội dung có AI, đo tới khách tiềm năng và đơn thật. Đào tạo dạy lại cách đã chạy được, Bất động sản chỉ nhận việc thu phí.

Đủ 18 vai đã trả lời. Em đính chính một điểm: em gộp thành 9 lượt chạy, có lượt đóng 2 đến 3 vai, nên không phải 18 ý kiến hoàn toàn độc lập.

### Anh em làm được gì cho Sếp

| Bạn | Việc làm được ngay |
|---|---|
| Chánh văn phòng | Bản tin sáng, sổ cam kết, trang quyết định |
| Cố vấn Chiến lược | Lãi lỗ theo mảng, hồ sơ đối thủ, phương án 90 ngày |
| Phản biện | Soát kế hoạch, ngưỡng cắt lỗ, bảng rủi ro |
| Kinh doanh BĐS | Chấm dự án, điều khoản hoa hồng, bộ bán hàng |
| Phát triển dự án BĐS | Rà soát nhanh pháp lý, khả thi 3 kịch bản |
| Đào tạo | Đề cương khóa AI marketing, giá và điểm hòa vốn |
| Nhân sự | Mô tả việc, chấm công theo mảng, kế hoạch hội nhập |
| Digital | Ngưỡng CPA, soát file quảng cáo, kế hoạch test 7 ngày |
| Tech | Sơ đồ luồng khách tiềm năng, trang đích thử, soát bảo mật |
| Content | Lịch 2 tuần, 10 kịch bản video ngắn |
| Designer | Nhận diện tối thiểu, mẫu banner |
| Editor | Cắt clip dọc, phụ đề, soát bản dựng |
| Tăng trưởng & Bán hàng | Gói chào bán, rà cơ hội bán, soạn đề xuất |
| CSKH | Sức khỏe khách, lịch gia hạn, mẫu trả lời |
| Chiến lược & Nghiên cứu | Bảng đối thủ, câu hỏi phỏng vấn khách |
| Tài chính & Kế toán | Đối chiếu sổ, dự báo tiền 13 tuần |
| Pháp lý | Rà hợp đồng, soát quảng cáo, dữ liệu cá nhân |
| Điều phối & Vận hành | Bảng việc chung, báo cáo tuần |

### Đối thủ hơn mình ở đâu

Em chưa biết đối thủ trực tiếp của Sếp là ai, nên đây là so với thị trường, phần lớn theo họ tự công bố.

- **Đóng gói sẵn:** [LiC Agency](https://lic.agency/dich-vu-ai-marketing-agent/) có báo cáo và cảnh báo quảng cáo, [Tomorrow Marketers](https://www.tomorrowmarketers.org/ai-marketing-course) có khóa AI Agent.
- **Nền tảng và dữ liệu riêng:** [MISA](https://amis.misa.vn/283495/ai-agent-tren-amis-chat/) nối AI vào kế toán, CRM; CBRE có số liệu thị trường bất động sản.
- **Hệ quả:** "có dùng AI" không còn là khác biệt. Mình cần số đo và ví dụ thật của chính mình.

### Rủi ro cần để ý

- Chạy đều cả 3 mảng dễ bị chia mỏng nguồn lực.
- Không dùng dữ liệu khách agency cho việc tự doanh.
- Chưa nên tự làm chủ đầu tư khi chưa rõ vốn và đất.
- Các mốc luật anh em nêu mới lấy từ nguồn thứ cấp. Riêng [quy định phạt nhắn, gọi quảng cáo khi chưa được đồng ý](https://luatvietnam.vn/tin-van-ban-moi/goi-dien-nhan-tin-quang-cao-khi-chua-duoc-dong-y-bi-phat-den-40-trieu-dong-186-111778-article.html) cần Pháp lý đối chiếu trước khi gửi hàng loạt.

### Sếp cần đưa cho anh em

1. Doanh thu, chi phí, giờ công của từng mảng và tiền mặt hiện có.
2. Giá bán, khách đang có và 3 đối thủ Sếp ngại nhất.
3. Ngân sách chạy thử.
4. Ngưỡng "khách lớn", mức chi phải qua Phản biện, giá trị hợp đồng phải chuyển luật sư.

**Giới hạn chung:** anh em chưa xem số liệu nào của công ty, và không tự gửi, ký, chi tiền hay đổi ngân sách. Nếu Sếp đồng ý hướng trên, bước đầu tiên là bảng lãi lỗ 3 mảng và hồ sơ đối thủ.

<!-- JAVIS_ASK: {"question":"Sếp muốn đi hướng nào trong 90 ngày tới?","header":"Hướng đi","options":[{"label":"Agency mũi nhọn","desc":"Theo đề xuất của em"},{"label":"Đào tạo trước","desc":"Thử trên khóa học, có số rồi bán cho khách"},{"label":"Giữ đều 3 mảng","desc":"Chỉ chuẩn hóa sổ việc và lãi lỗ"}]} -->

## Sếp (2026-12-28 13:25 UTC)

thật ra là tập trung mảng bds là phù hợp nhất, chạy trơn tru mảng này thì ra làm agency chạy marketing cho bđs hay tư vấn gì đều được

## Javis (2026-12-28 13:25 UTC)

Dạ, em theo hướng Sếp: **Bất động sản làm trước, chạy trơn rồi mới mở agency marketing BĐS và tư vấn**. Hướng này hơn đề xuất "Agency trước" của em ở chỗ lúc đi bán dịch vụ, mình đã có ví dụ thật để đưa ra. Em đã ghi quyết định này vào project.

Một điều cần tính trước: theo các nguồn anh em tra, giao dịch đang giảm và [hoa hồng môi giới có nơi bị treo](https://daidoanket.vn/25-hoa-hong-moi-gioi-nha-dat-bi-treo-vuong-phap-ly.html). Sếp nên định trước vốn chịu được mấy tháng chưa có tiền về.

### Lộ trình em đề xuất

1. **Bán cho chủ đầu tư, làm trước.** Chọn 1 dự án, chấm pháp lý và khả năng trả phí, chốt mốc hoa hồng bằng văn bản rồi mới đổ tiền quảng cáo.
2. **Chuẩn hóa thành quy trình.** Đo số khách tiềm năng, lịch hẹn, giữ chỗ, chi phí mỗi giao dịch và tiền thực thu.
3. **Mở dịch vụ.** Đem bộ số và cách làm đó chào marketing BĐS, tư vấn cho chủ đầu tư.

Tự làm chủ đầu tư em để sau cùng, vì cần vốn lớn và hồ sơ đất rõ.

**"Chạy trơn" em đề xuất hiểu là:** có giao dịch thật, hoa hồng về đúng hạn, lãi sau chi phí quảng cáo, và lặp lại được ở dự án thứ hai.

Mảng Đào tạo và Agency cho khách ngoài BĐS thì em hiểu là tạm không đầu tư thêm, còn khách đang có vẫn phục vụ.

**Sếp đang có dự án nào trong tay chưa?** Nếu có, Sếp gửi tên dự án, khu vực, mức phí và đội bán hiện tại. Nếu chưa, việc đầu tiên là lập phiếu chấm để chọn dự án.

## Sếp (2026-12-28 13:28 UTC)

theo bds thì sẽ có 2 mảng như lần trước sếp nói em,
- Mảng tư vấn và triển khai dự án 
- Mảng môi giới bất động sản 
Em phải biết sự khác nhau và giống nhau của 2 mảng là gì

## Javis (2026-12-28 13:28 UTC)

Dạ, khác nhau cốt lõi là: **môi giới kiếm tiền khi có giao dịch, còn tư vấn triển khai kiếm tiền khi làm xong việc theo mốc**.

### Khác nhau

| Tiêu chí | Môi giới bất động sản | Tư vấn và triển khai dự án |
|---|---|---|
| Bán cái gì | Khả năng tìm người mua và chốt giao dịch | Chuyên môn đưa dự án từ ý tưởng tới triển khai |
| Khách trả tiền | Thường là chủ đầu tư, theo thỏa thuận | Chủ đầu tư hoặc chủ đất |
| Cách thu | Hoa hồng theo giao dịch | Phí theo giai đoạn, theo tháng hoặc trọn gói |
| Công việc chính | Chọn dự án, quảng cáo, chăm khách, xem nhà, giữ chỗ, chốt | Rà pháp lý, tính khả thi, thị trường, sản phẩm, tiến độ, phối hợp nhà thầu |
| Chu kỳ | Ngắn đến vừa | Dài, nhiều tháng đến nhiều năm |
| Chi phí bỏ trước | Quảng cáo, đội bán hàng | Người giỏi chuyên môn, ít tốn quảng cáo |
| Rủi ro lớn nhất | Không bán được, hoa hồng bị treo | Tư vấn sai, dự án vướng pháp lý, chậm thu phí |
| Số đo | Khách tiềm năng, lịch hẹn, giữ chỗ, giao dịch, tiền thực thu | Mốc đạt đúng hạn, hồ sơ được duyệt, phí đã thu |
| Người phụ trách | Kinh doanh BĐS | Phát triển dự án BĐS |

### Giống nhau

- Cùng phụ thuộc **pháp lý dự án** và sức khỏe của chủ đầu tư.
- Cùng cần hiểu thị trường, sản phẩm, giá và người mua.
- Cùng bán bằng uy tín, khách chủ yếu là tổ chức hoặc người chi số tiền lớn.
- Cùng cần hợp đồng ghi rõ phạm vi, mốc trả tiền và trách nhiệm.

### Hai mảng nuôi nhau

Môi giới cho biết khách thật đang mua gì, đó là dữ liệu để tư vấn sản phẩm. Ngược lại, tư vấn từ sớm có thể mở đường để mình được phân phối dự án đó.

**Cần tách rõ:** nếu vừa tư vấn vừa bán cùng một dự án thì phải nói rõ với chủ đầu tư, và không cam kết số bán khi chỉ làm tư vấn.

**Điều kiện pháp lý của môi giới:** theo em hiểu về Luật Kinh doanh bất động sản 29/2023, phải hoạt động qua doanh nghiệp và người môi giới cần chứng chỉ. Em chưa đối chiếu văn bản trong lượt này, Pháp lý cần kiểm trước khi làm, kể cả bản mới áp dụng từ 01/07/2027.

Còn việc **tự làm chủ đầu tư** thì không nằm trong hai mảng này, em để riêng như một bước sau.

## Sếp (2026-12-28 13:29 UTC)

Môi giới BĐS. Kể từ khi có dự án đầu tiên, em phải biết kinh doanh làm gì, cần gì. MKT cần gì và làm gì. Từng bộ phận phòng ban và team sẽ làm gì, phân xuống thì từng agent làm gì.

## Javis (2026-12-28 13:29 UTC)

Dạ, từ dự án đầu tiên mình đi theo 4 chặng, **chưa qua cổng nhận dự án thì chưa chi tiền marketing**.

### 4 chặng của dự án đầu tiên

Thời lượng là em đề xuất, chỉnh theo dự án thật.

| Chặng | Việc chính | Đạt khi |
|---|---|---|
| 0. Nhận dự án (tuần 1) | Kiểm pháp lý, hợp đồng phân phối, hoa hồng, tính lãi | Sếp duyệt nhận |
| 1. Chuẩn bị (tuần 2-3) | Bộ bán hàng, trang đích, đo lường, đội sale | Gọi thử được, khách để lại số thì có người nhận |
| 2. Chạy bán (từ tuần 4) | Chạy thử nhỏ, gọi khách, dẫn xem, giữ chỗ, cọc | Có số thật để quyết tăng hay dừng |
| 3. Thu tiền, tổng kết | Đối soát, thu hoa hồng, rút bài học | Tiền đã về, có bộ mẫu cho dự án sau |

### Kinh doanh và Marketing

| | Kinh doanh | Marketing |
|---|---|---|
| **Làm gì** | Thẩm định dự án, quản giỏ hàng, gọi khách, dẫn tham quan, chốt, đòi hoa hồng | Chân dung khách, thông điệp, nội dung, quảng cáo, trang đích, đo lường |
| **Cần gì** | Hợp đồng phân phối, bảng giá, giỏ hàng, chính sách bán, người bán có chứng chỉ | Tài liệu được chủ đầu tư cho dùng, ảnh thật, pháp lý dự án, ngân sách, tài khoản quảng cáo |
| **Trả cho bên kia** | Khách nào tốt, khách từ chối vì sao | Khách tiềm năng kèm nguồn |
| **Số đo** | Liên hệ, tham quan, cọc, ký, tiền thu | Chi phí mỗi khách tiềm năng và mỗi lịch hẹn |

Nhịp chung: **khách mới được gọi trong 15 phút giờ làm việc**, mỗi tuần hai bên đối số một lần.

### Từng Team

| Team | Làm gì |
|---|---|
| BOD_DieuHanh | Duyệt nhận dự án, ngân sách, điểm dừng |
| BDS_Sales | Chủ trì cả 4 chặng |
| MKT_Digital | Quảng cáo, đo lường, báo cáo tuần |
| MKT_Media | Bài viết, hình, video |
| MKT_Tech | Trang đích, form, luồng dữ liệu khách |
| MKT_Trade, KD_Sales | Chưa dùng riêng ở dự án đầu, BDS_Sales đã có người phụ trách tăng trưởng và CSKH |
| OPS_Backoffice | Hợp đồng, sổ sách, tuyển sale |
| BDS_Project | Hỗ trợ thẩm định khi pháp lý hoặc khả thi phức tạp |
| EDU_Training | Tập huấn sale nếu cần |

### Từng agent

| Agent | Việc trong dự án |
|---|---|
| Kinh doanh BĐS | Chủ trì: thẩm định, giỏ hàng, phễu, hoa hồng |
| Phát triển dự án BĐS | Soát khả thi, tiến độ dự án |
| Chiến lược & Nghiên cứu | Đối thủ cùng khu, chân dung người mua |
| Tăng trưởng & Bán hàng | Kịch bản gọi, xử lý từ chối, chấm điểm khách |
| CSKH | Chăm khách đã giữ chỗ, lịch thanh toán |
| Digital | Kế hoạch và tối ưu quảng cáo, UTM |
| Content | Thông điệp, bài, kịch bản video, PR |
| Designer | Banner, tài liệu bán hàng |
| Editor | Video dự án, clip ngắn, phụ đề |
| Tech | Trang đích, form, chống trùng khách |
| Pháp lý | Điều kiện bán, hợp đồng, soát quảng cáo |
| Tài chính | Lãi 3 kịch bản, công nợ hoa hồng |
| Điều phối | Bảng việc, hạn, báo cáo xanh/vàng/đỏ |
| Chánh văn phòng | Bản tin và việc chờ Sếp quyết |
| Cố vấn Chiến lược | Có nên nhận, có nên tăng tiền |
| Phản biện | Soi giả định trước khi trình Sếp |
| Nhân sự | Tuyển và hội nhập sale |
| Đào tạo | Bài tập huấn sản phẩm cho sale |

**Phần phải là người thật:** gọi điện, gặp khách, dẫn xem, ký và nhận tiền đúng quy định. Agent chỉ chuẩn bị, nhắc và đối số.

Quy trình đã có để dùng: thẩm định và dựng giỏ hàng, chiến dịch tạo khách, đối soát tuần (chưa chạy thử). Nếu Sếp thấy khung này đúng, em lưu thành tài liệu chuẩn. Còn để đi vào chặng 0, Sếp cho em biết **đã có dự án hay người bán nào chưa**.

## Sếp (2026-12-28 13:32 UTC)

trong môi giới bds, sẽ có dự án mới cũng sẽ có dự án đã bán qua 1 hoặc 2 nhịp rồi mới mời công ty mình nhảy vào làm. Cho nên Cũng nên có hướng triển khai cho cả 2 loại này. Đầu vào phải nắm mới biết chạy như nào, làm như nào và các bộ phận phối hợp ra làm sao

## Javis (2026-12-28 13:33 UTC)

Dạ, hai loại khác nhau ở câu hỏi đầu tiên. Dự án mới hỏi **"sản phẩm này bán cho ai"**, còn dự án đã bán hỏi **"vì sao phần còn lại chưa bán được"**.

### So sánh

| | A. Mở bán mới | B. Đã bán 1-2 đợt |
|---|---|---|
| Hàng | Đầy đủ, còn căn đẹp | Phần còn lại, có thể là căn khó |
| Dữ liệu | Chưa có, phải chạy thử | Có lịch sử bán, khách, quảng cáo cũ (nếu được giao) |
| Rủi ro chính | Đoán sai khách, pháp lý chưa đủ | Tiếng xấu, giá lệch, khách trùng, đại lý khác tranh chấp |
| Việc đầu tiên | Chân dung khách, định vị, chạy thử | Khám bệnh: tìm điểm nghẽn |
| Marketing | Tạo nhận biết, thu khách mới | Góc bán mới, đánh trúng lý do từ chối |

### Đầu vào phải có

**Cả hai loại:**
- Pháp lý và điều kiện được bán.
- Hợp đồng phân phối: phạm vi, độc quyền hay không, mức và mốc trả hoa hồng.
- Bảng giá, giỏ hàng, chính sách bán, tiến độ thi công.
- Ai trả tiền quảng cáo, chỉ tiêu số căn và thời hạn.

**Thêm cho loại B** (thiếu thì đừng nhận chỉ tiêu cứng):
- Đã bán bao nhiêu, căn nào còn, vì sao còn.
- Khách từ chối vì gì, bao nhiêu cọc bị hủy.
- Ai đã bán, chi phí quảng cáo và số khách thu được.
- Quy định khách trùng giữa các đơn vị bán.
- Phản ánh của khách, hoa hồng đơn vị trước có bị nợ không.

### Cách chạy

**Loại A:** kiểm hồ sơ → nghiên cứu khách → chuẩn bị bộ bán hàng → chạy thử nhỏ → đạt thì tăng tiền.

**Loại B:** kiểm hồ sơ → khám bệnh → **kết luận nghẽn ở đâu** → sửa → chạy thử trên phần còn lại.

| Nghẽn ở | Cách xử lý |
|---|---|
| Giá, chính sách | Đề xuất chủ đầu tư chỉnh, không sửa thì cân nhắc từ chối |
| Sản phẩm | Gom nhóm căn, tìm đúng nhóm người mua |
| Niềm tin, pháp lý, tiến độ | Phải có giấy tờ và bằng chứng trước khi quảng cáo |
| Thông điệp, kênh | Làm lại nội dung và quảng cáo |
| Đội bán | Đổi kịch bản, tập huấn, tăng tốc độ gọi |

### Ai phối hợp ở đâu

| Bước | Chủ trì | Hỗ trợ | Riêng loại B |
|---|---|---|---|
| Kiểm hồ sơ | Kinh doanh BĐS | Pháp lý, Phát triển dự án | Soát tranh chấp, khách trùng |
| Nghiên cứu / khám bệnh | Chiến lược & Nghiên cứu | Digital, CSKH | Đọc số cũ, hỏi sale cũ và khách từ chối |
| Quyết nhận | Sếp | Tài chính, Phản biện, Cố vấn | Lãi tính trên hàng còn lại |
| Chuẩn bị | Content | Designer, Editor, Tech | Góc bán mới |
| Chạy | Digital và đội sale | Tăng trưởng & Bán hàng | Loại trùng khách cũ |
| Đối soát | Kinh doanh BĐS | Tài chính, Điều phối | Tách giao dịch của mình và đơn vị trước |

**Cổng chung:** pháp lý chưa đủ, hoa hồng không ghi rõ bằng văn bản, hoặc tính ra không lãi thì không nhận.

Bước hợp lý tiếp theo là em gộp khung này thành **phiếu đầu vào một trang** để Sếp gửi chủ đầu tư điền. Sếp muốn thì em viết luôn.

<!-- JAVIS_CARD: {"type":"buttons","buttons":[{"label":"Viết phiếu đầu vào","reply":"Viết phiếu đầu vào một trang cho cả dự án mở bán mới và dự án đã bán 1-2 đợt, lưu thành tài liệu"}]} -->

## Sếp (2026-12-28 13:35 UTC)

thường cđt có link thông tin dự án rồi sẽ bổ sung dần các thông tin vào trong đó, nên nếu sếp gửi cho em link thì em chạy được không

## Javis (2026-12-28 13:35 UTC)

Dạ được, Sếp cứ gửi link. Em đọc, đối chiếu với đầu vào cần có, rồi báo ngay **cái gì đã đủ, cái gì thiếu, cái gì mâu thuẫn**.

### Link nào đọc được

| Loại link | Khả năng |
|---|---|
| Trang web công khai | Đọc được phần chữ, trang tải nội dung bằng mã có thể bị thiếu |
| Google Drive, Sheets, Docs | Đọc được nếu đã chia sẻ cho tài khoản Google đang nối với em |
| PDF, bảng giá | Thường đọc được, bản scan mờ cần soát lại số |
| Phải đăng nhập, nhóm Zalo, app riêng | Thường không vào được, Sếp tải file gửi em |
| Video | Hạn chế, nên gửi kèm tài liệu chữ |

### Khi chủ đầu tư bổ sung dần

Em **không tự biết** khi link có thông tin mới. Có 2 cách:

- Sếp nhắn "cập nhật dự án", em đọc lại và chỉ ra phần thay đổi.
- Em đặt lịch kiểm tra hằng ngày, nếu Sếp muốn và link đọc được tự động.

Mỗi dự án em lập một hồ sơ riêng theo mã (kiểu `CMB-271226`), ghi ngày đọc và nguồn, để bảng giá cũ không bị dùng nhầm.

### Sếp cần lưu ý

- Thông tin trên link **chưa phải là pháp lý đã xác nhận**. Hoa hồng, quyền phân phối, điều kiện bán vẫn cần văn bản.
- Link thường thiếu số của dự án đã bán dở, như lý do khách từ chối hay cọc bị hủy. Phần này Sếp phải hỏi chủ đầu tư.

Sếp gửi link kèm một câu: **dự án mới hay đã bán mấy đợt rồi**.

## Sếp (2026-12-28 13:39 UTC)

thường sẽ có quy trình vẽ căn, làm video dự án do cung cấp thông tin, lên kế hoạch chạy ads, báo cáo mỗi ngày, mỗi tuần, đưa ra định hướng điều chỉnh ngay trong ngày, trong tuần

## Javis (2026-12-28 13:39 UTC)

Dạ, em hiểu là một vòng chạy hằng ngày như dưới đây. "Vẽ căn" em đang hiểu là **dựng hình mặt bằng, phối cảnh từng loại căn**; nếu Sếp nói ý khác thì chỉnh em.

### Chuỗi việc khi nhận thông tin dự án

| Bước | Việc | Ai làm | Ra cái gì |
|---|---|---|---|
| 1 | Đọc link, lập hồ sơ | Kinh doanh BĐS, Pháp lý | Đủ, thiếu, được phép nói gì |
| 2 | Vẽ căn | Designer | Hình từng loại căn từ mặt bằng của chủ đầu tư |
| 3 | Video dự án | Content viết kịch bản, Editor dựng | Video dài và clip ngắn |
| 4 | Kế hoạch ads | Digital | Kênh, tệp khách, ngân sách, mức dừng |
| 5 | Trang đích, đo lường | Tech | Khách để lại số, biết đến từ đâu |
| 6 | Chạy và gọi khách | Digital, đội sale | Khách, lịch hẹn, phản hồi |
| 7 | Báo cáo, điều chỉnh | Digital, Kinh doanh BĐS, Điều phối | Việc sửa ngay |

Hình và video dựng thêm phải ghi rõ **hình minh họa**, không vẽ khác mặt bằng gốc.

### Báo cáo và điều chỉnh

| | Hằng ngày | Hằng tuần |
|---|---|---|
| Xem gì | Tiền tiêu, khách mới, giá mỗi khách, khách đã gọi, chất lượng khách | Lịch hẹn, tham quan, cọc, mẫu và tệp thắng thua, lý do từ chối |
| Chỉnh gì | Tắt mẫu kém, đổi tệp, dồn ngân sách, nhắc sale gọi sót | Đổi góc bán, làm hình và video mới, tăng giảm ngân sách |
| Ai quyết | Sửa nhỏ trong mức Sếp cho phép | Sếp duyệt |

Mỗi báo cáo ngắn theo mẫu: **số → vấn đề → việc sửa → ai làm → hạn**.

Một lưu ý: số vài giờ còn ít, đổi liên tục làm quảng cáo khó ổn định. Trong ngày chỉ nên xử lý cái lệch rõ, ví dụ tiêu gấp đôi giá khách mục tiêu mà chưa ra khách nào.

### Để chạy được thật

- Tài khoản quảng cáo của dự án phải nối vào, em chưa kiểm trong lượt này.
- Sale phải ghi kết quả cuộc gọi hằng ngày, không thì chỉ biết số lượng khách.
- Sếp chốt mức được tự sửa. Em đề xuất: tắt mẫu kém thì được, **tăng ngân sách phải hỏi Sếp**.

Sếp thấy đúng chuỗi này thì em gộp cùng phiếu đầu vào thành quy trình chuẩn cho môi giới, dùng cho cả hai loại dự án.

<!-- JAVIS_CARD: {"type":"buttons","buttons":[{"label":"Gộp thành quy trình chuẩn","reply":"Gộp chuỗi việc, phiếu đầu vào và báo cáo ngày, tuần thành một tài liệu quy trình chuẩn môi giới BĐS cho cả dự án mới và dự án đã bán dở"}]} -->

## Sếp (2026-12-28 13:40 UTC)

sếp giờ không nhớ nổi quy trình chi tiết nhưng đại loại sếp nới đến đâu e cứ nhớ, rồi sẽ phân định tổng hợp lại rồi dựng 1 quy trình chính, sau đó phân xuống quy trình nhỏ cho các team

## Javis (2026-12-28 13:40 UTC)

Dạ, em mở một **sổ nháp** để ghi dồn, Sếp nhớ đến đâu nói đến đó.

## Javis (2026-12-28 13:41 UTC)

Dạ được, Sếp không cần nhớ đủ hay đúng thứ tự. **Nhớ đến đâu nói đến đó, em ghi dồn, phân loại và tổng hợp.**

Em đã mở [sổ nháp quy trình môi giới](Javis/quy-trinh-moi-gioi-bds-nhap.md), ghi sẵn những ý Sếp nói từ nãy. Sổ tách riêng:

- Ý Sếp đã nêu.
- Phần em đề xuất, Sếp chưa duyệt.
- Câu cần Sếp xác nhận.
- Pháp lý cần kiểm.

Khi Sếp bảo đủ, em sẽ làm theo thứ tự: **dựng 1 quy trình chính, Sếp duyệt, rồi tách quy trình nhỏ cho từng Team**. Trước đó em chưa tạo hay sửa workflow nào.

Sếp cứ nói tiếp, kể theo chuyện một dự án từng làm cũng được.

## Sếp (2026-12-28 13:45 UTC)

[FILE ĐANG MỞ trong trình sửa của Javis: C:\Users\Admin\javis-os\brains\Brain Default\Javis\quy-trinh-moi-gioi-bds-nhap.md
Đây là file người dùng ĐANG LÀM VIỆC TRÊN ĐÓ - coi như đầu vào của cuộc trò chuyện này. Đọc nó trước khi trả lời. Khi được yêu cầu sửa/viết thêm/dọn lại mà không nói rõ file nào thì ghi thẳng vào chính file này.]

ví dụ dự án Sun FourS, bán mấy đợt rồi, giờ cđt có giỏ hàng, thì đưa qua cho mình có mã căn, diện tích, view, giá, các giá của phương thức thanh toán, thì kinh doanh cần có công cụ tư vấn cho khách. Media cần thiết kế hình ảnh trỏ căn, video phân tích căn,. Các video phân tích thị trường Đà Nẵng, phân khu, quy hoạch tác động dự án, các tiện ích, cđt,. Agent digital thì lập plan xin chi phí triển khai ngay ngân sách, lên tuyến nội dung triển khai ads, phối hợp content viết content media ads (brief lại cho team media). Viết content ads trên các nền tảng đảm bảo tiêu chí nền tảng và các câu từ cấm của nền tảng, câu hook, dẫn chứng, bật ads đặt cú pháp chiến dịch, để sau này kéo dữ liệu xuống làm báo cáo, report và realtime.

## Javis (2026-12-28 13:45 UTC)

Dạ, em đã ghi phần Sun FourS vào [sổ nháp](Javis/quy-trinh-moi-gioi-bds-nhap.md). Em hiểu **"vẽ căn" là hình trỏ căn**, tức chỉ vị trí căn trên mặt bằng kèm thông tin chính, Sếp xác nhận giúp em.

### Luồng đang hình thành

| Bộ phận | Nhận vào | Làm ra |
|---|---|---|
| Kinh doanh | Giỏ hàng: mã căn, diện tích, view, giá, phương thức thanh toán | Công cụ tư vấn khách |
| Media | Giỏ hàng, mặt bằng, brief | Hình trỏ căn, video phân tích căn, video thị trường và dự án |
| Digital | Hồ sơ dự án | Plan, đề nghị chi phí, tuyến nội dung, brief Media, chạy ads |
| Content | Tuyến nội dung | Nội dung đúng luật từng nền tảng, có hook và dẫn chứng |
| Đo lường | Cú pháp chiến dịch | Báo cáo ngày, tuần và gần realtime |

### Em bổ sung 3 đề xuất

- **Công cụ tư vấn:** sale chọn căn và phương thức thanh toán, ra ngay số tiền từng đợt và phiếu báo giá có ghi ngày.
- **Cú pháp chiến dịch:** `MãDựÁn_Kênh_MụcTiêu_TệpKhách_ddmmyy`, mẫu quảng cáo gắn thêm mã nội dung và mã căn. Phải chốt trước khi bật ads.
- **Video quy hoạch, thị trường:** mỗi thông tin phải có nguồn và ngày. Hạ tầng mới là đề xuất thì không được nói như đã triển khai.

Sếp nói tiếp đoạn sau khi có khách để lại số: **ai nhận, gọi thế nào, chăm tới lúc cọc ra sao**. Đó là đoạn sổ nháp còn trống nhiều nhất.

## Sếp (2026-12-28 13:49 UTC)

[File đính kèm để ĐỌC (đường dẫn):
- C:\Users\Admin\javis-os\server\.staging\_6C3C4D6C-BBF8-4876-B9D3-7477EAD9DE4B_.png
- C:\Users\Admin\javis-os\server\.staging\_889C9253-87BE-43F3-9E25-230B3FFBCB6E_.png
- C:\Users\Admin\javis-os\server\.staging\_AA237C8E-E8CB-43E8-A21F-AE85806150E4_.png
Mặc định: chỉ đọc file rồi trả lời, KHÔNG tự lưu đi đâu.
CHỈ khi user yêu cầu rõ (vd "lưu vào source", "ingest", "ghi vào second brain") thì mới: chuyển thành .md (ảnh thì đọc hiểu + mô tả) lưu vào Sources="C:\Users\Admin\javis-os\brains\Brain Default\sources" (ảnh gốc chuyển vào Attachments="C:\Users\Admin\javis-os\brains\Brain Default\attachments"), kèm frontmatter source.]

sếp đang đặt tên cho chiến dịch là: SunFourS_Meta_Lead_TepKhachA_281226, em xem cú pháp có ổn (tên dự án-phase (hoặc sàn)_Form/mess (định dạng)_ngày/tháng/năm (ngày tháng năm)_chân dung target_....

Còn nhóm và quảng cáo thì như hình

## Javis (2026-12-28 13:50 UTC)

Sếp, **khung tên chiến dịch ổn về ý, nhưng cách đang đặt trong hình sẽ khó kéo báo cáo**. Cần sửa cho đều trước khi áp cho Sun FourS.

### Chỗ đang vướng

| Cấp | Trong hình | Hệ quả |
|---|---|---|
| Chiến dịch | Lẫn `_` với ` - `, có khoảng trống và dấu | Không tách cột tự động được |
| Chiến dịch | Ngày kiểu `5122026`, `4102026` | Số chữ số không đều, dễ đọc sai |
| Chiến dịch | `CBO` nằm ở chỗ chân dung | Lẫn kiểu ngân sách với tệp khách |
| Nhóm | `Trang Sức - Bản sao`, có cái kèm `30.11` | Mỗi tên một kiểu |
| Quảng cáo | Các dòng đang thấy đều là `Post4_Video4_KB4-OT1 - Bản sao` | Chỉ nhìn tên quảng cáo thì không biết thuộc tệp nào |

### Cú pháp em đề xuất

| Cấp | Công thức | Ví dụ |
|---|---|---|
| Chiến dịch | `DuAn_Phase_Kenh_DinhDang_TepKhach_ddmmyy` | `SunFourS_P2_Meta_Form_LAL-TrangSuc_281226` |
| Nhóm | `TepKhach_KhuVuc_DoTuoi_ddmmyy` | `LAL-TrangSuc_DN_30-55_281226` |
| Quảng cáo | `MaPost_MaVideo_KichBan_Hook_MaCan` | `P04_V04_KB4-OT1_H1_CH1205` |

Mã căn, khu vực, độ tuổi và `P2` là ví dụ giả định.

- `_` ngăn giữa các trường, `-` nối trong một trường.
- Không dấu, không khoảng trắng, xóa hết "Bản sao".
- Thứ tự cố định: `Form` hoặc `Mess` luôn đứng ở ô định dạng. `Lead` là mục tiêu nên bỏ.
- Đặt tên xong **trước khi đăng**, vì UTM lấy theo tên có thể không đổi khi Sếp sửa tên sau.

### Một điểm ngoài tên

Hình cho thấy **57 nhóm và 448 quảng cáo**, nhiều dòng chưa qua giai đoạn máy học. Có thể ngân sách đang bị chia mỏng, nhưng em cần số chi tiêu và khách theo từng nhóm mới kết luận được. Sếp xuất file báo cáo gửi em thì em soi.

Em đã ghi cú pháp này vào [sổ nháp](Javis/quy-trinh-moi-gioi-bds-nhap.md) ở dạng chờ Sếp duyệt.

## Sếp (2026-12-28 13:51 UTC)

em xem giống như hình anh gửi em

## Javis (2026-12-28 13:51 UTC)

Dạ, em hiểu là **anh muốn đặt tên đúng theo kiểu trong hình**, nên em giữ kiểu của anh, không đổi sang cú pháp em đưa ra.

| Cấp | Công thức theo hình | Áp cho Sun FourS |
|---|---|---|
| Chiến dịch | `DựÁn-SànPhase_Form_ngàythángnăm - ChânDung` | `Sun FourS-SGLPhase1_Form_28122026 - Trang Sức` |
| Nhóm | `ChânDung` | `Trang Sức`, `LAL Trang Sức`, `DLND` |
| Quảng cáo | `Post_Video_KịchBản` | `Post1_Video1_KB1-OT1` |

`SGL`, `Phase1`, ngày và số bài là em lấy làm ví dụ, anh thay theo thực tế.

Em chỉ đề nghị 2 chỉnh nhỏ, không đổi kiểu đặt:

- **Ngày luôn đủ 8 số:** `05122026`, không viết `5122026`.
- **Xóa đuôi "- Bản sao"** sau khi nhân bản.

Em đã ghi vào [sổ nháp](Javis/quy-trinh-moi-gioi-bds-nhap.md). Nếu ý anh là xem thêm hình khác thì tin này chưa có hình đính kèm, anh gửi lại giúp em.

## Sếp (2026-12-28 13:52 UTC)

e nhớ vào sổ nháp tạm đi, anh nhớ đến đâu anh nói em để em ghi vào rồi mình sắp lại cho đúng việc của team nào, agent nào

## Javis (2026-12-28 13:52 UTC)

Dạ, anh cứ nói, em ghi vào [sổ nháp](Javis/quy-trinh-moi-gioi-bds-nhap.md). Đến giờ sổ đã có **15 ý của anh**, phần em đề xuất để riêng.

Khi anh bảo đủ, em sẽ sắp lại theo **từng bước → Team nào → agent nào → đầu vào, đầu ra**, anh duyệt rồi mới dựng quy trình.

Anh nói tiếp đi ạ.

## Sếp (2026-12-28 13:53 UTC)

em dựa vào sơ đồ công ty mình, sơ đồ phòng, sơ đồ team và tính chuyên môn/chức năng của từng agent. Em lên cho anh các sơ đồ của bds môi giới, bds dự án trước. Rồi khi nào phù hợp thì sếp mới bảo em đưa vào sổ nháp nhé.

## Javis (2026-12-28 13:53 UTC)

Anh, đây là bản sơ đồ để anh xem và chỉnh. **Em chưa đưa vào sổ nháp**, chờ anh bảo.

### 1. Mảng Bất động sản trong công ty

```
SẾP (duyệt)
 └─ BOD_DieuHanh: Chánh văn phòng, Cố vấn, Tài chính, Phản biện
     │
     ├─ MÔI GIỚI: Team BDS_Sales
     │    Trưởng: Kinh doanh BĐS
     │
     ├─ DỰ ÁN (tư vấn, triển khai): Team BDS_Project
     │    Trưởng: Phát triển dự án BĐS
     │
     └─ HỖ TRỢ CHUNG
          ├─ MKT_Digital: trưởng Digital
          ├─ MKT_Media:   trưởng Content
          ├─ MKT_Tech:    trưởng Tech
          └─ OPS_Backoffice: trưởng Điều phối
```

### 2. Luồng Môi giới

```
1. NHẬN DỰ ÁN ......... BDS_Sales
   Kinh doanh BĐS (chủ trì), Pháp lý, Tài chính*, Phản biện
   Ra: hồ sơ, giỏ hàng, tính lãi
   ◆ CỔNG: Sếp duyệt nhận
        ▼
2. CHUẨN BỊ BÁN ....... BDS_Sales + MKT_Tech
   Tăng trưởng & Bán hàng: kịch bản tư vấn
   Tech: công cụ tư vấn, trang đích, đo lường
        ▼
3. SẢN XUẤT ........... MKT_Media
   Content: tuyến nội dung, kịch bản
   Designer: hình trỏ căn
   Editor: video căn, thị trường, dự án
   Pháp lý: soát trước khi đăng
        ▼
4. CHẠY ADS ........... MKT_Digital
   Digital: plan, xin ngân sách, brief, chạy, tối ưu
   ◆ CỔNG: Sếp duyệt ngân sách
        ▼
5. TƯ VẤN, CHỐT ....... BDS_Sales + đội sale người thật
   Sale gọi, dẫn xem, chốt cọc
   Tăng trưởng: chấm khách, xử lý từ chối
        ▼
6. SAU CỌC ............ BDS_Sales
   CSKH: chăm khách, lịch thanh toán
   Kinh doanh BĐS + Tài chính*: đối soát, hoa hồng
        ▼
7. BÁO CÁO ............ ngày: Digital | tuần: Kinh doanh BĐS
   Điều phối*: theo hạn  →  quay lại bước 3, 4 để chỉnh
```

### 3. Luồng Dự án (tư vấn và triển khai)

```
1. TIẾP NHẬN .......... Phát triển dự án BĐS
   Ra: nhu cầu, hồ sơ đất, phạm vi, phí
        ▼
2. RÀ PHÁP LÝ ......... Pháp lý
   Ra: còn thiếu giấy gì, điểm chặn
        ▼
3. KHẢ THI ............ Chiến lược & Nghiên cứu (thị trường)
   Tài chính (3 kịch bản), Kinh doanh BĐS (bán được không)
        ▼
4. PHƯƠNG ÁN .......... Phát triển dự án + Cố vấn, Phản biện
   ◆ CỔNG: khách và Sếp chốt, ký hợp đồng
        ▼
5. TRIỂN KHAI ......... Phát triển dự án + Điều phối
   Hồ sơ, nhà thầu, tiến độ, vốn
        ▼
6. THEO DÕI TUẦN ...... Điều phối, Tài chính
        ▼
7. BÀN GIAO ........... chuyển sang Môi giới nếu được phân phối
```

**Dấu `*`:** agent này chưa nằm trong BDS_Sales, cần gọi thêm hoặc bổ sung vào Team. Đó là Tài chính và Điều phối; em chưa sửa Team nào.

Anh xem giúp em **bước nào đang sai với cách làm thực tế**, nhất là bước 5 của Môi giới: đội sale là người của mình hay thuê cộng tác viên?

## Sếp (2026-12-28 13:54 UTC)

vẽ sơ đồ cây, dạng biểu đồ chứ không phải dạng text. làm lại

## Javis (2026-12-28 13:55 UTC)

Anh xem 3 biểu đồ dưới đây. **Em vẫn chưa đưa vào sổ nháp.**

### 1. Cây tổ chức mảng Bất động sản

```svg-inline
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 625" font-family="sans-serif" font-size="13" text-anchor="middle">
<title>Cây tổ chức mảng Bất động sản</title>
<path d="M380 50V76M380 132V158M125 158H635M125 158V180M380 158V180M635 158V180M25 240V600M280 240V560M535 240V400" stroke="#8a94a6" stroke-width="2" fill="none"/>
<path d="M25 280H40M25 320H40M25 360H40M25 400H40M25 440H40M25 480H40M25 520H40M25 560H40M25 600H40M280 280H295M280 320H295M280 360H295M280 400H295M280 440H295M280 480H295M280 520H295M280 560H295M535 280H550M535 320H550M535 360H550M535 400H550" stroke="#8a94a6" stroke-width="2"/>
<rect x="310" y="10" width="140" height="40" rx="8" fill="#1f2a44"/><text x="380" y="35" fill="#fff" font-weight="bold">SẾP (duyệt)</text>
<rect x="170" y="76" width="420" height="56" rx="8" fill="#3b4a6b"/><g fill="#fff"><text x="380" y="99" font-weight="bold">BOD_DieuHanh</text><text x="380" y="119">Chánh văn phòng (trưởng), Cố vấn, Tài chính, Phản biện...</text></g>
<g fill="#fff"><rect x="10" y="180" width="230" height="60" rx="8" fill="#c2571a"/><rect x="265" y="180" width="230" height="60" rx="8" fill="#1d7a5f"/><rect x="520" y="180" width="230" height="60" rx="8" fill="#5b4ab3"/>
<text x="125" y="205" font-weight="bold">MÔI GIỚI</text><text x="125" y="225">Team BDS_Sales</text><text x="380" y="205" font-weight="bold">DỰ ÁN (tư vấn, triển khai)</text><text x="380" y="225">Team BDS_Project</text><text x="635" y="205" font-weight="bold">HỖ TRỢ CHUNG</text><text x="635" y="225">Các Team dùng chung</text></g>
<g fill="#fdebdc" stroke="#c2571a"><rect x="40" y="264" width="200" height="32" rx="6"/><rect x="40" y="304" width="200" height="32" rx="6"/><rect x="40" y="344" width="200" height="32" rx="6"/><rect x="40" y="384" width="200" height="32" rx="6"/><rect x="40" y="424" width="200" height="32" rx="6"/><rect x="40" y="464" width="200" height="32" rx="6"/><rect x="40" y="504" width="200" height="32" rx="6"/><rect x="40" y="544" width="200" height="32" rx="6"/><rect x="40" y="584" width="200" height="32" rx="6"/></g>
<g fill="#222"><text x="140" y="285" font-weight="bold">Kinh doanh BĐS (trưởng)</text><text x="140" y="325">Tăng trưởng &amp; Bán hàng</text><text x="140" y="365">Digital</text><text x="140" y="405">Content</text><text x="140" y="445">Designer</text><text x="140" y="485">Editor</text><text x="140" y="525">CSKH</text><text x="140" y="565">Pháp lý</text><text x="140" y="605">Phản biện</text></g>
<g fill="#dff3ec" stroke="#1d7a5f"><rect x="295" y="264" width="200" height="32" rx="6"/><rect x="295" y="304" width="200" height="32" rx="6"/><rect x="295" y="344" width="200" height="32" rx="6"/><rect x="295" y="384" width="200" height="32" rx="6"/><rect x="295" y="424" width="200" height="32" rx="6"/><rect x="295" y="464" width="200" height="32" rx="6"/><rect x="295" y="504" width="200" height="32" rx="6"/><rect x="295" y="544" width="200" height="32" rx="6"/></g>
<g fill="#222"><text x="395" y="285" font-weight="bold">Phát triển dự án (trưởng)</text><text x="395" y="325">Kinh doanh BĐS</text><text x="395" y="365">Pháp lý</text><text x="395" y="405">Tài chính</text><text x="395" y="445">Chiến lược &amp; Nghiên cứu</text><text x="395" y="485">Cố vấn Chiến lược</text><text x="395" y="525">Điều phối</text><text x="395" y="565">Phản biện</text></g>
<g fill="#ece9fb" stroke="#5b4ab3"><rect x="550" y="264" width="200" height="32" rx="6"/><rect x="550" y="304" width="200" height="32" rx="6"/><rect x="550" y="344" width="200" height="32" rx="6"/><rect x="550" y="384" width="200" height="32" rx="6"/></g>
<g fill="#222"><text x="650" y="285">MKT_Digital: Digital</text><text x="650" y="325">MKT_Media: Content</text><text x="650" y="365">MKT_Tech: Tech</text><text x="650" y="405">OPS_Backoffice: Điều phối</text></g>
</svg>
```

### 2. Luồng Môi giới

```svg-inline
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 640" font-family="sans-serif" font-size="13">
<title>Luồng công việc môi giới bất động sản</title>
<path d="M145 60V560M270 84H310M270 168H310M270 252H310M270 336H310M270 420H310M270 504H310M270 588H310" stroke="#8a94a6" stroke-width="2" fill="none"/>
<path d="M270 588H290" stroke="#8a94a6"/>
<g fill="#c2571a"><rect x="20" y="10" width="720" height="40" rx="8"/></g><text x="380" y="35" fill="#fff" text-anchor="middle" font-weight="bold">MÔI GIỚI BĐS (chủ trì: Kinh doanh BĐS)</text>
<g fill="#c2571a"><rect x="20" y="56" width="250" height="60" rx="8"/><rect x="20" y="140" width="250" height="60" rx="8"/><rect x="20" y="224" width="250" height="60" rx="8"/><rect x="20" y="308" width="250" height="60" rx="8"/><rect x="20" y="392" width="250" height="60" rx="8"/><rect x="20" y="476" width="250" height="60" rx="8"/><rect x="20" y="560" width="250" height="60" rx="8"/></g>
<g fill="#fff" font-weight="bold" text-anchor="middle"><text x="145" y="81">1. Nhận dự án</text><text x="145" y="102">◆ Sếp duyệt nhận</text><text x="145" y="165">2. Chuẩn bị bán</text><text x="145" y="186">BDS_Sales, MKT_Tech</text><text x="145" y="249">3. Sản xuất nội dung</text><text x="145" y="270">MKT_Media</text><text x="145" y="333">4. Chạy quảng cáo</text><text x="145" y="354">◆ Sếp duyệt ngân sách</text><text x="145" y="417">5. Tư vấn, chốt cọc</text><text x="145" y="438">BDS_Sales</text><text x="145" y="501">6. Sau cọc, hoa hồng</text><text x="145" y="522">BDS_Sales</text><text x="145" y="585">7. Báo cáo ngày, tuần</text><text x="145" y="606">Chỉnh lại bước 3, 4</text></g>
<g fill="#fdebdc" stroke="#c2571a"><rect x="310" y="56" width="430" height="60" rx="8"/><rect x="310" y="140" width="430" height="60" rx="8"/><rect x="310" y="224" width="430" height="60" rx="8"/><rect x="310" y="308" width="430" height="60" rx="8"/><rect x="310" y="392" width="430" height="60" rx="8"/><rect x="310" y="476" width="430" height="60" rx="8"/><rect x="310" y="560" width="430" height="60" rx="8"/></g>
<g fill="#222"><text x="324" y="81">Kinh doanh BĐS, Pháp lý, Tài chính*, Phản biện</text><text x="324" y="102">Ra: hồ sơ, giỏ hàng, tính lãi</text><text x="324" y="165">Tăng trưởng: kịch bản tư vấn</text><text x="324" y="186">Tech: công cụ tư vấn, trang đích, đo lường</text><text x="324" y="249">Content: tuyến bài, kịch bản | Designer: hình trỏ căn</text><text x="324" y="270">Editor: video | Pháp lý: soát trước khi đăng</text><text x="324" y="333">Digital: plan, xin ngân sách, brief Media</text><text x="324" y="354">Chạy, đặt tên chiến dịch, tối ưu</text><text x="324" y="417">Sale (người thật): gọi, dẫn xem, chốt</text><text x="324" y="438">Tăng trưởng: chấm khách, xử lý từ chối</text><text x="324" y="501">CSKH: chăm khách, lịch thanh toán</text><text x="324" y="522">Kinh doanh BĐS, Tài chính*: đối soát, hoa hồng</text><text x="324" y="585">Ngày: Digital | Tuần: Kinh doanh BĐS</text><text x="324" y="606">Điều phối*: theo việc và hạn</text></g>
</svg>
```

### 3. Luồng Dự án

```svg-inline
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 640" font-family="sans-serif" font-size="13">
<title>Luồng tư vấn và triển khai dự án bất động sản</title>
<path d="M145 60V560M270 84H310M270 168H310M270 252H310M270 336H310M270 420H310M270 504H310M270 588H310" stroke="#8a94a6" stroke-width="2" fill="none"/>
<rect x="20" y="10" width="720" height="40" rx="8" fill="#1d7a5f"/><text x="380" y="35" fill="#fff" text-anchor="middle" font-weight="bold">TƯ VẤN, TRIỂN KHAI DỰ ÁN (chủ trì: Phát triển dự án BĐS)</text>
<g fill="#1d7a5f"><rect x="20" y="56" width="250" height="60" rx="8"/><rect x="20" y="140" width="250" height="60" rx="8"/><rect x="20" y="224" width="250" height="60" rx="8"/><rect x="20" y="308" width="250" height="60" rx="8"/><rect x="20" y="392" width="250" height="60" rx="8"/><rect x="20" y="476" width="250" height="60" rx="8"/><rect x="20" y="560" width="250" height="60" rx="8"/></g>
<g fill="#fff" font-weight="bold" text-anchor="middle"><text x="145" y="91">1. Tiếp nhận</text><text x="145" y="175">2. Rà pháp lý</text><text x="145" y="259">3. Nghiên cứu khả thi</text><text x="145" y="333">4. Phương án</text><text x="145" y="354">◆ Chốt và ký hợp đồng</text><text x="145" y="427">5. Triển khai</text><text x="145" y="511">6. Theo dõi tuần</text><text x="145" y="595">7. Bàn giao</text></g>
<g fill="#dff3ec" stroke="#1d7a5f"><rect x="310" y="56" width="430" height="60" rx="8"/><rect x="310" y="140" width="430" height="60" rx="8"/><rect x="310" y="224" width="430" height="60" rx="8"/><rect x="310" y="308" width="430" height="60" rx="8"/><rect x="310" y="392" width="430" height="60" rx="8"/><rect x="310" y="476" width="430" height="60" rx="8"/><rect x="310" y="560" width="430" height="60" rx="8"/></g>
<g fill="#222"><text x="324" y="81">Phát triển dự án BĐS</text><text x="324" y="102">Ra: nhu cầu, hồ sơ đất, phạm vi, phí</text><text x="324" y="165">Pháp lý</text><text x="324" y="186">Ra: giấy tờ còn thiếu, điểm chặn</text><text x="324" y="249">Nghiên cứu: thị trường | Tài chính: 3 kịch bản</text><text x="324" y="270">Kinh doanh BĐS: có bán được không</text><text x="324" y="333">Phát triển dự án, Cố vấn, Phản biện</text><text x="324" y="354">Khách và Sếp chốt</text><text x="324" y="417">Phát triển dự án, Điều phối</text><text x="324" y="438">Hồ sơ, nhà thầu, tiến độ, vốn</text><text x="324" y="501">Điều phối, Tài chính</text><text x="324" y="522">Tiến độ, chi phí, vốn</text><text x="324" y="585">Phát triển dự án</text><text x="324" y="606">Được phân phối thì chuyển sang Môi giới</text></g>
</svg>
```

**Dấu `*`:** Tài chính và Điều phối chưa nằm trong Team BDS_Sales. Em chưa sửa Team.

Anh chỉ chỗ cần chỉnh, khi ưng thì bảo em đưa vào sổ nháp.

## Sếp (2026-12-28 14:05 UTC)

luồng môi giới:
1. Nhận dự án: sếp sẽ đi gặp cđt, rồi ngồi trao đổi, lấy các thông tin đầu vào. Sau đó về họp triển khai nội dung cho team MKT và kinh doanh 
2. Kinh doanh: đánh giá dự án cùng MKT, thấy ok thì mới tính đến phương án chạy triển khai cho đội ngũ sale ở dưới và MKT làm việc của mình. Training, đào tạo dự án, lên kế hoạch triển khai kinh doanh tổng thể, đặt mục tiêu và phối hợp với phòng mkt 
3. Phòng MKT: nhận thông tin, họp với sếp xin chủ trương, ngồi với sếp và kinh doanh nhận thông tin, định hướng đánh như thế nào. Lên plan cho 1 IMC triển khai chiến dịch tổng thể, từ imc cho media, imc cho digital cùng phối hợp với timeline của kinh doanh. Phân tích, nghiên cứu đối thủ, cho ra hướng triển khai tốt nhất. 
4. Thực thi thì các phòng ban sẽ thực thi chung kế hoạch, team media lên tuyến nội dung, kịch bản quay, dựng làm video, sản xuất ấn phẩm truyền thông branding và ấn phẩm phục vụ kinh doanh bán hàng, làm nhiều idea ấn phẩm. Team digital cũng cần phối hợp với team nghiên cứu để phân tích đối thủ, phân tích thị trường, rồi mới biết mình cần làm gì cho tốt nhất . Phân data CRM, theo dõi, phân tích feedback, trạng thái, tình trạng, và báo cáo report tổng thể cuối tuần, trình bày slide đầu tuần để review
5. Sale chăm sóc khách, nhận data của mkt, gửi thông tin, tư vấn, lên kịch bản chăm khách, gọi khách, gửi tin cho khách, mời khách đi event, báo cáo khách cho MKT, cho lãnh đạo kinh doanh, quản lý kinh doanh. Chốt khách và làm hợp đồng cho khách
6. .................
Sếp mới nghĩ đến đó, em sắp xếp lại thành sơ đồ tổ chức, sơ đồ quy trình trước

## Javis (2026-12-28 14:05 UTC)

Em ghi ý mới của sếp vào sổ nháp trước (chỉ lời sếp, chưa đưa sơ đồ), rồi vẽ.

## Javis (2026-12-28 14:06 UTC)

Em đã ghi ý mới vào sổ nháp (mục 16-21). Hai sơ đồ dưới đây **chưa đưa vào sổ**, chờ sếp duyệt.

### 1. Sơ đồ tổ chức theo luồng của sếp

```svg-inline
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 550" font-family="sans-serif" font-size="13" text-anchor="middle">
<title>Sơ đồ tổ chức môi giới bất động sản</title>
<path d="M230 45H300M380 70V100M135 100H625M135 100V120M380 100V120M625 100V120M135 180V215M380 180V215M625 180V215" stroke="#8a94a6" stroke-width="2" fill="none"/>
<rect x="60" y="22" width="170" height="46" rx="8" fill="#eef0f4" stroke="#8a94a6"/><text x="145" y="50" fill="#222">Chủ đầu tư (bên ngoài)</text>
<rect x="300" y="20" width="160" height="50" rx="8" fill="#1f2a44"/><text x="380" y="50" fill="#fff" font-weight="bold">SẾP</text>
<g fill="#fff"><rect x="20" y="120" width="230" height="60" rx="8" fill="#c2571a"/><rect x="265" y="120" width="230" height="60" rx="8" fill="#5b4ab3"/><rect x="510" y="120" width="230" height="60" rx="8" fill="#1d7a5f"/>
<text x="135" y="145" font-weight="bold">PHÒNG KINH DOANH</text><text x="135" y="166">Kinh doanh BĐS (trưởng)</text><text x="380" y="145" font-weight="bold">PHÒNG MARKETING</text><text x="380" y="166">Kế hoạch IMC</text><text x="625" y="145" font-weight="bold">HỖ TRỢ</text><text x="625" y="166">Dùng chung*</text></g>
<g fill="#fdebdc" stroke="#c2571a"><rect x="20" y="215" width="230" height="56" rx="6"/><rect x="20" y="283" width="230" height="56" rx="6"/><rect x="20" y="351" width="230" height="56" rx="6"/></g>
<g fill="#222"><text x="135" y="238" font-weight="bold">Đào tạo, mục tiêu</text><text x="135" y="259">Tăng trưởng, Đào tạo*</text><text x="135" y="306" font-weight="bold">Đội Sale (người thật)</text><text x="135" y="327">gọi, tư vấn, mời event, chốt</text><text x="135" y="374" font-weight="bold">Chăm khách, hợp đồng</text><text x="135" y="395">CSKH, Pháp lý</text></g>
<g fill="#ece9fb" stroke="#5b4ab3"><rect x="265" y="215" width="230" height="56" rx="6"/><rect x="265" y="283" width="230" height="86" rx="6"/><rect x="265" y="381" width="230" height="70" rx="6"/><rect x="265" y="463" width="230" height="70" rx="6"/></g>
<g fill="#222"><text x="380" y="238" font-weight="bold">Nghiên cứu</text><text x="380" y="259">Chiến lược &amp; Nghiên cứu*</text><text x="380" y="306" font-weight="bold">Media</text><text x="380" y="328">Content, Designer</text><text x="380" y="348">Editor</text><text x="380" y="406" font-weight="bold">Digital</text><text x="380" y="428">Ads, data, report</text><text x="380" y="488" font-weight="bold">CRM, công cụ tư vấn</text><text x="380" y="510">Tech*</text></g>
<g fill="#dff3ec" stroke="#1d7a5f"><rect x="510" y="215" width="230" height="56" rx="6"/><rect x="510" y="283" width="230" height="56" rx="6"/><rect x="510" y="351" width="230" height="56" rx="6"/></g>
<g fill="#222"><text x="625" y="248">Tài chính: ngân sách, hoa hồng</text><text x="625" y="316">Điều phối: timeline, hạn</text><text x="625" y="384">Phản biện: soát kế hoạch</text></g>
</svg>
```

### 2. Sơ đồ quy trình

```svg-inline
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 700" font-family="sans-serif" font-size="13" text-anchor="middle">
<title>Quy trình môi giới bất động sản</title>
<defs><marker id="m" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0L8 4L0 8Z" fill="#8a94a6"/></marker></defs>
<g stroke="#8a94a6" stroke-width="2" fill="none"><path d="M380 70V94" marker-end="url(#m)"/><path d="M380 154V178" marker-end="url(#m)"/><path d="M490 208H548" marker-end="url(#m)"/><path d="M380 238V268" marker-end="url(#m)"/><path d="M380 328V350M135 350H625"/><path d="M135 350V370" marker-end="url(#m)"/><path d="M380 350V370" marker-end="url(#m)"/><path d="M625 350V370" marker-end="url(#m)"/><path d="M135 460V482M625 460V482M135 482H625M380 460V500" marker-end="url(#m)"/><path d="M380 560V584" marker-end="url(#m)"/><path d="M270 620H18V298H268" stroke-dasharray="6 5" marker-end="url(#m)"/></g>
<g fill="#fff"><rect x="220" y="10" width="320" height="60" rx="8" fill="#1f2a44"/><rect x="220" y="94" width="320" height="60" rx="8" fill="#c2571a"/><path d="M380 178L490 208L380 238L270 208Z" fill="#b8860b"/><rect x="550" y="186" width="190" height="44" rx="8" fill="#a33a3a"/><rect x="270" y="268" width="220" height="60" rx="8" fill="#5b4ab3"/><rect x="30" y="370" width="210" height="90" rx="8" fill="#5b4ab3"/><rect x="275" y="370" width="210" height="90" rx="8" fill="#5b4ab3"/><rect x="520" y="370" width="210" height="90" rx="8" fill="#c2571a"/><rect x="220" y="500" width="320" height="60" rx="8" fill="#c2571a"/><rect x="270" y="584" width="220" height="72" rx="8" fill="#1f2a44"/>
<text x="380" y="35" font-weight="bold">1. Nhận dự án</text><text x="380" y="56">Sếp gặp CĐT, lấy đầu vào, họp triển khai</text><text x="380" y="119" font-weight="bold">2. Đánh giá dự án</text><text x="380" y="140">Kinh doanh cùng Marketing</text><text x="380" y="213" font-weight="bold">Dự án ổn?</text><text x="645" y="213">Chưa ổn: dừng*</text><text x="380" y="293" font-weight="bold">3. Chủ trương, IMC</text><text x="380" y="314">Sếp duyệt, đặt mục tiêu</text>
<text x="135" y="396" font-weight="bold">4A. Media</text><text x="135" y="420">Tuyến bài, kịch bản</text><text x="135" y="440">Video, ấn phẩm</text><text x="380" y="396" font-weight="bold">4B. Digital</text><text x="380" y="420">Đối thủ, thị trường</text><text x="380" y="440">Plan, ads, data CRM</text><text x="625" y="396" font-weight="bold">4C. Kinh doanh</text><text x="625" y="420">Đào tạo dự án</text><text x="625" y="440">Kế hoạch bán, đội sale</text>
<text x="380" y="525" font-weight="bold">5. Sale nhận data, chăm khách</text><text x="380" y="546">Gọi, tư vấn, event, chốt, hợp đồng</text><text x="380" y="607" font-weight="bold">Report</text><text x="380" y="627">Tổng cuối tuần</text><text x="380" y="646">Review slide đầu tuần</text></g>
<g fill="#8a94a6"><text x="402" y="258">Ổn</text><text x="135" y="610">Feedback, chỉnh kế hoạch</text><text x="380" y="686">6. Sau hợp đồng: sếp bổ sung sau</text></g>
</svg>
```

**Chỗ em thêm hoặc còn hở:**

- Dấu `*` là em thêm. Đào tạo, Nghiên cứu, Tech, Tài chính và Điều phối **chưa nằm trong Team BDS_Sales**, em chưa sửa Team.
- Ở bước 2, sếp chưa nói dự án không ổn thì làm gì. Em tạm ghi "dừng".

Bước 6 em đề xuất là **theo dõi thanh toán, đối soát hoa hồng với chủ đầu tư, chăm khách sau bán và tổng kết dự án**. Sếp thấy đúng hướng không?

## Sếp (2026-12-28 14:10 UTC)

em đề xuất thì cứ thử vẽ lên đi

## Javis (2026-12-28 14:11 UTC)

Em vẽ riêng **bước 6: sau hợp đồng**, nối tiếp bước 5. Đây là đề xuất của em, **chưa đưa vào sổ nháp**.

```svg-inline
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 660" font-family="sans-serif" font-size="13" text-anchor="middle">
<title>Đề xuất bước 6: sau hợp đồng</title>
<defs><marker id="a" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0L8 4L0 8Z" fill="#8a94a6"/></marker></defs>
<g stroke="#8a94a6" stroke-width="2" fill="none"><path d="M380 60V84" marker-end="url(#a)"/><path d="M380 134V156M135 156H625"/><path d="M135 156V178" marker-end="url(#a)"/><path d="M380 156V178" marker-end="url(#a)"/><path d="M625 156V178" marker-end="url(#a)"/><path d="M135 278V298" marker-end="url(#a)"/><path d="M380 278V298" marker-end="url(#a)"/><path d="M625 278V298" marker-end="url(#a)"/><path d="M135 398V420H625V398M380 398V442" marker-end="url(#a)"/><path d="M380 514V538" marker-end="url(#a)"/><path d="M380 602V610" /></g>
<rect x="240" y="10" width="280" height="50" rx="8" fill="#c2571a"/><text x="380" y="40" fill="#fff" font-weight="bold">5. Khách ký hợp đồng</text>
<rect x="240" y="84" width="280" height="50" rx="8" fill="#1f2a44"/><text x="380" y="114" fill="#fff" font-weight="bold">6. Sau hợp đồng</text>
<g fill="#fff"><rect x="30" y="178" width="210" height="100" rx="8" fill="#c2571a"/><rect x="275" y="178" width="210" height="100" rx="8" fill="#1d7a5f"/><rect x="520" y="178" width="210" height="100" rx="8" fill="#5b4ab3"/>
<text x="135" y="204" font-weight="bold">6A. Thanh toán</text><text x="135" y="228">CSKH, Sale</text><text x="135" y="248">Nhắc lịch đóng đợt</text><text x="135" y="266">Hỗ trợ hồ sơ, vay</text>
<text x="380" y="204" font-weight="bold">6B. Hoa hồng</text><text x="380" y="228">Kinh doanh BĐS, Tài chính</text><text x="380" y="248">Đối soát với CĐT</text><text x="380" y="266">Thu tiền, chia sale</text>
<text x="625" y="204" font-weight="bold">6C. Chăm sau bán</text><text x="625" y="228">CSKH, Content</text><text x="625" y="248">Cập nhật tiến độ dự án</text><text x="625" y="266">Xin giới thiệu khách</text></g>
<g fill="#f1f3f7" stroke="#8a94a6"><rect x="30" y="298" width="210" height="100" rx="8"/><rect x="275" y="298" width="210" height="100" rx="8"/><rect x="520" y="298" width="210" height="100" rx="8"/></g>
<g fill="#222"><text x="135" y="324" font-weight="bold">Theo dõi</text><text x="135" y="348">Đúng hạn, trễ hạn</text><text x="135" y="368">Nguy cơ hủy cọc</text><text x="380" y="324" font-weight="bold">Theo dõi</text><text x="380" y="348">Đã thu, còn nợ</text><text x="380" y="368">Lãi, lỗ từng dự án</text><text x="625" y="324" font-weight="bold">Theo dõi</text><text x="625" y="348">Khiếu nại</text><text x="625" y="368">Khách giới thiệu</text></g>
<rect x="220" y="442" width="320" height="72" rx="8" fill="#1f2a44"/><g fill="#fff"><text x="380" y="468" font-weight="bold">7. Tổng kết đợt bán</text><text x="380" y="488">Chi phí mỗi khách, mỗi giao dịch</text><text x="380" y="506">Được gì, hỏng gì, sửa gì</text></g>
<rect x="220" y="538" width="320" height="64" rx="8" fill="#b8860b"/><g fill="#fff"><text x="380" y="564" font-weight="bold">Sếp quyết định</text><text x="380" y="586">Chạy đợt tiếp, đổi hướng hoặc dừng</text></g>
<text x="380" y="636" fill="#8a94a6">Chạy đợt tiếp: quay lại bước 2, đánh giá lại dự án</text>
</svg>
```

- **Thêm bước 7:** tổng kết đợt bán, vì dự án thường bán nhiều đợt. Số liệu đợt trước là đầu vào cho đợt sau.
- **Chỗ cần sếp xác nhận:** ai thu tiền của khách, chủ đầu tư hay công ty mình? Nếu khách đóng thẳng cho chủ đầu tư, nhánh 6A chỉ còn nhắc lịch và hỗ trợ hồ sơ.

## Sếp (2026-12-28 14:24 UTC)

cđt thu tiền khách, em kết hợp bước 1->7 lại thành 1 biểu đồ đi

## Javis (2026-12-28 14:24 UTC)

Em ghi ý "chủ đầu tư thu tiền khách" vào sổ nháp rồi gộp biểu đồ.

## Javis (2026-12-28 14:24 UTC)

Dưới đây là quy trình gộp từ bước 1 đến 7. **Chủ đầu tư thu tiền khách**, nên bên mình chỉ nhắc lịch, hỗ trợ hồ sơ và thu hoa hồng từ chủ đầu tư.

```svg-inline
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 1040" font-family="sans-serif" font-size="13" text-anchor="middle">
<title>Quy trình môi giới bất động sản từ bước 1 đến 7</title>
<defs><marker id="f" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0L8 4L0 8Z" fill="#8a94a6"/></marker></defs>
<g stroke="#8a94a6" stroke-width="2" fill="none"><path d="M380 70V92" marker-end="url(#f)"/><path d="M380 152V172" marker-end="url(#f)"/><path d="M490 202H548" marker-end="url(#f)"/><path d="M380 232V260" marker-end="url(#f)"/><path d="M380 320V340M135 340H625"/><path d="M135 340V360" marker-end="url(#f)"/><path d="M380 340V360" marker-end="url(#f)"/><path d="M625 340V360" marker-end="url(#f)"/><path d="M135 448V468H625V448M380 448V490" marker-end="url(#f)"/><path d="M380 550V572" marker-end="url(#f)"/><path d="M380 622V642M135 642H625"/><path d="M135 642V662" marker-end="url(#f)"/><path d="M380 642V662" marker-end="url(#f)"/><path d="M625 642V662" marker-end="url(#f)"/><path d="M135 768V788H625V768M380 768V810" marker-end="url(#f)"/><path d="M380 882V904" marker-end="url(#f)"/><path d="M270 940H16V202H268" stroke-dasharray="6 5" marker-end="url(#f)"/></g>
<g fill="#1f2a44"><rect x="220" y="10" width="320" height="60" rx="8"/><rect x="240" y="572" width="280" height="50" rx="8"/><rect x="220" y="810" width="320" height="72" rx="8"/></g>
<g fill="#c2571a"><rect x="220" y="92" width="320" height="60" rx="8"/><rect x="520" y="360" width="210" height="88" rx="8"/><rect x="220" y="490" width="320" height="60" rx="8"/><rect x="30" y="662" width="210" height="106" rx="8"/></g>
<g fill="#5b4ab3"><rect x="270" y="260" width="220" height="60" rx="8"/><rect x="30" y="360" width="210" height="88" rx="8"/><rect x="275" y="360" width="210" height="88" rx="8"/><rect x="520" y="662" width="210" height="106" rx="8"/></g>
<rect x="275" y="662" width="210" height="106" rx="8" fill="#1d7a5f"/>
<path d="M380 172L490 202L380 232L270 202Z" fill="#b8860b"/><rect x="550" y="180" width="180" height="44" rx="8" fill="#a33a3a"/><rect x="270" y="904" width="220" height="72" rx="8" fill="#b8860b"/>
<g fill="#fff">
<text x="380" y="35" font-weight="bold">1. Nhận dự án</text><text x="380" y="56">Sếp gặp CĐT, lấy đầu vào, họp triển khai</text>
<text x="380" y="117" font-weight="bold">2. Đánh giá dự án</text><text x="380" y="138">Kinh doanh cùng Marketing</text>
<text x="380" y="207" font-weight="bold">Dự án ổn?</text><text x="640" y="207">Chưa ổn: dừng</text>
<text x="380" y="285" font-weight="bold">3. Chủ trương, IMC</text><text x="380" y="306">Sếp duyệt, đặt mục tiêu</text>
<text x="135" y="386" font-weight="bold">4A. Media</text><text x="135" y="410">Tuyến bài, kịch bản</text><text x="135" y="430">Video, ấn phẩm</text>
<text x="380" y="386" font-weight="bold">4B. Digital</text><text x="380" y="410">Đối thủ, thị trường</text><text x="380" y="430">Plan, ads, data CRM</text>
<text x="625" y="386" font-weight="bold">4C. Kinh doanh</text><text x="625" y="410">Đào tạo dự án</text><text x="625" y="430">Kế hoạch bán, đội sale</text>
<text x="380" y="515" font-weight="bold">5. Sale nhận data, chăm và chốt</text><text x="380" y="536">Gọi, tư vấn, mời event, ký hợp đồng</text>
<text x="380" y="602" font-weight="bold">6. Sau hợp đồng</text>
<text x="135" y="690" font-weight="bold">6A. Theo thanh toán</text><text x="135" y="716">Khách đóng cho CĐT</text><text x="135" y="736">Mình nhắc lịch,</text><text x="135" y="756">hỗ trợ hồ sơ, vay</text>
<text x="380" y="690" font-weight="bold">6B. Hoa hồng</text><text x="380" y="716">Đối soát với CĐT</text><text x="380" y="736">Thu từ CĐT</text><text x="380" y="756">Chia cho sale</text>
<text x="625" y="690" font-weight="bold">6C. Chăm sau bán</text><text x="625" y="716">Cập nhật tiến độ</text><text x="625" y="736">Xử lý khiếu nại</text><text x="625" y="756">Xin giới thiệu khách</text>
<text x="380" y="836" font-weight="bold">7. Tổng kết đợt bán</text><text x="380" y="856">Chi phí mỗi khách, mỗi giao dịch</text><text x="380" y="874">Được gì, hỏng gì, sửa gì</text>
<text x="380" y="934" font-weight="bold">Sếp quyết định</text><text x="380" y="956">Chạy tiếp, đổi hướng, dừng</text>
</g>
<g fill="#8a94a6"><text x="402" y="251">Ổn</text><text x="140" y="930">Chạy đợt tiếp: về bước 2</text><text x="380" y="1008">Xuyên suốt bước 4-5: report cuối tuần, review slide đầu tuần,</text><text x="380" y="1028">feedback của sale quay lại Media và Digital</text></g>
</svg>
```

Bước 6, 7 và nhánh "chưa ổn thì dừng" vẫn là **đề xuất của em**, chưa vào sổ nháp. Sếp ưng thì bảo em ghi vào.

## Sếp (2026-12-28 14:35 UTC)

đây là quy trình chung của 1 dự án, em bắt đầu tách từng nhóm trong biểu đồ ra làm từng quy trình riêng bằng sơ đồ. Tất cả hội thoại này lưu hết vào nháp. Rồi sếp và em sẽ phân bổ đúng vai trò cho từng agent, cho từng team

## Javis (2026-12-28 14:36 UTC)

Em làm hai việc: lưu cả cuộc trò chuyện vào nháp, rồi tách quy trình chung thành từng sơ đồ riêng.

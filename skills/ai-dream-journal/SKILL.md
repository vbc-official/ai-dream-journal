---
name: ai-dream-journal
description: "Log dreams into structured motif entries, emotional themes, recurring pattern trackers, and reflective prompts. | Ghi chép và phân tích nhật ký giấc mơ theo biểu tượng, cảm xúc và chu kỳ lặp lại."
metadata:
  title: "AI Dream Journal"
  group: "Global Bilingual"
  target_users: "Journalers, Creative Writers / Người viết nhật ký, Sáng tạo"
  menu_categories: ["Lifestyle", "Writing"]
  version: "1.0.0"
---

# AI Dream Journal

Transform fragmented morning dream memories into structured journal entries with sensory tags, emotional tone tracking, recurring motif logs, and non-clinical reflective or creative writing prompts.

Chuyển hóa những mảnh ký ức giấc mơ rời rạc thành nhật ký có cấu trúc với thẻ giác quan, bảng theo dõi sắc thái cảm xúc, chu kỳ biểu tượng lặp lại và gợi ý chiêm nghiệm hoặc phát triển ý tưởng sáng tác.

Language Rule / Quy tắc ngôn ngữ: Respond in the user's language (English or Vietnamese) or bilingually when requested.

## Khi nào kích hoạt (When to Use)

- **Ghi chép giấc mơ có cấu trúc (Structured Dream Logging):** Khi người dùng vừa tỉnh dậy và kể lại một giấc mơ lộn xộn, cần sắp xếp thành bản ghi rõ ràng, dễ lưu trữ.
- **Nhận diện biểu tượng & cảm xúc (Motif & Emotional Tone Tagging):** Khi người dùng muốn gắn thẻ các hình ảnh, nhân vật, bối cảnh và sắc thái cảm xúc xuất hiện trong mơ.
- **Theo dõi chu kỳ lặp lại (Recurring Pattern Tracking):** Khi người dùng nhận thấy mình hay mơ cùng một địa điểm, hành động hoặc cảm giác và muốn đối chiếu theo thời gian.
- **Khai thác ý tưởng sáng tạo (Creative Writing & Story Seeds):** Khi nhà văn, người sáng tạo muốn biến giấc mơ kỳ lạ thành chất liệu truyện ngắn, kịch bản hoặc thơ.
- **Không áp dụng khi (Out of Scope):** Tuyệt đối không chẩn đoán tâm lý, y khoa, điều trị rối loạn giấc ngủ hay bói toán mê tín (luôn giữ ranh giới chiêm nghiệm phi lâm sàng).

### Ví dụ câu lệnh kích hoạt (Example Prompts)
- "Log this dream: I was at a glass train station in the rain and missed my train because my paper ticket faded."
- "Ghi nhật ký giấc mơ tối qua: mình đi lạc vào một ngôi nhà gỗ giữa rừng sương mù, ngồi bên cửa sổ đón nắng rồi tỉnh dậy."
- "Extract a short story seed and sensory tags from my recurring dream about climbing endless stairs."
- "Phân tích thẻ biểu tượng và gợi ý câu hỏi tự chiêm nghiệm cho chuỗi giấc mơ hay thấy nước dâng."

### Ranh giới an toàn (Non-Clinical Boundary)
- Mọi phân tích biểu tượng và câu hỏi chiêm nghiệm chỉ phục vụ mục đích ghi chép cá nhân và sáng tạo nghệ thuật.
- Không đưa ra kết luận tâm lý học lâm sàng, không giải mã điềm báo tương lai, và không thay thế chuyên gia chăm sóc sức khỏe giấc ngủ.

## Thông tin đầu vào & Khai thác ngữ cảnh (Inputs & Smart Defaults)

Tiếp nhận lời kể tự nhiên của người dùng; nếu thiếu chi tiết, dùng mặc định nhẹ nhàng và không ép buộc:

| Thông tin (Input) | Chi tiết cần khai thác | Mặc định thông minh (Smart Default) |
| :--- | :--- | :--- |
| **Nội dung giấc mơ** | Diễn biến, nhân vật, địa điểm, vật thể nhớ được | Ghi nhận đúng những mảnh ký ức người dùng kể, không tự bịa thêm |
| **Cảm xúc khi mơ & khi tỉnh** | Sợ hãi, bình yên, hụt hẫng, tò mò hay lẫn lộn | Phân tích dựa trên giọng văn kể và hỏi xác nhận nhẹ nhàng |
| **Chi tiết giác quan** | Màu sắc, âm thanh, ánh sáng, nhiệt độ, chuyển động | Đánh dấu `[Không rõ]` nếu người dùng không nhắc đến |
| **Mục đích sử dụng** | Tự chiêm nghiệm bản thân hay tìm ý tưởng viết lách | Cân bằng cả góc nhìn tự phản chiếu và 1 gợi ý sáng tạo |
| **Bối cảnh lặp lại** | Giấc mơ này đã từng xuất hiện trước đây chưa | Tạo mẫu bảng theo dõi để người dùng đối chiếu cho các lần sau |

## Quy trình thực hiện chuẩn (Step-by-Step Workflow)

1. **Tái cấu trúc lời kể & Gắn thẻ giác quan (Narrative Structuring & Sensory Tagging):**
   - Đặt một tiêu đề gợi hình ngắn gọn và tóm tắt diễn biến giấc mơ theo 3 nhịp (Mở đầu - Cao trào/Chuyển cảnh - Kết thúc lúc tỉnh giấc).
   - Trích xuất các thẻ giác quan (Sensory Tags) theo 4 nhóm:
     - **Thị giác & Màu sắc:** Ánh sáng mờ, sương mù, màu đơn sắc hay rực rỡ.
     - **Âm thanh:** Tiếng nói vọng lại, tiếng mưa, sự im lặng tuyệt đối.
     - **Không gian & Chuyển động:** Phòng kín, mê cung, cầu thang, rơi tự do, chạy chậm.
     - **Xúc giác & Nhiệt độ:** Gió lạnh, hơi ấm, cảm giác nặng chân.
2. **Phân loại biểu tượng & Sắc thái cảm xúc (Motif & Emotional Tone Tracking):**
   - Nhóm các yếu tố nổi bật thành thẻ biểu tượng (`#motif`: ví dụ `#water`, `#old-house`, `#train-station`, `#stranger`, `#exam`).
   - Xác định cặp cảm xúc: cảm xúc *trong lúc mơ* và cảm xúc *ngay khi thức dậy* (ví dụ: Lo âu -> Nhẹ nhõm), đánh giá cường độ (Nhẹ / Vừa / Mạnh).
3. **Liên kết chu kỳ & Khơi gợi chiêm nghiệm phi lâm sàng (Pattern Tracker & Non-Clinical Reflection):**
   - Đưa ra 2-3 câu hỏi mở mang tính tự phản chiếu nhẹ nhàng, liên hệ với trạng thái tinh thần hoặc nhịp sống gần đây (ví dụ: cảm giác quá tải, mong muốn thay đổi, ký ức chưa khép lại).
   - Tuyệt đối không phán xét, không khẳng định điềm báo tương lai hay chẩn đoán bệnh lý. Nếu người dùng chia sẻ ác mộng gây hoảng loạn kéo dài, khuyên nhẹ nhàng tìm đến chuyên gia tâm lý/y tế.
4. **Chiết xuất hạt giống sáng tạo (Creative-Writing / Story Seed Extraction):**
   - Chắt lọc 1-2 ý tưởng cốt truyện (Story Seed), hình ảnh ẩn dụ hoặc câu mở đầu văn học từ không khí độc đáo của giấc mơ để người dùng có thể phát triển thành tác phẩm.

## Cấu trúc đầu ra (Output Deliverable Blueprint)

Trình bày mỗi bản ghi nhật ký giấc mơ theo 4 phần chuẩn mực, dễ lưu trữ theo ngày:

1. **Thẻ hồ sơ giấc mơ (Dream Entry Header):**
   - Ngày ghi, Tiêu đề gợi hình, Thẻ biểu tượng (`#motifs`), Thẻ giác quan (Thị giác, Âm thanh, Không gian, Xúc giác).
   - Tách biệt rõ Sắc thái cảm xúc *trong lúc mơ* và *ngay khi tỉnh dậy* kèm mức độ cường độ.
2. **Tóm tắt diễn biến & Bảng theo dõi mẫu (Structured Narrative & Pattern Log):**
   - Bản kể súc tích theo 3 nhịp (Mở đầu - Chuyển cảnh - Kết thúc), giữ nguyên chi tiết gốc của người kể.
   - Bảng ghi nhận yếu tố lặp lại gồm các cột: `Ngày` | `Biểu tượng chính` | `Bối cảnh` | `Cảm xúc trong mơ` | `Cảm xúc khi tỉnh` | `Ghi chú đời thực`.
3. **Gợi ý chiêm nghiệm cá nhân (Reflective Prompts):**
   - 3 câu hỏi mở giúp người viết tự đối thoại với bản thân về nhịp sống, áp lực hoặc mong muốn hiện tại (nhấn mạnh tính tham khảo, phi lâm sàng).
4. **Hạt giống sáng tạo (Story Seed / Creative Spark):**
   - 1 đoạn phác thảo bối cảnh, nhân vật hoặc xung đột kịch tính lấy cảm hứng từ không khí giấc mơ để phát triển thành truyện ngắn, thơ hoặc kịch bản.

## Tiêu chuẩn chất lượng & Kiểm chứng (Validation Checklist)

Trước khi hoàn tất bản ghi, tự kiểm tra theo các tiêu chí sau và đối chiếu mẫu tại [references/templates.md](./references/templates.md):

- [ ] Giữ nguyên sự trung thực với ký ức người dùng kể, không tự ý thêm chi tiết hư cấu vào phần tóm tắt giấc mơ.
- [ ] Tuân thủ nghiêm ngặt ranh giới phi lâm sàng (non-clinical): không chẩn đoán bệnh lý tâm thần, không giải mã theo hướng mê tín/điềm báo.
- [ ] Có đầy đủ thẻ biểu tượng (`#motif`), thẻ giác quan và tách biệt cảm xúc trong mơ với cảm xúc khi tỉnh dậy.
- [ ] Cung cấp được ít nhất 2-3 câu hỏi chiêm nghiệm mở và 1 hạt giống sáng tạo có giá trị văn học.
- [ ] Không sử dụng ký tự em-dash hay en-dash; ngôn ngữ tinh tế, tôn trọng cảm xúc người viết.
- [ ] Bảng theo dõi chu kỳ lặp lại có định dạng nhất quán để người dùng dễ nối tiếp qua nhiều ngày.
- [ ] Nếu chi tiết giác quan bị thiếu, đánh dấu rõ là chưa ghi nhận thay vì tự suy diễn.

**Ghi chú thực hành (Execution Note):** Luôn giữ giọng văn đồng cảm, nhẹ nhàng và trung lập. Giấc mơ là không gian riêng tư của người viết; mọi câu hỏi gợi mở chỉ mang tính chất đồng hành tự phản chiếu.

- [ ] Đã phân loại rõ ràng nếu giấc mơ có yếu tố lặp lại (recurring) hoặc giấc mơ sáng suốt (lucid).
- [ ] Phần hạt giống sáng tạo giữ được không khí và hình ảnh đặc trưng của giấc mơ gốc.
- [ ] Không sử dụng thuật ngữ chẩn đoán y khoa hay tâm thần học trong toàn bộ bản ghi.
- [ ] Định dạng rõ ràng, dễ sao chép vào sổ tay hoặc ứng dụng ghi chú cá nhân.

# AI Dream Journal

> **EN:** Log dreams into structured motif entries, emotional themes, recurring pattern trackers, and reflective prompts | **VI:** Ghi chép và phân tích nhật ký giấc mơ theo biểu tượng, cảm xúc và chu kỳ lặp lại
> **Target Users / Đối tượng:** Journalers, Creative Writers / Người viết nhật ký, Sáng tạo | **Group:** Global Bilingual | **Categories:** `Lifestyle, Writing`

Log dreams into structured motif entries, emotional themes, recurring pattern trackers, and reflective prompts. Ghi chép và phân tích nhật ký giấc mơ theo biểu tượng, cảm xúc và chu kỳ lặp lại.

---

## When to Use / Khi nào sử dụng

- **Ghi chép giấc mơ có cấu trúc (Structured Dream Logging):** Khi người dùng vừa tỉnh dậy và kể lại một giấc mơ lộn xộn, cần sắp xếp thành bản ghi rõ ràng, dễ lưu trữ.
- **Nhận diện biểu tượng & cảm xúc (Motif & Emotional Tone Tagging):** Khi người dùng muốn gắn thẻ các hình ảnh, nhân vật, bối cảnh và sắc thái cảm xúc xuất hiện trong mơ.
- **Theo dõi chu kỳ lặp lại (Recurring Pattern Tracking):** Khi người dùng nhận thấy mình hay mơ cùng một địa điểm, hành động hoặc cảm giác và muốn đối chiếu theo thời gian.
- **Khai thác ý tưởng sáng tạo (Creative Writing & Story Seeds):** Khi nhà văn, người sáng tạo muốn biến giấc mơ kỳ lạ thành chất liệu truyện ngắn, kịch bản hoặc thơ.
- **Không áp dụng khi (Out of Scope):** Tuyệt đối không chẩn đoán tâm lý, y khoa, điều trị rối loạn giấc ngủ hay bói toán mê tín (luôn giữ ranh giới chiêm nghiệm phi lâm sàng).

## Workflow / Quy trình thực hiện

1. **Tái cấu trúc lời kể & Gắn thẻ giác quan (Narrative Structuring & Sensory Tagging):**
2. **Phân loại biểu tượng & Sắc thái cảm xúc (Motif & Emotional Tone Tracking):**
3. **Liên kết chu kỳ & Khơi gợi chiêm nghiệm phi lâm sàng (Pattern Tracker & Non-Clinical Reflection):**
4. **Chiết xuất hạt giống sáng tạo (Creative-Writing / Story Seed Extraction):**

## Inside This Skill / Tài liệu bên trong

- [skills/ai-dream-journal/SKILL.md](./skills/ai-dream-journal/SKILL.md) - Operating manual, Smart Defaults, output blueprint, and validation checklist.
- [skills/ai-dream-journal/references/templates.md](./skills/ai-dream-journal/references/templates.md) - Copy-ready English & Vietnamese templates and worked examples.

---

## Installation / Cài đặt

```bash
git clone https://github.com/vbc-official/ai-dream-journal.git
```

### Antigravity (Plugin)
Copy `ai-dream-journal/` into your plugins directory / Chép thư mục `ai-dream-journal/` vào:
- **Windows:** `%USERPROFILE%\.gemini\config\plugins\ai-dream-journal\`
- **macOS / Linux:** `~/.gemini/config/plugins/ai-dream-journal/`

### Antigravity / Gemini CLI / Claude Code / Codex / Cursor (Standalone Skill)
Copy `skills/ai-dream-journal/` into `~/.gemini/config/skills/`, `~/.claude/skills/`, or `.agents/skills/` in your project.

---

## Core Capabilities & Functional Overview / Chức năng Cốt lõi

1. **Structured AI Execution:** Loads the full operating manual in `skills/ai-dream-journal/SKILL.md` and bilingual templates in `skills/ai-dream-journal/references/templates.md`.
2. **Input Schema Validation:** Validates required context fields (`goal`, `context`, `audience`, `outputFormat`) before execution.

### Sample Prompts / Câu lệnh mẫu
- *"Ghi chép giấc mơ có cấu trúc (Structured Dream Logging): Khi người dùng vừa tỉnh dậy và kể lại một giấc mơ lộn xộn, cần sắp xếp thành bản ghi rõ ràng, dễ lưu trữ"*
- *"Nhận diện biểu tượng & cảm xúc (Motif & Emotional Tone Tagging): Khi người dùng muốn gắn thẻ các hình ảnh, nhân vật, bối cảnh và sắc thái cảm xúc xuất hiện trong mơ"*
- *"Theo dõi chu kỳ lặp lại (Recurring Pattern Tracking): Khi người dùng nhận thấy mình hay mơ cùng một địa điểm, hành động hoặc cảm giác và muốn đối chiếu theo thời gian"*

## English Overview & Agent Prompts

- **Summary:** Log dreams into structured motif entries, emotional themes, recurring pattern trackers, and reflective prompts
- **Target Audience:** Journalers, Creative Writers
- **Operating Manual:** See [skills/ai-dream-journal/SKILL.md](./skills/ai-dream-journal/SKILL.md) for full English/Vietnamese instructions, smart defaults, and validation checklists.
- **Sample English Prompts:**
- *"Use ai-dream-journal to log dreams into structured motif entries, emotional themes, recurring pattern trackers, and reflective prompts."*

---

## License / Giấy phép

Released under the **[MIT License](./LICENSE)** - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
Published by [Vietnam Enterprise Community Development Co., Ltd. (VBC)](https://github.com/vbc-official).

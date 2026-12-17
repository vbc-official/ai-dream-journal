#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");
const SKILL_SPEC = {
  "slug": "ai-dream-journal",
  "title": "AI Dream Journal - Log dreams into structured motif entries, emotional themes, recurring pattern trackers, and reflective prompts | Ghi chép và phân tích nhật ký giấc mơ theo biểu tượng, cảm xúc và chu kỳ lặp lại",
  "description": "Log dreams into structured motif entries, emotional themes, recurring pattern trackers, and reflective prompts. Ghi chép và phân tích nhật ký giấc mơ theo biểu tượng, cảm xúc và chu kỳ lặp lại. Target: Journalers, Creative Writers / Người viết nhật ký, Sáng tạo.",
  "prompts": [
    "Ghi chép giấc mơ có cấu trúc (Structured Dream Logging): Khi người dùng vừa tỉnh dậy và kể lại một giấc mơ lộn xộn, cần sắp xếp thành bản ghi rõ ràng, dễ lưu trữ",
    "Nhận diện biểu tượng & cảm xúc (Motif & Emotional Tone Tagging): Khi người dùng muốn gắn thẻ các hình ảnh, nhân vật, bối cảnh và sắc thái cảm xúc xuất hiện trong mơ",
    "Theo dõi chu kỳ lặp lại (Recurring Pattern Tracking): Khi người dùng nhận thấy mình hay mơ cùng một địa điểm, hành động hoặc cảm giác và muốn đối chiếu theo thời gian"
  ],
  "requiredFields": [
    "goal",
    "context",
    "audience",
    "outputFormat"
  ]
};

function buildTemplate() {
  const tpl = {};
  for (const f of SKILL_SPEC.requiredFields) tpl[f] = "";
  return tpl;
}

function validateInput(payload) {
  const missing = SKILL_SPEC.requiredFields.filter((f) => payload[f] === undefined || payload[f] === null || String(payload[f]).trim() === "");
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, missing };
}

if (require.main === module) {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    fs.writeFileSync(path.resolve(args[tplIdx + 1]), JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
  } else {
    console.log(JSON.stringify({ slug: SKILL_SPEC.slug, title: SKILL_SPEC.title, fields: SKILL_SPEC.requiredFields }, null, 2));
  }
}
module.exports = { SKILL_SPEC, buildTemplate, validateInput };

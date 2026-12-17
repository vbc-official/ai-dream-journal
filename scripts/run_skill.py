#!/usr/bin/env python3
"""Python CLI runner for ai-dream-journal."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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
}""")


def build_template() -> Dict[str, str]:
    return {field: "" for field in SKILL_SPEC["requiredFields"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    missing: List[str] = []
    present: List[str] = []
    for field in SKILL_SPEC["requiredFields"]:
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    return {"slug": SKILL_SPEC["slug"], "ready": len(missing) == 0, "present": present, "missing": missing}


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    args = parser.parse_args()
    if args.template:
        Path(args.template).write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        return 0
    if args.validate:
        report = validate_payload(json.loads(Path(args.validate).read_text(encoding="utf-8")))
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    print(json.dumps({"slug": SKILL_SPEC["slug"], "title": SKILL_SPEC["title"], "fields": SKILL_SPEC["requiredFields"]}, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Python runner and input validator for ctr-consulting-retainer-agreement."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "113",
  "slug": "ctr-consulting-retainer-agreement",
  "title": "Soạn thảo Hợp đồng tư vấn chuyên môn và Phạm vi công việc (SOW)",
  "description": "Soạn thảo Hợp đồng dịch vụ tư vấn chuyên môn (tư vấn chiến lược, tài chính, pháp lý, nhân sự, chuyển đổi số) kèm Phạm vi công việc (Statement of Work - SOW), bảo vệ quyền tư vấn độc lập, giới hạn trách nhiệm và bảo mật thông tin.",
  "category": "Hợp đồng B2B & Hành chính Nghị định 30/2020",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Bên Thuê tư vấn & Bên Tư vấn",
      "detail": "Thông tin pháp nhân (hoặc cá nhân chuyên gia), lĩnh vực tư vấn, đội ngũ chuyên gia chính (Key Personnel)."
    },
    {
      "field": "Mục tiêu & Phạm vi SOW",
      "detail": "Các hạng mục khảo sát, hội thảo, báo cáo chẩn đoán, tài liệu quy trình cần bàn giao."
    },
    {
      "field": "Cơ chế Phí tư vấn",
      "detail": "Phí cố định trọn gói (Fixed Fee), phí theo giờ/ngày công (Time & Materials) hoặc phí định kỳ (Retainer) + chi phí công tác."
    },
    {
      "field": "Trách nhiệm phối hợp của Khách hàng",
      "detail": "Cung cấp số liệu, cử nhân sự đầu mối, thời hạn phản hồi tài liệu."
    },
    {
      "field": "Bảo mật & Không lôi kéo nhân sự",
      "detail": "Thời hạn bảo mật thông tin doanh nghiệp, điều khoản không tuyển dụng nhân sự của nhau (Non-solicitation)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Xác định cấu trúc MSA + SOW và Đội ngũ chuyên gia",
      "actions": [
        "Tách phần điều khoản pháp lý chung vào Hợp đồng khung và phần nội dung chuyên môn, tiến độ, giá vào Phụ lục SOW.",
        "Ghi rõ tên các Chuyên gia chủ chốt (Key Experts) tham gia dự án; Bên Tư vấn không được tự ý thay thế nhân sự này nếu chưa có sự đồng ý của Khách hàng."
      ]
    },
    {
      "stepTitle": "Thiết lập Tiêu chuẩn nghiệm thu sản phẩm tư vấn (Deliverables)",
      "actions": [
        "Vì dịch vụ tư vấn mang tính chất trí tuệ/vô hình, cần định nghĩa rõ sản phẩm hữu hình để nghiệm thu (Báo cáo khảo sát, Sơ đồ quy trình, Bộ KPI, Biên bản đào tạo).",
        "Quy định số vòng góp ý/chỉnh sửa báo cáo và thời hạn nghiệm thu (thường 05-07 ngày làm việc sau khi trình bày báo cáo)."
      ]
    },
    {
      "stepTitle": "Phân định Trách nhiệm tư vấn và Giới hạn trách nhiệm",
      "actions": [
        "Khẳng định Bên Tư vấn cung cấp giải pháp dựa trên thông tin Khách hàng cung cấp và chuẩn mực nghề nghiệp, không bảo đảm kết quả lợi nhuận tài chính tuyệt đối nếu Khách hàng thực thi sai.",
        "Đặt mức trần bồi thường thiệt hại (Liability Cap) tối đa bằng tổng giá trị phí tư vấn đã thanh toán."
      ]
    },
    {
      "stepTitle": "Quy định Quyền sở hữu trí tuệ đối với Tài liệu tư vấn",
      "actions": [
        "Khách hàng được quyền sử dụng vĩnh viễn các báo cáo, giải pháp thiết kế riêng cho nội bộ doanh nghiệp.",
        "Bên Tư vấn giữ quyền sở hữu đối với phương pháp luận, mô hình tính toán và mẫu biểu có sẵn (Pre-existing Tools/Templates)."
      ]
    },
    {
      "stepTitle": "Cài đặt điều khoản Phối hợp, Bảo mật và Không lôi kéo (Non-solicitation)",
      "actions": [
        "Quy định quyền gia hạn tiến độ hoặc điều chỉnh phí nếu Khách hàng chậm cung cấp dữ liệu đầu vào quá 07 ngày.",
        "Bổ sung điều khoản hai bên không lôi kéo, tuyển dụng nhân sự trực tiếp tham gia dự án của bên kia trong thời gian hợp đồng và 12 tháng sau khi kết thúc."
      ]
    }
  ],
  "rules": [
    "Nếu tính phí theo ngày công (Man-day): Phải quy định rõ 01 man-day = 08 giờ làm việc, có bảng chấm công (Timesheet) được hai bên xác nhận cuối tháng.",
    "Chi phí công tác (Out-of-pocket expenses): Vé máy bay, khách sạn, đi lại tỉnh ngoài phải có hóa đơn thực tế và được duyệt trước theo hạn mức.",
    "Quyền từ chối trách nhiệm số liệu: Bên Tư vấn không chịu trách nhiệm nếu Khách hàng cung cấp số liệu kế toán, pháp lý đầu vào không trung thực."
  ],
  "pitfalls": [
    "Nghiệm thu dựa trên cảm tính ('hài lòng' hay 'không hài lòng') mà không gắn với danh mục tài liệu bàn giao (Deliverables) cụ thể.",
    "Quên quy định trách nhiệm cung cấp thông tin đúng hạn của Khách hàng, dẫn đến dự án kéo dài và Bên Tư vấn bị kẹt nguồn lực.",
    "Thiếu điều khoản Không lôi kéo nhân sự (Non-solicitation) khiến Khách hàng tuyển thẳng chuyên gia của công ty tư vấn sau dự án."
  ],
  "checklist": [
    "Hợp đồng dịch vụ tư vấn chuyên môn và mẫu Phụ lục SOW chi tiết.",
    "Danh mục sản phẩm bàn giao (Deliverables) làm căn cứ nghiệm thu rõ ràng.",
    "Điều khoản bảo mật, quyền sở hữu phương pháp luận và giới hạn trách nhiệm.",
    "Điều khoản Non-solicitation và quy chế duyệt chi phí phát sinh."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())

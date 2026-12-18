import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}

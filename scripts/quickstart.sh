#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="113"
SKILL_SLUG="ctr-consulting-retainer-agreement"
REPO_URL="https://github.com/vbc-official/ctr-consulting-retainer-agreement.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Bên Thuê tư vấn & Bên Tư vấn" "Thông tin pháp nhân (hoặc cá nhân chuyên gia), lĩnh vực tư vấn, đội ngũ chuyên gia chính (Key Personnel)."
  printf '  - %s: %s\n' "Mục tiêu & Phạm vi SOW" "Các hạng mục khảo sát, hội thảo, báo cáo chẩn đoán, tài liệu quy trình cần bàn giao."
  printf '  - %s: %s\n' "Cơ chế Phí tư vấn" "Phí cố định trọn gói (Fixed Fee), phí theo giờ/ngày công (Time & Materials) hoặc phí định kỳ (Retainer) + chi phí công tác."
  printf '  - %s: %s\n' "Trách nhiệm phối hợp của Khách hàng" "Cung cấp số liệu, cử nhân sự đầu mối, thời hạn phản hồi tài liệu."
  printf '  - %s: %s\n' "Bảo mật & Không lôi kéo nhân sự" "Thời hạn bảo mật thông tin doanh nghiệp, điều khoản không tuyển dụng nhân sự của nhau (Non-solicitation)."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Hợp đồng dịch vụ tư vấn chuyên môn và mẫu Phụ lục SOW chi tiết."
  printf '%s\n' "2. [ ] Danh mục sản phẩm bàn giao (Deliverables) làm căn cứ nghiệm thu rõ ràng."
  printf '%s\n' "3. [ ] Điều khoản bảo mật, quyền sở hữu phương pháp luận và giới hạn trách nhiệm."
  printf '%s\n' "4. [ ] Điều khoản Non-solicitation và quy chế duyệt chi phí phát sinh."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac

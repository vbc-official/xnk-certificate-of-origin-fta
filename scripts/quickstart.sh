#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="258"
SKILL_SLUG="xnk-certificate-of-origin-fta"
REPO_URL="https://github.com/vbc-official/xnk-certificate-of-origin-fta.git"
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
  printf '  - %s: %s\n' "Thị trường xuất/nhập khẩu & Form C/O" "Tên nước đối tác để xác định đúng Form C/O (Form D, E, AK, AJ, VJ, CPTPP, RCEP, EUR.1/REX)."
  printf '  - %s: %s\n' "Mã HS thành phẩm & Định mức NVL (BOM)" "Mã HS 6-8 số của thành phẩm và danh sách từng nguyên phụ liệu cấu thành (kèm mã HS, xuất xứ, hóa đơn mua vào/tờ khai nhập khẩu)."
  printf '  - %s: %s\n' "Giá xuất xưởng (EXW) hoặc Giá FOB" "Đơn giá bán thành phẩm để tính tỷ lệ RVC."
  printf '  - %s: %s\n' "Quy trình sản xuất thực tế" "Mô tả các công đoạn gia công chế biến tại Việt Nam (để loại trừ gia công giản đơn)."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bảng tính toán tiêu chí xuất xứ (RVC hoặc bảng đối chiếu CTC) đạt chuẩn FTA."
  printf '%s\n' "2. [ ] Danh mục hồ sơ xin cấp C/O đầy đủ theo Thông tư 05/2018/TT-BCT."
  printf '%s\n' "3. [ ] Checklist kiểm tra 13 ô quan trọng trên C/O nhập khẩu trước khi nộp hải quan."
  printf '%s\n' "4. [ ] Hướng dẫn xử lý tình huống hàng quá cảnh nước thứ 3 hoặc hóa đơn bên thứ 3."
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

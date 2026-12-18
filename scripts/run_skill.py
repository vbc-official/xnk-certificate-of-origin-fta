#!/usr/bin/env python3
"""Python runner and input validator for xnk-certificate-of-origin-fta."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "258",
  "slug": "xnk-certificate-of-origin-fta",
  "title": "Lập hồ sơ xin Giấy chứng nhận xuất xứ C/O ưu đãi thuế FTA (Form D, E, EUR.1)",
  "description": "Kiểm tra tiêu chí xuất xứ hàng hóa (WO, RVC, CTC, CTH, CTSH) theo từng Hiệp định thương mại tự do (FTA), tính toán hàm lượng giá trị khu vực và chuẩn bị hồ sơ xin cấp C/O hoặc tự chứng nhận xuất xứ.",
  "category": "Xuất Nhập Khẩu, Hải quan & Logistics",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Thị trường xuất/nhập khẩu & Form C/O",
      "detail": "Tên nước đối tác để xác định đúng Form C/O (Form D, E, AK, AJ, VJ, CPTPP, RCEP, EUR.1/REX)."
    },
    {
      "field": "Mã HS thành phẩm & Định mức NVL (BOM)",
      "detail": "Mã HS 6-8 số của thành phẩm và danh sách từng nguyên phụ liệu cấu thành (kèm mã HS, xuất xứ, hóa đơn mua vào/tờ khai nhập khẩu)."
    },
    {
      "field": "Giá xuất xưởng (EXW) hoặc Giá FOB",
      "detail": "Đơn giá bán thành phẩm để tính tỷ lệ RVC."
    },
    {
      "field": "Quy trình sản xuất thực tế",
      "detail": "Mô tả các công đoạn gia công chế biến tại Việt Nam (để loại trừ gia công giản đơn)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Tra cứu Quy tắc xuất xứ cụ thể mặt hàng (PSR) theo FTA",
      "actions": [
        "Xác định mã HS 6 số của thành phẩm trong Phụ lục Quy tắc cụ thể mặt hàng (PSR) của FTA tương ứng.",
        "Kiểm tra tiêu chí áp dụng: Xuất xứ thuần túy (WO), Chuyển đổi mã số hàng hóa (CC/CTH/CTSH), Hàm lượng giá trị khu vực (RVC >= 40% hoặc 30-50% tùy FTA), hoặc Công đoạn gia công cụ thể."
      ]
    },
    {
      "stepTitle": "Tính toán và chứng minh đạt tiêu chí xuất xứ",
      "actions": [
        "Nếu dùng RVC: Thu thập hóa đơn GTGT đầu vào (NVL trong nước), tờ khai hải quan NK (NVL nhập khẩu, kèm C/O cộng gộp nếu có) để tính công thức trực tiếp hoặc gián tiếp.",
        "Nếu dùng CTC (CTH/CTSH): Đối chiếu mã HS của tất cả NVL không có xuất xứ với mã HS thành phẩm xem có chuyển đổi đúng cấp độ (4 số hoặc 6 số) hay không."
      ]
    },
    {
      "stepTitle": "Lập bộ hồ sơ xin cấp C/O trên hệ thống eCoSys / VCCI",
      "actions": [
        "Chuẩn bị: Đơn đề nghị cấp C/O, Tờ khai hải quan xuất khẩu đã thông quan, Invoice, Packing List, B/L, Bảng kê khai nguyên phụ liệu và Quy trình sản xuất.",
        "Lưu ý trường hợp xuất sang EU: Nếu lô hàng trên 6.000 EUR, doanh nghiệp tự chứng nhận xuất xứ theo mã số REX (hoặc tuân thủ hướng dẫn mới nhất của Bộ Công Thương)."
      ]
    },
    {
      "stepTitle": "Kiểm tra tính hợp lệ của C/O nhập khẩu (nếu là bên mua)",
      "actions": [
        "Đối chiếu dấu mộc, chữ ký mẫu, tiêu chí xuất xứ (Origin Criterion), mã HS 6 số, trọng lượng, số hóa đơn và thời hạn nộp C/O (thường trong vòng 30 ngày kể từ ngày đăng ký tờ khai hoặc nộp bổ sung theo quy định).",
        "Kiểm tra quy tắc vận tải thẳng (Direct Consignment) nếu hàng có quá cảnh qua nước thứ 3 (cần Through B/L hoặc xác nhận không gia công thêm của hải quan nước quá cảnh)."
      ]
    },
    {
      "stepTitle": "Lưu trữ hồ sơ chứng minh xuất xứ phục vụ hậu kiểm",
      "actions": [
        "Lưu giữ toàn bộ hóa đơn đầu vào, bảng tính RVC/CTC, quy trình sản xuất và bản sao C/O tối thiểu 3-5 năm theo quy định từng FTA.",
        "Sẵn sàng giải trình khi cơ quan hải quan nước nhập khẩu gửi yêu cầu xác minh xuất xứ (Verification Request)."
      ]
    }
  ],
  "rules": [
    "Công thức RVC trực tiếp (Build-up): RVC = [(Chi phí NVL có xuất xứ + Nhân công trực tiếp + Chi phí phân bổ trực tiếp + Lợi nhuận + Chi phí khác) / Giá FOB] x 100%.",
    "Công thức RVC gián tiếp (Build-down): RVC = [(Giá FOB - Trị giá NVL không có xuất xứ) / Giá FOB] x 100%.",
    "Gia công giản đơn (đóng gói lại, dán nhãn, phân loại, pha loãng đơn giản...) KHÔNG tạo ra xuất xứ hàng hóa."
  ],
  "pitfalls": [
    "Mua nguyên liệu trong nước từ công ty thương mại có hóa đơn VAT nhưng không có chứng từ chứng minh nguồn gốc sản xuất tại Việt Nam, dẫn đến bị tính là NVL không có xuất xứ.",
    "Lỗi C/O bên thứ 3 (Third-party Invoicing) nhưng quên đánh dấu vào ô tương ứng trên Form D/E hoặc thiếu thông tin công ty phát hành hóa đơn.",
    "Chênh lệch tên hàng, mã HS 6 số hoặc trọng lượng giữa C/O và Tờ khai hải quan nhập khẩu dẫn đến bị hải quan bác bỏ C/O và truy thu thuế MFN."
  ],
  "checklist": [
    "Bảng tính toán tiêu chí xuất xứ (RVC hoặc bảng đối chiếu CTC) đạt chuẩn FTA.",
    "Danh mục hồ sơ xin cấp C/O đầy đủ theo Thông tư 05/2018/TT-BCT.",
    "Checklist kiểm tra 13 ô quan trọng trên C/O nhập khẩu trước khi nộp hải quan.",
    "Hướng dẫn xử lý tình huống hàng quá cảnh nước thứ 3 hoặc hóa đơn bên thứ 3."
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

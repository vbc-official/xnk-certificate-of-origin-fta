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

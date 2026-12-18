# Lập hồ sơ xin Giấy chứng nhận xuất xứ C/O ưu đãi thuế FTA (Form D, E, EUR.1)

> **Nhóm chuyên môn:** Xuất Nhập Khẩu, Hải quan & Logistics | **Kho độc lập:** `vbc-official/xnk-certificate-of-origin-fta` | **Giấy phép:** MIT

Kiểm tra tiêu chí xuất xứ hàng hóa (WO, RVC, CTC, CTH, CTSH) theo từng Hiệp định thương mại tự do (FTA), tính toán hàm lượng giá trị khu vực và chuẩn bị hồ sơ xin cấp C/O hoặc tự chứng nhận xuất xứ.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Lập hồ sơ xin Giấy chứng nhận xuất xứ C/O ưu đãi thuế FTA (Form D, E, EUR.1)** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Khi xuất khẩu hàng hóa sang các nước có FTA với Việt Nam (ASEAN, Trung Quốc, EU, Nhật Bản, Hàn Quốc, UK, CPTPP...) để khách hàng được hưởng thuế nhập khẩu 0% hoặc ưu đãi.
- Khi nhập khẩu hàng hóa có C/O nước ngoài cần kiểm tra tính hợp lệ của C/O (Form D, E, AK, AJ, VJ, EUR.1, CPTPP) để được hải quan Việt Nam chấp nhận hưởng thuế ưu đãi.
- Khi cần tính toán lại chuỗi cung ứng nguyên liệu để đạt ngưỡng RVC (ví dụ >= 40%) hoặc chuyển đổi mã số hàng hóa (CTC).

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `xnk-certificate-of-origin-fta` để thực hiện: Lập hồ sơ xin Giấy chứng nhận xuất xứ C/O ưu đãi thuế FTA (Form D, E, EUR.1)."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Lập hồ sơ xin Giấy chứng nhận xuất xứ C/O ưu đãi thuế FTA (Form D, E, EUR.1)."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Lập hồ sơ xin Giấy chứng nhận xuất xứ C/O ưu đãi thuế FTA (Form D, E, EUR.1)."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Nghị định 31/2018/NĐ-CP quy định chi tiết Luật Quản lý ngoại thương về xuất xứ hàng hóa.
- Thông tư 05/2018/TT-BCT về quy tắc xuất xứ hàng hóa và các Thông tư hướng dẫn riêng cho từng FTA (TT 22/2016/TT-BCT Form D, TT 12/2019/TT-BCT Form E, TT 11/2020/TT-BCT EVFTA/EUR.1...).
- Thông tư 33/2023/TT-BTC của Bộ Tài chính quy định về xác định xuất xứ hàng hóa xuất khẩu, nhập khẩu.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Thị trường xuất/nhập khẩu & Form C/O** | Tên nước đối tác để xác định đúng Form C/O (Form D, E, AK, AJ, VJ, CPTPP, RCEP, EUR.1/REX). |
| **Mã HS thành phẩm & Định mức NVL (BOM)** | Mã HS 6-8 số của thành phẩm và danh sách từng nguyên phụ liệu cấu thành (kèm mã HS, xuất xứ, hóa đơn mua vào/tờ khai nhập khẩu). |
| **Giá xuất xưởng (EXW) hoặc Giá FOB** | Đơn giá bán thành phẩm để tính tỷ lệ RVC. |
| **Quy trình sản xuất thực tế** | Mô tả các công đoạn gia công chế biến tại Việt Nam (để loại trừ gia công giản đơn). |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Thị trường xuất/nhập khẩu & Form C/O": "<Tên nước đối tác để xác định đúng Form C/O (Form>",
  "Mã HS thành phẩm & Định mức NVL (BOM)": "<Mã HS 6-8 số của thành phẩm và danh sách từng ng>",
  "Giá xuất xưởng (EXW) hoặc Giá FOB": "<Đơn giá bán thành phẩm để tính tỷ lệ RVC.>",
  "Quy trình sản xuất thực tế": "<Mô tả các công đoạn gia công chế biến tại Việt N>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Tra cứu Quy tắc xuất xứ cụ thể mặt hàng (PSR) theo FTA
  - Xác định mã HS 6 số của thành phẩm trong Phụ lục Quy tắc cụ thể mặt hàng (PSR) của FTA tương ứng.
  - Kiểm tra tiêu chí áp dụng: Xuất xứ thuần túy (WO), Chuyển đổi mã số hàng hóa (CC/CTH/CTSH), Hàm lượng giá trị khu vực (RVC >= 40% hoặc 30-50% tùy FTA), hoặc Công đoạn gia công cụ thể.

### Bước 2: Tính toán và chứng minh đạt tiêu chí xuất xứ
  - Nếu dùng RVC: Thu thập hóa đơn GTGT đầu vào (NVL trong nước), tờ khai hải quan NK (NVL nhập khẩu, kèm C/O cộng gộp nếu có) để tính công thức trực tiếp hoặc gián tiếp.
  - Nếu dùng CTC (CTH/CTSH): Đối chiếu mã HS của tất cả NVL không có xuất xứ với mã HS thành phẩm xem có chuyển đổi đúng cấp độ (4 số hoặc 6 số) hay không.

### Bước 3: Lập bộ hồ sơ xin cấp C/O trên hệ thống eCoSys / VCCI
  - Chuẩn bị: Đơn đề nghị cấp C/O, Tờ khai hải quan xuất khẩu đã thông quan, Invoice, Packing List, B/L, Bảng kê khai nguyên phụ liệu và Quy trình sản xuất.
  - Lưu ý trường hợp xuất sang EU: Nếu lô hàng trên 6.000 EUR, doanh nghiệp tự chứng nhận xuất xứ theo mã số REX (hoặc tuân thủ hướng dẫn mới nhất của Bộ Công Thương).

### Bước 4: Kiểm tra tính hợp lệ của C/O nhập khẩu (nếu là bên mua)
  - Đối chiếu dấu mộc, chữ ký mẫu, tiêu chí xuất xứ (Origin Criterion), mã HS 6 số, trọng lượng, số hóa đơn và thời hạn nộp C/O (thường trong vòng 30 ngày kể từ ngày đăng ký tờ khai hoặc nộp bổ sung theo quy định).
  - Kiểm tra quy tắc vận tải thẳng (Direct Consignment) nếu hàng có quá cảnh qua nước thứ 3 (cần Through B/L hoặc xác nhận không gia công thêm của hải quan nước quá cảnh).

### Bước 5: Lưu trữ hồ sơ chứng minh xuất xứ phục vụ hậu kiểm
  - Lưu giữ toàn bộ hóa đơn đầu vào, bảng tính RVC/CTC, quy trình sản xuất và bản sao C/O tối thiểu 3-5 năm theo quy định từng FTA.
  - Sẵn sàng giải trình khi cơ quan hải quan nước nhập khẩu gửi yêu cầu xác minh xuất xứ (Verification Request).

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Công thức RVC trực tiếp (Build-up): RVC = [(Chi phí NVL có xuất xứ + Nhân công trực tiếp + Chi phí phân bổ trực tiếp + Lợi nhuận + Chi phí khác) / Giá FOB] x 100%.
- Công thức RVC gián tiếp (Build-down): RVC = [(Giá FOB - Trị giá NVL không có xuất xứ) / Giá FOB] x 100%.
- Gia công giản đơn (đóng gói lại, dán nhãn, phân loại, pha loãng đơn giản...) KHÔNG tạo ra xuất xứ hàng hóa.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Mua nguyên liệu trong nước từ công ty thương mại có hóa đơn VAT nhưng không có chứng từ chứng minh nguồn gốc sản xuất tại Việt Nam, dẫn đến bị tính là NVL không có xuất xứ.
- [!] Lỗi C/O bên thứ 3 (Third-party Invoicing) nhưng quên đánh dấu vào ô tương ứng trên Form D/E hoặc thiếu thông tin công ty phát hành hóa đơn.
- [!] Chênh lệch tên hàng, mã HS 6 số hoặc trọng lượng giữa C/O và Tờ khai hải quan nhập khẩu dẫn đến bị hải quan bác bỏ C/O và truy thu thuế MFN.

### Checklist đầu ra bắt buộc
- [ ] Bảng tính toán tiêu chí xuất xứ (RVC hoặc bảng đối chiếu CTC) đạt chuẩn FTA.
- [ ] Danh mục hồ sơ xin cấp C/O đầy đủ theo Thông tư 05/2018/TT-BCT.
- [ ] Checklist kiểm tra 13 ô quan trọng trên C/O nhập khẩu trước khi nộp hải quan.
- [ ] Hướng dẫn xử lý tình huống hàng quá cảnh nước thứ 3 hoặc hóa đơn bên thứ 3.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/xnk-certificate-of-origin-fta.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\xnk-certificate-of-origin-fta` (Windows) hoặc `~/.gemini/config/plugins/xnk-certificate-of-origin-fta` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/xnk-certificate-of-origin-fta/` vào `.agents/skills/xnk-certificate-of-origin-fta` hoặc `.claude/skills/xnk-certificate-of-origin-fta`.

### Cấu trúc tệp trong Repository
```text
xnk-certificate-of-origin-fta/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/xnk-certificate-of-origin-fta/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).

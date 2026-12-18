# Soạn thảo Hợp đồng tư vấn chuyên môn và Phạm vi công việc (SOW)

> **Nhóm chuyên môn:** Hợp đồng B2B & Hành chính Nghị định 30/2020 | **Kho độc lập:** `vbc-official/ctr-consulting-retainer-agreement` | **Giấy phép:** MIT

Soạn thảo Hợp đồng dịch vụ tư vấn chuyên môn (tư vấn chiến lược, tài chính, pháp lý, nhân sự, chuyển đổi số) kèm Phạm vi công việc (Statement of Work - SOW), bảo vệ quyền tư vấn độc lập, giới hạn trách nhiệm và bảo mật thông tin.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Soạn thảo Hợp đồng tư vấn chuyên môn và Phạm vi công việc (SOW)** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 5 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp thuê công ty tư vấn hoặc chuyên gia độc lập xây dựng chiến lược, tái cấu trúc, tư vấn M&A hoặc triển khai ISO.
- Đơn vị tư vấn cần chuẩn hóa hợp đồng khung (MSA) kèm từng SOW cụ thể cho mỗi giai đoạn dự án.
- Cần phân biệt rõ trách nhiệm 'Nỗ lực tốt nhất' (Best Efforts) của nhà tư vấn với kết quả kinh doanh thực tế do doanh nghiệp tự thực thi.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `ctr-consulting-retainer-agreement` để thực hiện: Soạn thảo Hợp đồng tư vấn chuyên môn và Phạm vi công việc (SOW)."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Soạn thảo Hợp đồng tư vấn chuyên môn và Phạm vi công việc (SOW)."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Soạn thảo Hợp đồng tư vấn chuyên môn và Phạm vi công việc (SOW)."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Bộ luật Dân sự 91/2015/QH13 (Điều 513-521: Hợp đồng dịch vụ).
- Luật Thương mại 36/2005/QH11 (cung ứng dịch vụ tư vấn thương mại).
- Luật Sở hữu trí tuệ (bản quyền tài liệu tư vấn, bộ công cụ đánh giá, báo cáo khuyến nghị).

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
| **Bên Thuê tư vấn & Bên Tư vấn** | Thông tin pháp nhân (hoặc cá nhân chuyên gia), lĩnh vực tư vấn, đội ngũ chuyên gia chính (Key Personnel). |
| **Mục tiêu & Phạm vi SOW** | Các hạng mục khảo sát, hội thảo, báo cáo chẩn đoán, tài liệu quy trình cần bàn giao. |
| **Cơ chế Phí tư vấn** | Phí cố định trọn gói (Fixed Fee), phí theo giờ/ngày công (Time & Materials) hoặc phí định kỳ (Retainer) + chi phí công tác. |
| **Trách nhiệm phối hợp của Khách hàng** | Cung cấp số liệu, cử nhân sự đầu mối, thời hạn phản hồi tài liệu. |
| **Bảo mật & Không lôi kéo nhân sự** | Thời hạn bảo mật thông tin doanh nghiệp, điều khoản không tuyển dụng nhân sự của nhau (Non-solicitation). |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Bên Thuê tư vấn & Bên Tư vấn": "<Thông tin pháp nhân (hoặc cá nhân chuyên gia), l>",
  "Mục tiêu & Phạm vi SOW": "<Các hạng mục khảo sát, hội thảo, báo cáo chẩn đo>",
  "Cơ chế Phí tư vấn": "<Phí cố định trọn gói (Fixed Fee), phí theo giờ/n>",
  "Trách nhiệm phối hợp của Khách hàng": "<Cung cấp số liệu, cử nhân sự đầu mối, thời hạn p>",
  "Bảo mật & Không lôi kéo nhân sự": "<Thời hạn bảo mật thông tin doanh nghiệp, điều kh>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Xác định cấu trúc MSA + SOW và Đội ngũ chuyên gia
  - Tách phần điều khoản pháp lý chung vào Hợp đồng khung và phần nội dung chuyên môn, tiến độ, giá vào Phụ lục SOW.
  - Ghi rõ tên các Chuyên gia chủ chốt (Key Experts) tham gia dự án; Bên Tư vấn không được tự ý thay thế nhân sự này nếu chưa có sự đồng ý của Khách hàng.

### Bước 2: Thiết lập Tiêu chuẩn nghiệm thu sản phẩm tư vấn (Deliverables)
  - Vì dịch vụ tư vấn mang tính chất trí tuệ/vô hình, cần định nghĩa rõ sản phẩm hữu hình để nghiệm thu (Báo cáo khảo sát, Sơ đồ quy trình, Bộ KPI, Biên bản đào tạo).
  - Quy định số vòng góp ý/chỉnh sửa báo cáo và thời hạn nghiệm thu (thường 05-07 ngày làm việc sau khi trình bày báo cáo).

### Bước 3: Phân định Trách nhiệm tư vấn và Giới hạn trách nhiệm
  - Khẳng định Bên Tư vấn cung cấp giải pháp dựa trên thông tin Khách hàng cung cấp và chuẩn mực nghề nghiệp, không bảo đảm kết quả lợi nhuận tài chính tuyệt đối nếu Khách hàng thực thi sai.
  - Đặt mức trần bồi thường thiệt hại (Liability Cap) tối đa bằng tổng giá trị phí tư vấn đã thanh toán.

### Bước 4: Quy định Quyền sở hữu trí tuệ đối với Tài liệu tư vấn
  - Khách hàng được quyền sử dụng vĩnh viễn các báo cáo, giải pháp thiết kế riêng cho nội bộ doanh nghiệp.
  - Bên Tư vấn giữ quyền sở hữu đối với phương pháp luận, mô hình tính toán và mẫu biểu có sẵn (Pre-existing Tools/Templates).

### Bước 5: Cài đặt điều khoản Phối hợp, Bảo mật và Không lôi kéo (Non-solicitation)
  - Quy định quyền gia hạn tiến độ hoặc điều chỉnh phí nếu Khách hàng chậm cung cấp dữ liệu đầu vào quá 07 ngày.
  - Bổ sung điều khoản hai bên không lôi kéo, tuyển dụng nhân sự trực tiếp tham gia dự án của bên kia trong thời gian hợp đồng và 12 tháng sau khi kết thúc.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Nếu tính phí theo ngày công (Man-day): Phải quy định rõ 01 man-day = 08 giờ làm việc, có bảng chấm công (Timesheet) được hai bên xác nhận cuối tháng.
- Chi phí công tác (Out-of-pocket expenses): Vé máy bay, khách sạn, đi lại tỉnh ngoài phải có hóa đơn thực tế và được duyệt trước theo hạn mức.
- Quyền từ chối trách nhiệm số liệu: Bên Tư vấn không chịu trách nhiệm nếu Khách hàng cung cấp số liệu kế toán, pháp lý đầu vào không trung thực.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Nghiệm thu dựa trên cảm tính ('hài lòng' hay 'không hài lòng') mà không gắn với danh mục tài liệu bàn giao (Deliverables) cụ thể.
- [!] Quên quy định trách nhiệm cung cấp thông tin đúng hạn của Khách hàng, dẫn đến dự án kéo dài và Bên Tư vấn bị kẹt nguồn lực.
- [!] Thiếu điều khoản Không lôi kéo nhân sự (Non-solicitation) khiến Khách hàng tuyển thẳng chuyên gia của công ty tư vấn sau dự án.

### Checklist đầu ra bắt buộc
- [ ] Hợp đồng dịch vụ tư vấn chuyên môn và mẫu Phụ lục SOW chi tiết.
- [ ] Danh mục sản phẩm bàn giao (Deliverables) làm căn cứ nghiệm thu rõ ràng.
- [ ] Điều khoản bảo mật, quyền sở hữu phương pháp luận và giới hạn trách nhiệm.
- [ ] Điều khoản Non-solicitation và quy chế duyệt chi phí phát sinh.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/ctr-consulting-retainer-agreement.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\ctr-consulting-retainer-agreement` (Windows) hoặc `~/.gemini/config/plugins/ctr-consulting-retainer-agreement` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/ctr-consulting-retainer-agreement/` vào `.agents/skills/ctr-consulting-retainer-agreement` hoặc `.claude/skills/ctr-consulting-retainer-agreement`.

### Cấu trúc tệp trong Repository
```text
ctr-consulting-retainer-agreement/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/ctr-consulting-retainer-agreement/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).

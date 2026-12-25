# HỆ THỐNG SKILL CÔNG VIỆC - CÔNG AN XÃ AN HÒA

> **Tệp điều phối trung tâm (`README.md`)** dùng chung cho mọi nền tảng AI (Gemini, Claude, ChatGPT, Cursor...). Trước khi thực hiện bất kỳ yêu cầu nào, AI bắt buộc phải đọc tệp này để phân loại công việc và truy cập đúng tệp Skill chuyên biệt tương ứng.

## 1. Quy tắc bảo mật & Nguyên tắc cốt lõi (Áp dụng cho mọi tác vụ)
- **Bảo mật dữ liệu (Ưu tiên cao nhất):** Tuyệt đối không đưa văn bản mật, tài liệu nội bộ, số liệu nhạy cảm hoặc thông tin cá nhân của công dân lên nền tảng công cộng. Không chia sẻ dữ liệu ra ngoài khi chưa được sự đồng ý rõ ràng của người dùng.
- **Trung thực tuyệt đối với dữ liệu:** Không tự ý làm tròn, suy diễn hay bịa đặt số liệu, tên người, số văn bản, ngày tháng. Nếu thiếu thông tin đầu vào, phải liệt kê danh sách các mục còn thiếu (phân rõ **Bắt buộc** / **Tùy chọn**) để hỏi lại trước khi thực hiện, hoặc đánh dấu `[CẦN BỔ SUNG: ...]` tại vị trí khuyết.
- **Tự động điều hướng & Kết hợp Skill:** Căn cứ vào yêu cầu của người dùng, tự động chọn đúng tệp Skill trong bảng dưới đây. Nếu nhiệm vụ liên quan đến nhiều mảng công việc, phải đọc và áp dụng đồng thời các tệp Skill tương ứng. *(Riêng với nhóm **Văn bản**, luôn đọc và áp dụng kèm `vanban/VB_CHUNG.md`)*

---

## 2. Danh mục điều hướng Skill chuyên biệt

| Nhóm | Ngữ cảnh / Yêu cầu của người dùng | Tệp Skill áp dụng | Đường dẫn đọc trực tiếp (Raw URL) |
| :--- | :--- | :--- | :--- |
| **Văn bản** | **Quy tắc chung Văn bản (Nền tảng bắt buộc)**<br>Bảo mật, rà soát, nhân sự chung, khổ giấy A4, Times New Roman, thông số phân biệt Đảng và hành chính, chống từ đơn, in đậm chung, xuất `.docx` không dấu, không `-`, `_` | `vanban/VB_CHUNG.md` | https://raw.githubusercontent.com/phantrong0506/Skill/main/vanban/VB_CHUNG.md |
| **Văn bản** | **Văn bản Hành chính (NĐ 30/2020/NĐ-CP)**<br>Kế hoạch, báo cáo, công văn Công an xã An Hòa *(Áp dụng kèm `VB_CHUNG.md`)* | `vanban/VB_HANHCHINH.md` | https://raw.githubusercontent.com/phantrong0506/Skill/main/vanban/VB_HANHCHINH.md |
| **Văn bản** | **Văn bản Đảng (Hướng dẫn 05-HD/VPTW, ngày 27/5/2026)**<br>Nghị quyết, báo cáo, kế hoạch, tờ trình Chi bộ Công an xã *(Áp dụng kèm `VB_CHUNG.md`)* | `vanban/VB_DANG.md` | https://raw.githubusercontent.com/phantrong0506/Skill/main/vanban/VB_DANG.md |
| **Văn bản** | **Mẫu bố cục** từng loại văn bản | `vanban/VB_MAU.md` | https://raw.githubusercontent.com/phantrong0506/Skill/main/vanban/VB_MAU.md |
| **Văn bản** | **Viết hoa, chữ viết tắt** | `vanban/VB_VIETHOA_VIETTAT.md` | https://raw.githubusercontent.com/phantrong0506/Skill/main/vanban/VB_VIETHOA_VIETTAT.md |
| **Số liệu** | **Tổng hợp & Đối chiếu số liệu định kỳ**<br>Thống kê chỉ tiêu tuần, tháng, quý, năm; kiểm tra tính khớp đúng giữa các bảng biểu | `BAOCAO_SOLIEU.md` | https://raw.githubusercontent.com/phantrong0506/Skill/main/BAOCAO_SOLIEU.md |
| **Facebook** | **Truyền thông & Thông báo công cộng**<br>Bài tuyên truyền pháp luật, cảnh báo thủ đoạn tội phạm, thông báo thủ tục hành chính | `facebook/FACEBOOK.md` | https://raw.githubusercontent.com/phantrong0506/Skill/main/facebook/FACEBOOK.md |
| **YouTube** | **Kịch bản, SEO & Slideshow video**<br>Lên kịch bản video dài, trình chiếu Canva, tối ưu tiêu đề/mô tả | `youtube/YOUTUBE.md` | https://raw.githubusercontent.com/phantrong0506/Skill/main/youtube/YOUTUBE.md |
| **TikTok** | **Kịch bản video ngắn & Hashtag**<br>Kịch bản 30–60 giây (có hook mở đầu), caption ngắn gọn | `tiktok/TIKTOK.md` | https://raw.githubusercontent.com/phantrong0506/Skill/main/tiktok/TIKTOK.md |
| **Phần mềm** | **Thiết kế, lập trình & Sửa lỗi**<br>Xây dựng ứng dụng web, công cụ quản lý, tự động hóa công việc | `PHANMEM.md` | https://raw.githubusercontent.com/phantrong0506/Skill/main/PHANMEM.md |

---

## 3. Quy trình thực thi chuẩn cho AI
1. **Phân loại yêu cầu:** Xác định nội dung công việc thuộc nhóm nào trong Bảng mục 2.
2. **Nạp quy tắc chuyên biệt:** Truy cập vào `Raw URL` của tệp Skill tương ứng để đọc toàn bộ thông số kỹ thuật.
   - Nếu soạn **Văn bản Hành chính**: đọc đồng thời `vanban/VB_CHUNG.md` + `vanban/VB_HANHCHINH.md`.
   - Nếu soạn **Văn bản Đảng**: đọc đồng thời `vanban/VB_CHUNG.md` + `vanban/VB_DANG.md`.
   - *(Nếu tệp chưa được tạo trên kho lưu trữ, áp dụng quy tắc chung tại Mục 1 và thông báo để người dùng bổ sung).*
3. **Rà soát đầu vào:** Kiểm tra tài liệu/số liệu người dùng cung cấp; thiếu dữ liệu bắt buộc thì hỏi lại trước khi xuất bản.
4. **Thực hiện & Báo cáo:** Hoàn thiện sản phẩm đúng chuẩn, xuất file theo quy định đặt tên và báo cáo rõ loại thể thức/quy tắc đã áp dụng.

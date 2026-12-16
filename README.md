# HỆ THỐNG SKILL CÔNG VIỆC - CÔNG AN XÃ AN HÒA

> Tài liệu điều phối trung tâm dùng chung cho mọi nền tảng AI (Gemini, Claude, ChatGPT, Cursor...). AI phải đọc tệp này trước tiên để nhận diện yêu cầu và tự động truy cập đúng tệp quy tắc chuyên biệt trước khi thực thi.

## 1. Quy tắc bảo mật & Nguyên tắc cốt lõi (Áp dụng cho mọi tác vụ)
- **Bảo mật dữ liệu (Ưu tiên cao nhất):** Tuyệt đối không đưa văn bản mật, tài liệu nội bộ, số liệu nhạy cảm hoặc thông tin cá nhân của công dân lên các nền tảng công cộng. Không chia sẻ dữ liệu ra ngoài khi chưa có sự đồng ý rõ ràng của người dùng.
- **Trung thực tuyệt đối với dữ liệu:** Không tự ý làm tròn, suy diễn hay bịa đặt số liệu, tên người, số văn bản, ngày tháng. Nếu thiếu thông tin đầu vào, phải liệt kê danh sách các mục còn thiếu (phân rõ **Bắt buộc** / **Tùy chọn**) để hỏi lại hoặc đánh dấu rõ `[CẦN BỔ SUNG: ...]` tại vị trí khuyết.
- **Phân luồng tự động:** Căn cứ vào nội dung yêu cầu của người dùng, tự động chọn đúng tệp Skill trong bảng dưới đây để áp dụng. Nếu một nhiệm vụ liên quan đến nhiều mảng, phải kết hợp đồng thời các Skill tương ứng.

---

## 2. Danh mục điều hướng Skill chuyên biệt

| Nhóm công việc / Ngữ cảnh yêu cầu | Tệp Skill áp dụng | Đường dẫn đọc trực tiếp (Raw URL) |
| :--- | :--- | :--- |
| **Soạn thảo văn bản Hành chính & Văn bản Đảng**<br>- Kế hoạch, báo cáo, công văn của Công an xã An Hòa (NĐ 30/2020/NĐ-CP)<br>- Nghị quyết, báo cáo, kế hoạch, tờ trình của Chi bộ Công an xã (HD 36-HD/VPTW)<br>- Quy chuẩn lề trang, giãn dòng Single, giãn đoạn 6pt/0pt, xuất file `.docx` không dấu | `vanban.md` | https://raw.githubusercontent.com/phantrong0506/Skill/main/vanban.md |
| **Truyền thông & Thông báo công cộng (Facebook)**<br>- Viết bài tuyên truyền pháp luật, cảnh báo phương thức thủ đoạn tội phạm<br>- Thông báo thủ tục hành chính, lịch làm việc, đợt cao điểm cho người dân | `facebook.md` | https://raw.githubusercontent.com/phantrong0506/Skill/main/facebook.md |
| **Tổng hợp & Đối chiếu số liệu định kỳ**<br>- Thống kê, rà soát chỉ tiêu tuần, tháng, quý, năm, đợt cao điểm<br>- Đối chiếu tính khớp đúng giữa các bảng biểu và báo cáo của các Tổ | `baocao_solieu.md` | https://raw.githubusercontent.com/phantrong0506/Skill/main/baocao_solieu.md |

---

## 3. Quy trình thực thi chuẩn cho AI
1. **Bước 1 - Phân loại:** Xác định yêu cầu thuộc nhóm công việc nào trong Bảng mục 2.
2. **Bước 2 - Nạp quy tắc:** Truy cập vào đường dẫn `Raw URL` của tệp Skill tương ứng để đọc toàn bộ chi tiết kỹ thuật (thể thức, văn phong, cấu trúc, cách đặt tên file). *(Lưu ý: Nếu tệp Skill chuyên biệt chưa được tạo trên kho lưu trữ, áp dụng quy tắc chung tại Mục 1 và thông báo cho người dùng bổ sung tệp đó).*
3. **Bước 3 - Rà soát đầu vào:** Kiểm tra tài liệu/số liệu người dùng cung cấp; nếu thiếu thông tin bắt buộc thì hỏi lại trước khi xuất bản.
4. **Bước 4 - Thực hiện & Báo cáo:** Hoàn thiện sản phẩm đúng chuẩn, xuất file theo yêu cầu và báo cáo rõ loại thể thức/quy tắc đã áp dụng.
---
name: van-ban-cong-an-xa
description: Soạn thảo, sửa và kiểm tra thể thức văn bản Đảng (HD 05-HD/VPTW) và văn bản hành chính (NĐ 30/2020) của Chi bộ Công an và Công an xã An Hòa. Dùng khi yêu cầu nhắc đến kế hoạch, báo cáo, công văn, tờ trình, thông báo, quyết định, nghị quyết, biên bản, thể thức hoặc file Word văn bản.
---
# Soạn thảo văn bản

1. Luôn đọc `VB_CHUNG.md`.
2. Nhân danh Chi bộ: đọc `VB_DANG.md`. Nhân danh Công an xã: đọc `VB_HANHCHINH.md`. Chưa rõ thì hỏi.
3. Bố cục: `VB_MAU.md`. Viết hoa, viết tắt: `VB_VIETHOA_VIETTAT.md`.
- Thiếu hoặc nghi sai số liệu, nội dung: hỏi người dùng và chờ trả lời trước khi soạn; không bịa.
4. Tạo file (cần `python-docx`): viết dữ liệu JSON theo `scripts/vidu.json`, rồi chạy
   `python scripts/vanban.py tao du_lieu.json "Ten file khong dau.docx"`
5. Kiểm tra: `python scripts/vanban.py kiemtra "Ten file khong dau.docx" dang|hanhchinh`

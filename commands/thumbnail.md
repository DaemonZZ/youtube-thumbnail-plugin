---
description: Lên 3 phương án thumbnail (có lý do dẫn từ tài liệu), chờ chọn, rồi bàn giao vẽ và kiểm qua 3 cổng.
argument-hint: "[video / kịch bản / chủ đề] [anh-that | anh-ve]"
---

Dùng skill `youtube-thumbnail` cho yêu cầu này. Trả lời bằng tiếng Việt.

Tham số: $ARGUMENTS

Làm đúng quy trình trong SKILL.md của skill:
1. Bước 0: đọc lại từ đầu `SKILL.md` và toàn bộ `references/quy-tac.md` (bỏ qua bản skill đã đọc trước đó trong cuộc trò chuyện, nếu có), cùng các file references cần cho việc này.
2. Bỏ mọi quy tắc thiết kế thumbnail cũ theo mục "Quy tắc ưu tiên".
3. Bước 1: thu thập và xem đối thủ (`so_canh.py`). Rồi Bước 1b, chốt phong cách ảnh: tham số có `anh-that` hoặc `anh-ve` thì dùng luôn; không có thì lấy mặc định của session (`scripts/phong_cach.py`), rồi mặc định của kênh; chưa có nữa mới hỏi một câu, kèm số đối thủ dùng ảnh chụp.
4. Đưa đúng 3 phương án, mỗi phương án có lý do kèm dẫn chứng `[file §mục · mã]`, qua Cổng 1, rồi dừng ở Bước 2b chờ người dùng chọn. Chưa vẽ (riêng `anh-that` được đưa kèm bản ghép thử). Người dùng nói "tự chọn rồi vẽ luôn" thì không hỏi ở cả hai chỗ, làm theo SKILL.md.

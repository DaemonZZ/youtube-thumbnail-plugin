# Nghiên cứu từ khóa

Lưu bằng chứng thô vào một file: mỗi nguồn một mục, ghi ngày, câu đã tìm. Tags, tiêu đề, mô tả đều rút từ file này. Nguồn không truy cập được thì ghi rõ và ghi đã thay bằng gì.

## Nguồn (dùng ít nhất 4 loại)
1. **Gợi ý khi gõ trên YouTube**: từng từ gốc, từ gốc + a, b, c…, và dạng câu hỏi (là gì, vì sao, cách, so với). Ghi thứ hạng và ngày.
2. **Gợi ý của Google + tìm kiếm liên quan** cho cùng các từ đó.
3. **"Mọi người cũng hỏi"**: câu hỏi video nên trả lời; dùng làm tên chương và ý trong mô tả.
4. **Top video YouTube**: tiêu đề, lượt xem, tuổi, độ dài và **thumbnail** (`so_canh.py` của skill youtube-thumbnail làm cả bảng lẫn ảnh). Kênh nhỏ mà nhiều lượt xem đáng học hơn kênh lớn.
5. **Tags của các video top**: đọc thẻ `keywords` của trang hoặc `yt-dlp --print tags`; đếm tag lặp lại.
6. **Nhu cầu và xu hướng**: Google Trends lọc theo YouTube Search, hoặc công cụ từ khóa nếu có. Không nói "đang trend" khi không có nguồn và ngày.
7. Thêm nếu có: bình luận dưới video top, hội nhóm, và mục tìm kiếm của khán giả trong YouTube Studio, để lấy đúng lời người xem nói.

## Cách làm
1. 3–5 **từ gốc** mà người xem sẽ gõ, đúng cách họ viết (cả có dấu và không dấu).
2. Chạy các nguồn, lưu thô.
3. **Xét từng ứng viên**: có người tìm không, top 10 mạnh cỡ nào, video có trả lời trọn vẹn không. Bỏ từ mà video không phục vụ.
4. **Chốt**: từ khóa chính, 3–6 từ phụ, một câu chỗ trống, nguồn nào thiếu.
5. **Tags**: từ khóa chính trước, rồi từ phụ, câu hỏi dài, tên riêng có thật trong video, vài từ rộng, cách viết sai hay gặp. Mỗi tag một dòng `| tag | nguồn | tín hiệu |` trong file bằng chứng, nguồn ghi cụ thể ("YouTube gợi ý #3, 13/12").
6. Chạy `check_tags.py --evidence`.

Không ai tìm từ khóa đó thì nói thẳng với người dùng: video sẽ phải sống nhờ trang chủ và đề xuất, nên tiêu đề nghiêng về tò mò.

# Đọc số và chẩn đoán

## 1. Đủ số chưa?
- Theo YouTube Help, một nửa số kênh và video có CTR trong khoảng 2–10%. Video mới hoặc dưới 100 lượt xem dao động mạnh hơn nhiều.
- `so_ctr.py … xem` in **khoảng thật** của CTR. Hai video có khoảng chồng nhau thì chưa nói được ảnh nào tốt hơn.
- Chỉ so các video **cùng kênh, cùng nguồn truy cập**. YouTube đẩy video ra trang chủ cho người lạ thì CTR thường giảm, đó không phải dấu hiệu xấu.
- YouTube khuyên xem CTR ở Trang chủ và Đề xuất trong 24 giờ đầu, trên các video có lượt hiển thị cao hơn mức thường.

## 2. Hỏng ở đâu?

| Hiển thị | CTR | Thời gian xem | Nhiều khả năng | Làm gì |
|---|---|---|---|---|
| Thấp | Thấp | bất kỳ | Người được cho xem đầu tiên không bấm, nên YouTube không đẩy tiếp | Đổi tiêu đề trước vì rẻ, rồi tới ảnh |
| Thấp | Ổn hoặc cao | bất kỳ | Đề tài ít người quan tâm, kênh mới, hoặc các video trước giữ chân kém | Xem lại đề tài và nhu cầu. Đổi ảnh gần như vô ích |
| Đủ | Thấp hơn các video khác của kênh | Ổn | Ảnh và tiêu đề chưa cho lý do bấm | Làm lại **ý tưởng** của cặp, theo skill `youtube-thumbnail` |
| Đủ | Cao | Thấp | Hứa hơn những gì video cho, hoặc trả lời quá muộn | Sửa phần mở đầu: điều ảnh hứa phải xuất hiện trong khoảng 30 giây đầu. Hoặc hạ lời hứa |
| Đủ | Ổn | Ổn | Đang chạy tốt | Đừng đụng vào; ghi khuôn này vào sổ để dùng lại |

"Đủ" là so với các video khác của chính kênh. Kênh mới chưa có gì để so thì lấy khoảng 1.000 lượt hiển thị làm mốc tạm.

## 3. Tìm lý do từ sổ
Mở ảnh của 2 video CTR cao nhất và 2 video thấp nhất cạnh nhau. Hỏi: nhóm cao có gì mà nhóm thấp không có? Nhìn lần lượt: có so sánh không, có số tiền không, có khuôn mặt không, có từ gọi tên người xem không, tiêu đề mở đầu bằng gì. Viết ra **một** giả thuyết để thử ở video tiếp theo.

Dưới 10 video thì gọi là "dấu hiệu". Đề tài cũng góp phần: video về tiền CTR cao có thể vì chuyện tiền, không phải vì bố cục.

## 4. Đổi và đo
- **A/B Testing của YouTube Studio** (chỉ trên máy tính, cần bật tính năng nâng cao, không dùng cho Short): thử tối đa 3 ảnh và/hoặc tiêu đề, tối đa khoảng 2 tuần. Bản thắng là bản có **thời gian xem** cao nhất, không phải CTR cao nhất. Các bản phải khác nhau rõ về ý, quá giống thì không ra kết quả. Ảnh nào dưới 1280×720 thì cả bộ bị hạ xuống 480p. YouTube khuyên thử video cũ trước.
- **Khi nào đổi:** sau 24 giờ, hiển thị và CTR **đều** thấp hơn mức thường của kênh ở cùng tuổi video thì đổi luôn. Ở mức trung bình thì chờ qua thời điểm video của kênh hay bắt đầu lên: có kênh 2 ngày, có kênh hơn một tuần. Tìm thời điểm đó bằng dải xám "mức thường thấy" trong Studio, chỗ đường cong đổi độ dốc. Đang chạy tốt thì không đụng.
- **Đổi rồi thì chờ.** Tác dụng có thể mất một tuần hoặc hơn mới thấy; đừng đổi liên tục. Đang chạy A/B Testing thì không đổi tay, vì bài thử sẽ dừng.
- **Đổi tay:** ghi `--ban-moi` vào sổ cùng ngày đổi. Studio hiện CTR cộng dồn, nên muốn biết bản mới ra sao phải chọn khoảng ngày sau khi đổi.
- Mỗi lần đổi một thứ nếu muốn biết thứ nào có tác dụng. Video gần như không còn được hiển thị thì ưu tiên video khác.

## 5. Báo cho người dùng
Một câu kết luận hỏng ở đâu; bảng số; giả thuyết và mức chắc chắn; việc nên làm trước. Không hứa CTR sẽ lên bao nhiêu.

Nguồn: YouTube Help, các trang "Impressions & click-through-rate FAQs", "Thumbnail & title tips", "A/B test titles & thumbnails" (đọc 28/12/2026). Mốc "khi nào đổi" là kinh nghiệm của một nhà sáng tạo dạy về YouTube, không phải quy định của YouTube.

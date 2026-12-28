---
name: youtube-seo
description: Làm SEO cho video YouTube của mọi kênh và chẩn đoán CTR thấp. Nghiên cứu từ khóa có bằng chứng, viết tiêu đề đi cặp với thumbnail, mô tả, chương, hashtag, tags, kiểm theo giới hạn YouTube; đọc số hiển thị, CTR, thời gian xem để biết nên đổi ảnh, đổi tiêu đề, đổi đề tài hay sửa phần mở đầu; giữ sổ CTR từng kênh để lần sau học lại. Dùng skill này khi người dùng nói "làm SEO", "viết metadata", "đặt tiêu đề", "tiêu đề và mô tả", "tags", "hashtag", "chương video", "từ khóa", "CTR thấp", "video không ai xem", "vì sao ít view", "ghi số CTR", hoặc gửi ảnh chụp YouTube Studio. Ý tưởng và hình của thumbnail thuộc skill youtube-thumbnail. Also for English requests about YouTube SEO, titles, descriptions, tags, chapters, low CTR or impressions.
---

# YouTube SEO

Trả lời bằng ngôn ngữ của người dùng. Metadata viết bằng ngôn ngữ của kênh.

Dồn sức theo thứ tự tác động: **đề tài có người muốn xem → tiêu đề + thumbnail → 2 dòng đầu mô tả → chương → hashtag và tags**. YouTube Help ghi rõ tags đóng vai trò rất nhỏ, chủ yếu giúp khi người xem hay gõ sai chính tả. Tags vẫn làm từ nghiên cứu thật, nhưng đừng mong tags cứu một video không ai bấm.

Quy trình gọi skill này (ví dụ vox-total) có mẫu file, chỗ lưu, số lượng tags hay cổng duyệt riêng thì theo quy trình đó.

## Điều cố định
- **Nói thật:** không hứa điều video không có, không khẳng định sai về sức khỏe, tiền, pháp lý, không buộc tội khi chưa có kết luận chính thức.
- **Từ khóa và tags lấy từ nghiên cứu**, không viết theo trí nhớ. Nguồn nào không truy cập được thì nói ra.
- **Không nhồi từ khóa**, không đặt tags hay hashtag lạc đề, không dùng tên kênh đối thủ.
- **Giới hạn của YouTube:** tiêu đề ≤ 100 ký tự; tags tổng ≤ 500 ký tự; chương bắt đầu 0:00, từ 3 mốc trở lên, mỗi chương ≥ 10 giây.

## Quy trình làm metadata

1. **Hiểu video.** Đọc kịch bản hoặc phụ đề. Ghi một câu nội dung chính và chi tiết gây choáng nhất.
2. **Nghiên cứu từ khóa** theo `references/nghien-cuu.md`. Kết quả: 1 từ khóa chính có người tìm thật và video trả lời trọn vẹn, 3–6 từ khóa phụ, một câu "chỗ trống" mà đối thủ chưa nói.
3. **Tiêu đề, đi cùng thumbnail** theo năm bước ở `references/tieu-de.md`: tìm câu hỏi → mượn cấu trúc của video vượt trội → đổi từ nhạt → đọc lướt cũng hiểu → theo dõi và đổi. Học cấu trúc, không chép câu chữ. Đã có thumbnail thì viết tiêu đề khớp với nó. Chưa có thì gọi skill `youtube-thumbnail` để nghĩ cả cặp. Đưa **3 tiêu đề có lý do bấm khác nhau**, đặt cạnh chữ trên ảnh, nói đề xuất cái nào và để người dùng chọn.
4. **Mô tả.** Hai dòng đầu (khoảng 160 ký tự) có từ khóa chính và lời hứa của video, vì đây là phần hiện ra trước khi bấm "xem thêm". Sau đó: video có gì, chương, nguồn và lưu ý (nhân vật hư cấu, ngày của số liệu, không phải lời khuyên), dòng cuối là hashtag. Mẫu: `references/mau-metadata.md`.
5. **Chương**, chỉ khi đã có phụ đề cuối: `python3 scripts/chapters.py <phụ đề.srt> "<câu mở chương 2>" "<câu mở chương 3>" …`, rồi đọc quanh từng mốc để chắc là đúng chỗ. Tên chương là điều người xem được biết, không phải "Phần 1".
6. **Hashtag và tags.** 3–5 hashtag; YouTube hiện tối đa 3 cái cạnh tiêu đề. Tags viết một dòng, cách nhau dấu phẩy, không có `#`, từ khóa chính đứng đầu, kèm các cách viết sai hay gặp.
7. **Kiểm:** `python3 scripts/check_tags.py <tags.txt> --main "<từ khóa chính>"` (có file bằng chứng thì thêm `--evidence <file>`) và `python3 scripts/check_metadata.py <metadata.md> --keyword "<từ khóa chính>"` (Short thêm `--short`). Lỗi `ERROR` thì sửa; `REVIEW` chỉ để cân nhắc.

Short: `references/short.md`.

Nếu chỉ được hỏi một phần (ví dụ "đặt tiêu đề giúp") thì chỉ làm phần đó, nhưng làm đủ các bước của nó: tiêu đề vẫn qua năm bước trong `references/tieu-de.md`, kể cả mượn khung từ video vượt trội và nháp 10 câu trước khi đưa 3 câu.

## Chẩn đoán CTR thấp, video ít người xem
Đọc `references/ctr.md`. Nguyên tắc: **có số mới kết luận**. Cần số lượt hiển thị, CTR, thời gian xem trung bình và nguồn truy cập chính. Thiếu thì hỏi, hoặc đọc từ YouTube Studio nếu người dùng cho. Ghi số vào sổ rồi mới phân tích.

## Sổ CTR
```
python3 scripts/so_ctr.py "<kênh>" xem
python3 scripts/so_ctr.py "<kênh>" ghi --video <mã> --hien-thi 5000 --ctr 4.2 --xem-tb "35%" --nguon "trang chủ" --ngay 2026-01-31
python3 scripts/so_ctr.py "<kênh>" nhap "Table data.csv"
```
Dùng đúng một tên cho mỗi kênh. Vừa đổi ảnh hoặc tiêu đề thì ghi thêm `--ban-moi`. Người dùng gửi số ở bất kỳ lúc nào thì ghi luôn, vì đây là thứ duy nhất cho biết ý nào thật sự hiệu quả. Không điền số không ai đưa.

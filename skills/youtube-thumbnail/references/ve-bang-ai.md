# Bàn giao cho công cụ vẽ (AI tạo ảnh, ghép ảnh)

Khi phiên dùng AI tạo ảnh (Flow, ChatGPT, Midjourney…) hay ghép ảnh, phương án được chọn phải được chuyển sang dạng công cụ đó làm đúng được. Phần này giúp ý tưởng không bị "rơi" ở bước vẽ.

Phong cách `anh-ve` dùng mục 1–3; phong cách `anh-that` dùng mục 4 (xem `phong-cach.md`).

## 1. Nguyên tắc

- **Ảnh nền không có chữ.** AI tạo ảnh hay sai dấu tiếng Việt. Chữ ghép sau bằng công cụ khác.
- **Có bản nháp thô thì gửi kèm** (công cụ nhận ảnh mẫu): ghép sơ vai chính, vai phụ, chỗ trống cho chữ, rồi ghi rõ từng chỗ cần sửa.
- **Đưa bố cục vào prompt**, không chỉ mô tả hình: vị trí chủ thể theo phần ba, độ cao của mắt/điểm nhấn, vùng phải để trống, danh sách màu được phép, góc dưới phải trống.
- **Chừa lề**: AI hay đặt chủ thể quá thấp hoặc quá to. Xin ảnh rộng hơn một chút (nhiều không gian phía trên và hai bên) để còn cắt/dịch về đúng đường 1/3 khi ghép.
- **Màu**: ghi mã hex và cụm "only these colors… no other colors". Liệt kê rõ màu cấm nếu chủ đề có phối sai.

## 2. Khung prompt (tiếng Anh, vì công cụ AI hiểu tốt hơn)

```
<style>, 16:9 landscape, full-bleed, no frame, no text, no letters, no logos.
Color palette: ONLY <main #hex>, <secondary #hex>, <accent #hex> plus neutral black/white; no <banned colors>.
Composition: <subject> placed in the <left/right/center> third of the frame, <its eyes / focal point> exactly one third from the top of the image, facing <toward the center>.
<The other zones>: <left two-thirds | top band | ...> kept as clean empty <background> for text.
Bottom-right corner empty.
Leave extra space above the subject's head.
<Mood / lighting that matches the topic>.
```

Ví dụ (chủ thể bên phải, chủ đề cảnh báo sức khỏe):
```
Bold editorial illustration, 16:9 landscape, full-bleed, no frame, no text, no letters, no logos.
Color palette: ONLY dark navy #0D1530, white, deep red #D7261E plus black ink; no yellow, no purple, no green.
Composition: a single glowing red glass in the right third of the frame, the rim of the glass exactly one third from the top, tilted toward the center.
Left two-thirds: clean empty dark navy background for text.
Bottom-right corner empty. Leave extra space above the glass.
Tense, warning mood, single soft top light.
```

## 3. Khi ảnh AI trả về chưa đúng

| Lỗi trên ảnh | Sửa |
|---|---|
| Mắt/điểm nhấn thấp hơn đường 1/3 | Cắt bớt phía trên hoặc dịch ảnh lên khi ghép (nếu còn lề); không còn lề thì vẽ lại với "more empty space above" |
| Thêm màu ngoài danh sách (đèn, đồ vật) | Prompt sửa: "remove the <màu> <vật>, keep only <danh sách>" |
| Chủ thể lấn sang vùng chữ | Vẽ lại với vị trí phần ba nói rõ hơn, hoặc dịch ngang khi ghép |
| Có chữ, logo giả, khung viền | Prompt sửa: "remove all text, logos and borders" |
| Góc dưới phải có chi tiết quan trọng | Dịch hoặc cắt; nếu không được thì vẽ lại |

Vẽ lại tối đa khoảng 3 lần. Sau đó, nếu vẫn chưa đạt, dừng lại và báo người dùng những chỗ còn yếu cùng cách xử lý đề xuất, thay vì cứ thế đi tiếp.

## 4. Ghép ảnh thật (ảnh chụp người, sản phẩm)

- **Ưu tiên không tách nền**: giữ nguyên ảnh gốc trong nửa khung (đường chia chéo trắng) hoặc ô tròn. Tóc tơ trên nền tối rất khó tách sạch; viền lem, quầng trắng làm ảnh trông rẻ tiền.
- Với người thật: dùng ảnh chụp có nguồn, không để AI vẽ ảnh giả như thật. Ưu tiên ảnh đúng sự kiện; ảnh chụp lúc khác thì nói rõ với người dùng.
- Ghi tác giả, link, giấy phép vào tệp nguồn và vào mô tả video khi giấy phép yêu cầu.

- Tách nền **sạch** (mép tóc, vai): mép răng cưa hoặc viền sáng làm thumbnail trông rẻ tiền. Kiểm mép ở cỡ 100% trước khi ghép.
- Nền phải **cùng hướng sáng** với ảnh chủ thể; thêm bóng đổ nhẹ để chủ thể không "trôi".
- Ảnh thật của người thật: không chỉnh sai lệch biểu cảm theo hướng bôi nhọ.

# Font chữ cho thumbnail

> Chỗ tra cứu khi bí, không phải danh sách phải đạt. Ý tưởng mạnh thì cứ làm khác.

## 1. Yêu cầu bắt buộc

1. **Đủ dấu tiếng Việt**, kể cả chữ hoa có dấu chồng (Ầ, Ẫ, Ữ, Ở). Nhiều font display nổi tiếng (ví dụ Bebas Neue bản gốc, nhiều font "impact" miễn phí) **thiếu hoặc lỗi dấu tiếng Việt**: luôn kiểm tra trước, hoặc dùng bản Việt hóa.
2. **Dày**: Bold, ExtraBold hoặc Black. Nét mảnh biến mất ở bản thu nhỏ.
3. **Không chân (sans-serif)** cho chữ chính, trừ khi chủ đề cần chất riêng (kinh dị, lịch sử).
4. **Tối đa 2 họ font** trên một thumbnail: một font chính cho chữ lớn, một font phụ (nếu cần) cho nhãn nhỏ. Nếu kênh có font thương hiệu thì dùng font đó.

## 2. Font gợi ý (Google Fonts, miễn phí, có bộ ký tự tiếng Việt)

| Font | Kiểu | Hợp với |
|---|---|---|
| **Be Vietnam Pro** (ExtraBold/Black) | Sans tròn, rõ, thiết kế cho tiếng Việt | Mọi chủ đề; lựa chọn an toàn mặc định |
| **Montserrat** (Black) | Hình học, hiện đại | Giáo dục, kinh doanh, công nghệ |
| **Inter** (Black) | Trung tính, rất dễ đọc | Giáo dục, công nghệ, how-to |
| **Lexend** (Bold) | Rộng, thoáng | Giáo dục, trẻ em, sức khỏe |
| **Oswald** (Bold) | Hẹp (condensed), mạnh | Tin tức, chữ dài cần nhét vừa một dòng |
| **Roboto Condensed** (Black) | Hẹp, nghiêm túc | Tin tức, thể thao, băng chữ (banner) |
| **Anton** | Rất hẹp, rất đậm | Sốc, giật tít, con số lớn |
| **Playfair Display** (Black) | Có chân, cổ điển | Lịch sử, bí ẩn, kinh dị, sang trọng |
| **Noto Serif** (Bold) | Có chân, chuẩn | Lịch sử, chính luận |
| **Patrick Hand** | Viết tay | Vlog, đời sống, ghi chú vui |
| **Dancing Script** (Bold) | Viết tay mềm | Vlog nhẹ nhàng, ẩm thực, chữ phụ |

Trước khi chốt, kiểm tra trang font trên Google Fonts có bộ "Vietnamese", rồi gõ thử cụm từ thật có dấu chồng.

## 3. Chọn font theo chủ đề

| Chủ đề | Font chính | Cách viết |
|---|---|---|
| Giáo dục, giải thích | Be Vietnam Pro / Montserrat / Inter, Black | IN HOA hoặc chữ thường đều được; ưu tiên rõ ràng |
| Tin tức | Oswald / Roboto Condensed, Bold–Black | IN HOA trong băng màu (đỏ, vàng) |
| Vlog, đời sống | Patrick Hand / Dancing Script, hoặc sans tròn | chữ thường, mềm, có thể nghiêng nhẹ |
| Kinh dị, bí ẩn | Playfair Display / Noto Serif, hoặc font cọ/xước có dấu tiếng Việt | IN HOA, màu đỏ sậm hoặc trắng mờ |
| Sốc, giải trí mạnh | Anton / Be Vietnam Pro Black | IN HOA, viền dày |
| Tài chính, kinh doanh | Montserrat / Inter, Black | IN HOA, số to |

## 4. Cỡ chữ trên khung 1280×720

| Thành phần | Cỡ gợi ý | Ghi chú |
|---|---|---|
| Dòng chính (từ khóa) | 110–170 px | Khoảng 15–24% chiều cao khung |
| Dòng phụ | 70–110 px | Không nhỏ hơn ~60% dòng chính |
| Nhãn nhỏ (tag, ngày) | ≥ 48 px | Nhỏ hơn thì gần như không đọc được ở bản thu nhỏ |

- **Khoảng cách dòng** 1.05–1.15; tiếng Việt IN HOA có dấu chồng cần nới lên ~1.15–1.2 để dấu không chạm dòng trên.
- **Giãn chữ** để mặc định hoặc hơi khít (−1%); không giãn rộng.
- Một dòng nên nằm gọn trong 2 cột lưới (≤ ~850 px). Dài hơn thì đổi sang font hẹp hoặc cắt chữ.

## 5. Xử lý chữ để tách khỏi nền

| Nền | Xử lý |
|---|---|
| Phẳng, tương phản tốt | Không cần, hoặc bóng đổ nhẹ |
| Sáng hoặc ảnh nhiều chi tiết | **Viền đen** dày 6–10 px + bóng đổ |
| Tối | Chữ trắng/vàng; với chữ màu tối thì **viền trắng** 4–6 px |
| Rất rối | **Khối nền** (nhãn dán màu nhấn, hơi xoay) phía sau từ khóa |

Tô màu riêng **một** từ khóa (vàng, đỏ, xanh lá hoặc khối nền màu). Tô nhiều từ thì mất điểm nhấn.

## 6. In hoa hay chữ thường

- **IN HOA**: mạnh, gấp, hợp tin tức, sốc, giáo dục dạng tiêu đề. Chiếm nhiều chiều cao hơn vì dấu chồng.
- **Chữ thường**: gần gũi, nhẹ, hợp vlog, chữa lành, ẩm thực.
- Không trộn hai kiểu trong cùng một dòng, trừ khi cố ý nhấn một chữ (ví dụ "MUA hay THUÊ?").

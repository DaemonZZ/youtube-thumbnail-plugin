# Bộ quy tắc có mã (đọc toàn bộ mỗi lần dùng skill)

Mỗi quy tắc có một **mã** (B1, M3, …). Phiếu thiết kế, các cổng kiểm và bảng chấm đều ghi mã này, để mỗi quyết định truy được về một quy tắc cụ thể. Chi tiết và ví dụ nằm ở các file `bo-cuc.md`, `mau-sac-van-ban.md`, `font-chu.md`, `tieu-de.md`.

Cột **Giai đoạn** cho biết quy tắc được kiểm ở cổng nào: **P** = phiếu thiết kế (Cổng 1), **N** = ảnh nền chưa chữ (Cổng 2), **H** = ảnh hoàn chỉnh (Cổng 3).

## B — Bố cục & ánh nhìn

| Mã | Quy tắc | Cách kiểm | Giai đoạn |
|---|---|---|---|
| B1 | Khung 16:9, xuất 1280×720 | Kích thước file | N, H |
| B2 | Xác định **nội dung chính** trước khi chọn bố cục: cảm xúc / ý tưởng / con người / mối quan hệ / 3 vai trò | Phiếu ghi rõ một trong năm | P |
| B3 | Bố cục khớp nội dung chính: cảm xúc → chủ thể TRÁI; ý tưởng → chủ thể PHẢI; con người → GIỮA; mối quan hệ → 2 chủ thể, chính bên phải; 3 vai trò → tam giác, chính giữa | Đối chiếu bảng | P, H |
| B4 | Mắt chủ thể chính (hoặc **điểm nhấn** của đồ vật) nằm trên **đường 1/3 trên**: y ≈ 240 (chấp nhận 200–280) | Đo trên ảnh lưới | P, N, H |
| B5 | Chủ thể nhìn/hướng **vào trong khung**, không ra mép | Nhìn hướng mặt, hướng vật | P, N, H |
| B6 | Đường nhìn trái → phải, trên → dưới **kết thúc ở thứ cần nhớ**; câu chuyện trước → sau xếp trái → phải | Mô tả đường nhìn | P, H |
| B7 | **Mỗi vùng 1/3 làm một việc**; chữ không đè lên mặt hay chủ thể | Ảnh lưới | P, N, H |
| B8 | **Góc dưới phải trống** (x > 1080, y > 640): không mặt, không chữ, không chi tiết quan trọng | Ảnh lưới | P, N, H |
| B9 | 2 chủ thể: chính bên phải và nổi hơn (to/gần/sáng hơn). 3 chủ thể: tam giác, đầu người chính cao nhất, chính có màu hoặc khác biệt | Nhìn ảnh | P, N, H |
| B10 | Chủ thể chính **đủ lớn**: mặt/vật chính cao ≥ ~1/3 khung; ở bố cục TRÁI thì biểu cảm phải mạnh | Đo trên ảnh | P, N, H |

## C — Chữ trên ảnh

| Mã | Quy tắc | Cách kiểm | Giai đoạn |
|---|---|---|---|
| C1 | **3–5 từ, ≤ 2 dòng** (con số tính một từ, ký hiệu → ? ! không tính). Không chữ cũng được nếu hình tự kể chuyện | Đếm | P, H |
| C2 | Chữ **ngắn, dễ hiểu ngay**, người xem **không phải suy nghĩ** mới hiểu; chỉ cần **liên quan** tới video (không cần tóm ý). **Ưu tiên giọng đùa, hài, hoặc chạm vào tranh luận, bê bối, điều gây tranh cãi** có thật trong video. Không chép nguyên tiêu đề; không khẳng định điều video không nói | Đọc 1 lần: hiểu ngay chưa? có liên quan video không? có thật trong video không? | P, H |
| C3 | Tô màu riêng **đúng một** từ khóa (màu nhấn hoặc khối nền) | Nhìn ảnh | P, H |
| C4 | Chữ **ngược độ sáng** với nền; nền sáng/rối thì có viền dày hoặc khối nền | Ảnh đen trắng | P, H |
| C5 | Chữ nằm gọn trong **một hàng hoặc một cột 1/3**; một dòng ≤ ~850 px | Ảnh lưới | P, H |

## F — Font

| Mã | Quy tắc | Cách kiểm | Giai đoạn |
|---|---|---|---|
| F1 | Font **đủ dấu tiếng Việt**, kiểm bằng chính cụm chữ sẽ dùng | Xem chữ đã ghép | P, H |
| F2 | Font **dày** (Bold–Black); không chân, trừ chủ đề cần (kinh dị, lịch sử) | Tên font + độ đậm | P |
| F3 | **≤ 2 họ font** | Đếm | P, H |
| F4 | Cỡ chữ: dòng chính 110–170 px, dòng phụ 70–110 px, không gì < 48 px (trên khung 720) | Đo | P, H |
| F5 | Font chọn theo **bảng chủ đề** trong `font-chu.md`, hoặc là **font thương hiệu chính thức** (định nghĩa ở SKILL.md) | Ghi nguồn | P |

## M — Màu

| Mã | Quy tắc | Cách kiểm | Giai đoạn |
|---|---|---|---|
| M1 | Phân loại **chủ đề** video và lấy **bộ màu chủ đề** từ `mau-sac-van-ban.md` mục 4 | Ghi tên chủ đề + bộ màu | P |
| M2 | Nếu có **màu thương hiệu chính thức**, đặt vào vai chủ lực hoặc nhấn, giữ phần còn lại từ bộ chủ đề. Không có thì dùng nguyên bộ chủ đề | Ghi nguồn | P |
| M3 | **Tối đa 3 màu chính** (chủ lực, chữ, nhấn), **đếm cả màu trong ảnh nền** (đèn, vật trang trí, quần áo). Màu trung tính đen/xám/trắng gần như không tính khi chỉ làm nền phụ | Liệt kê màu nhìn thấy | P, N, H |
| M4 | Màu nhấn chiếm **≈ 10% diện tích** (tối đa ~15%) | Ước lượng % | P, N, H |
| M5 | Không dùng các **phối sai** của chủ đề đó | Đối chiếu danh sách ❌ | P, N, H |
| M6 | **Chủ thể tách khỏi nền** (tương phản sáng tối giữa chủ thể và nền) | Ảnh đen trắng | N, H |

## T — Tiêu đề

| Mã | Quy tắc | Cách kiểm | Giai đoạn |
|---|---|---|---|
| T1 | **Nỗi đau + Tò mò + Cụ thể**, ghi rõ từng phần là chữ nào | Tách 3 phần | P |
| T2 | **≤ ~60 ký tự**, từ khóa chính ở nửa đầu | Đếm ký tự | P |
| T3 | Video **trả lời được** điều tiêu đề và chữ trên ảnh hứa; sức khỏe/tài chính không khẳng định sai sự thật | Đối chiếu nội dung video | P |

## K — Phép thử trên file thật

| Mã | Quy tắc | Cách kiểm | Giai đoạn |
|---|---|---|---|
| K1 | **Thu nhỏ** còn ~246 px chiều rộng: đọc được chữ, nhận ra chủ thể | Ảnh thu nhỏ thật | H |
| K2 | **Đen trắng**: chữ và chủ thể vẫn tách khỏi nền | Ảnh đen trắng thật | H |
| K3 | **Lưới**: phủ lưới 3×3 và nhãn thời lượng giả lên ảnh để kiểm B4, B7, B8, C5 | Ảnh lưới thật | N, H |

K1–K3 phải làm trên **ảnh thật** bằng công cụ có trong phiên (thu nhỏ, chuyển xám, vẽ lưới). Chỉ ghi "ước lượng" khi thật sự không xem hoặc không xử lý được ảnh, và nói rõ lý do.

## Lỗi thiết kế hay gặp và cách sửa nhanh

| Lỗi | Sửa |
|---|---|
| Chữ trắng không viền trên nền sáng | Viền đen dày hoặc khối nền màu sau chữ |
| Chữ dài như tiêu đề thứ hai | Cắt còn 3–5 từ gây tò mò, phần còn lại để tiêu đề lo |
| Chủ thể bên trái quay mặt ra mép | Lật ngang ảnh hoặc chuyển chủ thể sang bên kia |
| Mặt hoặc chữ ở góc dưới phải | Dời lên hàng trên hoặc sang cột khác |
| Mặt nhỏ, cảm xúc nhạt ở bố cục TRÁI | Cắt sát mặt, chọn khung hình biểu cảm mạnh, hoặc đổi sang bố cục PHẢI |
| 4–5 màu tranh nhau | Giữ 1 chủ lực + 1 chữ + 1 nhấn, đưa phần còn lại về trung tính |
| Hai người to bằng nhau, không rõ ai chính | Phóng to, làm sáng hoặc đưa gần người chính (bên phải) |
| Ba người xếp hàng ngang đều nhau | Nâng đầu người giữa, cho có màu, hai bên lùi xa hoặc giảm màu |

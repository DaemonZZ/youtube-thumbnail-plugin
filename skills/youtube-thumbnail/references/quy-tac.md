# Bộ quy tắc có mã (đọc toàn bộ mỗi lần dùng skill)

> ## TỰ DO SÁNG TẠO (mặc định từ 26/12/2026, mọi kênh)
> **Mọi quy tắc có mã ở dưới (D, S, B, C, F, M, T1, T2, T4, K) chỉ là GỢI Ý để tham khảo. Không quy tắc nào là bắt buộc, không có điểm sàn, không cổng nào được chặn.** Bố cục, màu, font, độ dài và giọng chữ, độ dài tiêu đề, số màu, vùng trống, cỡ chữ, phong cách, cặp ảnh-tiêu đề: người làm tự quyết theo ý tưởng mạnh nhất. Khi một gợi ý cản ý tưởng hay thì bỏ gợi ý, không bỏ ý tưởng; không cần xin phép, không cần biện hộ từng mã.
> Các cổng và phép thử (Cổng 1–3, K1–K3) chỉ dùng để **soi và báo** điểm yếu, ghi vào bảng chấm cho người dùng cân nhắc; ❌ không phải lý do để vẽ lại hay từ chối.
> **Chỉ còn bốn điều giữ cố định** (không phải vì thẩm mỹ):
> 1. **Nói thật (T3):** video phải trả lời được điều tiêu đề và chữ trên ảnh hứa; không bịa số liệu, không khẳng định sai về sức khỏe, tài chính, pháp lý; không buộc tội ai khi chưa có kết luận chính thức.
> 2. **Kích thước xuất** đúng khung nền tảng (ngang 1280×720, dọc 1080×1920) và **font có đủ dấu tiếng Việt** (không lỗi ô vuông).
> 3. **Quyền sử dụng ảnh** (ảnh thật phải có nguồn, giấy phép).
> 4. **Yêu cầu trực tiếp của người dùng** trong lần gọi đó đứng trên mọi thứ khác.
> Nhận diện thương hiệu của kênh (màu, font, logo) cũng chỉ là gợi ý cho thumbnail và tiêu đề, trừ khi người dùng nói phải theo.

Mỗi quy tắc có một **mã** (D1, S1, B1, M3, …). Phiếu thiết kế, các cổng kiểm và bảng chấm đều ghi mã này, để mỗi quyết định truy được về một quy tắc cụ thể. Chi tiết và ví dụ nằm ở các file `bo-cuc.md`, `mau-sac-van-ban.md`, `font-chu.md`, `tieu-de.md`.

Cột **Giai đoạn** cho biết quy tắc được kiểm ở cổng nào: **P** = phiếu thiết kế (Cổng 1), **N** = ảnh nền chưa chữ (Cổng 2), **H** = ảnh hoàn chỉnh (Cổng 3).

## D — Độ kéo bấm (kiểm TRƯỚC mọi quy tắc khác)

Nhóm B, C, F, M chỉ bảo đảm ảnh **gọn và đọc được**. Ảnh đạt hết các nhóm đó vẫn có thể không ai bấm. Nhóm D trả lời câu hỏi: giữa một hàng video khác, vì sao bấm cái này?

| Mã | Quy tắc | Cách kiểm | Giai đoạn |
|---|---|---|---|
| D1 | **Một câu hỏi bỏ ngỏ**: viết được câu "Người xem bấm vì muốn biết …" và câu đó hiện ra từ hình + chữ + tiêu đề, không cần giải thích thêm. Hình và chữ nói **cùng một điều**, hình không được cãi lại chữ | Viết câu đó ra. Che chữ, hỏi hình đang nói gì, rồi so với chữ. Chỉ điền được tên chủ đề ("muốn biết về Thâm Quyến") là ❌ | P, H |
| D2 | **Nhận ra chủ đề trong 1 giây** bằng thứ người xem đã biết: mặt người nổi tiếng, logo, sản phẩm, địa danh, con số tiền. Nhân vật dẫn của kênh **không tính** vì người lạ chưa biết | Che chữ đi, còn đoán được chủ đề không | P, N, H |
| D3 | **Tiêu đề và chữ trên ảnh là một cặp**: không quá nửa số từ có nghĩa trên ảnh nằm trong tiêu đề; ảnh nêu cú sốc hoặc cảm xúc, tiêu đề nêu từ khóa và lời hứa | `so_canh.py --chu --tieu-de` | P, H |
| D4 | **Nổi giữa đối thủ thật**: đặt cạnh các video đầu trang tìm kiếm của từ khóa chính, ở cỡ điện thoại, ảnh của mình vẫn bắt mắt, và có góc chưa ai nói | Xem `so_canh.png`, ghi khác đối thủ ở điểm nào | P, H |
| D7 | **Cùng loại hình với trang đầu**: đếm bao nhiêu đối thủ dùng ảnh chụp, bao nhiêu dùng tranh vẽ. Con số này dùng để **đề xuất phong cách** (S1). Phong cách đã chọn khác đa số thì ghi rõ và nói cho người dùng, không tự đổi. Mục này không tính vào điểm n/12 | Ghi "ảnh chụp x/n" vào phiếu | P |
| D5 | **Không giống video gần nhất của kênh**: khác ít nhất 2 trong 3 thứ (tông nền sáng/tối, cỡ và chỗ đặt chủ thể, loại hình chính) so với 3 video mới nhất | Hàng "video cũ của kênh" trong `so_canh.png` | P, H |
| D6 | **Có chuyện đang xảy ra**: va chạm, nghịch lý, trước/sau, vật đặt sai chỗ, con số gây choáng. Một nhân vật ngạc nhiên đứng cạnh chữ chưa phải là chuyện | Tả hình bằng một câu có **động từ** | P, N, H |

**Chấm D ở Cổng 1:** mỗi mục 0 / 1 / 2 điểm. Phương án dưới **8/12**, hoặc có **D1 hay D2 = 0**, thì làm lại, không đưa cho người dùng. Điểm này để so các phương án với nhau; nó **không dự đoán CTR**.

**Khi quy tắc chọi nhau:** D đứng trên C và M. Nếu bộ màu chủ đề (M1) làm ảnh chìm giữa đối thủ (D4) hay trùng video cũ (D5), đổi sang nền sáng hoặc đảo vai chủ lực và nhấn, ghi lý do. T3 (nói thật) không bao giờ bị hy sinh cho D.

## S — Phong cách ảnh

Chi tiết từng phong cách ở `phong-cach.md`.

| Mã | Quy tắc | Cách kiểm | Giai đoạn |
|---|---|---|---|
| S1 | **Phong cách được chốt trước khi nghĩ ý tưởng**: `anh-that` hoặc `anh-ve`, theo lời người dùng → mặc định của session → mặc định của kênh → hỏi một câu | Phiếu ghi phong cách và nguồn | P |
| S2 | **Một ảnh, một phong cách**: chủ thể và nền cùng loại hình, không dán nhân vật vẽ lên ảnh chụp hay ngược lại, trừ khi người dùng yêu cầu | Nhìn ảnh | P, N, H |
| S3 | Qua đủ phần **"Không được"** và **"Kiểm ở Cổng 2"** của phong cách đó | Đối chiếu `phong-cach.md` | N, H |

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
| C2 | Chữ **ngắn, dễ hiểu ngay**, người xem **không phải suy nghĩ** mới hiểu; phải **liên quan** tới video (không cần tóm ý) và giữ được câu hỏi ở D1: câu đùa mà người lạ không biết video nói gì thì tính là ❌. Đọc **riêng chữ trên ảnh**, chưa xem tiêu đề, phải biết **ai hoặc cái gì, và chuyện gì xảy ra**, và chuyện đó thuộc nội dung chính của video. **Ưu tiên giọng đùa, hài, hoặc chạm vào tranh luận, bê bối, điều gây tranh cãi** có thật trong video. Không chép nguyên tiêu đề; không khẳng định điều video không nói | Đọc 1 lần: hiểu ngay chưa? có liên quan video không? có thật trong video không? | P, H |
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
| M3 | **Tối đa 3 màu chính** (chủ lực, chữ, nhấn), **đếm cả màu trong ảnh nền** (đèn, vật trang trí, quần áo); riêng phong cách `anh-that` chỉ đếm màu chữ, khối và tông chung, không đếm màu tự nhiên trong ảnh chụp. Màu trung tính đen/xám/trắng gần như không tính khi chỉ làm nền phụ | Liệt kê màu nhìn thấy | P, N, H |
| M4 | Màu nhấn chiếm **≈ 10% diện tích** (tối đa ~15%) | Ước lượng % | P, N, H |
| M5 | Không dùng các **phối sai** của chủ đề đó | Đối chiếu danh sách ❌ | P, N, H |
| M6 | **Chủ thể tách khỏi nền** (tương phản sáng tối giữa chủ thể và nền) | Ảnh đen trắng | N, H |

## T — Tiêu đề

| Mã | Quy tắc | Cách kiểm | Giai đoạn |
|---|---|---|---|
| T1 | **Nỗi đau + Tò mò + Cụ thể**, ghi rõ từng phần là chữ nào | Tách 3 phần | P |
| T2 | Nhắm **≤ 60 ký tự**, trần cứng 70; từ khóa chính ở nửa đầu; 45 ký tự đầu tự nó đã có lý do bấm | Đếm ký tự | P |
| T4 | **Rõ nghĩa trước, tò mò sau**: chỉ đọc tiêu đề, người lạ nói đúng được **nội dung chính của cả video** (không phải một chi tiết). Câu trọn vẹn, từ thông dụng, không lược bỏ chủ ngữ, không ghép hai vế bắt người đọc tự nối | Viết "Video này nói về …" chỉ từ tiêu đề, so với tóm tắt video; lệch là ❌ | P |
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
| Ảnh sạch, đúng bố cục nhưng không có lý do bấm (D1, D6) | Đổi ý tưởng, đừng chỉnh màu: tìm con số, nghịch lý hoặc va chạm mạnh nhất trong kịch bản |
| Nhân vật kênh chiếm ảnh, không thấy chủ đề (D2) | Vật hoặc người thật của chủ đề làm chủ thể; nhân vật kênh nhỏ lại hoặc tương tác với vật đó |
| Chữ trắng không viền trên nền sáng | Viền đen dày hoặc khối nền màu sau chữ |
| Chữ dài như tiêu đề thứ hai | Cắt còn 3–5 từ gây tò mò, phần còn lại để tiêu đề lo |
| Chủ thể bên trái quay mặt ra mép | Lật ngang ảnh hoặc chuyển chủ thể sang bên kia |
| Mặt hoặc chữ ở góc dưới phải | Dời lên hàng trên hoặc sang cột khác |
| Mặt nhỏ, cảm xúc nhạt ở bố cục TRÁI | Cắt sát mặt, chọn khung hình biểu cảm mạnh, hoặc đổi sang bố cục PHẢI |
| 4–5 màu tranh nhau | Giữ 1 chủ lực + 1 chữ + 1 nhấn, đưa phần còn lại về trung tính |
| Hai người to bằng nhau, không rõ ai chính | Phóng to, làm sáng hoặc đưa gần người chính (bên phải) |
| Ba người xếp hàng ngang đều nhau | Nâng đầu người giữa, cho có màu, hai bên lùi xa hoặc giảm màu |

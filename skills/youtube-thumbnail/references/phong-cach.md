# Phong cách ảnh

Phong cách = loại hình của **chủ thể chính và nền**. Chữ, khối nền chữ, viền, mũi tên, đường chia khung không tính. Một thumbnail chỉ dùng **một** phong cách (S2).

| Mã | Tên | Hình lấy từ đâu |
|---|---|---|
| `anh-that` | Ảnh thật | Ảnh chụp, ảnh vệ tinh, khung hình video có nguồn; ghép và thêm chữ |
| `anh-ve` | Ảnh vẽ | AI tạo ảnh hoặc họa sĩ vẽ: minh họa, hoạt hình, 3D, cắt dán |

Thêm phong cách mới: thêm một dòng vào bảng này và một mục bên dưới đủ 4 phần (Hợp khi, Cách làm, Không được, Kiểm ở Cổng 2). Rồi thêm mã vào gợi ý tham số ở `commands/thumbnail.md`, Bước 1b và Bước 3 của `SKILL.md`; dùng với vox-total thì thêm vào `THUMB_STYLE` trong `bin/studio.py`.

## 1. Chọn phong cách (Bước 1b, trước khi nghĩ ý tưởng)

Lấy theo thứ tự, có ở dòng nào thì dùng dòng đó và **không hỏi**:
1. Người dùng nói trong lần gọi này: tham số `anh-that` / `anh-ve`, hoặc lời nói ("dùng ảnh thật", "vẽ đi").
2. Mặc định của **session**: chạy `scripts/phong_cach.py` (trong thư mục skill); in ra mã thì dùng mã đó, in `chưa đặt` thì xuống dòng dưới. Đặt bằng `/youtube-thumbnail:phong-cach`.
3. Mặc định của kênh mà quy trình gọi skill đưa sang (vox-total: `thumb_style`), hoặc tài liệu kênh ghi rõ.
4. Người dùng nói "tự chọn rồi vẽ luôn": lấy theo đa số đối thủ, không hỏi. Ngang nhau thì `anh-that` nếu đã tìm được ảnh đủ giấy phép, không thì `anh-ve`. Báo đã chọn gì, vì sao.
5. Chưa có: **hỏi một câu** bằng AskUserQuestion, hai lựa chọn Ảnh thật / Ảnh vẽ. Hỏi **sau khi** đã xem đối thủ. Đặt phong cách nên dùng lên đầu, ghi "(Đề xuất)", kèm con số "ảnh thật x/n đối thủ đầu trang" (D7). Nhắc một câu cách đặt mặc định để lần sau không hỏi: cho session này `/youtube-thumbnail:phong-cach <mã>`; cho cả kênh, vox-total dùng `studio.py set thumb_style=<mã>`; dùng riêng skill này thì ghi một dòng `Phong cách thumbnail mặc định: <mã>` vào CLAUDE.md của dự án.

Cả ba phương án dùng phong cách đã chọn. Người dùng xin "mỗi kiểu một cái" thì ghi phong cách riêng cho từng phương án. Muốn đổi sau khi đã chọn phương án: giữ ý tưởng và bố cục, làm lại hình, chạy lại từ Cổng 2.

Phong cách đã chọn mà ngược với đa số đối thủ: vẫn làm theo, nói một câu cho người dùng biết (D7). Đừng tự đổi.

## 2. `anh-that` — Ảnh thật

**Hợp khi:** chủ đề có người, địa danh, sản phẩm, sự kiện có thật; đối thủ đầu trang phần lớn dùng ảnh chụp.

**Cách làm:**
- **Tìm ảnh trước khi viết phiếu.** Phương án chỉ được đưa ra khi đã có ảnh trong tay: ghi vào phiếu tên ảnh, tác giả, giấy phép, link. Không tìm được ảnh thì đổi ý, không hứa suông.
- Nguồn: ảnh người dùng đưa, khung hình video của kênh, Wikimedia Commons, ảnh cơ quan nhà nước, ảnh vệ tinh mở (NASA, Copernicus). Ảnh lấy từ tìm kiếm mà không rõ giấy phép thì không dùng.
- Cho người dùng xem bản ghép thử bằng ảnh thật ở cỡ điện thoại ngay ở Bước 2b nếu phiên ghép được; tả bằng chữ rất khó hình dung. Bản ghép thử là một phần của phương án, không tính là "vẽ trước khi chọn".
- Ghép theo `ve-bang-ai.md` mục 4: ưu tiên khung chia chéo hoặc ô tròn, không tách nền.
- M3 đếm màu của chữ, khối và tông chung; màu tự nhiên trong ảnh không tính, nhưng ảnh quá sặc sỡ thì giảm bão hòa hoặc làm tối.
- Cổng 2 không đạt: đổi ảnh khác hoặc cắt lại, không phải "vẽ lại".

**Không được:** dùng AI tạo "ảnh chụp" giả; đổi mặt, biểu cảm, hành động của người thật; ghép người thật vào nơi họ không có mặt như thể đó là ảnh sự kiện. Chỉ cắt, chỉnh sáng, làm mờ nền, thêm chữ.

**Kiểm ở Cổng 2:** đúng người/địa điểm ghi trên nhãn · đủ nét ở 1280×720 · không còn logo, hình mờ của nơi khác · đã ghi nguồn và giấy phép. Thiếu một thứ là ❌.

## 3. `anh-ve` — Ảnh vẽ

**Hợp khi:** ý tưởng trừu tượng, cảnh không thể chụp, kênh có nhân vật vẽ, hoặc đối thủ đầu trang phần lớn dùng hình vẽ.

**Cách làm:**
- Ghi vào phiếu **một** kiểu vẽ cụ thể (ví dụ minh họa phẳng nét mực, 3D hoạt hình, giấy cắt dán). Kênh đã có kiểu vẽ riêng thì dùng kiểu đó.
- Vẽ theo khung prompt `ve-bang-ai.md` mục 2; ô `<style>` là kiểu vẽ trên, thêm "illustration, not a photograph".
- Nhân vật kênh: đưa ảnh mẫu chuẩn làm tham chiếu, biểu cảm khớp câu chuyện.
- D2 dễ hỏng nhất ở phong cách này: phải có vật, địa danh hay bản đồ mà người lạ nhận ra ngay, không chỉ có nhân vật kênh.

**Không được:** vẽ giống thật tới mức người xem tưởng là ảnh chụp; vẽ người thật đang làm điều họ không làm; tách nhân vật vẽ rồi dán lên ảnh chụp (S2).

**Kiểm ở Cổng 2:** đúng kiểu vẽ đã ghi · không lẫn mảng ảnh chụp · tay, mắt, vật không méo · không có chữ hay logo giả.

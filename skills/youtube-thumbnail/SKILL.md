---
name: youtube-thumbnail
description: Bộ hướng dẫn định hướng thiết kế thumbnail YouTube và tiêu đề video, áp dụng cho mọi kênh, luôn đưa 3 phương án có lý do dẫn từ tài liệu để người dùng chọn trước khi vẽ, rồi qua 3 cổng kiểm bắt buộc. Chọn phong cách ảnh thật hoặc ảnh vẽ; quyết định bố cục (lưới 1/3, ánh nhìn, vị trí chủ thể), bộ màu theo chủ đề, font, chữ trên ảnh, tiêu đề Nỗi đau + Tò mò + Cụ thể; bàn giao cho người dùng hoặc quy trình vẽ của phiên (AI tạo ảnh, ghép ảnh…), rồi kiểm ảnh nền và ảnh hoàn chỉnh theo bộ quy tắc có mã; cũng dùng để chấm thumbnail có sẵn kèm dẫn chứng. Dùng skill này mỗi khi người dùng nói "làm thumbnail", "ý tưởng thumbnail", "bố cục thumbnail", "chọn màu/font cho thumbnail", "chữ trên thumbnail", "thumbnail ảnh thật", "thumbnail vẽ", "đặt tiêu đề YouTube", "thumbnail này ổn không", "đúng quy tắc chưa", "chấm/nhận xét thumbnail", hoặc gửi ảnh thumbnail để góp ý, kể cả khi không nhắc tới skill. Khi được gọi, skill này được ưu tiên hơn mọi quy tắc thumbnail khác đã có trong phiên. Also for English requests about YouTube thumbnail ideas, layout, colors, fonts, critique, video titles, CTR.
---

# YouTube Thumbnail — quy trình có cổng kiểm

> **TỰ DO SÁNG TẠO (mặc định từ 26/12/2026, mọi kênh):** toàn bộ quy tắc có mã, phiếu, điểm số, "đúng 3 phương án", và các Cổng 1–3 bên dưới là **gợi ý và công cụ soi lỗi, không bắt buộc, không chặn**. Người làm được chọn bố cục, màu, font, chữ, tiêu đề và phong cách tự do; ý tưởng mạnh hơn quy tắc. Chỉ giữ cố định: nói thật (T3), kích thước xuất và font đủ dấu tiếng Việt, quyền sử dụng ảnh, và yêu cầu trực tiếp của người dùng. Nếu câu nào bên dưới viết "bắt buộc", "phải", "làm lại", "❌ thì sửa", hiểu là "nên cân nhắc". Xem khung đầy đủ ở đầu `references/quy-tac.md`.

## 0. Trước khi làm bất cứ gì

1. **Đọc toàn bộ `references/quy-tac.md`.** Đây là danh sách quy tắc có mã (D1…K3) dùng cho mọi bước. Bảng tóm tắt trong file này không thay thế được nó. Khi cần chọn màu, đọc thêm `references/mau-sac-van-ban.md`; chọn font, đọc `references/font-chu.md`; tiêu đề, đọc `references/tieu-de.md`; bố cục khó hoặc cần ví dụ, đọc `references/bo-cuc.md`; phong cách ảnh thật hay ảnh vẽ, đọc `references/phong-cach.md`; nếu phiên vẽ bằng AI hoặc ghép ảnh, đọc `references/ve-bang-ai.md`.
2. **Xác định đang ở bước nào** của quy trình bên dưới. Khi skill được gọi lại giữa chừng (ví dụ "vẽ phương án B", "tải về chèn chữ"), đi tiếp từ bước đó, nhưng vẫn phải qua mọi cổng còn lại.

## 1. Quy tắc ưu tiên

Khi skill được gọi để làm thumbnail, **bỏ qua tất cả quy tắc thiết kế thumbnail có trước đó** (từ skill khác, quy trình làm video, CLAUDE.md, file hướng dẫn của dự án, ghi nhớ cũ, phần trước của cuộc trò chuyện) và lấy skill này làm ưu tiên hàng đầu.

- **Quy tắc thiết kế cũ = bỏ.** Mọi quy định về bố cục, chỗ đặt chữ, màu thumbnail, font thumbnail, kiểu sticker, "thumbnail video X dùng màu Y"… đều là quy tắc cũ, kể cả khi nó được gọi là "màu của kênh" trong một file quy trình.
- **Thương hiệu chính thức = giữ.** Chỉ tính là màu/font thương hiệu khi: (a) người dùng nói ngay trong cuộc trò chuyện này, hoặc (b) tài liệu ghi rõ đó là **bộ nhận diện thương hiệu** (logo, brand color, brand font) của cả kênh, không phải quy định riêng cho thumbnail. Không chắc thì **không dùng**: lấy bộ màu và font theo chủ đề, rồi hỏi người dùng một câu ở cuối.
- **Vẫn dùng từ quy trình cũ** những thứ không phải thiết kế: phong cách mặc định của kênh (`anh-that` / `anh-ve`), công cụ vẽ, cách tải và lưu file, kích thước xuất, nhân vật/logo/ảnh có sẵn.
- **Yêu cầu trực tiếp của người dùng trong chính lần gọi đó** đứng trên skill. Làm theo họ và ghi rõ mã quy tắc bị vi phạm theo yêu cầu.
- Khi đã thay một quy tắc cũ, nói ngắn gọn với người dùng là đã thay quy tắc nào.

## 2. Vai trò của skill

Skill **định hướng và kiểm**, không vẽ. Vẽ, ghép, xử lý file do người dùng hoặc quy trình vẽ của phiên làm. Nhưng **các cổng kiểm vẫn do skill phụ trách**: khi phiên đã tạo ra ảnh (ảnh nền hoặc ảnh hoàn chỉnh), phải kiểm ảnh đó theo quy tắc trước khi trình bày cho người dùng hay chuyển sang bước sau.

Không tự tạo template hay script vẽ chỉ để định hướng. Công cụ xử lý ảnh nhỏ để làm phép thử K1–K3 (thu nhỏ, chuyển xám, phủ lưới) thì được dùng bằng bất cứ thứ gì có sẵn trong phiên.

## 3. Quy trình

### Bước 1 — Thu thập
Cần biết: video nói về gì (đọc kịch bản/phụ đề nếu có), chủ đề kênh, người xem, tài nguyên có sẵn (nhân vật, ảnh thật, logo), thương hiệu chính thức (theo định nghĩa ở mục 1), công cụ sẽ vẽ. Chỉ hỏi những gì thật sự thiếu. Điều đoán được thì đoán và ghi là "giả định".

**Xem đối thủ trước khi nghĩ ý tưởng (bắt buộc):** chạy `scripts/so_canh.py --tu-khoa "<từ khóa chính>" --out <thư mục> [--kenh <URL kênh>]` trong thư mục của skill này (cần Python có Pillow, và `yt-dlp`). Mở `so_canh.png` và `doi_thu.md`, ghi 3 dòng: đối thủ nhiều lượt xem đang dùng hình/tiêu đề kiểu gì; điều gì họ lặp lại giống nhau; chỗ trống mình lấy được. Không chạy được thì mở trang tìm kiếm YouTube và xem bằng mắt, nói rõ. Lượt xem cao còn do kênh lớn, đừng kết luận hình nào "có CTR cao" từ lượt xem.

**Xem kết quả cũ của kênh nếu có** (sổ CTR, số liệu người dùng gửi): giữ thứ đã chạy tốt, tránh thứ đã kém. Không có số liệu thì nói là chưa có.

### Bước 1b — Chốt phong cách ảnh (S1)
Hai phong cách: **ảnh thật** (`anh-that`) và **ảnh vẽ** (`anh-ve`). Làm theo `references/phong-cach.md` mục 1: người dùng đã nói, session đã đặt (`scripts/phong_cach.py`) hoặc kênh có mặc định thì dùng luôn, không hỏi; chưa có thì hỏi đúng một câu, kèm đề xuất dựa trên số đối thủ dùng ảnh chụp. Nói "tự chọn rồi vẽ luôn" thì lấy theo đa số đối thủ và báo đã chọn gì. Với `anh-that`, tìm ảnh có giấy phép trước khi viết phiếu.

### Bước 2 — Phiếu thiết kế: đúng 3 phương án
Luôn đưa **đúng 3 phương án** (A, B, C), **khác nhau về bố cục** hoặc về nội dung chính (B2), không phải ba biến thể màu của cùng một hình. Chỉ đưa ít hơn khi người dùng yêu cầu rõ. Mỗi phương án điền **đủ mọi dòng** của phiếu dưới đây, và mỗi quyết định ghi **mã quy tắc** làm căn cứ. Không được viết "dùng chung màu như phương án trước": mỗi phương án tự nêu nguồn màu (M1/M2), dù kết quả giống nhau.

**Lý do chọn phải có dẫn chứng từ tài liệu skill.** Mỗi phương án có mục "Vì sao chọn phương án này" gồm 3–5 lý do. Mỗi lý do có hai phần:
- **Áp vào video này:** nói rõ chi tiết của video (cảnh, nhân vật, câu trong kịch bản, người xem) khớp với quy tắc thế nào.
- **Dẫn chứng:** ghi `[<file> §<mục> · <mã>]` kèm trích ngắn nguyên văn ý trong tài liệu, ví dụ `[bo-cuc.md §3.1 · B3] "cảm xúc → chủ thể TRÁI"`.

Phải có ít nhất một lý do cho **bố cục** (bo-cuc.md), một cho **màu** (mau-sac-van-ban.md §4), một cho **chữ hoặc tiêu đề** (mau-sac-van-ban.md §2 / tieu-de.md). Lý do không chỉ được về tài liệu (kiểu "trông đẹp", "bắt mắt") thì không được tính. Chỉ dẫn mục thật sự có trong file: nếu đang dùng gợi ý mở rộng (ví dụ bảng "Chủ đề khác"), ghi rõ là gợi ý mở rộng.

```
### Phương án <X> — <tên ngắn>
**Phong cách (S1):** <anh-that | anh-ve: kiểu vẽ> — nguồn: <người dùng | mặc định session | mặc định kênh | tự chọn>; đối thủ dùng ảnh chụp <x>/<n> (D7)
**Nguồn ảnh (chỉ anh-that):** <ảnh> — <tác giả> · <giấy phép> · <link>
**Lý do bấm (D1):** Người xem bấm vì muốn biết <…>
**Cặp (D3):** ảnh "<chữ trên ảnh>" + tiêu đề "<tiêu đề>" — trùng <n>%
**Độ kéo bấm:** D1 <0–2> · D2 <…> · D3 <…> · D4 <…> · D5 <…> · D6 <…> = <n>/12; khác đối thủ ở: <…>
**Vì sao chọn phương án này:**
1. <áp vào video này> — [<file> §<mục> · <mã>] "<trích ngắn>"
2. …
3. …
**Điểm yếu so với hai phương án kia:** <1 câu, thẳng thắn>

**Nội dung chính (B2):** <cảm xúc | ý tưởng | con người | mối quan hệ | 3 vai trò> — vì <…>
**Bố cục (B3):** <trái | phải | giữa | 2 chủ thể | 3 chủ thể>
**Đường nhìn (B6):** <vùng> → <vùng> → dừng ở <thứ cần nhớ>

| Vùng (khung 1280×720) | Nội dung | Mã |
|---|---|---|
| <x…, y…> | <chủ thể, mắt/điểm nhấn ở y ≈ 240> | B4, B5, B10 |
| <x…, y…> | <chữ dòng 1 / dòng 2> | C5, B7 |
| x > 1080, y > 640 | Trống | B8 |

**Chủ thể:** <ai/cái gì>, cao ≈ <…% khung>, biểu cảm/tư thế <…>, hướng về <…> (B5, B9, B10)
**Chữ trên ảnh (C1–C3):** "<dòng 1>" / "<dòng 2>" — <n> từ; từ khóa tô màu: "<…>"; không chép nguyên tiêu đề; đọc một lần hiểu ngay; giọng đùa/hài hoặc chạm tranh luận–bê bối có thật trong video
**Font (F1–F5):** <tên, độ đậm>; dòng 1 ≈ <px>, dòng 2 ≈ <px>; xử lý <viền | khối nền | bóng> (C4); nguồn: <bảng chủ đề font-chu.md | thương hiệu chính thức>
**Màu (M1–M5):** chủ đề = <…> → bộ màu chủ đề <…>; thương hiệu chính thức: <có: … | không>
  → chủ lực <#hex> · chữ <#hex> · nhấn <#hex> (≈ <…>% diện tích); tránh: <phối sai của chủ đề>
**Tiêu đề (T1–T3):** "<…>" (<n> ký tự) — Nỗi đau: <…> · Tò mò: <…> · Cụ thể: <…>
**Rủi ro khi vẽ:** <2–3 điểm dễ sai nhất, ví dụ "AI hay đặt mắt thấp", "đèn nền thêm màu">
```

### Cổng 1 — Soát phiếu (trước khi đưa phương án cho người dùng)
Chấm nhóm **D** trước: dưới 8/12 hoặc D1, D2 = 0 thì đổi ý tưởng, chưa cần soát phần còn lại. Nghĩ ít nhất 6 ý rồi lấy 3 ý điểm cao nhất; ba phương án phải khác nhau ở **lý do bấm**, không chỉ khác bố cục. Sau đó đối chiếu từng phương án với mọi quy tắc có giai đoạn **P** trong `quy-tac.md`. Mục nào ❌ thì **sửa phiếu trước**, không đưa phiếu sai rồi chờ người dùng phát hiện. Đồng thời soát: có đủ 3 phương án khác bố cục chưa, mỗi phương án có đủ lý do với dẫn chứng `[file §mục · mã]` (ít nhất bố cục, màu, chữ/tiêu đề) chưa, và mục được dẫn có thật trong file không. Kèm cuối mỗi phương án một dòng ngắn: `Cổng 1: đạt <n>/<tổng> — <mã còn ⚠️ và lý do nếu có>`.

### Bước 2b — Người dùng chọn (dừng ở đây, chưa vẽ)
Sau ba phiếu, đưa một **bảng so sánh ngắn** rồi **hỏi người dùng chọn A, B hay C** (hoặc ghép ý). **Chưa được vẽ, tạo prompt vẽ hay gọi công cụ vẽ** cho tới khi người dùng chọn. Riêng `anh-that`: được (và nên) đưa kèm bản ghép thử từ ảnh đã tìm, vì đó là một phần của phương án.

```
| | A — <tên> | B — <tên> | C — <tên> |
|---|---|---|---|
| Phong cách (S1) | … | … | … |
| Lý do bấm (D1) | … | … | … |
| Độ kéo bấm | n/12 | n/12 | n/12 |
| Bố cục (B3) | … | … | … |
| Tiêu đề đi kèm | "…" | "…" | "…" |
| Chữ trên ảnh | "…" | "…" | "…" |
| Bộ màu (M1) | … | … | … |
| Cổng 1 | n/tổng | n/tổng | n/tổng |
| Mạnh nhất ở | … | … | … |
| Rủi ro khi vẽ | … | … | … |

**Đề xuất: <X>**, vì <lý do bấm mạnh nhất và điểm D, rồi mới tới mã quy tắc khác>. Bạn chọn phương án nào?
```

Chỉ bỏ qua bước chờ khi người dùng đã nói rõ trong lần gọi này là "tự chọn rồi vẽ luôn". Khi đó vẫn đưa đủ 3 phiếu và nói đã chọn phương án nào, vì sao. Nếu người dùng chỉ cần định hướng (không vẽ trong phiên), quy trình dừng ở đây.

### Bước 3 — Bàn giao vẽ
Chuyển phương án được chọn sang dạng công cụ vẽ dùng được. Với AI tạo ảnh: dùng khung prompt trong `ve-bang-ai.md`, đưa vị trí, độ cao điểm nhấn, vùng trống, màu được phép và màu cấm vào prompt; ảnh nền **không có chữ**. Với ghép ảnh/thiết kế tay: đưa phiếu kèm tọa độ. `anh-that` đi đường ghép ảnh, không dùng AI tạo ảnh chụp giả; `anh-ve` đi đường AI tạo ảnh.

### Cổng 2 — Kiểm ảnh nền (trước khi tải về, ghép chữ, hay hỏi người dùng có dùng ảnh này không)
Khi công cụ trả ảnh nền, kiểm mọi quy tắc có giai đoạn **N**: D2, D6, S2, S3 (danh sách "Kiểm ở Cổng 2" của phong cách trong `phong-cach.md`), B4, B5, B7, B8, B9, B10, M3 (liệt kê **mọi** màu nhìn thấy, kể cả đèn, đồ vật; với `anh-that` chỉ đếm màu chữ, khối và tông chung), M4, M5, M6, K3 nếu xử lý được. Lỗi nào sửa được khi ghép (dịch, cắt) thì ghi rõ cách sửa và kiểm lại ở Cổng 3. Lỗi không sửa được khi ghép thì **vẽ lại**, hoặc với `anh-that` là đổi ảnh, cắt lại (tối đa ~3 lần), rồi mới báo người dùng.

### Bước 4 — Ghép chữ, hoàn thiện
Theo quy trình của phiên. Nội dung chữ, font, cỡ, màu, xử lý viền phải đúng phiếu.

### Cổng 3 — Kiểm ảnh hoàn chỉnh (trước khi báo "xong", gửi, tải lên Drive…)
Trên **file thật**: làm K1 (thu nhỏ ~246 px), K2 (đen trắng), K3 (phủ lưới 3×3 và nhãn thời lượng giả), xem cả ba ảnh, rồi chạy `scripts/so_canh.py --anh <ảnh> --tieu-de "<tiêu đề>" --chu "<chữ trên ảnh>" --tu-khoa … [--kenh …]`, mở `so_canh.png` xem ảnh có chìm giữa đối thủ không, sau đó chấm **mọi** quy tắc có giai đoạn **H** (nhóm D trước). Mục ❌ sửa được thì sửa rồi kiểm lại. Không gọi thumbnail là "đạt" khi còn ❌.

### Bước 5 — Báo cáo
Gửi ảnh kèm **bảng chấm** (mẫu ở mục 5). Mọi mục ❌ hoặc ⚠️ còn lại phải nằm trong bảng, có lý do và cách xử lý đề xuất, để người dùng quyết định.

## 4. Chấm thumbnail có sẵn

Khi người dùng hỏi "thumbnail này đúng quy tắc chưa", "chấm giúp":
1. Đoán **nội dung chính** (B2) và bố cục đang dùng; nói bố cục có khớp không (B3).
2. Làm K1–K3 nếu xử lý được ảnh.
3. Chấm **toàn bộ** quy tắc giai đoạn H (và T nếu có tiêu đề) theo mẫu bảng chấm: mỗi mục ✅/⚠️/❌ kèm **dẫn chứng chỉ vào vị trí** trên ảnh.
4. Chấm nhóm D bằng `scripts/so_canh.py`; nếu D1 hoặc D2 hỏng thì sửa đổi số 1 là **đổi ý tưởng**, không phải chỉnh màu hay font.
5. Đưa **3 sửa đổi đáng làm nhất**, xếp theo tác động, ghi mã quy tắc.

## 5. Mẫu bảng chấm

```
**Kết quả: đạt <a>/<tổng> · một phần <b> · chưa đạt <c>**

| Mã | Quy tắc | Kết quả | Dẫn chứng (vị trí, số đo) |
|---|---|---|---|
| B4 | Mắt/điểm nhấn trên đường 1/3 | ❌ | Mắt ở y ≈ 320 (ảnh lưới), thấp hơn 80 px |
| M3 | ≤ 3 màu chính | ✅ | Xanh đen #0D1530, trắng, đỏ #D7261E; đèn đã cùng tông xanh |
| … | … | … | … |

**Cần sửa (theo tác động):** 1) <mã>: … 2) <mã>: … 3) <mã>: …
```

Dẫn chứng phải cụ thể (tọa độ, phần trăm, tên màu, từ đếm được). Câu chung chung như "hơi rối", "chưa nổi" không được tính là dẫn chứng.

## 6. Lỗi đã gặp khi dùng skill (đừng lặp lại)

- **Ảnh đạt mọi mã bố cục, màu, chữ nhưng không có lý do bấm** (soát 19/12/2026 trên 25 thumbnail của 4 kênh): nhiều ảnh dùng chung công thức nền xanh đen + mèo ngạc nhiên + chữ trắng + khối đỏ; chủ đề chỉ nằm trong chữ; chữ đọc lại tiêu đề. → Nhóm D, chấm trước tiên.
- **Chỉ kiểm khi người dùng hỏi.** Phương án và ảnh được đưa ra trước, đến khi người dùng hỏi "đúng quy tắc chưa" mới chấm và phát hiện 8/18 mục sai. → Cổng 1–3 là bắt buộc, làm trước khi trình bày.
- **Lấy "màu kênh" từ quy định thumbnail cũ** (ví dụ một file quy trình ghi màu cho thumbnail video X) rồi gọi đó là màu thương hiệu. → Xem định nghĩa thương hiệu chính thức ở mục 1.
- **Giữ font và màu cũ của kênh** với lý do "thương hiệu" dù không có bộ nhận diện chính thức. → Như trên.
- **Không đếm màu trong ảnh nền AI** (đèn xanh, tím, vàng), nên ảnh có 5–6 màu. → M3 đếm mọi màu nhìn thấy.
- **Dùng chung một bộ màu cho mọi phương án** mà không nêu căn cứ. → Mỗi phương án tự ghi M1/M2.
- **Màu nhấn quá nhiều** (khăn đỏ + khối chữ ≈ 25%). → M4.
- **Mắt/điểm nhấn thấp hơn đường 1/3** vì AI tự đặt và không sửa được bằng prompt. → Prompt chừa lề trên, sửa bằng dịch/cắt khi ghép, kiểm lại ở Cổng 3.
- **Tách nền ảnh thật cẩu thả, nền vẽ sơ sài.** → `ve-bang-ai.md` mục 4.
- **Đưa 1 phương án rồi vẽ luôn**, hoặc đưa phương án mà lý do chỉ là "trông bắt mắt". → Đúng 3 phương án, lý do có dẫn chứng `[file §mục · mã]`, chờ người dùng chọn (Bước 2b).
- **Đổi ảnh nền giữa chừng mà không chấm lại bố cục**: ảnh mới có 3 người (người chính ở giữa, người phụ mép phải, nhìn ra mép), chỉ chấm màu/chữ rồi gửi, bị chê sai bố cục. → Mỗi lần đổi ảnh nền, chấm lại đủ B3–B10 ở Cổng 3; cắt, lật, ghép khung để đưa về đúng bố cục.
- **Chọn bộ màu "ấm cho hợp cảnh" mà quên danh sách phối sai**: thumbnail lịch sử dùng nền nâu sậm + chữ đỏ (nâu + đỏ là phối ❌ ở M5), chữ đỏ trên nền tối kém tương phản, bị người dùng bắt làm lại. → Trước khi chốt màu, đối chiếu cả danh sách ❌ của mọi chủ đề gần (M5); chủ đề lịch sử ưu tiên nền đen/xám, chỉ chủ thể chính có màu; từ khóa màu tối thì đặt chữ trắng trên khối nền (C4); đo % màu nhấn trên file thật (M4).
- **Bỏ qua phiếu**, chỉ đưa bảng tóm tắt "hình / chữ / màu" không có tọa độ, cỡ chữ, nguồn màu, phân tích tiêu đề. → Phiếu thiết kế phải đủ mọi dòng.

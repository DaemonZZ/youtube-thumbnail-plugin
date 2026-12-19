---
description: Đặt phong cách ảnh mặc định (ảnh thật hoặc ảnh vẽ) cho riêng session này; session khác không đổi.
argument-hint: "[anh-that | anh-ve | xoa]"
---

Đặt phong cách thumbnail mặc định cho session đang chạy. Trả lời bằng tiếng Việt, ngắn.

Tham số: $ARGUMENTS

Script: `python3 "${CLAUDE_PLUGIN_ROOT}/skills/youtube-thumbnail/scripts/phong_cach.py" [mã]`

1. Có tham số: đổi lời người dùng ra mã ("ảnh thật" → `anh-that`, "vẽ" → `anh-ve`, "bỏ", "xóa" → `xoa`) rồi chạy script với mã đó.
2. Không có tham số: chạy script không mã để xem phong cách đang đặt, rồi hỏi một câu bằng AskUserQuestion: Ảnh thật / Ảnh vẽ / Bỏ mặc định của session (chỉ hiện khi đang có). Ghi lựa chọn bằng script.
3. Báo một câu: session này dùng phong cách gì. Từ giờ mọi lần làm thumbnail trong session dùng phong cách đó mà không hỏi; một video muốn khác thì nói lúc gọi lệnh.

Không làm thumbnail ở lệnh này.

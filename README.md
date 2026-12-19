# youtube-thumbnail (plugin Claude Code)

Định hướng thumbnail YouTube cho mọi kênh. Không vẽ: đưa 3 phương án có lý do dẫn từ tài liệu, chờ chọn, bàn giao cho công cụ vẽ của phiên, rồi kiểm ảnh qua 3 cổng.

## Gồm
- Skill `youtube-thumbnail` (tự kích hoạt khi nói "làm thumbnail", "chấm thumbnail", "đặt tiêu đề"…)
- Lệnh `/youtube-thumbnail:thumbnail [video/chủ đề] [anh-that | anh-ve]`
- Lệnh `/youtube-thumbnail:phong-cach [anh-that | anh-ve | xoa]`: đặt phong cách mặc định cho riêng session
- Lệnh `/youtube-thumbnail:cham-thumbnail [ảnh] [tiêu đề]`

## Phong cách ảnh
- `anh-that`: ảnh chụp, ảnh vệ tinh có nguồn và giấy phép, ghép khung, thêm chữ.
- `anh-ve`: AI tạo ảnh hoặc họa sĩ vẽ.

Không ghi thì lấy mặc định của session, rồi của kênh; chưa có thì hỏi một câu kèm đề xuất theo đối thủ. Thêm phong cách mới trong `references/phong-cach.md`.

## Cài
```
claude plugin marketplace add /đường/dẫn/youtube-thumbnail-plugin
claude plugin install youtube-thumbnail@thumbskill
```
Từ GitHub: `claude plugin marketplace add DaemonZZ/youtube-thumbnail-plugin` rồi `claude plugin install youtube-thumbnail@thumbskill`.

## Cập nhật
Sửa file trong `skills/youtube-thumbnail/`, tăng `version` trong `.claude-plugin/plugin.json`, rồi `claude plugin marketplace update thumbskill`.

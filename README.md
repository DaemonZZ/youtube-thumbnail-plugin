# youtube-thumbnail (plugin Claude Code)

Định hướng thumbnail YouTube cho mọi kênh. Không vẽ: đưa 3 phương án có lý do dẫn từ tài liệu, chờ chọn, bàn giao cho công cụ vẽ của phiên, rồi kiểm ảnh qua 3 cổng.

## Gồm
- Skill `youtube-thumbnail` (tự kích hoạt khi nói "làm thumbnail", "chấm thumbnail", "đặt tiêu đề"…)
- Lệnh `/youtube-thumbnail:thumbnail [video/chủ đề]`
- Lệnh `/youtube-thumbnail:cham-thumbnail [ảnh] [tiêu đề]`

## Cài
```
claude plugin marketplace add /đường/dẫn/youtube-thumbnail-plugin
claude plugin install youtube-thumbnail@thumbskill
```
Từ GitHub: `claude plugin marketplace add DaemonZZ/youtube-thumbnail-plugin` rồi `claude plugin install youtube-thumbnail@thumbskill`.

## Cập nhật
Sửa file trong `skills/youtube-thumbnail/`, tăng `version` trong `.claude-plugin/plugin.json`, rồi `claude plugin marketplace update thumbskill`.

# youtube-thumbnail (plugin Claude Code)

Thumbnail và SEO cho video YouTube, mọi kênh. Mục tiêu là có người bấm: học từ ảnh đã có CTR cao, đưa 3 cặp ảnh + tiêu đề để chọn, soi ảnh thật cạnh đối thủ, ghi lại CTR để lần sau làm tốt hơn.

## Lệnh
| Lệnh | Việc |
|---|---|
| `/youtube-thumbnail:thumbnail [video] [anh-that \| anh-ve]` | 3 cặp ảnh + tiêu đề, chọn rồi vẽ |
| `/youtube-thumbnail:cham-thumbnail [ảnh] [tiêu đề]` | Soi ảnh có sẵn |
| `/youtube-thumbnail:seo [video]` | Từ khóa, tiêu đề, mô tả, chương, hashtag, tags |
| `/youtube-thumbnail:ctr [kênh] [số liệu]` | Sổ CTR và chẩn đoán CTR thấp |
| `/youtube-thumbnail:phong-cach [anh-that \| anh-ve \| xoa]` | Phong cách ảnh mặc định của session |

Hai skill tự chạy khi nói bình thường: `youtube-thumbnail` ("làm thumbnail", "ảnh này ổn không") và `youtube-seo` ("đặt tiêu đề", "làm SEO", "CTR thấp").

## Sổ CTR
Nằm ở `~/.youtube-thumbnail/ctr/`, ngoài plugin, không đưa lên GitHub. Nhập nhanh bằng file xuất từ YouTube Studio: Analytics → Advanced mode → Export.

## Cài
```
claude plugin marketplace add DaemonZZ/youtube-thumbnail-plugin
claude plugin install youtube-thumbnail@thumbskill
```
Cần `yt-dlp` và Python có Pillow để so với đối thủ.

## Cập nhật
Sửa trong `skills/`, tăng `version` trong `.claude-plugin/plugin.json`, rồi `claude plugin marketplace update thumbskill` và `claude plugin update youtube-thumbnail@thumbskill`.

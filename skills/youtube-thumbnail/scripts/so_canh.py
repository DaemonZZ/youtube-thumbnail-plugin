#!/usr/bin/env python3
"""Đặt thumbnail + tiêu đề cạnh đối thủ thật trên YouTube, ở cỡ điện thoại, để kiểm D3, D4, D5.
python3 so_canh.py --tu-khoa "<từ khóa chính>" --out DIR [--anh a.png --tieu-de "…"]... [--chu "<chữ trên ảnh>"]... [--kenh URL_KÊNH] [--ngon-ngu vi] [--phut-min 4]
Không có --anh: chỉ lấy đối thủ (dùng ở Bước 1). Cần yt-dlp và Pillow.
Ra: doi_thu.md (bảng tiêu đề, lượt xem), so_canh.png (lưới trộn ảnh của mình với đối thủ, nền sáng và tối).
Script không chấm thay: phải MỞ so_canh.png ra xem."""
import argparse, io, json, pathlib, re, shutil, subprocess, sys, unicodedata, urllib.request
from PIL import Image, ImageDraw, ImageFont

ap = argparse.ArgumentParser()
ap.add_argument('--tu-khoa', required=True); ap.add_argument('--out', required=True)
ap.add_argument('--anh', action='append', default=[]); ap.add_argument('--tieu-de', action='append', default=[])
ap.add_argument('--chu', action='append', default=[]); ap.add_argument('--kenh')
ap.add_argument('--ngon-ngu', default='vi', help='vi, ja, en…: để YouTube trả tiêu đề gốc, không dịch')
ap.add_argument('--phut-min', type=float, default=4); ap.add_argument('--so', type=int, default=8)
a = ap.parse_args()
if len(a.anh) != len(a.tieu_de): sys.exit('mỗi --anh cần một --tieu-de')
if a.chu and len(a.chu) != len(a.tieu_de): sys.exit('số --chu phải bằng số --tieu-de')
out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)

BO = set('và là của có cho với ở trong từ thì mà các những một bị được đã đang sẽ này kia ra vào gì sao vì không hay the a of to in is'.split())
def words(s): return [w for w in re.findall(r'\w+', unicodedata.normalize('NFC', s).lower()) if w not in BO]
def lap(chu, tieu_de):
    """Tỉ lệ từ có nghĩa của chữ trên ảnh đã nằm trong tiêu đề. Tiếng Nhật/Trung không cách chữ: so theo cặp ký tự."""
    if re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', chu):
        c = re.sub(r'\W', '', chu); p = {c[i:i+2] for i in range(len(c) - 1)}; t = re.sub(r'\W', '', tieu_de)
        hit = [x for x in p if x in t]; return (len(hit) / len(p) if p else 0), hit
    c = list(dict.fromkeys(words(chu))); t = set(words(tieu_de)); hit = [x for x in c if x in t]
    return (len(hit) / len(c) if c else 0), hit
for c, t in zip(a.chu, a.tieu_de):
    r, hit = lap(c, t)
    print(f'D3 {"SỬA" if r > .5 else "ok "} {r:.0%} chữ trên ảnh đã có trong tiêu đề: {" ".join(hit) or "-"} | "{c}" + "{t}"')

yt = shutil.which('yt-dlp') or '/opt/homebrew/bin/yt-dlp'
if not pathlib.Path(yt).exists(): sys.exit('thiếu yt-dlp: mở trang tìm kiếm YouTube bằng trình duyệt, chụp màn hình và so bằng mắt')
def ls(src):
    p = subprocess.run([yt, '--flat-playlist', '-j', '--extractor-args', f'youtube:lang={a.ngon_ngu}', '--extractor-args', f'youtubetab:lang={a.ngon_ngu}', src], capture_output=True, text=True, timeout=180)
    r = [json.loads(l) for l in p.stdout.splitlines() if l.startswith('{')]
    if not r: print('CẢNH BÁO không lấy được:', src, p.stderr.strip()[-200:], file=sys.stderr)
    return r
minh = ls(a.kenh.rstrip('/').removesuffix('/videos') + '/videos') if a.kenh else []
cua_minh = {d['id'] for d in minh}; minh = minh[:6]          # video của chính kênh không phải đối thủ
kq = [d for d in ls(f'ytsearch20:{a.tu_khoa}') if (d.get('duration') or 0) >= a.phut_min * 60 and d['id'] not in cua_minh][:a.so]
if not kq: sys.exit('không có kết quả tìm kiếm nào')
def bang(L): return '| # | Lượt xem | Kênh | Tiêu đề | Link |\n|---|---|---|---|---|\n' + '\n'.join(
    f"| {n} | {d.get('view_count') or 0:,} | {d.get('channel') or d.get('uploader') or ''} | {d['title'].replace('|', '/')} | https://www.youtube.com/watch?v={d['id']} |" for n, d in enumerate(L, 1))
(out / 'doi_thu.md').write_text(f'# Đối thủ trên trang tìm kiếm: {a.tu_khoa}\n\n{bang(kq)}\n' + (f'\n## Video gần nhất của kênh\n\n{bang(minh)}\n' if minh else ''), encoding='utf-8')

def tai(i):
    for q in ('maxresdefault', 'hqdefault'):
        try: return Image.open(io.BytesIO(urllib.request.urlopen(f'https://i.ytimg.com/vi/{i}/{q}.jpg', timeout=20).read())).convert('RGB')
        except Exception: pass
    return Image.new('RGB', (1280, 720), (90, 90, 90))
def font(n):
    for f in ('/System/Library/Fonts/Supplemental/Arial Unicode.ttf', '/Library/Fonts/Arial Unicode.ttf', '/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 'C:/Windows/Fonts/arial.ttf'):
        if pathlib.Path(f).exists(): return ImageFont.truetype(f, n)
    return ImageFont.load_default()
W, H, G = 246, 138, 14; CH = H + 58; f1, f2 = font(13), font(11)
def fit(im):
    w, h = im.size; nh = w * 9 // 16
    if h > nh: im = im.crop((0, (h - nh) // 2, w, (h + nh) // 2))
    return im.resize((W, H), Image.LANCZOS)
the = [(fit(tai(d['id'])), d['title'], f"{d.get('channel') or ''} · {d.get('view_count') or 0:,} lượt xem") for d in kq]
cu = [(fit(tai(d['id'])), d['title'], 'video cũ của kênh') for d in minh]
for n, (p, t) in enumerate(zip(a.anh, a.tieu_de)):   # trộn vào giữa đối thủ, không đặt đầu hàng
    the.insert(min(1 + n * 3, len(the)), (fit(Image.open(p).convert('RGB')), t, 'Kênh của mình'))
def ve(nen, chu, phu):
    C = 4; n1 = -(-len(the) // C); n2 = -(-len(cu) // C)
    im = Image.new('RGB', (G + C * (W + G), G + (n1 + n2) * (CH + G)), nen); d = ImageDraw.Draw(im)
    o = list(enumerate(the)) + [(n1 * C + k, c) for k, c in enumerate(cu)]   # video cũ bắt đầu ở hàng mới
    for k, (t, td, kenh) in o:
        x, y = G + k % C * (W + G), G + k // C * (CH + G); im.paste(t, (x, y))
        dong, cur = [], ''
        for tu in (td if re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', td) else re.findall(r'\S+\s*', td)):   # tối đa 2 dòng như điện thoại
            if cur and d.textlength(cur + tu.rstrip(), font=f1) > W: dong.append(cur); cur = tu
            else: cur += tu
        dong.append(cur)
        if len(dong) > 2: dong = [dong[0], dong[1].rstrip()[:-2] + '…']
        for r, s in enumerate(dong): d.text((x, y + H + 4 + r * 17), s.strip(), font=f1, fill=chu)
        d.text((x, y + H + 40), kenh, font=f2, fill=phu)
    return im
A, B = ve((255, 255, 255), (15, 15, 15), (96, 96, 96)), ve((15, 15, 15), (241, 241, 241), (170, 170, 170))
im = Image.new('RGB', (A.width, A.height * 2)); im.paste(A, (0, 0)); im.paste(B, (0, A.height)); im.save(out / 'so_canh.png')
print('đã ghi', out / 'doi_thu.md', out / 'so_canh.png', '- mở ảnh ra xem rồi mới chấm D4, D5')

#!/usr/bin/env python3
"""Đặt thumbnail + tiêu đề cạnh đối thủ thật trên YouTube, ở cỡ điện thoại.
python3 so_canh.py --tu-khoa "<từ khóa>" [--tu-khoa …] --out DIR [--anh a.png --tieu-de "…"]... [--chu "<chữ trên ảnh>"]... [--kenh URL_KÊNH] [--ngon-ngu vi] [--phut-min 4]
Một --tu-khoa: giữ thứ tự trang tìm kiếm. Nhiều --tu-khoa: gộp lại, một nửa là video nhiều lượt xem nhất, một nửa là video vượt xa số người đăng ký của kênh.
Không có --anh: chỉ lấy đối thủ để học. Chỉ có --chu và --tieu-de: chỉ kiểm chữ trùng tiêu đề. Cần yt-dlp và Pillow.
Ra: doi_thu.md (bảng tiêu đề, lượt xem), so_canh.png (lưới trộn ảnh của mình với đối thủ, nền sáng và tối), tv.png khi có --anh (chỉ nửa trên của ảnh, như hàng đề xuất trên TV).
Script không chấm thay: phải MỞ so_canh.png ra xem."""
import argparse, io, json, os, pathlib, re, shutil, subprocess, sys, unicodedata, urllib.request
from concurrent.futures import ThreadPoolExecutor
try: from PIL import Image, ImageDraw, ImageFont
except ImportError:   # python3 của máy hay thiếu Pillow: chạy lại bằng môi trường có sẵn
    v = next((p for p in sorted(pathlib.Path.home().glob('.*/venv/bin/python')) if not os.environ.get('SO_CANH_LAI') and subprocess.run([p, '-c', 'import PIL'], capture_output=True).returncode == 0), None)
    if not v: sys.exit('thiếu Pillow: python3 -m pip install pillow, hoặc so bằng trình duyệt')
    os.environ['SO_CANH_LAI'] = '1'; os.execv(str(v), [str(v), *sys.argv])

ap = argparse.ArgumentParser()
ap.add_argument('--tu-khoa', action='append'); ap.add_argument('--out')
ap.add_argument('--anh', action='append', default=[]); ap.add_argument('--tieu-de', action='append', default=[])
ap.add_argument('--chu', action='append', default=[]); ap.add_argument('--kenh')
ap.add_argument('--ngon-ngu', default='vi', help='vi, ja, en…: để YouTube trả tiêu đề gốc, không dịch')
ap.add_argument('--phut-min', type=float, default=4); ap.add_argument('--so', type=int)
a = ap.parse_args()
if a.anh and len(a.anh) != len(a.tieu_de): sys.exit('mỗi --anh cần một --tieu-de')
if a.chu and len(a.chu) != len(a.tieu_de): sys.exit('số --chu phải bằng số --tieu-de')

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
    print(f'{"TRÙNG NHIỀU" if r > .5 else "ok"}: {r:.0%} chữ trên ảnh đã có trong tiêu đề: {" ".join(hit) or "-"} | "{c}" + "{t}"')
if not a.tu_khoa:
    if a.chu: sys.exit()
    sys.exit('cần --tu-khoa')
if not a.out: sys.exit('cần --out')
out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)

yt = shutil.which('yt-dlp') or '/opt/homebrew/bin/yt-dlp'
if not pathlib.Path(yt).exists(): sys.exit('thiếu yt-dlp: mở trang tìm kiếm YouTube bằng trình duyệt, chụp màn hình và so bằng mắt')
def ls(src, lang=None):
    p = subprocess.run([yt, '--flat-playlist', '-j', '--extractor-args', f'youtube:lang={lang or a.ngon_ngu}', '--extractor-args', f'youtubetab:lang={lang or a.ngon_ngu}', src], capture_output=True, text=True, timeout=180)
    r = [json.loads(l) for l in p.stdout.splitlines() if l.startswith('{')]
    if not r: print('CẢNH BÁO không lấy được:', src, p.stderr.strip()[-200:], file=sys.stderr)
    return r
minh = ls(a.kenh.rstrip('/').removesuffix('/videos') + '/videos') if a.kenh else []
if minh and a.ngon_ngu != 'en':   # trang kênh viết tắt "965 N", yt-dlp đọc thành 965; bản tiếng Anh "965K" đọc đúng
    v = {d['id']: d.get('view_count') for d in ls(a.kenh.rstrip('/').removesuffix('/videos') + '/videos', 'en')}
    for d in minh: d['view_count'] = v.get(d['id'])
cua_minh = {d['id'] for d in minh}; minh = minh[:6]          # video của chính kênh không phải đối thủ
with ThreadPoolExecutor(4) as ex: tim = list(ex.map(lambda k: ls(f'ytsearch20:{k}'), a.tu_khoa))
kq = [d for d in {d['id']: d for r in tim for d in r}.values() if (d.get('duration') or 0) >= a.phut_min * 60 and d['id'] not in cua_minh]
xem = lambda d: d.get('view_count') or 0
so = a.so or (8 if len(a.tu_khoa) == 1 else 16)
if len(a.tu_khoa) > 1: kq.sort(key=lambda d: -xem(d)); kq = kq[:32]
else: kq = kq[:so]
def nguoi_dk(d):
    try: d['dk'] = int(subprocess.run([yt, '--skip-download', '--no-warnings', '--print', 'channel_follower_count', 'https://www.youtube.com/watch?v=' + d['id']], capture_output=True, text=True, timeout=40).stdout.strip())
    except (ValueError, subprocess.TimeoutExpired): d['dk'] = 0      # kênh ẩn số đăng ký
with ThreadPoolExecutor(8) as ex: list(ex.map(nguoi_dk, kq))
ti = lambda d: xem(d) / d['dk'] if d.get('dk') else 0
if len(a.tu_khoa) > 1:
    dau = kq[:so - so // 2]; kq = dau + sorted(kq[len(dau):], key=lambda d: -(ti(d) if xem(d) >= 5000 else 0))[:so // 2]
if not kq: sys.exit('không có kết quả tìm kiếm nào')
def bang(L): return '| # | Lượt xem | Người đăng ký | Xem/đăng ký | Kênh | Tiêu đề | Link |\n|---|---|---|---|---|---|---|\n' + '\n'.join(
    f"| {n} | {d.get('view_count') or 0:,} | {format(d['dk'], ',') if d.get('dk') else '?'} | {f'{ti(d):.1f}×' if ti(d) else '?'} | {d.get('channel') or d.get('uploader') or ''} | {d['title'].replace('|', '/')} | https://www.youtube.com/watch?v={d['id']} |" for n, d in enumerate(L, 1))
(out / 'doi_thu.md').write_text(f'# Đối thủ: {" · ".join(a.tu_khoa)}\n\n{bang(kq)}\n' + (f'\n## Video gần nhất của kênh\n\n{bang(minh)}\n' if minh else ''), encoding='utf-8')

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
the = [(fit(tai(d['id'])), d['title'], f"{(d.get('channel') or '')[:14]} · {d.get('view_count') or 0:,} lượt xem") for d in kq]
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
if a.anh:   # hàng đề xuất trên TV chỉ lộ nửa trên ảnh: ảnh của mình trước, rồi vài đối thủ
    r = [Image.open(p).convert('RGB') for p in a.anh] + [tai(d['id']) for d in kq[:max(1, 4 - len(a.anh))]]
    tv = Image.new('RGB', (20 + 420 * len(r), 153), (15, 15, 15))
    for k, x in enumerate(r):
        w, h = x.size; nh = min(h, w * 9 // 16); x = x.crop((0, (h - nh) // 2, w, (h + nh) // 2)).resize((400, 225), Image.LANCZOS)
        tv.paste(x.crop((0, 0, 400, 113)), (20 + 420 * k, 20))
    tv.save(out / 'tv.png'); print('đã ghi', out / 'tv.png', '- ảnh của mình ở bên trái')
print('đã ghi', out / 'doi_thu.md', out / 'so_canh.png', '- mở ảnh ra xem')

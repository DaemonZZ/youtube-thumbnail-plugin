#!/usr/bin/env python3
"""Sổ CTR của từng kênh: đã dùng cặp ảnh + tiêu đề nào, được bao nhiêu, để lần sau học lại.
python3 so_ctr.py "<kênh>" xem                      bảng xếp theo CTR, số mới nhất của từng video
python3 so_ctr.py "<kênh>" ghi --video <mã> [--hien-thi 5000 --ctr 4.2 --xem-tb "35%" --nguon "trang chủ" --ngay 2026-01-31]
        [--tieu-de "…" --chu "…" --ly-do "…" --anh thumb.png --ghi-chu "…"] [--ban-moi]
python3 so_ctr.py "<kênh>" nhap <Table data.csv>    file xuất từ YouTube Studio (Analytics > Advanced mode > Export)
--ban-moi: vừa đổi ảnh hoặc tiêu đề, số cũ thuộc về bản trước. Dữ liệu nằm ở ~/.youtube-thumbnail/ctr/, không nằm trong plugin.
Chỉ ghi số có thật. Không ước lượng."""
import argparse, csv, datetime, math, os, pathlib, re, shutil, sys, unicodedata

COT = ['ngay_doc', 'video', 'ban', 'hien_thi', 'ctr', 'xem_tb', 'nguon', 'tieu_de', 'chu', 'ly_do', 'anh', 'ghi_chu']
ap = argparse.ArgumentParser(); ap.add_argument('kenh'); sp = ap.add_subparsers(dest='lenh', required=True)
sp.add_parser('xem'); g = sp.add_parser('ghi'); n = sp.add_parser('nhap'); n.add_argument('csv')
g.add_argument('--video', required=True); g.add_argument('--hien-thi', type=int); g.add_argument('--ctr', type=float, help='phần trăm: 4.2')
for x in ('xem-tb', 'nguon', 'tieu-de', 'chu', 'ly-do', 'anh', 'ghi-chu', 'ngay'): g.add_argument('--' + x, default='')
g.add_argument('--ban-moi', action='store_true')
a = ap.parse_args()
ten = re.sub(r'[^\w-]+', '-', unicodedata.normalize('NFC', a.kenh).lower()).strip('-') or sys.exit('tên kênh trống')
goc = pathlib.Path(os.environ.get('YT_THUMB_HOME') or '~/.youtube-thumbnail').expanduser() / 'ctr'
f = goc / (ten + '.csv')
R = list(csv.DictReader(f.open(encoding='utf-8'))) if f.exists() else []
hom = datetime.date.today().isoformat()
def luu():
    goc.mkdir(parents=True, exist_ok=True); t = f.with_suffix('.tmp')
    with t.open('w', encoding='utf-8', newline='') as h: w = csv.DictWriter(h, COT); w.writeheader(); w.writerows(R)
    t.replace(f)
def moi_nhat(v): return next((r for r in reversed(R) if r['video'] == v), None)
def them(v, moi=False, **k):
    """Mỗi lần đọc số là một dòng mới; thông tin về ảnh và tiêu đề chép tiếp từ dòng trước của cùng bản."""
    c = moi_nhat(v); r = dict.fromkeys(COT, '')
    if c and not moi: r.update({x: c[x] for x in ('tieu_de', 'chu', 'ly_do', 'anh', 'nguon', 'hien_thi', 'ctr', 'xem_tb')})
    r.update(video=v, ban=str(int(c['ban']) + bool(moi)) if c else '1', ngay_doc=hom); r.update({x: str(y) for x, y in k.items() if y not in ('', None)})
    if c and not moi and c['ctr'] and not k.get('ctr'): r['ngay_doc'] = c['ngay_doc']   # không có số mới thì ngày đọc số giữ nguyên
    if c and all(c[x] == r[x] for x in COT if x != 'ngay_doc'): return False
    R.append(r); return True
def khoang(ctr, hien):
    """Khoảng 95% (Wilson) của CTR thật."""
    p, z = ctr / 100, 1.96; m = 1 + z*z/hien; c = p + z*z/2/hien; d = z * math.sqrt(p*(1-p)/hien + z*z/4/hien**2)
    return max(0, (c-d)/m*100), (c+d)/m*100

if a.lenh == 'ghi':
    if (a.ctr is None) != (a.hien_thi is None): sys.exit('CTR phải đi kèm số hiển thị, thiếu một trong hai thì không đọc được')
    if a.ctr is not None and not (0 <= a.ctr <= 100 and a.hien_thi > 0): sys.exit('CTR phải trong 0–100 và số hiển thị > 0')
    try: ngay = datetime.date.fromisoformat(a.ngay).isoformat() if a.ngay else hom
    except ValueError: sys.exit('--ngay viết dạng 2026-01-31')
    anh = ''
    if a.anh:
        p = pathlib.Path(a.anh).expanduser()
        if not p.is_file(): sys.exit(f'không thấy ảnh {p}')
        c = moi_nhat(a.video); ban = int(c['ban']) + a.ban_moi if c else 1
        d = goc / ten; d.mkdir(parents=True, exist_ok=True)      # giữ bản sao vì thư mục làm video hay bị dọn
        q = d / f"{re.sub(r'[^A-Za-z0-9_-]', '-', a.video)}_ban{ban}{p.suffix.lower()}"
        if p.resolve() != q.resolve(): shutil.copy(p, q)
        anh = q
    them(a.video, a.ban_moi, ngay_doc=ngay, hien_thi=a.hien_thi, ctr=a.ctr, xem_tb=a.xem_tb, nguon=a.nguon, tieu_de=a.tieu_de, chu=a.chu, ly_do=a.ly_do, anh=anh, ghi_chu=a.ghi_chu)
    luu(); print('đã ghi', a.video, 'vào', f)
elif a.lenh == 'nhap':
    L = list(csv.DictReader(open(pathlib.Path(a.csv).expanduser(), encoding='utf-8-sig')))
    if not L: sys.exit('file trống')
    def cot(*rx): return next((c for r in rx for c in L[0] if c and re.search(r, c, re.I)), None)
    cc = cot(r'click-through', r'tỷ lệ nhấp|tỉ lệ nhấp', r'クリック率'); ch = cot(r'^impressions$', r'^(số )?lượt hiển thị$', r'^インプレッション数$')
    cv = cot(r'^content$', r'^nội dung$', r'^コンテンツ$'); ct = cot(r'video title', r'tiêu đề', r'タイトル'); cx = cot(r'average percentage', r'tỷ lệ phần trăm.*trung bình', r'平均視聴率', r'average view duration')
    if not (cc and ch and cv): sys.exit('không thấy đủ cột Content, Impressions, Impressions click-through rate. Cột đang có: ' + ', '.join(L[0]))
    dem = 0
    for r in L:
        h = re.sub(r'\D', '', r[ch] or ''); c = (r[cc] or '').replace('%', '').replace(',', '.').strip(); v = (r[cv] or '').strip()
        if not h or int(h) == 0 or not c or not v or v.lower() in ('total', 'tổng', '合計'): continue
        t = (r.get(ct) or '').strip() if ct else ''
        cu = next((x['video'] for x in reversed(R) if t and x['tieu_de'] == t), v)     # trùng tiêu đề thì nối vào mã video đã có
        dem += them(cu, hien_thi=int(h), ctr=float(c), xem_tb=(r.get(cx) or '') if cx else '', tieu_de=t)
    luu(); print(f'đã nhập {dem} dòng vào {f}')
else:
    if not R: print('sổ trống: kênh chưa có số liệu CTR'); sys.exit()
    M = [moi_nhat(v) for v in dict.fromkeys(r['video'] for r in R)]
    co = sorted((r for r in M if r['ctr']), key=lambda r: -float(r['ctr'])); chua = [r for r in M if not r['ctr']]
    print(f'# Sổ CTR: {a.kenh}\n')
    if co:
        H = sum(int(r['hien_thi']) for r in co); print(f"CTR chung {sum(float(r['ctr'])*int(r['hien_thi']) for r in co)/H:.1f}% trên {H:,} lượt hiển thị, {len(co)} video\n")
        print('| Video | CTR | Khoảng thật | Hiển thị | Xem TB | Nguồn | Đọc ngày | Tiêu đề | Chữ trên ảnh | Lý do bấm |\n|' + '---|' * 10)
        for r in co:
            lo, hi = khoang(float(r['ctr']), int(r['hien_thi'])); s = lambda x: r[x].replace('|', '/').replace('\n', ' ')
            print(f"| {r['video']}{' (bản ' + r['ban'] + ')' if r['ban'] != '1' else ''} | {float(r['ctr']):.1f}% | {lo:.1f}–{hi:.1f}% | {int(r['hien_thi']):,} | {s('xem_tb')} | {s('nguon')} | {r['ngay_doc']} | {s('tieu_de')} | {s('chu')} | {s('ly_do')} |")
        print('\nẢnh nên mở ra xem:'); [print(f"- {r['video']} ({r['ctr']}%): {r['anh'] or 'chưa lưu ảnh'}") for r in ([co[0], co[-1]] if len(co) > 1 else co)]
        if len(co) > 1 and khoang(float(co[0]['ctr']), int(co[0]['hien_thi']))[0] <= khoang(float(co[-1]['ctr']), int(co[-1]['hien_thi']))[1]: print('\nLƯU Ý: khoảng của video cao nhất và thấp nhất còn chồng nhau, chưa đủ số để kết luận ảnh nào tốt hơn.')
        if len(co) < 10: print('LƯU Ý: ít video, coi là dấu hiệu chứ chưa phải quy luật. Đề tài và nguồn truy cập cũng ảnh hưởng tới CTR.')
    if chua: print('\nChưa có số:', ', '.join(r['video'] for r in chua))

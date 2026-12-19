#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Phong cách ảnh mặc định của RIÊNG session này (khóa theo CLAUDE_CODE_SESSION_ID); session khác không đổi.
python3 phong_cach.py                  in phong cách của session, hoặc "chưa đặt"
python3 phong_cach.py anh-that|anh-ve  đặt
python3 phong_cach.py xoa              bỏ, quay về mặc định của kênh"""
import json, os, pathlib, re, sys, time

# mã phong cách lấy từ bảng trong phong-cach.md, để thêm phong cách mới không phải sửa script
bang = (pathlib.Path(__file__).resolve().parent.parent / 'references' / 'phong-cach.md').read_text(encoding='utf-8')
MA = dict(re.findall(r'^\| `([a-z0-9-]+)` \| ([^|]+?) \|', bang, re.M))
d = pathlib.Path(os.environ.get('YT_THUMB_HOME') or '~/.youtube-thumbnail').expanduser() / 'sessions'
sid = re.sub(r'[^A-Za-z0-9_-]', '', os.environ.get('CLAUDE_CODE_SESSION_ID', ''))
v = sys.argv[1] if len(sys.argv) > 1 else ''
if v and v != 'xoa' and v not in MA: sys.exit('phong cách chỉ nhận: %s, hoặc xoa' % ', '.join(MA))
if not sid:
    if v: sys.exit('không có mã session nên không lưu được: nhớ phong cách này trong cuộc trò chuyện')
    print('chưa đặt'); sys.exit()
f = d / (sid + '.json')
if v == 'xoa':
    if f.exists(): f.unlink()
elif v:
    d.mkdir(parents=True, exist_ok=True); f.write_text(json.dumps({'phong_cach': v}), encoding='utf-8')
    for x in d.glob('*.json'):   # dọn session cũ hơn 30 ngày
        if time.time() - x.stat().st_mtime > 30 * 86400: x.unlink()
try: c = json.loads(f.read_text(encoding='utf-8')).get('phong_cach')
except (OSError, ValueError): c = None
print('%s (%s)' % (c, MA[c]) if c in MA else 'chưa đặt')

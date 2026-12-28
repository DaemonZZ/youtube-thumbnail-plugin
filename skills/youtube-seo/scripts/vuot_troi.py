#!/usr/bin/env python3
"""Tìm video vượt trội: lượt xem so với mức giữa của CHÍNH kênh đó (150 video gần nhất).
python3 vuot_troi.py <link video hoặc link kênh> [link khác …]     tối đa khoảng 6 link một lần
Tiêu đề có thể là bản YouTube dịch sang tiếng Anh: mở link để lấy tiêu đề gốc trước khi bóc khung. Cần yt-dlp."""
import json, re, statistics, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
def yt(*a): return subprocess.run(['yt-dlp', '--no-warnings', *a], capture_output=True, text=True, timeout=90).stdout
def xem(u):
    try:
        vid = (re.search(r'(?:v=|youtu\.be/|shorts/)([\w-]{11})', u) or [None, None])[1]
        k = yt('--skip-download', '--print', 'channel_url', u).strip() if vid else re.sub(r'/(videos|featured)?/?$', '', u)
        # lang=en: trang tiếng Việt viết "965 N", yt-dlp đọc thành 965
        L = [d for d in map(json.loads, yt('--flat-playlist', '-j', '--playlist-end', '150', '--extractor-args', 'youtubetab:lang=en', k + '/videos').splitlines()) if d.get('view_count')]
        if not L: return f'## {u}\nkhông lấy được danh sách video'
        m = statistics.median(d['view_count'] for d in L); hang = lambda d: f"- {d['view_count']/m:.1f}× | {d['view_count']:,} | {d['title']} | https://youtu.be/{d['id']}"
        r = f"## {L[0].get('playlist_uploader') or L[0].get('playlist_title') or k} (mức giữa {m:,.0f}, {len(L)} video)\n"
        if vid: r += 'Video đang xét: ' + next((hang(d)[2:] for d in L if d['id'] == vid), 'không nằm trong 150 video gần nhất') + '\n'
        return r + '\n'.join(map(hang, sorted(L, key=lambda d: -d['view_count'])[:8]))
    except Exception as e: return f'## {u}\nlỗi: {e}'
if len(sys.argv) < 2: sys.exit(__doc__)
with ThreadPoolExecutor(6) as ex: print('\n\n'.join(ex.map(xem, sys.argv[1:])))

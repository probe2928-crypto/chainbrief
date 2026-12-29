#!/usr/bin/env python3
"""기존 립싱크 쇼츠 클립(clips/*_lip1.mp4, 오버레이 포함)을 이어 붙인 모음 쇼츠 (2026-12-29).

사용:
  python3 make_comp.py OUT.mp4 --head "송년회 분위기 살리는 트로트" \
     --seg clip.mp4 "1" "봄비" "수고했어요" --seg ... --end1 "송년회 때 틀어 주세요!" --end2 "저장해 두면 딱!" \
     [--start 1] [--len 14]
각 클립 윗부분(기존 제목 띠)을 새 띠로 덮음: 작은 머리말 + "번호  가수 「제목」".
"""
import argparse, os, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont

FONT = '/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'
W, H = 1080, 1920
F = lambda s: ImageFont.truetype(FONT, s, index=1)


def tc(d, y, s, f, col, sw=6):
    while d.textlength(s, font=f) > W - 60 and f.size > 40:
        f = F(f.size - 4)
    w = d.textlength(s, font=f)
    d.text(((W - w) / 2, y), s, font=f, fill=col, stroke_width=sw, stroke_fill=(0, 0, 0))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('out'); ap.add_argument('--head', required=True)
    ap.add_argument('--seg', nargs=4, action='append', required=True, metavar=('CLIP', 'NO', 'SINGER', 'TITLE'))
    ap.add_argument('--end1', required=True); ap.add_argument('--end2', default='')
    ap.add_argument('--start', type=float, default=1.0); ap.add_argument('--len', type=float, default=14.0)
    a = ap.parse_args()
    tmp = tempfile.mkdtemp(); parts = []
    for i, (clip, no, singer, title) in enumerate(a.seg):
        im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rectangle((0, 80, W, 390), fill=(10, 6, 8, 255))
        tc(d, 110, a.head, F(42), (255, 214, 90), 3)
        tc(d, 190, f'{no}  {singer} 「{title}」', F(88), (255, 255, 255), 7)
        im.save(f'{tmp}/h{i}.png')
        L = a.len
        subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-ss', str(a.start), '-t', str(L), '-i', clip, '-i', f'{tmp}/h{i}.png',
                               '-filter_complex', f'[0:v][1:v]overlay=0:0,fps=30,format=yuv420p[v];[0:a]afade=t=in:d=0.3,afade=t=out:st={L-0.5}:d=0.5,aresample=44100[a]',
                               '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-c:a', 'aac', '-b:a', '192k', f'{tmp}/p{i}.mp4'])
        parts.append(f'{tmp}/p{i}.mp4')
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((0, 640, W, 940), fill=(0, 0, 0, 180))
    tc(d, 670, a.end1, F(96), (255, 236, 150), 8)
    if a.end2:
        tc(d, 810, a.end2, F(76), (255, 255, 255), 7)
    im.save(f'{tmp}/end.png')
    n = len(parts); total = n * a.len
    ins = sum((['-i', p] for p in parts), []) + ['-i', f'{tmp}/end.png']
    cc = ''.join(f'[{i}:v][{i}:a]' for i in range(n)) + f'concat=n={n}:v=1:a=1[v][a];[v][{n}:v]overlay=0:0:enable=\'gte(t,{total-2.6:.2f})\'[vo]'
    subprocess.check_call(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', cc, '-map', '[vo]', '-map', '[a]',
                           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
                           '-movflags', '+faststart', a.out])
    print(a.out, total)


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""트롯스테이지 가로(1920x1080) 풀버전 렌더러 — 립싱크 없이 사진+가사 (2026-12-14).

사용:
  python3 make_long.py AUDIO.mp3 OUT.mp4 --singer 한결 --title "새해 복 많이 받으세요" \
      --key saehae --img a.jpg --img b.jpg [--tag "신곡 · 올해도 수고 많으셨어요"] [--color FFD27A]

- 사진(세로 9:16)을 흐린 배경 + 가운데 선명한 사진(천천히 줌)으로 깔고, 사진 여러 장이면 크로스페이드.
- 가사: lyrics_timing.json[key] 기준, 아래 짙은 띠에 2줄(흰/노랑).
- 처음 5초 타이틀 카드, 좌상단 가수「제목」, 우상단 트롯스테이지, AI 표기 상시.
"""
import argparse, json, os, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = '/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'
W, H = 1920, 1080
FPS = 30


def F(size):
    return ImageFont.truetype(FONT, size, index=1)


def tc(d, y, s, font, fill, stroke=6, x=None):
    w = d.textlength(s, font=font)
    d.text(((W - w) / 2 if x is None else x, y), s, font=font, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0))


def split2(s):
    ws = s.split(' ')
    if len(ws) < 2 or len(s) <= 12:
        return [s]
    best, bi = 1e9, 1
    for i in range(1, len(ws)):
        a, b = ' '.join(ws[:i]), ' '.join(ws[i:])
        if abs(len(a) - len(b)) < best:
            best, bi = abs(len(a) - len(b)), i
    return [' '.join(ws[:bi]), ' '.join(ws[bi:])]


def dur_of(p):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                                          '-of', 'csv=p=0', p]).decode().strip())


def scene(img, secs, out, tmp, i):
    src = Image.open(img).convert('RGB')
    bg = src.resize((W, int(src.height * W / src.width))).crop((0, 0, W, H))
    top = (bg.height - H) // 2 if bg.height > H else 0
    bg = src.resize((W, int(src.height * W / src.width)))
    bg = bg.crop((0, (bg.height - H) // 2, W, (bg.height - H) // 2 + H)).filter(ImageFilter.GaussianBlur(28))
    bg = ImageEnhance.Brightness(bg).enhance(0.55)
    bg.save(f'{tmp}/bg{i}.png')
    fh = H
    fw = int(src.width * fh / src.height)
    src.resize((fw * 2, fh * 2)).save(f'{tmp}/fg{i}.png')
    n = int(secs * FPS) + 1
    zin = i % 2 == 0
    z = f"1.0+0.08*on/{n}" if zin else f"1.08-0.08*on/{n}"
    flt = (f"[1:v]zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={fw}x{fh}:fps={FPS}[f];"
           f"[0:v][f]overlay=(W-w)/2:0,format=yuv420p[v]")
    subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-framerate', str(FPS), '-i', f'{tmp}/bg{i}.png',
                           '-loop', '1', '-i', f'{tmp}/fg{i}.png', '-filter_complex', flt, '-map', '[v]',
                           '-frames:v', str(n), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', out])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('audio'); ap.add_argument('out')
    ap.add_argument('--singer', required=True); ap.add_argument('--title', required=True)
    ap.add_argument('--key', required=True); ap.add_argument('--img', action='append', required=True)
    ap.add_argument('--tag', default='트롯스테이지 신곡'); ap.add_argument('--color', default='FFD27A')
    a = ap.parse_args()
    color = tuple(int(a.color[i:i + 2], 16) for i in (0, 2, 4))
    dur = dur_of(a.audio)
    tmp = tempfile.mkdtemp()
    k = len(a.img); X = 1.5
    seg = (dur + X * (k - 1)) / k
    clips = []
    for i, im in enumerate(a.img):
        scene(im, seg, f'{tmp}/s{i}.mp4', tmp, i)
        clips.append(f'{tmp}/s{i}.mp4')
    base = clips[0]
    if k > 1:
        ins, fl, last = [], [], '0:v'
        for c in clips:
            ins += ['-i', c]
        for i in range(1, k):
            off = i * (seg - X)
            fl.append(f'[{last}][{i}:v]xfade=transition=fade:duration={X}:offset={off:.2f}[x{i}]')
            last = f'x{i}'
        subprocess.check_call(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fl), '-map', f'[{last}]',
                               '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', f'{tmp}/base.mp4'])
        base = f'{tmp}/base.mp4'

    # 고정 오버레이
    st = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(st)
    d.text((40, 28), f'{a.singer} 「{a.title}」', font=F(40), fill=(255, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0))
    bw = d.textlength('트롯스테이지', font=F(34))
    d.text((W - 40 - bw, 32), '트롯스테이지', font=F(34), fill=color, stroke_width=4, stroke_fill=(0, 0, 0))
    d.rectangle((0, H - 250, W, H), fill=(0, 0, 0, 150))
    s = '※ AI로 만든 가상 가수의 오리지널 노래입니다'
    d.text((W - 40 - d.textlength(s, font=F(24)), H - 40), s, font=F(24), fill=(190, 190, 190))
    st.save(f'{tmp}/static.png')
    # 타이틀 카드
    tcard = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(tcard)
    d.rectangle((0, 330, W, 650), fill=(10, 6, 8, 190))
    tc(d, 370, a.tag, F(52), color, stroke=4)
    tc(d, 450, f'{a.singer} 「{a.title}」', F(120), (255, 255, 255), stroke=8)
    tcard.save(f'{tmp}/title.png')

    tim = json.load(open(os.path.join(HERE, 'lyrics_timing.json')))[a.key]
    ins = ['-i', base, '-i', a.audio, '-loop', '1', '-i', f'{tmp}/static.png', '-loop', '1', '-i', f'{tmp}/title.png']
    fl = ['[0:v][2:v]overlay=0:0[v0]', "[v0][3:v]overlay=0:0:enable='lt(t,5)'[v1]"]
    last, n = 'v1', 4
    for i, (s0, e0, t) in enumerate(tim):
        if s0 < 5:
            continue
        e0 = min(e0, s0 + 9)
        im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        ls = split2(t)
        y0 = H - 225 if len(ls) == 2 else H - 175
        for j, ln in enumerate(ls):
            tc(d, y0 + j * 92, ln, F(78), (255, 255, 255) if j == 0 else (255, 214, 90), stroke=6)
        im.save(f'{tmp}/l{i}.png')
        ins += ['-loop', '1', '-i', f'{tmp}/l{i}.png']
        fl.append(f"[{last}][{n}:v]overlay=0:0:enable='between(t,{s0:.2f},{e0:.2f})'[v{n}]")
        last = f'v{n}'; n += 1
    fl.append(f'[1:a]afade=t=out:st={dur - 3:.2f}:d=3[a]')
    subprocess.check_call(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fl), '-map', f'[{last}]',
                           '-map', '[a]', '-t', f'{dur:.2f}', '-r', str(FPS), '-c:v', 'libx264', '-preset', 'veryfast',
                           '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart',
                           a.out])
    print(a.out, f'{dur:.1f}s')


if __name__ == '__main__':
    main()

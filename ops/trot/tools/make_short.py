#!/usr/bin/env python3
"""트롯스테이지 숏츠 렌더러 (2026-12-09 재작성, 컨테이너 교체로 옛 short916.py 유실).

사용:
  python3 make_short.py LIP.mp4 AUDIO.mp3 OUT.mp4 --singer 연화 --title "빨간 내복" \
      --key naebok --offset 47.0 [--color FFD27A] [--end "엄마, 춥지 마요"]

- LIP: 립싱크 영상(Dreamina/Hedra, 세로). 1080x1920에 꽉 채움.
- AUDIO: 립싱크에 쓴 같은 구간 음원 (offset = 원곡에서 이 구간 시작 초).
- 가사 자막: lyrics_timing.json[key]의 [시작, 끝, 가사] (원곡 기준 초).
- 위: 'AI 가상 가수 · 트롯스테이지 신곡' + 가수「제목」 띠.
- 아래: 짙은 띠(Dreamina 로고 가림) + '풀버전은 채널에서' 문구.
- 마지막 2초: --end 문구 크게.
"""
import argparse, json, os, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = '/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'
W, H = 1080, 1920


def F(size):
    return ImageFont.truetype(FONT, size, index=1)


def text_c(d, y, s, font, fill, stroke=8, sfill=(0, 0, 0)):
    w = d.textlength(s, font=font)
    d.text(((W - w) / 2, y), s, font=font, fill=fill, stroke_width=stroke, stroke_fill=sfill)


def split2(s):
    ws = s.split(' ')
    if len(ws) < 2 or len(s) <= 9:
        return [s]
    best, bi = 1e9, 1
    for i in range(1, len(ws)):
        a, b = ' '.join(ws[:i]), ' '.join(ws[i:])
        if abs(len(a) - len(b)) < best:
            best, bi = abs(len(a) - len(b)), i
    return [' '.join(ws[:bi]), ' '.join(ws[bi:])]


def overlay_static(singer, title, color, label):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 120, W, 300), fill=(0, 0, 0, 150))
    text_c(d, 138, label, F(34), (255, 255, 255), stroke=3)
    tt, sz = f'{singer} 「{title}」', 82
    while sz > 50 and d.textlength(tt, font=F(sz)) > W - 70:
        sz -= 2
    text_c(d, 190 + (82 - sz) // 2, tt, F(sz), color, stroke=6)
    d.rectangle((0, H - 170, W, H), fill=(12, 8, 10, 245))
    text_c(d, H - 140, '▶ 풀버전은 트롯스테이지 채널에서', F(46), (255, 255, 255), stroke=0)
    text_c(d, H - 78, '※ AI로 만든 가상 가수의 노래입니다', F(30), (200, 200, 200), stroke=0)
    return im


def overlay_lyric(text, end=False):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if end:
        d.rectangle((0, 980, W, 1260), fill=(0, 0, 0, 120))
        lines = split2(text)
        y = 1010 if len(lines) == 2 else 1070
        for i, ln in enumerate(lines):
            text_c(d, y + i * 120, ln, F(96), (255, 236, 150), stroke=8)
        return im
    lines = split2(text)
    y = 1330
    for i, ln in enumerate(lines):
        col = (255, 255, 255) if i == 0 else (255, 214, 90)
        text_c(d, y + i * 104, ln, F(84), col, stroke=8)
    return im


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('lip'); ap.add_argument('audio'); ap.add_argument('out')
    ap.add_argument('--singer', required=True); ap.add_argument('--title', required=True)
    ap.add_argument('--key', required=True); ap.add_argument('--offset', type=float, required=True)
    ap.add_argument('--color', default='FFD27A'); ap.add_argument('--end', default='')
    ap.add_argument('--label', default='AI 가상 가수 · 트롯스테이지 신곡')
    a = ap.parse_args()
    color = tuple(int(a.color[i:i + 2], 16) for i in (0, 2, 4))
    dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                                         '-of', 'csv=p=0', a.audio]).decode().strip())
    lip_dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                                             '-of', 'csv=p=0', a.lip]).decode().strip())
    dur = min(dur, lip_dur)
    tim = json.load(open(os.path.join(HERE, 'lyrics_timing.json')))[a.key]
    tmp = tempfile.mkdtemp()
    overlay_static(a.singer, a.title, color, a.label).save(f'{tmp}/static.png')
    cues = []
    for s, e, t in tim:
        s2, e2 = s - a.offset, e - a.offset
        if e2 <= 0 or s2 >= dur:
            continue
        cues.append((max(0, s2), min(dur, e2, s2 + 8.5), t))
    end_t = dur - 2.2 if a.end else dur
    inputs = ['-i', a.lip, '-i', a.audio, '-loop', '1', '-i', f'{tmp}/static.png']
    flt = [f'[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,fps=30[b]',
           '[b][2:v]overlay=0:0[v0]']
    last = 'v0'
    n = 3
    for i, (s, e, t) in enumerate(cues):
        e = min(e, end_t)
        if e <= s:
            continue
        overlay_lyric(t).save(f'{tmp}/l{i}.png')
        inputs += ['-loop', '1', '-i', f'{tmp}/l{i}.png']
        flt.append(f"[{last}][{n}:v]overlay=0:0:enable='between(t,{s:.2f},{e:.2f})'[v{n}]")
        last = f'v{n}'; n += 1
    if a.end:
        overlay_lyric(a.end, end=True).save(f'{tmp}/end.png')
        inputs += ['-loop', '1', '-i', f'{tmp}/end.png']
        flt.append(f"[{last}][{n}:v]overlay=0:0:enable='gte(t,{end_t:.2f})'[v{n}]")
        last = f'v{n}'; n += 1
    flt.append(f'[1:a]afade=t=out:st={dur - 1.2:.2f}:d=1.2[a]')
    cmd = ['ffmpeg', '-v', 'error', '-y', *inputs, '-filter_complex', ';'.join(flt),
           '-map', f'[{last}]', '-map', '[a]', '-t', f'{dur:.2f}', '-c:v', 'libx264', '-preset', 'veryfast',
           '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', a.out]
    subprocess.check_call(cmd)
    print(a.out, f'{dur:.1f}s', len(cues), 'cues')


if __name__ == '__main__':
    main()

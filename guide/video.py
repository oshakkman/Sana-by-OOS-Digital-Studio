"""Sana · 30-second setup video (EN + AR), 1080x1350, 30 fps, silent.
Run: FONTS=<folder with the fonts> python3 guide/video.py en guide/video/setup-en.mp4 guide/video/setup-en.jpg 2.9"""
import sys, math, subprocess, functools
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import qrcode

W, H, FPS, DUR = 1080, 1350, 30, 30.0
import os
HERE = os.path.dirname(os.path.abspath(__file__))
# Merriweather.ttf, SourceSans3.ttf and PlexAr-*.ttf from Google Fonts (SIL Open Font License)
FONTS = os.environ.get('FONTS', os.path.expanduser('~/.fonts')) + '/'
IMG = os.path.join(HERE, 'img') + '/'
INK, SOFT, GOLD, WHITE = (25, 17, 21), (239, 235, 233), (162, 57, 35), (255, 255, 255)
MUTED, LINE, GLOW = (112, 94, 89), (221, 210, 205), (222, 134, 101)
LANG = sys.argv[1]
AR = LANG == 'ar'

URL = 'oshakkman.github.io/Sana-by-OOS-Digital-Studio'
T = {
 'en': dict(
   intro='Set up in 30 seconds.',
   s1='Open the link in Safari.', url=URL, s1b='or scan this code',
   s2='Tap Share, then Add to Home Screen.', a2h='Add to Home Screen', icon='Sana',
   s3='Start with Today.', rows=[('Energy', '4'), ('Mood', 'Calm'), ('Time for me', '5 min'), ('For you', 'Box breath')],
   s4='Make a post. Download it.', st1=('Ready to post', 'in your colours'), st2=('Website change?', 'live within 24 hours'),
   end=['Your practice.', 'Your content.', 'One app.'], btn='Open Sana', by='brought to you by', step='STEP'),
 'ar': dict(
   intro='جهّزيه بـ 30 ثانية.',
   s1='افتحي الرابط على Safari.', url=URL, s1b='أو امسحي هالكود',
   s2='اضغطي مشاركة، وضيفيه للشاشة الرئيسية.', a2h='إضافة إلى الشاشة الرئيسية', icon='Sana',
   s3='ابدئي بـ Today.', rows=[('الطاقة', '4'), ('المزاج', 'هادية'), ('وقتي إلي', '5 دقايق'), ('إلك اليوم', 'Box breath')],
   s4='اعملي بوست، ونزّليه.', st1=('جاهز للنشر', 'بألوانك'), st2=('تغيير عالموقع؟', 'بيصير خلال 24 ساعة'),
   end=['ممارستك.', 'محتواك.', 'بتطبيق واحد.'], btn='افتحي Sana', by='من', step='خطوة'),
}[LANG]

# ---------- helpers ----------
@functools.lru_cache(None)
def font(fam, wt, size):
    f = ImageFont.truetype(FONTS + fam + '.ttf', size)
    try:
        axes = f.get_variation_axes()
        f.set_variation_by_axes([wt] + [a['default'] for a in axes[1:]])
    except Exception:
        pass  # static font (Arabic)
    return f

def is_ar(s):
    return any('\u0600' <= ch <= '\u06ff' for ch in s)

AR_FILE = {400: 'PlexAr-Regular', 500: 'PlexAr-Regular', 600: 'PlexAr-SemiBold', 700: 'PlexAr-Bold', 800: 'PlexAr-Bold'}

def kw(s):
    return dict(direction='rtl', language='ar') if is_ar(s) else {}

@functools.lru_cache(None)
def text_img(s, fam, wt, size, color, maxw=0, lh=1.12):
    """Render text (wrapped) to a tight RGBA image."""
    if is_ar(s): fam = AR_FILE.get(wt, 'PlexAr-SemiBold')
    f = font(fam, wt, size)
    words, lines, cur = s.split(' '), [], ''
    for w_ in words:
        t = (cur + ' ' + w_).strip()
        if maxw and cur and f.getlength(t, **kw(t)) > maxw:
            lines.append(cur); cur = w_
        else:
            cur = t
    lines.append(cur)
    lw = [int(f.getlength(l, **kw(l))) + 4 for l in lines]
    asc, desc = f.getmetrics()
    lhpx = int(size * lh)
    im = Image.new('RGBA', (max(lw) + 8, lhpx * (len(lines) - 1) + asc + desc + 12), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i, l in enumerate(lines):
        x = im.width - 4 if is_ar(s) else 4
        d.text((x, 4 + i * lhpx), l, font=f, fill=color, anchor='ra' if is_ar(s) else 'la', **kw(l))
    return im

def H_(s, size, color, maxw=0):
    return text_img(s, 'Merriweather', 800 if is_ar(s) else 800, size, color, maxw, 1.45 if is_ar(s) else 1.14)

def B_(s, size, color, wt=500, maxw=0):
    return text_img(s, 'SourceSans3', wt, size, color, maxw, 1.3)

def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def eio(x): x = max(0, min(1, x)); return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2
def back(x):
    x = max(0, min(1, x)); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2

def fade(im, o):
    if o >= .999: return im
    im = im.copy(); a = im.getchannel('A').point(lambda v: int(v * max(0, o))); im.putalpha(a); return im

def put(frame, im, x, y, o=1.0, align='l', scale=1.0):
    """x is the left edge ('l'), the centre ('c') or the right edge ('r')."""
    if o <= 0.01: return
    if abs(scale - 1) > .005:
        im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.LANCZOS)
    im = fade(im, o)
    if align == 'c': x -= im.width // 2
    elif align == 'r': x -= im.width
    frame.alpha_composite(im, (int(x), int(y)))

def put_start(frame, im, y, o=1.0, dy=0, margin=90):
    """Place at the reading start: left in English, right in Arabic."""
    if AR: put(frame, im, W - margin, y + dy, o, 'r')
    else: put(frame, im, margin, y + dy, o, 'l')

def rounded(im, r):
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), r, fill=255)
    im = im.convert('RGBA'); im.putalpha(m); return im

@functools.lru_cache(None)
def card(w, h, r, fill, border=None, shadow=True):
    pad = 40 if shadow else 0
    im = Image.new('RGBA', (w + pad * 2, h + pad * 2), (0, 0, 0, 0))
    if shadow:
        sh = Image.new('RGBA', im.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle((pad, pad + 8, pad + w, pad + h + 8), r, fill=(25, 17, 21, 40))
        im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(10)))
    ImageDraw.Draw(im).rounded_rectangle((pad, pad, pad + w, pad + h), r, fill=fill, outline=border, width=2 if border else 0)
    return im

def ripple(frame, cx, cy, t, color=GOLD):
    """A tap: a ring that grows and fades over 0.6 s."""
    if t < 0 or t > .6: return
    p = t / .6
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    r = 30 + 70 * ease(p); a = int(200 * (1 - p))
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=color + (a,), width=8)
    d.ellipse((cx - 22, cy - 22, cx + 22, cy + 22), fill=color + (int(160 * (1 - p)),))
    frame.alpha_composite(ov)

# ---------- assets ----------
def phone_shot(path, crop_h, w):
    im = Image.open(path).convert('RGB')
    im = im.crop((0, 0, im.width, crop_h))
    h = int(im.height * w / im.width)
    im = im.resize((w, h), Image.LANCZOS)
    im = rounded(im, 46)
    base = card(w, h, 46, (25, 17, 21, 255), (221, 210, 205), True).copy()
    base.alpha_composite(im, (40, 40))
    return base

TODAY = phone_shot(IMG + 'post.jpg', 700, 560)
MARK = rounded(Image.open(IMG + 'mark.png').convert('RGB').resize((220, 220), Image.LANCZOS), 50)
MARK_BIG = rounded(Image.open(IMG + 'mark.png').convert('RGB').resize((190, 190), Image.LANCZOS), 44)
LOGO_W = Image.open(IMG + 'logo-white.png').convert('RGBA')
LOGO_W = LOGO_W.resize((int(LOGO_W.width * 46 / LOGO_W.height), 46), Image.LANCZOS)
q = qrcode.QRCode(border=2, box_size=12, error_correction=qrcode.constants.ERROR_CORRECT_M)
q.add_data('https://oshakkman.github.io/Sana-by-OOS-Digital-Studio/'); q.make(fit=True)
QR = q.make_image(fill_color=INK, back_color=WHITE).convert('RGBA').resize((250, 250), Image.NEAREST)
QR = rounded(QR, 18)

def share_glyph(size, color):
    im = Image.new('RGBA', (size, size), (0, 0, 0, 0)); d = ImageDraw.Draw(im); s = size / 100
    lw = int(7 * s)
    d.line([(35 * s, 42 * s), (24 * s, 42 * s), (24 * s, 88 * s), (76 * s, 88 * s), (76 * s, 42 * s), (65 * s, 42 * s)], fill=color, width=lw, joint='curve')
    d.line([(50 * s, 12 * s), (50 * s, 62 * s)], fill=color, width=lw)
    d.line([(34 * s, 27 * s), (50 * s, 11 * s), (66 * s, 27 * s)], fill=color, width=lw, joint='curve')
    return im

def compass(size):
    im = Image.new('RGBA', (size, size), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((0, 0, size - 1, size - 1), fill=(26, 122, 163)); c = size / 2
    d.polygon([(c + size * .2, c - size * .2), (c - size * .06, c - size * .06), (c + size * .06, c + size * .06)], fill=WHITE)
    d.polygon([(c - size * .2, c + size * .2), (c - size * .06, c - size * .06), (c + size * .06, c + size * .06)], fill=(255, 255, 255, 150))
    return im

def plus_box(size):
    im = Image.new('RGBA', (size, size), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((3, 3, size - 4, size - 4), int(size * .22), outline=INK, width=5)
    m = size // 2; a = int(size * .26)
    d.line([(m, m - a), (m, m + a)], fill=INK, width=5); d.line([(m - a, m), (m + a, m)], fill=INK, width=5)
    return im

# ---------- scenes (each draws onto frame for local time t) ----------
def bg(frame, color):
    ImageDraw.Draw(frame).rectangle((0, 0, W, H), fill=color)

def progress(frame, step, t):
    d = ImageDraw.Draw(frame); n = 4; x0, x1, y, g = 90, W - 90, 74, 14
    seg = (x1 - x0 - g * (n - 1)) / n
    for i in range(n):
        k = (n - 1 - i) if AR else i
        sx = x0 + k * (seg + g)
        d.rounded_rectangle((sx, y, sx + seg, y + 10), 5, fill=LINE)
        fill = 1 if i < step - 1 else (ease(t / .8) if i == step - 1 else 0)
        if fill > 0:
            if AR: d.rounded_rectangle((sx + seg * (1 - fill), y, sx + seg, y + 10), 5, fill=GOLD)
            else: d.rounded_rectangle((sx, y, sx + seg * fill, y + 10), 5, fill=GOLD)

def step_head(frame, n, title, t):
    o = ease((t - .15) / .45); dy = 40 * (1 - o)
    put_start(frame, B_(f"{T['step']} {n} / 4", 30, MUTED, 600), 130, o, dy)
    o2 = ease((t - .3) / .5)
    put_start(frame, H_(title, 64 if not AR else 66, INK, maxw=900), 185, o2, 50 * (1 - o2))

def s0(frame, t):
    bg(frame, INK)
    p = back((t - .1) / .55)
    if p > 0: put(frame, MARK, W / 2, 420 + 110 * (1 - max(.2, p)), min(1, p * 1.5), 'c', max(.2, p))
    word = H_('Sana', 150, WHITE)
    reveal = eio((t - .45) / .7)
    if reveal > 0:
        cw = int(word.width * reveal)
        part = word.crop((0, 0, max(1, cw), word.height))
        ww = word.width + 40
        put(frame, part, W / 2 - ww / 2, 700)
        dp = back((t - 1.1) / .4)
        if dp > 0:
            dot = 26 * dp
            d = ImageDraw.Draw(frame); cx = W / 2 - ww / 2 + word.width + 18; cy = 700 + word.height - 44
            d.ellipse((cx - dot / 2, cy - dot / 2, cx + dot / 2, cy + dot / 2), fill=GLOW)
    o = ease((t - 1.35) / .5)
    put(frame, B_(T['intro'], 50, (217, 201, 194), 400), W / 2, 900 + 30 * (1 - o), o, 'c')

def s1(frame, t):
    bg(frame, SOFT); progress(frame, 1, t); step_head(frame, 1, T['s1'], t)
    o = ease((t - .5) / .5)
    pw, ph = 900, 128
    put(frame, card(pw, ph, 64, WHITE, LINE, True), W / 2, 520 + 40 * (1 - o) - 40, o, 'c')
    if o > 0:
        top = 520 + 40 * (1 - o)
        put(frame, compass(70), W / 2 - pw / 2 + 30, top + 29, o)
        n = int(len(T['url']) * max(0, min(1, (t - .9) / 1.6)))
        s = T['url'][:n]
        if s:
            ti = text_img(s, 'SourceSans3', 500, 33, INK)
            put(frame, ti, W / 2 - pw / 2 + 118, top + 36, o)
            cx = W / 2 - pw / 2 + 118 + ti.width
        else:
            cx = W / 2 - pw / 2 + 122
        if int(t * 2.4) % 2 == 0 or t < 2.6:
            ImageDraw.Draw(frame).rectangle((cx + 2, top + 42, cx + 6, top + 90), fill=(26, 122, 163))
    o2 = ease((t - 2.7) / .5)
    put(frame, B_(T['s1b'], 36, MUTED, 400), W / 2, 760, o2, 'c')
    put(frame, card(270, 270, 26, WHITE, LINE, True), W / 2, 820 + 30 * (1 - o2) - 40, o2, 'c')
    put(frame, QR, W / 2, 830 + 30 * (1 - o2), o2, 'c')

def s2(frame, t):
    bg(frame, SOFT); progress(frame, 2, t); step_head(frame, 2, T['s2'], t)
    # 1. share button
    o = back((t - .45) / .45)
    put(frame, card(170, 170, 44, WHITE, LINE, True), W / 2, 520 - 40, min(1, o * 1.4), 'c', max(.3, o))
    if o > .3: put(frame, share_glyph(110, (26, 122, 163)), W / 2, 550, min(1, o), 'c')
    ripple(frame, W / 2, 605, t - 1.0, (26, 122, 163))
    d = ImageDraw.Draw(frame)
    a1 = ease((t - 1.35) / .35)
    if a1 > 0: d.line([(W / 2, 712), (W / 2, 712 + 60 * a1)], fill=(190, 184, 172), width=6)
    # 2. menu row
    o2 = ease((t - 1.5) / .45)
    rw, rh = 760, 116
    top = 790 + 30 * (1 - o2)
    put(frame, card(rw, rh, 30, WHITE, LINE, True), W / 2, top - 40, o2, 'c')
    if o2 > 0:
        lab = B_(T['a2h'], 40, INK, 500)
        pb = plus_box(62)
        if AR:
            put(frame, lab, W / 2 + rw / 2 - 40, top + 30, o2, 'r'); put(frame, pb, W / 2 - rw / 2 + 36, top + 27, o2)
        else:
            put(frame, lab, W / 2 - rw / 2 + 40, top + 30, o2); put(frame, pb, W / 2 + rw / 2 - 98, top + 27, o2)
    ripple(frame, W / 2, top + 58, t - 2.3)
    a2 = ease((t - 2.7) / .35)
    if a2 > 0: d.line([(W / 2, 935), (W / 2, 935 + 50 * a2)], fill=(190, 184, 172), width=6)
    # 3. app icon lands
    o3 = back((t - 2.9) / .5)
    if o3 > 0:
        put(frame, MARK_BIG, W / 2, 1010, min(1, o3 * 1.4), 'c', max(.2, o3))
        put(frame, B_(T['icon'], 34, INK, 600), W / 2, 1215, ease((t - 3.2) / .4), 'c')

def s3(frame, t):
    bg(frame, SOFT); progress(frame, 3, t); step_head(frame, 3, T['s3'], t)
    cw, rowh = 900, 150
    o = ease((t - .45) / .5)
    put(frame, card(cw, rowh * 4 + 40, 40, WHITE, LINE, True), W / 2, 470 + 40 * (1 - o) - 40, o, 'c')
    d = ImageDraw.Draw(frame)
    for i, (k, v) in enumerate(T['rows']):
        st = .9 + i * .55
        oi = ease((t - st) / .4)
        y = 490 + i * rowh + 20 * (1 - oi)
        if oi <= 0: continue
        if i: d.line([(W / 2 - cw / 2 + 40, 490 + i * rowh), (W / 2 + cw / 2 - 40, 490 + i * rowh)], fill=(236, 232, 224), width=2)
        kim = B_(k, 38, MUTED, 400)
        vim = H_(v, 46, INK) if not is_ar(v) else B_(v, 46, INK, 700)
        if AR:
            put(frame, kim, W / 2 + cw / 2 - 50, y + 48, oi, 'r'); put(frame, vim, W / 2 - cw / 2 + 50, y + 40, oi)
        else:
            put(frame, kim, W / 2 - cw / 2 + 50, y + 48, oi); put(frame, vim, W / 2 + cw / 2 - 50, y + 40, oi, 'r')
        ck = back((t - st - .3) / .35)
        if ck > 0:
            cx = (W / 2 - cw / 2 + 50 + kim.width + 40) if not AR else (W / 2 + cw / 2 - 50 - kim.width - 40)
            r = 16 * ck; cy = y + 75
            d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=GOLD)
    o2 = ease((t - 3.5) / .5)

def s4(frame, t):
    bg(frame, SOFT); progress(frame, 4, t); step_head(frame, 4, T['s4'], t)
    o = ease((t - .4) / .8)
    px = W / 2 + (-110 if not AR else 110)
    put(frame, TODAY, px, 440 + 260 * (1 - o), o, 'c')
    def sticker(txt, sub, fillc, tc, x, y, tt):
        p = back(tt / .45)
        if p <= 0: return
        a = H_(txt, 44, tc); b = B_(sub, 30, tc if tc == INK else (246, 228, 220), 500)
        w = max(a.width, b.width) + 64; h = a.height + b.height + 40
        im = card(w, h, 28, fillc, None, True).copy()
        im.alpha_composite(a, (40 + 32, 40 + 18)); im.alpha_composite(b, (40 + 32, 40 + 18 + a.height))
        im = im.rotate(-4 if not AR else 4, resample=Image.BICUBIC, expand=True)
        put(frame, im, x, y, min(1, p * 1.5), 'c', max(.3, p))
    sx = W - 240 if not AR else 240
    sticker(*T['st1'], GOLD + (255,), WHITE, sx, 640, t - 1.5)
    sticker(*T['st2'], WHITE + (255,), INK, sx + (20 if not AR else -20), 930, t - 2.4)

def s5(frame, t):
    bg(frame, INK)
    for i, wd in enumerate(T['end']):
        o = ease((t - .2 - i * .32) / .45)
        put(frame, H_(wd, 84, WHITE if i < 2 else GLOW), W / 2, 300 + i * 150 + 40 * (1 - o), o, 'c')
    o = back((t - 1.6) / .5)
    if o > 0:
        bw, bh = 560, 130
        im = card(bw, bh, 65, GOLD + (255,), None, False).copy()
        lab = H_(T['btn'], 44, WHITE); im.alpha_composite(lab, ((bw - lab.width) // 2, (bh - lab.height) // 2 + 2))
        put(frame, im, W / 2, 820, min(1, o * 1.5), 'c', max(.3, o))
    o2 = ease((t - 2.1) / .5)
    put(frame, B_(T['url'], 32, (168, 149, 141), 400), W / 2, 985, o2, 'c')
    o3 = ease((t - 2.6) / .6)
    by = B_(T['by'], 28, (168, 149, 141), 400)
    total = by.width + 16 + LOGO_W.width
    if AR:
        put(frame, LOGO_W, W / 2 - total / 2, 1170, o3); put(frame, by, W / 2 + total / 2, 1176, o3, 'r')
    else:
        put(frame, by, W / 2 - total / 2, 1176, o3); put(frame, LOGO_W, W / 2 + total / 2, 1170, o3, 'r')

SCENES = [(0.0, s0, INK), (3.2, s1, SOFT), (8.0, s2, SOFT), (13.4, s3, SOFT), (18.8, s4, SOFT), (25.0, s5, INK)]
TR = .5

def render(tt):
    idx = max(i for i, (s, _, _) in enumerate(SCENES) if s <= tt)
    s, fn, _ = SCENES[idx]
    frame = Image.new('RGBA', (W, H), SOFT + (255,))
    # the outgoing scene keeps playing until the wipe has covered it
    if idx > 0 and tt - s < TR:
        ps, pfn, _ = SCENES[idx - 1]
        pfn(frame, tt - ps)
        new = Image.new('RGBA', (W, H), SOFT + (255,)); fn(new, tt - s)
        p = eio((tt - s) / TR)
        top = int(H * (1 - p))
        if top < H:
            frame.paste(new.crop((0, top, W, H)), (0, top))
            if top > 0: ImageDraw.Draw(frame).rectangle((0, top - 10, W, top), fill=GOLD)
        return frame
    fn(frame, tt - s)
    return frame

if __name__ == '__main__':
    out = sys.argv[2]
    if len(sys.argv) > 3:
        render(float(sys.argv[4]) if len(sys.argv) > 4 else 27.5).convert('RGB').save(sys.argv[3], quality=88)
    if out == '-':
        sys.exit()
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-c:v', 'libx264', '-preset', 'slow', '-crf', '24', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-an', out]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)):
        pr.stdin.write(render(i / FPS).convert('RGB').tobytes())
    pr.stdin.close(); pr.wait()
    print('ok', out)

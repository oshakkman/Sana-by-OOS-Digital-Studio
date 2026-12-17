"""Builds the Sana guide: guide/index.html (EN) and guide/ar.html (AR).
With --pdf OUTDIR it also writes print versions (A4) as HTML, ready for WeasyPrint.
Edit the copy below, then run:  python3 guide/build.py
The setup videos live in guide/video/ and are made by guide/video.py."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
APP = '../'
import hashlib, pathlib
CSSV = hashlib.md5(pathlib.Path(__file__).with_name('guide.css').read_bytes()).hexdigest()[:8]
SITE = 'https://oshakkman.github.io/Sana-by-OOS-Digital-Studio/'

C = {
'en': dict(
  lang='en', dir='ltr', file='index.html', other='ar.html', priv='../privacy/',
  title='Sana · Your practice first. Then your content.',
  desc="Sana is Tara's studio on her phone: a daily practice, a weekly post plan, posts in her colours and website changes in one tap. Works offline.",
  switch='عربي', open='Open Sana',
  kick='tra.sana studio, on your phone',
  h1='Your practice first. Then your content.',
  sub='Sana checks in with you each morning, plans your week of posts, makes them in your colours, and sends website changes in one tap.',
  cta='Open Sana', watch='Watch the 30-second setup',
  chips=['Works offline', 'Your brand built in', 'Private'],
  st=('Box breath', '3 min, for you today'),
  facts=[('1', 'check-in each morning'), ('4', 'posts planned a week'), ('24h', 'for a website change')],
  vH='Set up in 30 seconds.', vS='Watch it once. Then do it on your iPhone.',
  steps=[('safari', 'Open the link in Safari', 'Or scan the code with your camera.'),
         ('share', 'Tap Share, then Add to Home Screen', 'Open it once online. After that it works offline.'),
         ('spark', 'Start with Today', 'Tap your energy and mood. Sana suggests a practice.'),
         ('list', 'Make a post and download it', 'Pick a format, add your photo, copy the caption.')],
  sH='Four tabs. Everything in one place.',
  screens=[('today', 'Today', 'How am I today?'), ('make', 'Make', 'What should I post?'),
           ('post', 'Post', 'In my colours.'), ('web', 'Website', 'Change my website.')],
  hH='Your week with Sana.',
  habit=[('Morning', 'Open Today. Breathe.'), ('Mon · Wed · Fri · Sat', 'Make the post. Download.'), ('After posting', 'Tap Posted in Plan.'), ('Website idea', 'Open Website. Send.')],
  pH='Nothing leaves your phone until you share it.', pS='No account. No server. No tracking.', pL='Privacy policy',
  fH='Ready?', fS='It takes 30 seconds.',
  by='brought to you by', legal='Sana is a planning and content tool. It is not medical advice.',
  pdf_scan='Scan to open Sana', pdf_watch='Scan to watch the 30-second setup', pdf_page='Sana guide'),
'ar': dict(
  lang='ar', dir='rtl', file='ar.html', other='./', priv='../privacy/ar.html',
  title='Sana · ممارستك أولاً، وبعدين محتواك',
  desc='Sana هو استوديو تارا على تلفونها: تمرين يومي، خطة بوستات للأسبوع، بوستات بألوانها، وتغييرات الموقع بضغطة. بيشتغل بدون إنترنت.',
  switch='English', open='افتحي Sana',
  kick='استوديو tra.sana، على تلفونك',
  h1='ممارستك أولاً. وبعدين محتواك.',
  sub='Sana بيسألك كل صبح كيف حاسّة، بيرتّب بوستات الأسبوع، بيعملها بألوانك، وبيبعث تغييرات الموقع بكبسة وحدة.',
  cta='افتحي Sana', watch='شوفي التجهيز بـ 30 ثانية',
  chips=['بيشتغل بدون إنترنت', 'هويّتك جاهزة فيه', 'خاص'],
  st=('Box breath', '3 دقايق، إلك اليوم'),
  facts=[('1', 'سؤال كل صبح'), ('4', 'بوستات بالأسبوع'), ('24h', 'لأي تغيير عالموقع')],
  vH='جهّزيه بـ 30 ثانية.', vS='شوفيه مرة، وبعدين اعمليها على الآيفون.',
  steps=[('safari', 'افتحي الرابط على Safari', 'أو امسحي الكود بكاميرا التلفون.'),
         ('share', 'اضغطي مشاركة، وضيفيه للشاشة الرئيسية', 'افتحيه مرة مع إنترنت، وبعدها بيشتغل بدونه.'),
         ('spark', 'ابدئي بـ Today', 'اختاري طاقتك ومزاجك، وSana بيقترح تمرين.'),
         ('list', 'اعملي بوست ونزّليه', 'اختاري الشكل، حطّي صورتك، وانسخي الكابشن.')],
  sH='أربع تبويبات. كل إشي بمكان واحد.',
  screens=[('today', 'Today', 'كيف حاسّة اليوم؟'), ('make', 'Make', 'شو أنزّل؟'),
           ('post', 'Post', 'جاهز بألواني.'), ('web', 'Website', 'بدّي أغيّر الموقع.')],
  hH='أسبوعك مع Sana.',
  habit=[('الصبح', 'افتحي <span class="lat">Today</span> وتنفّسي.'), ('4 أيام بالأسبوع', 'اعملي البوست ونزّليه.'), ('بعد النشر', 'من <span class="lat">Plan</span> اضغطي <span class="lat">Posted</span>.'), ('فكرة للموقع', 'من <span class="lat">Website</span> ابعتيها.')],
  pH='ولا إشي بيطلع من تلفونك إلا إذا شاركتيه.', pS='بدون حساب. بدون سيرفر. بدون تتبّع.', pL='سياسة الخصوصية',
  fH='جاهزة؟', fS='بياخد 30 ثانية.',
  by='من', legal='Sana أداة للتخطيط والمحتوى، ومش نصيحة طبية.',
  pdf_scan='امسحي الكود وافتحي Sana', pdf_watch='امسحي الكود وشوفي التجهيز بـ 30 ثانية', pdf_page='دليل <span class="bn">Sana</span>'),
}

ICON = {
 'safari': '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9.5"/><path d="M15.5 8.5l-2.2 4.8-4.8 2.2 2.2-4.8z"/></svg>',
 'share': '<svg viewBox="0 0 24 24"><path d="M8.5 9.5H6.5v11h11v-11h-2"/><path d="M12 3v11M8.5 6.5L12 3l3.5 3.5"/></svg>',
 'list': '<svg viewBox="0 0 24 24"><path d="M9 6.5h11M9 12h11M9 17.5h11"/><circle cx="4.5" cy="6.5" r="1"/><circle cx="4.5" cy="12" r="1"/><circle cx="4.5" cy="17.5" r="1"/></svg>',
 'spark': '<svg viewBox="0 0 24 24"><path d="M12 3v4M12 17v4M3 12h4M17 12h4M5.6 5.6l2.8 2.8M15.6 15.6l2.8 2.8M18.4 5.6l-2.8 2.8M8.4 15.6l-2.8 2.8"/></svg>',
 'play': '<svg viewBox="0 0 24 24"><path d="M8 5.5v13l10.5-6.5z" fill="currentColor" stroke="none"/></svg>',
 'arrow': '<svg viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 'lock': '<svg viewBox="0 0 24 24"><rect x="5" y="10.5" width="14" height="10" rx="2.5"/><path d="M8.5 10.5V7.5a3.5 3.5 0 017 0v3"/></svg>',
}

def dot(s):
    """Headlines end in a gold full stop."""
    if s.endswith('.'): return s[:-1] + '<i>.</i>'
    if s.endswith('?'): return s[:-1] + '<i>?</i>'
    if s.endswith('؟'): return s[:-1] + '<i>؟</i>'
    return s

FONTS = ('https://fonts.googleapis.com/css2?family=Merriweather:wght@700;900&family=Source+Sans+3:wght@400;600;700'
         '&family=IBM+Plex+Sans+Arabic:wght@400;600;700&display=swap')

def page(c):
    ar = c['lang'] == 'ar'
    chips = ''.join(f'<li>{x}</li>' for x in c['chips'])
    facts = ''.join(f'<li><b class="u">{a}</b><span>{b}</span></li>' for a, b in c['facts'])
    steps = ''.join(f'<li><span class="ic">{ICON[i]}</span><span class="n u">0{k+1}</span><div><h3>{h}</h3><p>{p}</p></div></li>'
                    for k, (i, h, p) in enumerate(c['steps']))
    screens = ''.join(f'<li><img class="shot" src="img/{s}.jpg" alt="{t}" loading="lazy" width="486" height="940"><span class="tag">{t}</span><h3>{q}</h3></li>'
                      for s, t, q in c['screens'])
    habit = ''.join(f'<li><span class="when">{w}</span><b>{h}</b></li>' for w, h in c['habit'])
    vid = f'video/setup-{c["lang"]}'
    me, other = ('ar', 'en') if ar else ('en', 'ar')
    redirect = "if(s==='en')location.replace('./');" if ar else "if(s==='ar'||(!s&&/^ar/i.test(navigator.language||'')))location.replace('ar.html');"
    arrow = f'<span class="arw">{ICON["arrow"]}</span>'
    return f'''<!DOCTYPE html>
<html lang="{c['lang']}" dir="{c['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{c['title']}</title>
<meta name="description" content="{c['desc']}">
<meta property="og:title" content="{c['title']}">
<meta property="og:description" content="{c['desc']}">
<meta property="og:image" content="{SITE}guide/{vid}.jpg">
<meta name="theme-color" content="#efebe9">
<link rel="icon" type="image/png" href="img/mark.png">
<link rel="alternate" hreflang="en" href="{SITE}guide/"><link rel="alternate" hreflang="ar" href="{SITE}guide/ar.html">
<script>try{{var s=localStorage.getItem('sana.lang');{redirect}}}catch(e){{}}</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONTS}" rel="stylesheet">
<link rel="stylesheet" href="guide.css?{CSSV}">
</head>
<body class="{me}">
<header class="top"><div class="wrap">
  <a class="brand" href="./"><img src="img/mark.png" alt=""><span class="bn">Sana</span></a>
  <nav><a class="lang" href="{c['other']}" data-lang="{other}" hreflang="{other}">{c['switch']}</a><a class="btn sm" href="{APP}">{c['open']}{arrow}</a></nav>
</div></header>

<main>
<section class="hero wrap">
  <div class="copy">
    <p class="kick">{c['kick']}</p>
    <h1>{dot(c['h1'])}</h1>
    <p class="sub">{c['sub']}</p>
    <div class="ctas"><a class="btn big" href="{APP}">{c['cta']}{arrow}</a><a class="play" href="#setup"><span>{ICON['play']}</span>{c['watch']}</a></div>
    <ul class="chips">{chips}</ul>
  </div>
  <div class="visual"><img class="shot" src="img/today.jpg" alt="Sana · Today" width="486" height="940"><div class="sticker"><b class="lat">{c['st'][0]}</b><span>{c['st'][1]}</span></div></div>
</section>

<section class="facts wrap"><ul>{facts}</ul></section>

<section class="setup" id="setup"><div class="wrap">
  <div class="vh"><h2>{dot(c['vH'])}</h2><p>{c['vS']}</p></div>
  <div class="vgrid">
    <div class="vbox"><video id="v" src="{vid}.mp4" poster="{vid}.jpg" playsinline muted controls preload="metadata" width="1080" height="1350"></video></div>
    <ol class="steps">{steps}</ol>
  </div>
  <p class="vcta"><a class="btn big gold" href="{APP}">{c['cta']}{arrow}</a></p>
</div></section>

<section class="screens wrap">
  <h2>{dot(c['sH'])}</h2>
  <ul>{screens}</ul>
</section>

<section class="habit wrap">
  <h2>{dot(c['hH'])}</h2>
  <ul>{habit}</ul>
  </section>

<section class="priv wrap"><div class="pbox">
  <span class="ic">{ICON['lock']}</span>
  <div><h2>{dot(c['pH'])}</h2><p>{c['pS']} <a href="{c['priv']}">{c['pL']}</a></p></div>
</div></section>

<section class="final wrap">
  <h2>{dot(c['fH'])}</h2><p>{c['fS']}</p>
  <a class="btn big" href="{APP}">{c['cta']}{arrow}</a>
</section>
</main>

<footer class="wrap">
  <p class="by">{c['by']} <img src="img/logo-black.png" alt="OOS"></p>
  <p class="legal">{c['legal']}</p>
  <p class="links"><a href="{c['priv']}">{c['pL']}</a><a href="{c['other']}" data-lang="{other}" hreflang="{other}">{c['switch']}</a></p>
</footer>

<script>
try{{localStorage.setItem('sana.lang','{me}')}}catch(e){{}}
document.querySelectorAll('[data-lang]').forEach(function(a){{a.addEventListener('click',function(){{try{{localStorage.setItem('sana.lang',a.dataset.lang)}}catch(e){{}}}})}});
var v=document.getElementById('v');
if('IntersectionObserver' in window&&v){{new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{var p=v.play();if(p&&p.catch)p.catch(function(){{}})}}else v.pause()}})}},{{threshold:.6}}).observe(v)}}
</script>
</body>
</html>
'''

# ---------- print version (A4, for WeasyPrint) ----------
def print_page(c, img, qr_app, qr_guide):
    # PDF renderers ignore CSS colours on inline icons, so spell them out
    ICON = {k: v.replace('<svg ', '<svg fill="none" stroke="#de8665" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" ') for k, v in globals()['ICON'].items()}
    def foot(n): return f'<div class="foot"><table><tr><td class="by">{c["by"]} <img src="{img}/logo-black.png"></td><td class="pn">{c["pdf_page"]} · <span class="ltr">0{n} / 03</span></td></tr></table></div>'
    facts = ''.join(f'<td><b class="u">{a}</b><span>{b}</span></td>' for a, b in c['facts'])
    chips = ''.join(f'<span class="chip">{x}</span>' for x in c['chips'])
    steps = ''.join(f'<tr><td class="ic">{ICON[i]}</td><td class="n u">0{k+1}</td><td class="tx"><h3>{h}</h3><p>{p}</p></td></tr>' for k, (i, h, p) in enumerate(c['steps']))
    habit = ''.join(f'<td><div class="hc"><span class="when">{w}</span><b>{h}</b></div></td>' for w, h in c['habit'])
    shots = ''.join(f'<td><img class="shot" src="{img}/{s}.jpg"><span class="tag">{t}</span><h3>{q}</h3></td>' for s, t, q in c['screens'])
    return f'''<!DOCTYPE html><html lang="{c['lang']}" dir="{c['dir']}"><head><meta charset="utf-8"><link rel="stylesheet" href="print.css"></head>
<body class="{c['lang']}">
<section class="pg p1">
  <div class="brand"><img src="{img}/mark.png"><span class="bn">Sana</span></div>
  <table class="hero"><tr><td class="copy">
    <p class="kick">{c['kick']}</p><h1>{dot(c['h1'])}</h1><p class="sub">{c['sub']}</p><div class="chips">{chips}</div>
  </td><td class="vis"><img class="shot" src="{img}/today.jpg"><div class="sticker"><b class="lat">{c['st'][0]}</b><span>{c['st'][1]}</span></div></td></tr></table>
  <table class="facts"><tr>{facts}</tr></table>
  <table class="qrrow"><tr><td class="q"><img src="{qr_app}"></td><td class="qt"><h3>{c['pdf_scan']}</h3><p class="url">oshakkman.github.io/Sana-by-OOS-Digital-Studio</p></td></tr></table>
  {foot(1)}
</section>
<section class="pg p2">
  <h2>{dot(c['vH'])}</h2>
  <table class="steps">{steps}</table>
  <table class="qrrow"><tr><td class="q"><img src="{qr_guide}"></td><td class="qt"><h3>{c['pdf_watch']}</h3><p class="url">oshakkman.github.io/Sana-by-OOS-Digital-Studio/guide</p></td></tr></table>
  <h2 class="h2b">{dot(c['hH'])}</h2>
  <table class="habit"><tr>{habit}</tr></table>
  {foot(2)}
</section>
<section class="pg p3">
  <h2>{dot(c['sH'])}</h2>
  <table class="shots"><tr>{shots}</tr></table>
  <div class="pbox"><table><tr><td class="ic">{ICON['lock']}</td><td><h3>{dot(c['pH'])}</h3><p>{c['pS']}</p></td></tr></table></div>
  <p class="legal">{c['legal']}</p>
  {foot(3)}
</section>
</body></html>'''

if __name__ == '__main__':
    for c in C.values():
        open(os.path.join(HERE, c['file']), 'w', encoding='utf-8').write(page(c))
    print('built', ', '.join(c['file'] for c in C.values()))
    if '--pdf' in sys.argv:
        out = sys.argv[sys.argv.index('--pdf') + 1]
        for c in C.values():
            open(os.path.join(out, f'print-{c["lang"]}.html'), 'w', encoding='utf-8').write(
                print_page(c, os.path.join(HERE, 'img'), os.path.join(out, 'qr-app.png'), os.path.join(out, f'qr-guide-{c["lang"]}.png')))
        print('print html in', out)

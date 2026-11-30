# Builds clone/thankupage.html: the conversion page every form redirects to (same path as on Wix).
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = open(os.path.join(ROOT, 'src', 'track.html'), encoding='utf-8').read()
WA = 'https://wa.me/972528344374'
html = f'''<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
{T}<meta name="robots" content="noindex,nofollow"><title>תודה! | KAI Events</title><link rel="canonical" href="https://www.kaiwedd.com/thankupage">
<style>
@font-face{{font-family:'Frank Ruhl Libre';font-weight:300;src:url(fonts/frank-ruhl-libre-hebrew-300-normal.woff2) format('woff2')}}
@font-face{{font-family:Assistant;font-weight:400;src:url(fonts/assistant-hebrew-400-normal.woff2) format('woff2')}}
@font-face{{font-family:Assistant;font-weight:500;src:url(fonts/assistant-hebrew-500-normal.woff2) format('woff2')}}
@font-face{{font-family:'Cormorant Garamond';font-weight:400;src:url(fonts/cormorant-garamond-latin-400-normal.woff2) format('woff2')}}
*{{box-sizing:border-box}}body{{margin:0;background:#fff;color:#5a5650;font:400 17px/1.7 Assistant,Arial,sans-serif}}
header{{height:80px;display:flex;align-items:center;justify-content:center;border-bottom:1px solid #eee6d8}}
header a{{font:400 26px/1 'Cormorant Garamond',serif;letter-spacing:.22em;color:#424242;text-decoration:none}}
main{{min-height:calc(100vh - 80px);display:flex;align-items:center;justify-content:center;background:#f0ede4;padding:64px 20px;text-align:center}}
.eb{{font:500 14px/1.4 Assistant,sans-serif;letter-spacing:.32em;color:#ceae7d}}
h1{{font:300 40px/1.25 'Frank Ruhl Libre',serif;color:#424242;margin:12px 0 16px}}
p{{max-width:520px;margin:0 auto 32px}}
.b{{display:flex;gap:12px;justify-content:center;flex-wrap:wrap}}
.b a{{display:inline-flex;align-items:center;height:44px;padding:0 26px;border-radius:40px;font:500 15px/1 Assistant,sans-serif;text-decoration:none;border:1px solid #ceae7d;background:#ceae7d;color:#fff}}
.b a.o{{background:transparent;border-color:#424242;color:#424242}}
@media(max-width:600px){{h1{{font-size:28px}}.b a{{height:40px;padding:0 20px;font-size:14px}}}}
</style></head><body><header><a href="./">KAI EVENTS</a></header>
<main><div><div class="eb">קיבלנו את הפרטים</div><h1>תודה! נחזור אליכם בקרוב</h1>
<p>הפנייה שלכם הגיעה אלינו. בדרך כלל אנחנו חוזרים תוך יום עסקים. רוצים לדבר כבר עכשיו? שלחו לנו הודעה.</p>
<div class="b"><a href="{WA}" target="_blank" rel="noopener">וואטסאפ</a><a class="o" href="./">חזרה לדף הבית</a></div></div></main></body></html>'''
open(os.path.join(ROOT, 'clone', 'thankupage.html'), 'w', encoding='utf-8').write(html)

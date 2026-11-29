#!/usr/bin/env python3
"""10 homepage design directions for KAI. Output: ../kaiwedd-site/mockups/*.html"""
import os, html
OUT = '/home/claude/kaiwedd-site/mockups'
os.makedirs(OUT, exist_ok=True)
e = html.escape
WA = 'https://wa.me/972528344374'

def u(i, w, h=None):
    m = f'cb7da2_{i}~mv2.jpg'
    if h: return f'https://static.wixstatic.com/media/{m}/v1/fill/w_{w},h_{h},al_c,q_80,enc_auto/k.jpg'
    return f'https://static.wixstatic.com/media/{m}/v1/fit/w_{w},h_{w},q_80,enc_auto/k.jpg'
def im(i, w, h, alt='', cls='', eager=False):
    return f'<img class="{cls}" src="{u(i,w,h)}" srcset="{u(i,w//2,h//2)} {w//2}w, {u(i,w,h)} {w}w" sizes="100vw" width="{w}" height="{h}" alt="{e(alt)}" {"fetchpriority=high" if eager else "loading=lazy"}>'

P = dict(beach='5696842646e54c50adb3041f05c7ee6c', cliff='51c15d92a7074a129a2dcdd264798fd8', arch='c7564c4223f0425fba329748f8294a2c',
 table='4c7c1b4ae7824e59bd47411a9f196c8d', candle='714c00c2ba224a239f172a663f9a65e8', fire='f88050d44061433e885bf1308a2b54f1',
 aerial='5a25f2cc89a0471485ef08916f1cb20b', island='8314fbb13efb4b86914e3ac377d62c2d', pool='6e64a57e7e36429981a3c10163ca798b',
 straw='91a959cc2c994b0abf5a44ce784cdc5b', bride='e923e38396c546f899e1c6932587aeb2', bw='0da820a56a534870b18af473064a0d36',
 wall='0cd023f996ec4fbe839895e39d551ac5', color='6500b0689ed04a3dac41219a20662ad5', walk='f9b00ae67aa54652a5cac8ba45fc3b6f',
 osher='ae2a79684c9a42d1bf8595f41dbeb5bc', michal='5b92f91dd28c4c569d7c19a7825296cc', lorene='d4f8718d7b9041f586938d564254a056',
 moriah='7c69f8cf64054e48b4f2972eaf269177', betty='c33635441df046f78a964644d834bd03', talya='6573f48f19ed433e8e6e8631df619627',
 gal='3fa3da7e48a045529dd9eb00afccb49a', tamar='deab291248f1439c8a91561d2d03de54', lee='6b1ba7767f834a33a3e1f92c5be9d045',
 cyhotel='f7f31101c93040c8a9ec41bbb3e3afa2', grhotel='6a4b95969f9549aa840fab32417396e3')

H1 = 'חולמים על חתונה מושלמת בחו"ל?'
LEAD = 'ברוכים הבאים ל-KAI WEDDING PLANNERS הבית שלכם לחתונה בלתי נשכחת מעבר לים.'
INTRO = 'אנו מתמחים בהפקת חתונות בלתי נשכחות במדינות כמו יוון, קפריסין, איטליה, צרפת ובכל מקום בעולם שבו אתם חולמים לחגוג את האהבה שלכם.'
QUOTE = 'התפקיד שלנו הוא להוביל וללוות אתכם לאירוע הגדול של חייכם. התפקיד שלכם הוא להיות רגועים ולהנות.'
ABOUT = 'המטרה העיקרית שאנו רואים לנגד עינינו היא יצירת אירוע מותאם אישית המביא לידי ביטוי את טעמם, סגנונם ואישיותם של לקוחותינו.'
INSP = 'בגלריות שלנו תמצאו את הרגעים המרגשים והמיוחדים ביותר שיצרנו עבור הזוגות שלנו.'
STEPS = [('הכרות', 'נלמד על החלומות שלכם, סגנון האירוע, מספר האורחים והתקציב.'), ('יעד ולוקיישן', 'נמליץ על יעדים ולוקיישנים – ריזורטים, וילות ומלונות בוטיק.'),
         ('תכנון וספקים', 'מבחירת המלון, דרך עיצוב ייחודי ועד בחירת הספקים.'), ('הפקה בפועל', 'הצוות שלנו נוכח לכל אורך החופשה, ואתם נהנים מכל רגע.')]
SERV = ['טקס חתונה', 'ספקים', 'מלונות', 'הפקה בפועל', 'כשרות']
DEST = [('יוון', P['osher'], '../greece.html'), ('קפריסין', P['cyhotel'], '../cyprus-hotels.html'), ('טוסקנה', P['lorene'], '../album11.html'), ('צרפת', P['tamar'], '../album17.html'), ('ישראל', P['gal'], '../galleries.html')]
WED = [('MICHAL & ILAN', 'קפריסין', P['michal'], '../album12.html'), ('MORIAH & DANIEL', 'יוון', P['moriah'], '../album18.html'), ('BETTY & BARAK', 'קפריסין', P['betty'], '../album16.html'), ('OSHER & NETANEL', 'יוון', P['osher'], '../album50.html')]
NAV = '<a href="../galleries.html">חתונות</a><a href="../greece.html">יוון</a><a href="../cyprus-hotels.html">קפריסין</a><a href="#contact">צור קשר</a>'
FORM = '''<form class="f" onsubmit="event.preventDefault();var d=new FormData(this),t=['פנייה מהאתר'];for(var p of d)if(p[1])t.push(p[0]+': '+p[1]);location.href='https://wa.me/972528344374?text='+encodeURIComponent(t.join('\\n'))">
<label>שם מלא<input name="שם" required autocomplete="name"></label><label>טלפון<input name="טלפון" type="tel" required autocomplete="tel"></label>
<label>יעד<select name="יעד"><option value="">עדיין לא החלטנו</option><option>יוון</option><option>קפריסין</option><option>איטליה</option><option>צרפת</option><option>ישראל</option></select></label>
<label>מועד משוער<input name="מועד" type="month"></label><button type="submit">שלח</button></form>'''
BASE = '''*{box-sizing:border-box;min-width:0}html{scroll-behavior:smooth}body{margin:0;overflow-x:clip}img{display:block;max-width:100%;height:auto}
a{color:inherit}.f{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px;align-items:end}.f label{display:grid;gap:6px;font-size:14px}
.f input,.f select{font:inherit;font-size:16px;min-height:48px;padding:10px 12px;border:1px solid currentColor;background:transparent;color:inherit;border-radius:0}
.f select option{color:#222}.f button{font:inherit;min-height:48px;cursor:pointer;border:0}
.mock{position:fixed;bottom:14px;left:14px;z-index:99;background:#111;color:#fff;font:13px/1 Arial;padding:10px 14px;border-radius:30px;text-decoration:none;opacity:.85}
@media(prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}'''

def page(n, name, font, css, body):
    doc = f'''<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>מוקאפ {n} – {name} | KAI</title><meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?{font}&display=swap" rel="stylesheet">
<style>{BASE}{css}</style></head><body>{body}<a class="mock" href="index.html">← כל המוקאפים</a></body></html>'''
    open(f'{OUT}/{n:02d}.html', 'w', encoding='utf-8').write(doc)

MOCKS = []
def mock(name, desc, ref, hero):
    def d(f): MOCKS.append((name, desc, ref, hero, f)); return f
    return d

# 1 ---------------------------------------------------------------
@mock('מגזין אופנה', 'סריף גדול, גריד של מגזין, הרבה אוויר. כמו כתבה בווג.', 'Calder Clark, Federica Beni', P['moriah'])
def m1(n, name):
    css = '''body{background:#fbfaf7;color:#1d1d1b;font:17px/1.7 Assistant}h1,h2,.serif{font-family:"Frank Ruhl Libre";font-weight:300}
header{display:flex;justify-content:space-between;align-items:center;padding:22px 5vw;border-bottom:1px solid #1d1d1b}header nav{display:flex;gap:24px;font-size:15px}header nav a{text-decoration:none}
.logo{font-family:"Frank Ruhl Libre";font-size:28px;letter-spacing:.2em}.mast{padding:4vw 5vw 3vw;display:grid;grid-template-columns:1fr 1fr;gap:5vw;align-items:center}
.mast h1{font-size:clamp(44px,7vw,104px);line-height:.98;margin:0}.mast p{font-size:19px;max-width:420px}.k{font-size:13px;letter-spacing:.2em;color:#8a8a84}
.mast img{aspect-ratio:4/5;max-height:78vh;object-fit:cover;width:100%}.row{display:grid;grid-template-columns:repeat(3,1fr);gap:2vw;padding:4vw 5vw;border-top:1px solid #1d1d1b}
.row a{text-decoration:none}.row img{aspect-ratio:4/5;object-fit:cover}.row h3{font-family:"Frank Ruhl Libre";font-weight:400;font-size:24px;margin:12px 0 0}
.quote{padding:9vw 12vw;text-align:center;font-family:"Frank Ruhl Libre";font-size:clamp(26px,3.6vw,50px);line-height:1.3;font-weight:300}
.duo{display:grid;grid-template-columns:1fr 1fr;gap:5vw;padding:0 5vw 6vw;align-items:center}.duo img{aspect-ratio:1;object-fit:cover}
ol{list-style:none;padding:0;margin:0;columns:2;column-gap:4vw}ol li{break-inside:avoid;border-top:1px solid #1d1d1b;padding:16px 0 20px}ol b{font-family:"Frank Ruhl Libre";font-size:24px;font-weight:400}
#contact{background:#1d1d1b;color:#fbfaf7;padding:7vw 5vw}#contact h2{font-size:clamp(36px,5vw,64px);margin:0 0 30px}.f button{background:#fbfaf7;color:#1d1d1b}
@media(max-width:760px){header nav{display:none}.mast,.duo{grid-template-columns:1fr}.row{grid-template-columns:1fr 1fr}.row a:last-child{display:none}ol{columns:1}}'''
    w = ''.join(f'<a href="{l}">{im(i,600,750,t)}<span class="k">{c}</span><h3>{t.title()}</h3></a>' for t, c, i, l in WED[:3])
    st = ''.join(f'<li><span class="k">0{k+1}</span><br><b>{a}</b><p>{b}</p></li>' for k, (a, b) in enumerate(STEPS))
    page(n, name, 'family=Frank+Ruhl+Libre:wght@300;400&family=Assistant:wght@300;400', css, f'''
<header><span class="logo">KAI</span><nav>{NAV}</nav></header>
<section class="mast"><div><span class="k">חתונות יעד · יוון · קפריסין · איטליה</span><h1>{H1}</h1><p>{LEAD}</p></div>{im(P['moriah'],900,1200,'זוג בחתונה ביוון',eager=True)}</section>
<section class="row">{w}</section>
<p class="quote">“{QUOTE}”</p>
<section class="duo">{im(P['table'],900,900,'שולחן חתונה')}<div><span class="k">איך זה עובד</span><h2 style="font-size:44px;margin:.2em 0 .6em">חתונה מעבר לים</h2><ol>{st}</ol></div></section>
<section id="contact"><h2>בואו נתחיל לתכנן.</h2>{FORM}</section>''')

# 2 ---------------------------------------------------------------
@mock('קולנועי', 'מסך מלא אחרי מסך מלא. כמעט בלי טקסט – רק תמונות שמספרות.', 'A Fox Event, Salt & Sea', P['beach'])
def m2(n, name):
    css = '''body{background:#000;color:#fff;font:17px/1.6 Heebo;font-weight:300}header{position:fixed;inset:0 0 auto;display:flex;justify-content:space-between;align-items:center;padding:20px 4vw;z-index:9;mix-blend-mode:difference}
header nav{display:flex;gap:22px}header nav a{text-decoration:none}.logo{font-weight:500;letter-spacing:.3em}
.sc{position:relative;height:100svh;overflow:hidden}.sc img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}.sc::after{content:"";position:absolute;inset:0;background:linear-gradient(0deg,rgba(0,0,0,.6),transparent 50%)}
.cap{position:absolute;z-index:1;bottom:8vh;right:4vw;left:4vw}.cap h1{font-size:clamp(40px,7vw,110px);font-weight:200;line-height:1;margin:0 0 16px}.cap h2{font-size:clamp(30px,5vw,72px);font-weight:200;margin:0}
.cap p{max-width:520px;opacity:.85}.btn{display:inline-block;border:1px solid #fff;padding:14px 30px;text-decoration:none;margin-top:10px}
.count{position:absolute;z-index:1;top:50%;left:4vw;font-size:13px;letter-spacing:.3em;writing-mode:vertical-rl}
#contact{padding:12vh 4vw;max-width:900px;margin:auto}#contact h2{font-size:clamp(34px,5vw,64px);font-weight:200}.f button{background:#fff;color:#000}
@media(max-width:700px){header nav a:not(:last-child){display:none}.count{display:none}}'''
    sc = [(P['cliff'], 'יוון', 'טקס על צוק מעל הים', '../greece.html'), (P['fire'], 'קפריסין', 'מסיבה עד הבוקר', '../cyprus-hotels.html'), (P['lorene'], 'טוסקנה', 'וילה בין כרמים', '../album11.html'), (P['wall'], 'רגעים', 'רק שניכם', '../galleries.html')]
    s = ''.join(f'<section class="sc">{im(i,1920,1080,t)}<span class="count">0{k+2} / 05</span><div class="cap"><h2>{c}</h2><p>{t}</p><a class="btn" href="{l}">לגלות</a></div></section>' for k, (i, c, t, l) in enumerate(sc))
    page(n, name, 'family=Heebo:wght@200;300;500', css, f'''
<header><span class="logo">KAI EVENTS</span><nav>{NAV}</nav></header>
<section class="sc">{im(P['beach'],1920,1080,'שדרת טקס בשקיעה',eager=True)}<span class="count">01 / 05</span><div class="cap"><h1>{H1}</h1><p>{LEAD}</p><a class="btn" href="#contact">צור קשר</a></div></section>
{s}<section id="contact"><h2>{QUOTE}</h2>{FORM}</section>''')

# 3 ---------------------------------------------------------------
@mock('ים תיכוני', 'לבן ותכלת אגאי, קשתות בהשראת יוון וקפריסין. שמשי ורגוע.', 'Voyage & Vow, Dream Weddings Mykonos', P['wall'])
def m3(n, name):
    css = '''body{background:#fff;color:#18324a;font:17px/1.7 Rubik;font-weight:300}h1,h2{font-family:"Suez One";font-weight:400;line-height:1.1}
header{display:flex;justify-content:space-between;align-items:center;padding:18px 5vw}header nav{display:flex;gap:22px}header nav a{text-decoration:none}.logo{font-family:"Suez One";font-size:26px;color:#1f5f8b}
.hero{display:grid;grid-template-columns:1fr 1fr;gap:4vw;align-items:center;padding:3vw 5vw 6vw}.hero h1{font-size:clamp(40px,5.4vw,76px);margin:0 0 18px;color:#1f5f8b}
.arch{border-radius:999px 999px 0 0;overflow:hidden;aspect-ratio:3/4}.arch img{width:100%;height:100%;object-fit:cover}
.btn{display:inline-block;background:#1f5f8b;color:#fff;padding:14px 30px;border-radius:40px;text-decoration:none}
.wave{background:#eaf3f8;padding:6vw 5vw}.dest{display:grid;grid-template-columns:repeat(5,1fr);gap:16px}.dest a{text-decoration:none;text-align:center}
.dest .arch{aspect-ratio:3/4.4}.dest b{display:block;font-family:"Suez One";font-weight:400;font-size:22px;margin-top:10px;color:#1f5f8b}
.steps{display:grid;grid-template-columns:repeat(4,1fr);gap:24px;padding:6vw 5vw}.steps div{background:#f6fafc;border-radius:24px;padding:26px}.steps b{font-family:"Suez One";font-weight:400;font-size:24px;color:#1f5f8b}
.q{text-align:center;padding:0 10vw 6vw;font-family:"Suez One";font-size:clamp(24px,3vw,38px);color:#1f5f8b}
#contact{background:#1f5f8b;color:#fff;padding:6vw 5vw;border-radius:40px 40px 0 0}.f button{background:#fff;color:#1f5f8b;border-radius:40px}.f input,.f select{border-radius:14px}
@media(max-width:760px){header nav{display:none}.hero{grid-template-columns:1fr}.dest{grid-template-columns:repeat(2,1fr)}.dest a:last-child{grid-column:span 2}.steps{grid-template-columns:1fr 1fr}}'''
    d = ''.join(f'<a href="{l}"><div class="arch">{im(i,500,730,c)}</div><b>{c}</b></a>' for c, i, l in DEST)
    st = ''.join(f'<div><b>{a}</b><p>{b}</p></div>' for a, b in STEPS)
    page(n, name, 'family=Suez+One&family=Rubik:wght@300;400', css, f'''
<header><span class="logo">KAI EVENTS</span><nav>{NAV}</nav></header>
<section class="hero"><div><h1>{H1}</h1><p>{LEAD}</p><p>{INTRO}</p><a class="btn" href="#contact">בואו נדבר</a></div><div class="arch">{im(P['wall'],900,1200,'זוג על חומה מול הים',eager=True)}</div></section>
<section class="wave"><h2 style="text-align:center;font-size:44px;color:#1f5f8b;margin-top:0">איפה תתחתנו?</h2><div class="dest">{d}</div></section>
<section class="steps">{st}</section><p class="q">{QUOTE}</p>
<section id="contact"><h2 style="font-size:40px;margin-top:0">בוא נדבר</h2>{FORM}</section>''')

# 4 ---------------------------------------------------------------
@mock('שוויצרי מינימליסטי', 'שחור-לבן, גריד קשוח, מספרים גדולים. מאופק ויוקרתי.', 'Mandy Scott, Emma Joy', P['bw'])
def m4(n, name):
    css = '''body{background:#fff;color:#000;font:16px/1.55 Heebo}header{display:grid;grid-template-columns:repeat(12,1fr);gap:16px;padding:20px 3vw;border-bottom:2px solid #000}
.logo{grid-column:span 3;font-weight:800;font-size:20px}header nav{grid-column:5/-1;display:flex;justify-content:space-between}header nav a{text-decoration:none;font-weight:500}
.g{display:grid;grid-template-columns:repeat(12,1fr);gap:16px;padding:0 3vw}h1{grid-column:1/9;font-size:clamp(46px,8vw,128px);font-weight:800;line-height:.92;letter-spacing:-.03em;margin:4vw 0}
.hi{grid-column:1/-1;aspect-ratio:21/9;object-fit:cover;width:100%;filter:grayscale(1)}.lead{grid-column:1/6;font-size:22px;font-weight:500;margin:3vw 0}.intro{grid-column:7/-1;margin:3vw 0}
.n{grid-column:span 3;border-top:2px solid #000;padding-top:12px}.n i{font-style:normal;font-size:72px;font-weight:800;line-height:1}.n b{display:block;font-size:20px;margin:8px 0}
.w{grid-column:span 4}.w img{aspect-ratio:1;object-fit:cover;filter:grayscale(1);transition:filter .4s}.w a:hover img{filter:none}.w a{text-decoration:none;font-weight:700}
.sp{height:6vw;grid-column:1/-1}#contact{background:#000;color:#fff;padding:5vw 3vw;margin-top:6vw}#contact h2{font-size:clamp(40px,6vw,90px);font-weight:800;margin:0 0 30px;letter-spacing:-.02em}
.f button{background:#fff;color:#000;font-weight:700}
@media(max-width:760px){header nav{display:none}h1,.lead,.intro,.hi{grid-column:1/-1}.n{grid-column:span 6}.w{grid-column:span 6}.w:last-child{display:none}}'''
    st = ''.join(f'<div class="n"><i>0{k+1}</i><b>{a}</b><p>{b}</p></div>' for k, (a, b) in enumerate(STEPS))
    w = ''.join(f'<div class="w"><a href="{l}">{im(i,700,700,t)}<p>{t} — {c}</p></a></div>' for t, c, i, l in WED[:3])
    page(n, name, 'family=Heebo:wght@400;500;700;800', css, f'''
<header><span class="logo">KAI EVENTS</span><nav>{NAV}</nav></header>
<div class="g"><h1>{H1}</h1>{im(P['bw'],1920,820,'זוג בשחור לבן',cls='hi',eager=True)}<p class="lead">{LEAD}</p><p class="intro">{INTRO}</p>
<div class="sp"></div>{st}<div class="sp"></div>{w}</div>
<section id="contact"><h2>בוא נדבר.</h2>{FORM}</section>''')

# 5 ---------------------------------------------------------------
@mock('קונסיירז׳ יעדים', 'היעדים במרכז: בוחרים מדינה ומתחילים. מספרים, כרטיסי "לתכנן כאן".', 'Wedded Wonderland Concierge', P['island'])
def m5(n, name):
    css = '''body{background:#f4f2ee;color:#222;font:17px/1.6 Assistant}h1,h2{font-family:Bellefair;font-weight:400;line-height:1.1}
header{display:flex;justify-content:space-between;align-items:center;padding:18px 4vw;background:#f4f2ee;position:sticky;top:0;z-index:5}header nav{display:flex;gap:22px}header nav a{text-decoration:none}.logo{font-family:Bellefair;font-size:28px}
.hero{position:relative;height:78vh;min-height:520px;margin:0 4vw;border-radius:6px;overflow:hidden;color:#fff}.hero img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.hero::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,.05),rgba(0,0,0,.5))}.hero div{position:absolute;z-index:1;top:50%;right:5vw;transform:translateY(-50%);max-width:560px}
.hero h1{font-size:clamp(42px,5.6vw,80px);margin:0 0 14px}.pick{display:flex;flex-wrap:wrap;gap:8px;margin-top:20px}.pick a{background:#fff;color:#222;padding:12px 20px;border-radius:30px;text-decoration:none}
.stats{display:grid;grid-template-columns:repeat(4,1fr);text-align:center;padding:4vw;gap:16px}.stats b{display:block;font-family:Bellefair;font-size:46px;font-weight:400}.stats span{color:#777}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;padding:0 4vw 5vw}.c{background:#fff;border-radius:6px;overflow:hidden}.c img{aspect-ratio:4/3;object-fit:cover}
.c div{padding:20px 22px 24px}.c h3{font-family:Bellefair;font-weight:400;font-size:30px;margin:0}.c small{color:#777}.c a.go{display:inline-block;margin-top:12px;border-bottom:1px solid;text-decoration:none}
#contact{background:#222;color:#fff;margin:0 4vw 4vw;border-radius:6px;padding:5vw}.f button{background:#fff;color:#222;border-radius:30px}
@media(max-width:760px){header nav{display:none}.stats{grid-template-columns:1fr 1fr}.cards{grid-template-columns:1fr}.hero{margin:0}}'''
    cards = [('יוון', 'חופים, איים ומלונות פרטיים', P['grhotel'], '../greece.html'), ('קפריסין', 'חוף, כפר הררי או ספא', P['cyhotel'], '../cyprus-hotels.html'), ('איטליה', 'וילות בטוסקנה', P['lorene'], '../album11.html'), ('צרפת', 'שאטו כפרי', P['tamar'], '../album17.html'), ('ישראל', 'חתונות בארץ', P['gal'], '../galleries.html'), ('בכל מקום בעולם', 'ספרו לנו על החלום', P['island'], '#contact')]
    c = ''.join(f'<article class="c">{im(i,700,525,t)}<div><h3>{t}</h3><small>{s}</small><br><a class="go" href="{l}">לתכנן כאן ←</a></div></article>' for t, s, i, l in cards)
    page(n, name, 'family=Bellefair&family=Assistant:wght@400;600', css, f'''
<header><span class="logo">KAI EVENTS</span><nav>{NAV}</nav></header>
<section class="hero">{im(P['island'],1920,1100,'אי ביוון ממעוף הציפור',eager=True)}<div><h1>{H1}</h1><p>{LEAD}</p><div class="pick"><a href="../greece.html">יוון</a><a href="../cyprus-hotels.html">קפריסין</a><a href="../album11.html">איטליה</a><a href="../album17.html">צרפת</a></div></div></section>
<section class="stats"><div><b>5</b><span>מדינות</span></div><div><b>12</b><span>מלונות נבחרים</span></div><div><b>[ ]</b><span>חתונות שהפקנו</span></div><div><b>[ ]</b><span>שנות ניסיון</span></div></section>
<section class="cards">{c}</section>
<section id="contact"><h2 style="font-size:46px;margin-top:0">בוא נדבר</h2><p>{QUOTE}</p>{FORM}</section>''')

# 6 ---------------------------------------------------------------
@mock('מותג אישי – נועם', 'השם שלך בגדול, פנייה אישית בגוף ראשון, חתימה. אנשים קונים מאנשים.', 'Marcy Blum, Modern Rebel', P['walk'])
def m6(n, name):
    css = '''body{background:#fff;color:#262626;font:18px/1.7 "Noto Sans Hebrew";font-weight:300}h1,h2{font-family:"Bellefair";font-weight:400}
header{display:flex;justify-content:space-between;align-items:center;padding:20px 5vw}header nav{display:flex;gap:24px}header nav a{text-decoration:none}.logo{font-size:15px;letter-spacing:.3em}
.big{font-family:Bellefair;font-size:clamp(70px,16vw,240px);line-height:.85;text-align:center;margin:3vw 0 0;letter-spacing:-.01em}.sub{text-align:center;letter-spacing:.3em;font-size:14px;color:#888;margin:14px 0 4vw}
.strip{display:grid;grid-template-columns:1fr 1.4fr 1fr;gap:12px;padding:0 5vw}.strip img{height:62vh;width:100%;object-fit:cover}
.letter{max-width:720px;margin:7vw auto;padding:0 5vw}.letter h2{font-size:clamp(34px,4vw,54px);margin:0 0 20px}.sig{font-family:"Amatic SC";font-size:48px;margin-top:10px}
.photo-slot{border:1px dashed #bbb;aspect-ratio:1;display:grid;place-items:center;color:#999;font-size:15px;max-width:260px;margin:0 auto 24px;border-radius:50%}
.w{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;padding:0 5vw 6vw}.w a{text-decoration:none;font-size:14px}.w img{aspect-ratio:3/4;object-fit:cover}
#contact{background:#f3f1ee;padding:6vw 5vw;text-align:center}#contact .f{max-width:900px;margin:auto;text-align:right}.f button{background:#262626;color:#fff}
@media(max-width:760px){header nav{display:none}.strip{grid-template-columns:1fr}.strip img{height:auto;aspect-ratio:4/5}.strip img:not(:nth-child(2)){display:none}.w{grid-template-columns:1fr 1fr}}'''
    w = ''.join(f'<a href="{l}">{im(i,500,670,t)}<p>{t}<br>{c}</p></a>' for t, c, i, l in WED)
    page(n, name, 'family=Bellefair&family=Noto+Sans+Hebrew:wght@300;400&family=Amatic+SC:wght@700', css, f'''
<header><span class="logo">KAI EVENTS</span><nav>{NAV}</nav></header>
<h1 class="big">נועם סלח</h1><p class="sub">מפיק חתונות בחו"ל · KAI EVENTS</p>
<section class="strip">{im(P['walk'],600,900,'כלה מובילה את החתן')}{im(P['beach'],900,900,'שדרת טקס בשקיעה',eager=True)}{im(P['color'],600,900,'זוג בין פרחים')}</section>
<section class="letter"><div class="photo-slot">כאן התמונה שלך</div><h2>{H1}</h2><p>{LEAD}</p><p>{INTRO}</p><p>{QUOTE}</p><div class="sig">נועם</div></section>
<section class="w">{w}</section>
<section id="contact"><h2 style="font-size:44px;margin-top:0">בוא נדבר</h2>{FORM}</section>''')

# 7 ---------------------------------------------------------------
@mock('מסך מפוצל', 'צד אחד תמונה שנשארת במקום, הצד השני גולל סיפור. כמו בית אופנה.', 'Mountain Weddings, אתרי אופנה', P['arch'])
def m7(n, name):
    css = '''body{background:#fff;color:#1c1c1c;font:17px/1.7 Assistant}h1,h2{font-family:"David Libre";font-weight:400;line-height:1.15}
.split{display:grid;grid-template-columns:1fr 1fr}.pin{position:sticky;top:0;height:100svh}.pin img{width:100%;height:100%;object-fit:cover}
.scroll{padding:0 6vw}header{display:flex;justify-content:space-between;align-items:center;padding:24px 0;border-bottom:1px solid #ddd}header nav{display:flex;gap:18px;font-size:15px}header nav a{text-decoration:none}
.logo{letter-spacing:.25em;font-size:14px}.blk{min-height:90svh;display:flex;flex-direction:column;justify-content:center;border-bottom:1px solid #eee;padding:8vh 0}
.blk h1{font-size:clamp(40px,4.6vw,70px);margin:0 0 18px}.blk h2{font-size:clamp(32px,3.4vw,50px);margin:0 0 18px}.k{font-size:13px;letter-spacing:.2em;color:#999}
.mini{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:20px}.mini img{aspect-ratio:4/5;object-fit:cover}.mini a{text-decoration:none;font-size:14px}
.list{list-style:none;padding:0;margin:0}.list li{display:flex;justify-content:space-between;padding:16px 0;border-bottom:1px solid #eee;font-family:"David Libre";font-size:24px}
.btn{display:inline-block;background:#1c1c1c;color:#fff;padding:14px 28px;text-decoration:none;align-self:flex-start;margin-top:10px}.f{color:#1c1c1c}.f button{background:#1c1c1c;color:#fff}
@media(max-width:860px){.split{grid-template-columns:1fr}.pin{position:relative;height:60svh}.blk{min-height:0}}'''
    mini = ''.join(f'<a href="{l}">{im(i,500,625,t)}<p>{t} · {c}</p></a>' for t, c, i, l in WED[:4])
    li = ''.join(f'<li><span>{s}</span><span class="k">0{k+1}</span></li>' for k, s in enumerate(SERV))
    page(n, name, 'family=David+Libre&family=Assistant:wght@400;600', css, f'''
<div class="split"><div class="pin">{im(P['arch'],1200,1600,'קשתות זהב ונברשות מול הים',eager=True)}</div>
<div class="scroll"><header><span class="logo">KAI EVENTS</span><nav>{NAV}</nav></header>
<section class="blk"><span class="k">חתונות יעד</span><h1>{H1}</h1><p>{LEAD}</p><a class="btn" href="#contact">צור קשר</a></section>
<section class="blk"><span class="k">חתונות אמיתיות</span><h2>מחפשים השראה?</h2><p>{INSP}</p><div class="mini">{mini}</div></section>
<section class="blk"><span class="k">מה אנחנו עושים</span><h2>השירותים שאנו מציעים</h2><ul class="list">{li}</ul></section>
<section class="blk"><span class="k">עלינו</span><h2>“{QUOTE}”</h2><p>{ABOUT}</p></section>
<section class="blk" id="contact"><span class="k">צור קשר</span><h2>בוא נדבר</h2>{FORM}</section></div></div>''')

# 8 ---------------------------------------------------------------
@mock('שעת זהב', 'גוונים חמים של חול וזית, תחושה של שקיעה ונופש. רך ומזמין.', 'Oak & Olive, Pocketful of Dreams', P['straw'])
def m8(n, name):
    css = '''body{background:#f3ece2;color:#3b3a2f;font:17px/1.75 Alef}h1,h2{font-family:"Karantina";font-weight:400;line-height:.95;letter-spacing:.01em}
header{display:flex;justify-content:space-between;align-items:center;padding:18px 5vw}header nav{display:flex;gap:22px}header nav a{text-decoration:none}.logo{font-family:Karantina;font-size:34px}
.hero{position:relative;margin:0 5vw;height:82vh;border-radius:220px 220px 16px 16px;overflow:hidden}.hero img{width:100%;height:100%;object-fit:cover}
.hero div{position:absolute;bottom:0;inset-inline:0;padding:5vw;background:linear-gradient(0deg,rgba(40,35,20,.75),transparent);color:#fff8ee;text-align:center}
.hero h1{font-size:clamp(54px,8vw,120px);margin:0}.olive{color:#5d6b3f}
.intro{max-width:760px;margin:6vw auto;text-align:center;font-size:20px;padding:0 5vw}
.dest{display:flex;gap:16px;overflow-x:auto;scroll-snap-type:x mandatory;padding:0 5vw 5vw}.dest a{flex:0 0 min(320px,75vw);scroll-snap-align:start;text-decoration:none}
.dest img{aspect-ratio:3/4;object-fit:cover;border-radius:160px 160px 10px 10px}.dest b{font-family:Karantina;font-size:40px;font-weight:400}
.band{background:#5d6b3f;color:#f3ece2;padding:6vw 5vw;display:grid;grid-template-columns:repeat(4,1fr);gap:28px}.band b{font-family:Karantina;font-size:40px;font-weight:400;display:block}
#contact{padding:6vw 5vw;max-width:1000px;margin:auto}#contact h2{font-size:80px;margin:0 0 20px}.f button{background:#5d6b3f;color:#fff}
@media(max-width:760px){header nav{display:none}.band{grid-template-columns:1fr 1fr}.hero{border-radius:140px 140px 12px 12px;margin:0 3vw}}'''
    d = ''.join(f'<a href="{l}">{im(i,640,850,c)}<b>{c}</b></a>' for c, i, l in DEST)
    st = ''.join(f'<div><b>{a}</b>{b}</div>' for a, b in STEPS)
    page(n, name, 'family=Karantina&family=Alef', css, f'''
<header><span class="logo">KAI EVENTS</span><nav>{NAV}</nav></header>
<section class="hero">{im(P['straw'],1600,1100,'ארוחת חתונה על החוף תחת שמשיות קש',eager=True)}<div><h1>{H1}</h1><p>{LEAD}</p></div></section>
<p class="intro">{INTRO}</p>
<section class="dest">{d}</section>
<section class="band">{st}</section>
<section id="contact"><h2 class="olive">בוא נדבר</h2><p>{QUOTE}</p>{FORM}</section>''')

# 9 ---------------------------------------------------------------
@mock('קולאז׳ הזמנה', 'תמונות בשכבות כמו אלבום או הזמנה לחתונה. אישי, חם וקצת שובב.', 'Dairing Events, Wren & Ivy', P['color'])
def m9(n, name):
    css = '''body{background:#fdfcfa;color:#2a2a2a;font:17px/1.7 Rubik;font-weight:300}h1,h2{font-family:"Secular One";font-weight:400;line-height:1.05}
header{display:flex;justify-content:space-between;align-items:center;padding:18px 5vw}header nav{display:flex;gap:22px}header nav a{text-decoration:none}.logo{font-family:"Secular One";font-size:24px}
.hero{display:grid;grid-template-columns:1fr 1fr;gap:3vw;align-items:center;padding:3vw 5vw 7vw}.hero h1{font-size:clamp(42px,5.4vw,82px);margin:0 0 14px}
.hand{font-family:"Amatic SC";font-size:40px;color:#b07a5a;font-weight:700}
.stack{position:relative;height:min(70vw,640px)}.stack figure{position:absolute;margin:0;background:#fff;padding:10px 10px 36px;box-shadow:0 12px 30px rgba(0,0,0,.12)}
.stack figure img{width:100%;aspect-ratio:4/5;object-fit:cover}.stack figcaption{font-family:"Amatic SC";font-size:24px;text-align:center;font-weight:700}
.p1{width:48%;top:0;right:4%;transform:rotate(-5deg)}.p2{width:44%;top:18%;left:2%;transform:rotate(6deg)}.p3{width:40%;bottom:0;right:22%;transform:rotate(-1deg)}
.tiles{display:grid;grid-template-columns:repeat(4,1fr);gap:20px;padding:0 5vw 6vw}.tiles a{text-decoration:none;background:#fff;padding:8px 8px 20px;box-shadow:0 8px 20px rgba(0,0,0,.08)}
.tiles a:nth-child(odd){transform:rotate(-1.5deg)}.tiles a:nth-child(even){transform:rotate(1.5deg)}.tiles img{aspect-ratio:1;object-fit:cover}
.tiles b{display:block;text-align:center;font-family:"Amatic SC";font-size:28px}
#contact{background:#2a2a2a;color:#fff;padding:6vw 5vw}.f button{background:#fff;color:#2a2a2a}
@media(max-width:760px){header nav{display:none}.hero{grid-template-columns:1fr}.stack{height:110vw}.tiles{grid-template-columns:1fr 1fr}}'''
    t = ''.join(f'<a href="{l}">{im(i,500,500,t)}<b>{t.title()} · {c}</b></a>' for t, c, i, l in WED)
    page(n, name, 'family=Secular+One&family=Rubik:wght@300;400&family=Amatic+SC:wght@700', css, f'''
<header><span class="logo">KAI EVENTS</span><nav>{NAV}</nav></header>
<section class="hero"><div><span class="hand">אמרו כן מעבר לים</span><h1>{H1}</h1><p>{LEAD}</p><p>{INTRO}</p></div>
<div class="stack"><figure class="p1">{im(P['color'],600,750,'זוג בין פרחים',eager=True)}<figcaption>ישראל</figcaption></figure><figure class="p2">{im(P['michal'],600,750,'מיכל ואילן')}<figcaption>קפריסין</figcaption></figure><figure class="p3">{im(P['moriah'],600,750,'מוריה ודניאל')}<figcaption>יוון</figcaption></figure></div></section>
<h2 style="text-align:center;font-size:48px">החתונות שלנו</h2><section class="tiles">{t}</section>
<section id="contact"><h2 style="font-size:46px;margin-top:0">בוא נדבר</h2>{FORM}</section>''')

# 10 --------------------------------------------------------------
@mock('לילה יוקרתי', 'רקע כהה עם נגיעות שמפניה, תמונות לילה, אורות וזיקוקים. דרמטי ויוקרתי.', 'Colin Cowie, David Stark', P['fire'])
def m10(n, name):
    css = '''body{background:#0f0f10;color:#e9e4da;font:17px/1.7 Heebo;font-weight:300}h1,h2{font-family:"Frank Ruhl Libre";font-weight:300;line-height:1.1;color:#f5efe2}
.gold{color:#c9b38a}header{position:absolute;inset:0 0 auto;z-index:5;display:flex;justify-content:space-between;align-items:center;padding:24px 5vw}header nav{display:flex;gap:26px}header nav a{text-decoration:none}
.logo{font-family:"Frank Ruhl Libre";letter-spacing:.3em}.hero{position:relative;height:100svh;overflow:hidden}.hero img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.75}
.hero div{position:absolute;z-index:1;inset:auto 5vw 10vh;max-width:760px}.hero h1{font-size:clamp(44px,6.4vw,96px);margin:0 0 16px}
.btn{display:inline-block;border:1px solid #c9b38a;color:#c9b38a;padding:14px 30px;text-decoration:none;margin-top:12px}.btn:hover{background:#c9b38a;color:#0f0f10}
.duo{display:grid;grid-template-columns:1fr 1fr;gap:5vw;align-items:center;padding:8vw 5vw}.duo img{aspect-ratio:4/5;object-fit:cover}
.g{display:grid;grid-template-columns:2fr 1fr 1fr;grid-auto-rows:28vw;gap:8px;padding:0 5vw 6vw}.g a{overflow:hidden;position:relative;text-decoration:none}.g a:first-child{grid-row:span 2}
.g img{width:100%;height:100%;object-fit:cover;transition:transform .8s}.g a:hover img{transform:scale(1.05)}.g span{position:absolute;bottom:12px;right:14px;color:#fff;font-size:14px;letter-spacing:.1em}
.line{border:0;border-top:1px solid #333;margin:0 5vw}.q{text-align:center;padding:8vw 12vw;font-family:"Frank Ruhl Libre";font-size:clamp(26px,3.4vw,46px);line-height:1.35}
#contact{padding:6vw 5vw;border-top:1px solid #333}.f input,.f select{border-color:#555}.f button{background:#c9b38a;color:#0f0f10}
@media(max-width:760px){header nav{display:none}.duo{grid-template-columns:1fr}.g{grid-template-columns:1fr 1fr;grid-auto-rows:44vw}.g a:first-child{grid-column:span 2;grid-row:auto}}'''
    g = ''.join(f'<a href="{l}">{im(i,800,800,t)}<span>{t} · {c}</span></a>' for t, c, i, l in [('קפריסין', 'לילה', P['pool'], '../cyprus-hotels.html')] + [(a, b, c, d) for a, b, c, d in WED])
    page(n, name, 'family=Frank+Ruhl+Libre:wght@300;400&family=Heebo:wght@300;400', css, f'''
<header><span class="logo">KAI EVENTS</span><nav>{NAV}</nav></header>
<section class="hero">{im(P['fire'],1920,1080,'זיקוקים מעל זוג בחתונה',eager=True)}<div><span class="gold">KAI WEDDING PLANNERS</span><h1>{H1}</h1><p>{LEAD}</p><a class="btn" href="#contact">צור קשר</a></div></section>
<section class="duo"><div><span class="gold">עלינו</span><h2 style="font-size:46px">חתונה מעבר לים</h2><p>{INTRO}</p><p>{ABOUT}</p></div>{im(P['candle'],800,1000,'נרות ופרחים מול הים')}</section>
<section class="g">{g}</section><hr class="line"><p class="q">“{QUOTE}”</p>
<section id="contact"><h2 style="font-size:46px;margin-top:0">בוא נדבר</h2>{FORM}</section>''')

for k, (name, desc, ref, hero, f) in enumerate(MOCKS, 1):
    f(k, name)

cards = ''.join(f'''<a class="c" href="{k:02d}.html"><img src="{u(h,700,480)}" alt="" loading="lazy"><div><span>{k:02d}</span><h2>{e(n)}</h2><p>{e(d)}</p><small>השראה: {e(r)}</small></div></a>''' for k, (n, d, r, h, f) in enumerate(MOCKS, 1))
open(f'{OUT}/index.html', 'w', encoding='utf-8').write(f'''<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>10 כיווני עיצוב | KAI</title><meta name="robots" content="noindex"><link href="https://fonts.googleapis.com/css2?family=Assistant:wght@300;400;600&display=swap" rel="stylesheet">
<style>*{{box-sizing:border-box}}body{{margin:0;background:#f4f4f2;color:#222;font:16px/1.6 Assistant}}header{{padding:48px 5vw 24px}}h1{{font-weight:300;font-size:clamp(34px,4vw,52px);margin:0}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:20px;padding:0 5vw 60px}}.c{{background:#fff;text-decoration:none;color:inherit;display:block;transition:transform .2s}}.c:hover{{transform:translateY(-3px)}}
.c img{{width:100%;aspect-ratio:16/11;object-fit:cover;display:block}}.c div{{padding:16px 20px 22px}}.c span{{color:#999;font-size:14px}}.c h2{{font-weight:400;margin:2px 0 6px;font-size:26px}}.c p{{margin:0 0 8px}}.c small{{color:#888}}</style></head>
<body><header><h1>10 כיווני עיצוב לדף הבית של KAI</h1><p>כל מוקאפ עם התמונות והטקסטים שלכם. פתחו, גללו, ובדקו גם בטלפון – ואז ספרו לי איזה כיוון (או שילוב) אהבתם.</p></header>
<section class="grid">{cards}</section></body></html>''')
print(len(MOCKS), 'mockups')

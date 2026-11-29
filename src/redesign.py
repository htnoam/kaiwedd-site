#!/usr/bin/env python3
"""Builds the four homepage concepts into redesign/. Run: python3 src/redesign.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from redesign_data import *

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'redesign')


def nav_links():
    return ('<a href="#weddings">החתונות שלנו</a><a href="#destinations">יעדים</a>'
            '<a href="#process">התהליך</a><a href="#about">אודות</a>')


def header(cls=''):
    return f'''<header class="hdr {cls}"><div class="hdr-in">
<a class="logo" href="#top" aria-label="KAI – דף הבית" dir="ltr"><span class="logo-k">KAI</span><span class="logo-s">Event Planners</span></a>
<nav class="nav" id="nav" aria-label="ניווט ראשי">{nav_links()}<a class="nav-cta" href="#contact">בואו נדבר</a></nav>
<button class="menu-btn" aria-controls="nav" aria-expanded="false" aria-label="תפריט"><span></span><span></span></button>
</div></header>'''


def footer(cls=''):
    return f'''<footer class="ftr {cls}"><div class="ftr-in">
<div class="ftr-brand" dir="ltr"><span class="logo-k">KAI</span><span class="logo-s">Event Planners</span></div>
<p class="ftr-line">הפקת חתונות בחו"ל · קפריסין · יוון · איטליה · צרפת</p>
<nav class="ftr-nav" aria-label="קישורים">{nav_links()}<a href="#contact">צור קשר</a></nav>
<div class="ftr-social"><a href="{WA}" rel="noopener">WhatsApp</a><a href="{IG}" rel="noopener">Instagram</a><a href="mailto:{MAIL}">אימייל</a></div>
<p class="ftr-copy">© KAI Event Planners · תל אביב</p></div></footer>'''


# ------------------------------------------------------------------ 1. EDITORIAL ELEGANCE
def editorial():
    F = 'family=Frank+Ruhl+Libre:wght@300;400;500&family=Assistant:wght@300;400;600&family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400'
    css = '''
:root{--bg:#FAF8F4;--ink:#1D1B19;--mute:#6B655E;--line:#DCD6CC;--acc:#7A5C48}
body{background:var(--bg);color:var(--ink);font:300 18px/1.75 Assistant,system-ui,sans-serif}
h1,h2,h3{font-family:"Frank Ruhl Libre",serif;font-weight:300;margin:0;line-height:1.15}
.lat{font-family:"Cormorant Garamond",serif;font-style:italic;font-weight:400}
.wrap{width:min(1240px,100% - 48px);margin-inline:auto}
.hdr{position:sticky;top:0;z-index:50;background:rgba(250,248,244,.94);backdrop-filter:blur(6px);border-bottom:1px solid var(--line)}
.hdr-in{width:min(1240px,100% - 48px);margin:auto;display:flex;align-items:center;justify-content:space-between;height:76px}
.logo{text-decoration:none;display:flex;flex-direction:column;align-items:center;line-height:1}
.logo-k{font:500 30px/1 "Cormorant Garamond",serif;letter-spacing:.32em;margin-right:-.32em}
.logo-s{font:400 10px/1 Assistant,sans-serif;letter-spacing:.34em;text-transform:uppercase;margin-top:5px;color:var(--mute)}
.nav{display:flex;gap:34px;align-items:center}.nav a{text-decoration:none;font-size:16px;font-weight:400}
.nav a:hover{color:var(--acc)}
.nav-cta{border-bottom:1px solid var(--ink);padding-bottom:2px}
.menu-btn{display:none}
.hero{padding:72px 0 96px}
.hero-grid{display:grid;grid-template-columns:5fr 7fr;gap:56px;align-items:end}
.kicker{font-size:13px;letter-spacing:.26em;text-transform:uppercase;color:var(--mute);display:block;margin-bottom:26px}
.hero h1{font-size:clamp(44px,5.6vw,84px);letter-spacing:-.01em}
.hero p{font-size:20px;color:var(--mute);max-width:30ch;margin:28px 0 36px}
.btn{display:inline-block;background:var(--ink);color:var(--bg);text-decoration:none;padding:17px 34px;font-size:16px;letter-spacing:.04em;border:1px solid var(--ink)}
.btn:hover{background:transparent;color:var(--ink)}
.txt-link{font-size:16px;margin-inline-start:26px;text-decoration:none;border-bottom:1px solid var(--line)}
.hero-imgs{display:grid;grid-template-columns:1.25fr 1fr;gap:16px;align-items:end}
.hero-imgs img{width:100%;object-fit:cover}.hero-imgs .a{aspect-ratio:4/5}.hero-imgs .b{aspect-ratio:3/4;margin-bottom:64px}
.cap{font-size:13px;color:var(--mute);margin-top:10px;letter-spacing:.04em}
.sec{padding:110px 0;border-top:1px solid var(--line)}
.sec-h{display:grid;grid-template-columns:140px 1fr;gap:24px;margin-bottom:56px;align-items:baseline}
.num{font:400 15px "Cormorant Garamond",serif;color:var(--mute);letter-spacing:.1em}
.sec-h h2{font-size:clamp(34px,3.6vw,54px)}
.intro{display:grid;grid-template-columns:140px 1fr 1fr;gap:24px}
.intro .big{font:300 clamp(24px,2.4vw,34px)/1.5 "Frank Ruhl Libre",serif;grid-column:2/4;margin:0 0 30px}
.intro p{margin:0;color:#3A3632}.intro .p2{grid-column:2}.intro .p3{grid-column:3}
.dest{display:grid;grid-template-columns:1fr 1fr;gap:48px}
.dest a{text-decoration:none;display:block}.dest img{aspect-ratio:4/5;width:100%;object-fit:cover;transition:transform 1.2s ease}
.dest .ph{overflow:hidden}.dest a:hover img{transform:scale(1.03)}
.dest h3{font-size:40px;margin:24px 0 10px}.dest p{color:var(--mute);margin:0 0 14px;max-width:46ch}
.more{color:var(--ink);font-size:15px;letter-spacing:.06em;border-bottom:1px solid var(--ink)}
.also{margin-top:46px;color:var(--mute);font-size:16px}
.wed{display:grid;grid-template-columns:repeat(12,1fr);gap:28px 24px}
.wed a{text-decoration:none;display:block}.wed img{width:100%;object-fit:cover}
.wed a:nth-child(1){grid-column:1/8}.wed a:nth-child(1) img{aspect-ratio:3/2}
.wed a:nth-child(2){grid-column:8/13;margin-top:120px}.wed a:nth-child(2) img{aspect-ratio:4/5}
.wed a:nth-child(3){grid-column:1/5}.wed a:nth-child(3) img{aspect-ratio:4/5}
.wed a:nth-child(4){grid-column:5/13;margin-top:60px}.wed a:nth-child(4) img{aspect-ratio:16/10}
.wed a:nth-child(5){grid-column:2/7}.wed a:nth-child(5) img{aspect-ratio:1}
.wed a:nth-child(6){grid-column:7/12;margin-top:80px}.wed a:nth-child(6) img{aspect-ratio:4/5}
.wed h3{font:400 24px/1.2 "Cormorant Garamond",serif;letter-spacing:.04em;margin:16px 0 2px}.wed span{font-size:14px;color:var(--mute)}
.all{margin-top:64px;text-align:center}
.steps{display:grid;grid-template-columns:repeat(4,1fr);gap:0;counter-reset:s;border-top:1px solid var(--ink)}
.steps li{list-style:none;padding:28px 0 0 28px;counter-increment:s}
.steps li::before{content:"0" counter(s);font:400 15px "Cormorant Garamond",serif;color:var(--mute);display:block;margin-bottom:18px}
.steps h3{font-size:26px;margin-bottom:12px}.steps p{margin:0;font-size:16px;color:#3A3632}
.quote{padding:130px 0;text-align:center;background:#F1EDE6}
.quote blockquote{margin:0 auto;max-width:900px;font:300 clamp(26px,3vw,40px)/1.5 "Frank Ruhl Libre",serif}
.quote .ph-note{display:inline-block;margin-top:26px;font-size:13px;letter-spacing:.08em;color:var(--acc);border:1px dashed var(--acc);padding:6px 12px}
.about{display:grid;grid-template-columns:5fr 6fr;gap:80px;align-items:center}
.about img{width:100%;aspect-ratio:4/5;object-fit:cover}
.about h2{font-size:clamp(32px,3.2vw,48px);margin-bottom:24px}.about p{color:#3A3632}
.contact{display:grid;grid-template-columns:4fr 6fr;gap:80px}
.contact h2{font-size:clamp(36px,4vw,60px);margin-bottom:20px}.contact p{color:var(--mute)}
.wa{display:inline-flex;gap:10px;align-items:center;margin-top:20px;text-decoration:none;border-bottom:1px solid var(--line);padding-bottom:4px}
.lead{display:grid;grid-template-columns:1fr 1fr;gap:26px 28px}
.lead label{display:flex;flex-direction:column;gap:6px;font-size:14px;color:var(--mute)}.lead .wide{grid-column:1/-1}
.lead input,.lead textarea{font:inherit;font-size:18px;color:var(--ink);background:transparent;border:0;border-bottom:1px solid #BDB5AA;padding:8px 0;border-radius:0}
.lead input:focus,.lead textarea:focus{outline:0;border-color:var(--ink)}
.lead button{grid-column:1/-1;justify-self:start;font:inherit;font-size:16px;background:var(--ink);color:var(--bg);border:0;padding:18px 48px;cursor:pointer;letter-spacing:.04em}
.msg{grid-column:1/-1;margin:0;min-height:1.5em;color:var(--acc)}
.ftr{border-top:1px solid var(--line);padding:70px 0 40px;text-align:center}
.ftr-in{width:min(1240px,100% - 48px);margin:auto}.ftr-brand{display:inline-flex;flex-direction:column;align-items:center}
.ftr-line{color:var(--mute);margin:18px 0 26px}.ftr-nav,.ftr-social{display:flex;justify-content:center;gap:28px;flex-wrap:wrap;margin-bottom:16px}
.ftr a{text-decoration:none;font-size:16px}.ftr-copy{font-size:14px;color:var(--mute);margin-top:30px}
@media (max-width:900px){
 body{font-size:17px}
 .nav{position:fixed;inset:76px 0 auto 0;background:var(--bg);flex-direction:column;gap:0;padding:12px 24px 28px;border-bottom:1px solid var(--line);
  transform:translateY(-130%);transition:transform .35s ease;z-index:40}
 .nav a{padding:16px 0;border-bottom:1px solid var(--line);width:100%;font-size:20px;font-family:"Frank Ruhl Libre",serif}
 .nav-cta{border-bottom:1px solid var(--line)!important}
 .nav-open .nav{transform:none}
 .menu-btn{display:flex;flex-direction:column;gap:7px;background:none;border:0;padding:12px;cursor:pointer}
 .menu-btn span{width:26px;height:1px;background:var(--ink);transition:.3s}
 .nav-open .menu-btn span:first-child{transform:translateY(4px) rotate(45deg)}.nav-open .menu-btn span:last-child{transform:translateY(-4px) rotate(-45deg)}
 .hero{padding:0 0 64px}.hero-grid{grid-template-columns:1fr;gap:34px}.hero-imgs{order:-1;grid-template-columns:1fr;margin-inline:-24px}.hero-imgs figure+figure{display:none}.hero-imgs .a{aspect-ratio:4/3}.hero-imgs .cap{padding-inline:24px}
 .sec{padding:76px 0}.sec-h{grid-template-columns:1fr;gap:8px;margin-bottom:36px}
 .intro{grid-template-columns:1fr}.intro .big,.intro .p2,.intro .p3{grid-column:auto}.intro p+p{margin-top:16px}
 .dest{grid-template-columns:1fr;gap:56px}.dest h3{font-size:34px}
 .wed{grid-template-columns:1fr 1fr;gap:28px 16px}.wed a{grid-column:auto!important;margin-top:0!important}
 .wed a:nth-child(1),.wed a:nth-child(4){grid-column:1/-1!important}.wed img{aspect-ratio:4/5!important}
 .wed a:nth-child(1) img,.wed a:nth-child(4) img{aspect-ratio:3/2!important}.wed h3{font-size:20px}
 .steps{grid-template-columns:1fr 1fr;gap:34px 20px}.steps li{padding:24px 0 0}
 .quote{padding:90px 0}.about,.contact{grid-template-columns:1fr;gap:40px}
 .lead{grid-template-columns:1fr}.lead button{justify-self:stretch}}
@media (max-width:520px){.steps{grid-template-columns:1fr}.txt-link{display:block;margin:20px 0 0}}
'''
    albums = ''.join(f'<a class="rv" href="{l}">{pic(i, 900, 700 if n in (0, 3) else 1100, nm + " – " + pl, sizes="(max-width:900px) 100vw,55vw")}'
                     f'<h3 dir="ltr">{nm}</h3><span>{pl}</span></a>' for n, (nm, pl, i, l) in enumerate(ALBUMS))
    dest = ''.join(f'<a class="rv" href="{l}"><div class="ph">{pic(i, 900, 1125, n, sizes="(max-width:900px) 100vw,50vw")}</div>'
                   f'<h3>{n}</h3><p>{t}</p><span class="more">לגלות את {n}</span></a>' for k, n, i, t, l in DEST)
    steps = ''.join(f'<li class="rv"><h3>{t}</h3><p>{d}</p></li>' for t, d in STEPS)
    body = f'''{header()}
<main id="main"><span id="top"></span>
<section class="hero"><div class="wrap hero-grid">
<div><span class="kicker" dir="ltr">Destination Weddings · Cyprus · Greece</span>
<h1>{H1}</h1><p>{LEAD}</p>
<a class="btn" href="#contact">בואו נדבר</a><a class="txt-link" href="#weddings">לחתונות שלנו</a></div>
<div class="hero-imgs"><figure style="margin:0">{pic(HERO, 900, 1125, 'שדרת טקס חתונה מול הים בשקיעה', 'a', True, '(max-width:900px) 60vw,32vw')}
<figcaption class="cap">טקס על קו המים</figcaption></figure>
<figure style="margin:0">{pic('d0b87fc1deee4eb293f1df03e343af9e', 700, 933, 'מפרץ ביוון בשעת ערב', 'b', True, '(max-width:900px) 40vw,24vw')}
<figcaption class="cap">יוון, בשעת ערב</figcaption></figure></div></div></section>

<section class="sec"><div class="wrap intro rv"><span class="num">01</span>
<p class="big">{INTRO[0]}</p><p class="p2">{INTRO[1]}</p><p class="p3">{INTRO[2]}</p></div></section>

<section class="sec" id="destinations"><div class="wrap"><div class="sec-h"><span class="num">02 — יעדים</span><h2>איפה תתחתנו?</h2></div>
<div class="dest">{dest}</div><p class="also">הפקנו חתונות גם באיטליה, בצרפת ובישראל – ונשמח ללוות אתכם לכל יעד שתבחרו.</p></div></section>

<section class="sec" id="weddings"><div class="wrap"><div class="sec-h"><span class="num">03 — תיק עבודות</span><h2>חתונות שהפקנו</h2></div>
<div class="wed">{albums}</div><p class="all"><a class="more" href="{LIVE}/galleries">לכל החתונות</a></p></div></section>

<section class="sec" id="process"><div class="wrap"><div class="sec-h"><span class="num">04 — התהליך</span><h2>מהשיחה הראשונה ועד הרגע הגדול</h2></div>
<ol class="steps" style="padding:0;margin:0">{steps}</ol></div></section>

<section class="quote"><div class="wrap rv"><blockquote>״{TESTI_NOTE}״</blockquote>
<span class="ph-note">טקסט זמני – יוחלף בהמלצה אמיתית</span></div></section>

<section class="sec" id="about"><div class="wrap about">{pic('0c655c7fc57942b49cf21247d4ab7dc5', 800, 1000, 'טבעות נישואין על שולחן עץ', 'rv', sizes='(max-width:900px) 100vw,45vw')}
<div class="rv"><span class="num">05 — אודות</span><h2 style="margin-top:14px">הבית שלכם לחתונה מעבר לים</h2>
<p>{INTRO[1]}</p><p>{INTRO[2]}</p></div></div></section>

<section class="sec" id="contact"><div class="wrap contact"><div class="rv"><span class="num">06</span>
<h2 style="margin-top:14px">בואו נדבר</h2><p>רוצים לשמוע עוד על חתונה בחו"ל? השאירו פרטים ונחזור אליכם בהקדם.</p>
<a class="wa" href="{WA}" rel="noopener">{WA_ICON}<span>או כתבו לנו בוואטסאפ</span></a></div>
{form('f-editorial')}</div></section></main>
{footer()}'''
    return page('redesign-1-editorial', 'Editorial Elegance', F, css, body)


# ------------------------------------------------------------------ 2. MEDITERRANEAN MINIMALISM
def mediterranean():
    F = 'family=Bellefair&family=Heebo:wght@300;400;500'
    css = '''
:root{--bg:#F3EEE6;--paper:#FBF9F5;--ink:#2B2A27;--mute:#77716A;--sea:#4F6A6E;--line:#DED6CA}
body{background:var(--bg);color:var(--ink);font:300 18px/1.8 Heebo,system-ui,sans-serif}
h1,h2,h3{font-family:Bellefair,serif;font-weight:400;margin:0;line-height:1.2}
.wrap{width:min(1180px,100% - 48px);margin-inline:auto}
.hdr{position:fixed;inset:0 0 auto;z-index:50;transition:background .4s,color .4s;color:#fff}
.hdr.solid{background:rgba(243,238,230,.96);color:var(--ink);box-shadow:0 1px 0 var(--line)}
.hdr-in{width:min(1180px,100% - 48px);margin:auto;display:flex;align-items:center;justify-content:space-between;height:80px}
.logo{text-decoration:none;display:flex;align-items:baseline;gap:12px}
.logo-k{font:400 30px/1 Bellefair,serif;letter-spacing:.28em}.logo-s{font:400 11px Heebo;letter-spacing:.3em;text-transform:uppercase;opacity:.8}
.nav{display:flex;gap:32px;align-items:center}.nav a{text-decoration:none;font-size:16px;font-weight:400}
.nav-cta{border:1px solid currentColor;padding:10px 22px}
.menu-btn{display:none}
.hero{position:relative;height:100svh;min-height:600px;color:#fff;display:flex;align-items:flex-end}
.hero img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.hero::after{content:"";position:absolute;inset:0;background:linear-gradient(to top,rgba(20,20,18,.68),rgba(20,20,18,.18) 62%,rgba(20,20,18,.38))}
.hero-in{position:relative;z-index:2;width:min(1180px,100% - 48px);margin:0 auto 90px}
.hero h1{font-size:clamp(42px,5.4vw,78px);max-width:16ch}
.hero p{font-size:20px;max-width:36ch;margin:18px 0 32px;opacity:.95}
.btn{display:inline-block;text-decoration:none;font-size:16px;padding:16px 34px;background:var(--paper);color:var(--ink);letter-spacing:.03em}
.btn.ghost{background:transparent;color:inherit;border:1px solid currentColor;margin-inline-start:12px}
.sec{padding:120px 0}.center{text-align:center}
.eyebrow{display:block;font-size:13px;letter-spacing:.24em;text-transform:uppercase;color:var(--sea);margin-bottom:18px}
.sec h2{font-size:clamp(34px,3.6vw,52px)}
.intro p{font-size:clamp(20px,1.9vw,25px);line-height:1.8;max-width:42ch;margin:30px auto 0;color:#4A4743}
.places{display:flex;justify-content:center;gap:42px;margin-top:44px;font:400 20px Bellefair,serif;color:var(--mute);flex-wrap:wrap}
.dest{display:grid;grid-template-columns:1fr 1fr;min-height:90vh}
.dest a{position:relative;display:block;overflow:hidden;color:#fff;text-decoration:none}
.dest img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform 1.4s ease}
.dest a:hover img{transform:scale(1.04)}
.dest a::after{content:"";position:absolute;inset:0;background:linear-gradient(to top,rgba(0,0,0,.5),transparent 50%)}
.dest .t{position:absolute;inset:auto 0 0 0;z-index:2;padding:48px}
.dest h3{font-size:clamp(40px,4vw,60px)}.dest p{max-width:40ch;margin:10px 0 18px;font-size:17px}
.dest .lnk{font-size:15px;letter-spacing:.08em;border-bottom:1px solid rgba(255,255,255,.7);padding-bottom:3px}
.wed{display:grid;grid-template-columns:repeat(3,1fr);gap:56px 32px;margin-top:64px}
.wed a{text-decoration:none}.wed img{width:100%;aspect-ratio:4/5;object-fit:cover}
.wed a:nth-child(3n+2){margin-top:70px}
.wed h3{font-size:26px;margin-top:20px;letter-spacing:.03em}.wed span{color:var(--mute);font-size:15px}
.paper{background:var(--paper)}
.steps{display:grid;grid-template-columns:repeat(4,1fr);gap:40px;margin:64px 0 0;padding:0}
.steps li{list-style:none;border-top:1px solid var(--line);padding-top:26px}
.steps b{display:block;font:400 15px Heebo;color:var(--sea);letter-spacing:.2em;margin-bottom:12px}
.steps h3{font-size:28px;margin-bottom:10px}.steps p{margin:0;font-size:16px;color:#55514C}
.split{display:grid;grid-template-columns:1fr 1fr;gap:96px;align-items:center}
.split img{width:100%;aspect-ratio:4/5;object-fit:cover}
.split h2{margin-bottom:22px}.split p{color:#55514C}
.quote{padding:120px 0;text-align:center}
.quote blockquote{font:400 clamp(26px,2.8vw,38px)/1.5 Bellefair,serif;margin:0 auto;max-width:820px}
.quote small{display:block;margin-top:22px;font-size:13px;color:var(--sea);letter-spacing:.1em}
.contact{background:#E9E2D7}
.contact-in{display:grid;grid-template-columns:5fr 6fr;gap:80px}
.contact h2{margin-bottom:18px}.contact p{color:#55514C}
.wa{display:inline-flex;align-items:center;gap:10px;margin-top:16px;text-decoration:none;font-weight:400}
.lead{display:grid;grid-template-columns:1fr 1fr;gap:18px;background:var(--paper);padding:44px}
.lead label{display:flex;flex-direction:column;gap:6px;font-size:14px;color:var(--mute)}.lead .wide{grid-column:1/-1}
.lead input,.lead textarea{font:inherit;font-size:17px;color:var(--ink);background:#fff;border:1px solid var(--line);padding:13px 14px;border-radius:0}
.lead input:focus,.lead textarea:focus{outline:2px solid var(--sea);outline-offset:-1px}
.lead button{grid-column:1/-1;font:inherit;font-size:17px;font-weight:400;background:var(--sea);color:#fff;border:0;padding:17px;cursor:pointer;letter-spacing:.04em}
.lead button:hover{background:#3F575A}
.msg{grid-column:1/-1;margin:0;min-height:1.4em;color:var(--sea)}
.ftr{padding:80px 0 46px;text-align:center;background:var(--bg)}
.ftr-in{width:min(1180px,100% - 48px);margin:auto}.ftr-brand{display:inline-flex;gap:12px;align-items:baseline}
.ftr-line{color:var(--mute);margin:16px 0 28px}.ftr-nav,.ftr-social{display:flex;justify-content:center;gap:28px;flex-wrap:wrap;margin-bottom:14px}
.ftr a{text-decoration:none}.ftr-copy{color:var(--mute);font-size:14px;margin-top:30px}
@media (max-width:900px){
 .hdr{color:var(--ink);background:rgba(243,238,230,.96)}.hdr-in{height:66px}.logo-s{display:none}
 .nav{position:fixed;inset:66px 0 0 0;background:var(--bg);flex-direction:column;justify-content:center;gap:22px;opacity:0;visibility:hidden;transition:.35s}
 .nav a{font:400 30px Bellefair,serif}.nav-cta{font-size:20px!important;padding:12px 30px}
 .nav-open .nav{opacity:1;visibility:visible}
 .menu-btn{display:flex;flex-direction:column;gap:7px;background:none;border:0;padding:12px;cursor:pointer}
 .menu-btn span{width:26px;height:1px;background:var(--ink);transition:.3s}
 .nav-open .menu-btn span:first-child{transform:translateY(4px) rotate(45deg)}.nav-open .menu-btn span:last-child{transform:translateY(-4px) rotate(-45deg)}
 .hero{height:88svh;min-height:520px}.hero-in{margin-bottom:56px}.btn.ghost{margin:12px 0 0}
 .sec{padding:80px 0}.dest{grid-template-columns:1fr;min-height:0}.dest a{aspect-ratio:4/5}.dest .t{padding:28px}
 .wed{grid-template-columns:1fr 1fr;gap:34px 14px}.wed a:nth-child(3n+2){margin-top:0}.wed h3{font-size:21px}
 .steps{grid-template-columns:1fr 1fr;gap:30px 20px}.split{grid-template-columns:1fr;gap:40px}
 .contact-in{grid-template-columns:1fr;gap:36px}.lead{grid-template-columns:1fr;padding:26px 20px}}
@media (max-width:520px){.steps{grid-template-columns:1fr}.places{gap:22px;font-size:18px}}
'''
    dest = ''.join(f'<a href="{l}">{pic(i, 1000, 1250, n, sizes="(max-width:900px) 100vw,50vw")}<div class="t"><h3>{n}</h3><p>{t}</p>'
                   f'<span class="lnk">למלונות ולחתונות</span></div></a>' for k, n, i, t, l in DEST)
    albums = ''.join(f'<a class="rv" href="{l}">{pic(i, 700, 875, nm, sizes="(max-width:900px) 50vw,33vw")}<h3 dir="ltr">{nm}</h3><span>{pl}</span></a>'
                     for nm, pl, i, l in ALBUMS)
    steps = ''.join(f'<li class="rv"><b>0{n}</b><h3>{t}</h3><p>{d}</p></li>' for n, (t, d) in enumerate(STEPS, 1))
    body = f'''{header()}
<main id="main"><span id="top"></span>
<section class="hero">{pic('d0b87fc1deee4eb293f1df03e343af9e', 1920, 1080, 'מפרץ ים תיכוני בשעת ערב', '', True, '100vw')}
<div class="hero-in"><h1>{H1}</h1><p>{LEAD}</p><a class="btn" href="#contact">בואו נדבר</a><a class="btn ghost" href="#weddings">לחתונות שלנו</a></div></section>
<section class="sec center"><div class="wrap intro rv"><span class="eyebrow">חתונות ביעד</span><h2>חתונה שמרגישה כמו חופשה</h2>
<p>{INTRO[0]}</p><div class="places"><span>קפריסין</span><span>יוון</span><span>איטליה</span><span>צרפת</span></div></div></section>
<section id="destinations" class="dest">{dest}</section>
<section class="sec" id="weddings"><div class="wrap"><div class="center rv"><span class="eyebrow">תיק עבודות</span><h2>חתונות שהפקנו</h2></div>
<div class="wed">{albums}</div><p class="center" style="margin-top:56px"><a class="btn ghost" style="margin:0" href="{LIVE}/galleries">לכל החתונות</a></p></div></section>
<section class="sec paper" id="process"><div class="wrap"><div class="center rv"><span class="eyebrow">התהליך</span><h2>ארבעה צעדים, אפס דאגות</h2></div><ol class="steps">{steps}</ol></div></section>
<section class="sec" id="about"><div class="wrap split">{pic('ddce088cfe3f45aab9f80e3101c87d86', 800, 1000, 'חוף עם שמשיות קש', 'rv', sizes='(max-width:900px) 100vw,50vw')}
<div class="rv"><span class="eyebrow">אודות</span><h2>מקומיים, מנוסים, איתכם עד הסוף</h2><p>{INTRO[1]}</p><p>{INTRO[2]}</p></div></div></section>
<section class="quote paper"><div class="wrap rv"><blockquote>״{TESTI_NOTE}״</blockquote><small>טקסט זמני – יוחלף בהמלצה אמיתית</small></div></section>
<section class="sec contact" id="contact"><div class="wrap contact-in"><div class="rv"><span class="eyebrow">צרו קשר</span><h2>בואו נדבר</h2>
<p>רוצים לשמוע עוד על חתונה בחו"ל? השאירו פרטים ונחזור אליכם בהקדם.</p><a class="wa" href="{WA}" rel="noopener">{WA_ICON} WhatsApp</a></div>{form('f-med')}</div></section></main>
{footer()}'''
    js = "var h=document.querySelector('.hdr');function s(){h.classList.toggle('solid',scrollY>40)}addEventListener('scroll',s,{passive:true});s();"
    return page('redesign-2-mediterranean', 'Mediterranean Minimalism', F, css, body, js)


# ------------------------------------------------------------------ 3. MODERN BESPOKE
def bespoke():
    F = 'family=Assistant:wght@300;400;600;700&family=Frank+Ruhl+Libre:wght@400'
    css = '''
:root{--bg:#FFFFFF;--ink:#161616;--mute:#6E6E6E;--line:#E4E4E4;--stone:#EFEDEA}
body{background:var(--bg);color:var(--ink);font:400 18px/1.7 Assistant,system-ui,sans-serif}
h1,h2,h3{margin:0;font-weight:600;letter-spacing:-.01em;line-height:1.1}
.wrap{width:min(1320px,100% - 48px);margin-inline:auto}
.hdr{position:sticky;top:0;z-index:50;background:#fff;border-bottom:1px solid var(--line)}
.hdr-in{width:min(1320px,100% - 48px);margin:auto;display:flex;align-items:center;justify-content:space-between;height:72px}
.logo{text-decoration:none;display:flex;align-items:center;gap:14px}
.logo-k{font:700 26px/1 Assistant;letter-spacing:.22em}.logo-s{font:400 11px Assistant;letter-spacing:.24em;text-transform:uppercase;color:var(--mute);border-inline-start:1px solid var(--line);padding-inline-start:14px}
.nav{display:flex;gap:36px;align-items:center}.nav a{text-decoration:none;font-size:16px}
.nav a:not(.nav-cta){position:relative}.nav a:not(.nav-cta)::after{content:"";position:absolute;inset:auto 0 -4px;height:1px;background:var(--ink);transform:scaleX(0);transition:transform .3s}
.nav a:hover::after{transform:scaleX(1)}
.nav-cta{background:var(--ink);color:#fff;padding:11px 22px;font-weight:600}
.menu-btn{display:none}
.hero{display:grid;grid-template-columns:1fr 1fr;min-height:calc(100svh - 72px)}
.hero-t{display:flex;flex-direction:column;justify-content:space-between;padding:72px 48px 56px}
.hero h1{font-size:clamp(46px,5.4vw,92px);font-weight:700;letter-spacing:-.02em}
.hero p{font-size:21px;color:var(--mute);max-width:32ch;margin:28px 0 40px}
.btn{display:inline-flex;align-items:center;gap:14px;background:var(--ink);color:#fff;text-decoration:none;padding:18px 30px;font-weight:600;font-size:16px}
.btn::after{content:"←";transition:transform .3s}.btn:hover::after{transform:translateX(-5px)}
.facts{display:grid;grid-template-columns:repeat(3,auto);gap:40px;border-top:1px solid var(--line);padding-top:24px;justify-content:start}
.facts b{display:block;font-size:22px}.facts span{font-size:14px;color:var(--mute)}
.hero-i{position:relative}.hero-i img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.row{display:grid;grid-template-columns:220px 1fr;border-top:1px solid var(--ink)}
.row>.lbl{padding:28px 0;font-size:14px;letter-spacing:.14em;text-transform:uppercase;color:var(--mute);font-weight:600}
.row>.c{padding:28px 0 110px}
.sec{padding-top:110px}
.statement{font:400 clamp(28px,3vw,46px)/1.35 "Frank Ruhl Libre",serif;margin:0;max-width:26ch}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:48px;margin-top:40px;color:#444}
.cols p{margin:0}
.dest{display:grid;grid-template-columns:1fr 1fr;gap:24px}
.dest a{text-decoration:none;display:block;background:var(--stone)}
.dest img{width:100%;aspect-ratio:3/2;object-fit:cover}
.dest .t{display:flex;justify-content:space-between;align-items:baseline;padding:22px 24px 26px;gap:20px}
.dest h3{font-size:34px}.dest p{margin:6px 0 0;color:#555;font-size:16px;max-width:42ch}
.arrow{font-size:22px;transition:transform .3s}.dest a:hover .arrow{transform:translateX(-6px)}
.index{margin:0;padding:0;border-bottom:1px solid var(--line)}
.index li{list-style:none;border-top:1px solid var(--line)}
.index a{display:grid;grid-template-columns:60px 1.4fr 1fr 120px;align-items:center;padding:22px 0;text-decoration:none;gap:20px;position:relative}
.index .n{color:var(--mute);font-size:14px}.index h3{font-size:clamp(24px,2.4vw,36px);font-weight:600}
.index .pl{color:var(--mute)}.index img{width:120px;aspect-ratio:4/3;object-fit:cover;filter:grayscale(1);transition:filter .4s}
.index a:hover img{filter:none}.index a:hover h3{text-decoration:underline;text-underline-offset:6px;text-decoration-thickness:1px}
.steps{display:grid;grid-template-columns:repeat(4,1fr);margin:0;padding:0;border-top:1px solid var(--line)}
.steps li{list-style:none;padding:30px 28px 10px 0;border-inline-start:1px solid var(--line)}
.steps li:first-child{border:0}
.steps b{font-size:48px;font-weight:300;color:#BDBDBD;display:block;line-height:1;margin-bottom:22px}
.steps h3{font-size:22px;margin-bottom:10px}.steps p{margin:0;font-size:16px;color:#555;padding-inline-end:22px}
.quote{background:var(--stone);padding:100px 48px;display:grid;grid-template-columns:220px 1fr}
.quote blockquote{margin:0;font:400 clamp(26px,2.6vw,38px)/1.45 "Frank Ruhl Libre",serif;max-width:30ch}
.quote small{display:block;margin-top:20px;font-size:13px;color:var(--mute);letter-spacing:.1em}
.about{display:grid;grid-template-columns:1fr 1fr;gap:48px;align-items:start}
.about img{width:100%;aspect-ratio:4/5;object-fit:cover}.about p{color:#444}
.contact{background:var(--ink);color:#fff;padding:110px 0}
.contact-in{width:min(1320px,100% - 48px);margin:auto;display:grid;grid-template-columns:220px 1fr 1.3fr;gap:40px}
.contact .lbl{font-size:14px;letter-spacing:.14em;text-transform:uppercase;color:#9A9A9A;font-weight:600}
.contact h2{font-size:clamp(40px,4.4vw,72px);font-weight:700}.contact p{color:#BDBDBD}
.wa{display:inline-flex;gap:10px;align-items:center;color:#fff;margin-top:14px;text-decoration:none;border-bottom:1px solid #555;padding-bottom:4px}
.lead{display:grid;grid-template-columns:1fr 1fr;gap:22px 24px}
.lead label{display:flex;flex-direction:column;gap:6px;font-size:14px;color:#A9A9A9}.lead .wide{grid-column:1/-1}
.lead input,.lead textarea{font:inherit;font-size:18px;color:#fff;background:transparent;border:0;border-bottom:1px solid #555;padding:9px 0;border-radius:0}
.lead input:focus,.lead textarea:focus{outline:0;border-color:#fff}
.lead button{grid-column:1/-1;justify-self:start;background:#fff;color:var(--ink);border:0;font:600 16px Assistant;padding:18px 40px;cursor:pointer}
.msg{grid-column:1/-1;margin:0;min-height:1.4em;color:#fff}
.ftr{padding:46px 0;border-top:1px solid var(--line)}
.ftr-in{width:min(1320px,100% - 48px);margin:auto;display:grid;grid-template-columns:auto 1fr auto;gap:20px 40px;align-items:center}
.ftr-brand{display:flex;gap:14px;align-items:center}.ftr-line{margin:0;color:var(--mute);font-size:15px}
.ftr-nav,.ftr-social{display:flex;gap:24px;flex-wrap:wrap}.ftr a{text-decoration:none;font-size:15px}
.ftr-nav{grid-column:1/3}.ftr-copy{margin:0;color:var(--mute);font-size:14px;text-align:left}
@media (max-width:980px){
 .hdr-in{height:62px}.logo-s{display:none}
 .nav{position:fixed;inset:62px 0 auto 0;background:#fff;flex-direction:column;align-items:stretch;gap:0;border-bottom:1px solid var(--ink);display:none}
 .nav a{padding:18px 24px;border-top:1px solid var(--line);font-size:22px;font-weight:600}.nav a::after{display:none}
 .nav-cta{margin:16px 24px 20px;text-align:center}.nav-open .nav{display:flex}
 .menu-btn{display:flex;flex-direction:column;gap:6px;background:none;border:0;padding:12px;cursor:pointer}
 .menu-btn span{width:24px;height:2px;background:var(--ink)}.nav-open .menu-btn span:first-child{transform:translateY(4px) rotate(45deg)}.nav-open .menu-btn span:last-child{transform:translateY(-4px) rotate(-45deg)}
 .hero{grid-template-columns:1fr;min-height:0}.hero-i{order:-1;aspect-ratio:4/5}.hero-t{padding:36px 24px 44px}
 .facts{gap:22px}.row,.quote,.contact-in{grid-template-columns:1fr}.row>.lbl{padding:20px 0 6px}.row>.c{padding:10px 0 72px}
 .sec{padding-top:64px}.cols,.dest,.about{grid-template-columns:1fr;gap:26px}
 .index a{grid-template-columns:36px 1fr 84px;gap:14px}.index .pl{grid-column:2;margin-top:-10px;font-size:15px}.index img{width:84px;grid-row:1/3;grid-column:3;filter:none}
 .steps{grid-template-columns:1fr 1fr}.steps li{border:0;border-top:1px solid var(--line)}
 .quote{padding:64px 24px}.contact{padding:72px 0}.lead{grid-template-columns:1fr}.lead button{justify-self:stretch}
 .ftr-in{grid-template-columns:1fr}.ftr-nav{grid-column:auto}.ftr-copy{text-align:right}}
@media (max-width:520px){.steps{grid-template-columns:1fr}.facts{grid-template-columns:1fr 1fr}}
'''
    dest = ''.join(f'<a class="rv" href="{l}">{pic(i, 1000, 667, n, sizes="(max-width:980px) 100vw,50vw")}'
                   f'<div class="t"><div><h3>{n}</h3><p>{t}</p></div><span class="arrow">←</span></div></a>' for k, n, i, t, l in DEST)
    idx = ''.join(f'<li><a href="{l}"><span class="n">0{n}</span><h3 dir="ltr">{nm}</h3><span class="pl">{pl}</span>'
                  f'{pic(i, 240, 180, nm, sizes="120px")}</a></li>' for n, (nm, pl, i, l) in enumerate(ALBUMS, 1))
    steps = ''.join(f'<li class="rv"><b>0{n}</b><h3>{t}</h3><p>{d}</p></li>' for n, (t, d) in enumerate(STEPS, 1))
    body = f'''{header()}
<main id="main"><span id="top"></span>
<section class="hero"><div class="hero-t"><div><h1>{H1}</h1><p>{LEAD}</p><a class="btn" href="#contact">לתיאום שיחת היכרות</a></div>
<div class="facts"><div><b>קפריסין · יוון</b><span>היעדים המובילים שלנו</span></div><div><b>הפקה מלאה</b><span>ממלון ועד ספקים</span></div><div><b>נוכחות בשטח</b><span>לאורך כל החופשה</span></div></div></div>
<div class="hero-i">{pic('5b92f91dd28c4c569d7c19a7825296cc', 1200, 1400, 'זוג מתחת לקשת פרחים מול הים', '', True, '(max-width:980px) 100vw,50vw')}</div></section>
<div class="wrap sec">
<div class="row"><div class="lbl">אודות</div><div class="c rv"><p class="statement">{INTRO[0]}</p><div class="cols"><p>{INTRO[1]}</p><p>{INTRO[2]}</p></div></div></div>
<div class="row" id="destinations"><div class="lbl">יעדים</div><div class="c"><div class="dest">{dest}</div></div></div>
<div class="row" id="weddings"><div class="lbl">חתונות</div><div class="c"><ul class="index">{idx}</ul>
<p style="margin-top:28px"><a class="btn" href="{LIVE}/galleries">לכל החתונות</a></p></div></div>
<div class="row" id="process"><div class="lbl">התהליך</div><div class="c"><ol class="steps">{steps}</ol></div></div>
</div>
<section class="quote"><div class="lbl" style="font-size:14px;letter-spacing:.14em;color:var(--mute);font-weight:600">המלצות</div>
<div class="rv"><blockquote>״{TESTI_NOTE}״</blockquote><small>טקסט זמני – יוחלף בהמלצה אמיתית</small></div></section>
<div class="wrap sec" id="about"><div class="row"><div class="lbl">הצוות</div><div class="c about">
{pic('7c69f8cf64054e48b4f2972eaf269177', 800, 1000, 'זוג בחתונה ביוון', 'rv', sizes='(max-width:980px) 100vw,40vw')}
<div class="rv"><h2 style="font-size:clamp(30px,3vw,46px);margin-bottom:22px">מקומיים, מנוסים ונוכחים</h2><p>{INTRO[1]}</p><p>{INTRO[2]}</p></div></div></div></div>
<section class="contact" id="contact"><div class="contact-in"><div class="lbl">צור קשר</div>
<div class="rv"><h2>בואו נדבר</h2><p>רוצים לשמוע עוד על חתונה בחו"ל? השאירו פרטים ונחזור אליכם בהקדם.</p><a class="wa" href="{WA}" rel="noopener">{WA_ICON} WhatsApp</a></div>
{form('f-bespoke')}</div></section></main>
{footer()}'''
    return page('redesign-3-bespoke', 'Modern Bespoke', F, css, body)


# ------------------------------------------------------------------ 4. CINEMATIC STORYTELLING
def cinematic():
    F = 'family=Frank+Ruhl+Libre:wght@300;400&family=Heebo:wght@300;400;500'
    css = '''
:root{--bg:#0F0F0E;--ink:#F2EEE7;--mute:#A8A196;--line:#2C2A27;--warm:#C9B8A0}
body{background:var(--bg);color:var(--ink);font:300 18px/1.75 Heebo,system-ui,sans-serif}
h1,h2,h3{font-family:"Frank Ruhl Libre",serif;font-weight:300;margin:0;line-height:1.15}
.wrap{width:min(1240px,100% - 48px);margin-inline:auto}
.hdr{position:fixed;inset:0 0 auto;z-index:50;transition:background .4s}
.hdr.solid{background:rgba(15,15,14,.9);backdrop-filter:blur(8px)}
.hdr-in{width:min(1400px,100% - 48px);margin:auto;display:flex;align-items:center;justify-content:space-between;height:80px}
.logo{text-decoration:none;display:flex;flex-direction:column;align-items:center}
.logo-k{font:400 28px/1 "Frank Ruhl Libre",serif;letter-spacing:.34em;margin-right:-.34em}.logo-s{font:400 9px Heebo;letter-spacing:.36em;text-transform:uppercase;color:var(--mute);margin-top:6px}
.nav{display:flex;gap:30px;align-items:center}.nav a{text-decoration:none;font-size:15px;letter-spacing:.04em}
.nav-cta{border:1px solid rgba(242,238,231,.6);padding:10px 22px}.nav-cta:hover{background:var(--ink);color:var(--bg)}
.menu-btn{display:none}
.hero{position:relative;height:100svh;min-height:560px;overflow:hidden}
.hero video,.hero .poster{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.hero::after{content:"";position:absolute;inset:0;background:rgba(10,10,9,.35)}
.hero-in{position:absolute;inset:auto 0 0;z-index:2;text-align:center;padding:0 24px 12vh}
.hero h1{font-size:clamp(40px,5.6vw,88px)}
.hero p{margin:18px auto 0;max-width:40ch;color:#E5DFD5;font-size:19px}
.vctl{position:absolute;z-index:3;left:24px;bottom:24px;background:rgba(0,0,0,.4);color:#fff;border:1px solid rgba(255,255,255,.4);font:400 13px Heebo;padding:8px 14px;cursor:pointer}
.scroll{position:absolute;z-index:2;left:50%;bottom:28px;width:1px;height:46px;background:rgba(255,255,255,.5);overflow:hidden}
.scroll::after{content:"";position:absolute;top:-46px;left:0;width:1px;height:46px;background:#fff;animation:sc 2.4s infinite}
@keyframes sc{to{top:46px}}
.chap{padding:140px 0;text-align:center}
.chap .no{font:400 13px Heebo;letter-spacing:.34em;color:var(--warm);text-transform:uppercase;display:block;margin-bottom:26px}
.chap h2{font-size:clamp(34px,3.8vw,58px)}
.chap p{max-width:46ch;margin:26px auto 0;color:#D6CFC4;font-size:20px}
.full{position:relative;height:92vh;min-height:520px}
.full img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.full::after{content:"";position:absolute;inset:0;background:linear-gradient(to top,rgba(10,10,9,.75),transparent 55%)}
.full .t{position:absolute;z-index:2;inset:auto 0 0;padding:0 6vw 9vh;max-width:760px}
.full h3{font-size:clamp(46px,6vw,96px)}.full p{color:#E5DFD5;margin:12px 0 22px;max-width:44ch}
.full a.l{color:var(--ink);text-decoration:none;border-bottom:1px solid rgba(242,238,231,.6);padding-bottom:3px;font-size:16px}
.reel{display:grid;grid-auto-flow:column;grid-auto-columns:min(30vw,420px);gap:20px;overflow-x:auto;scroll-snap-type:x mandatory;padding:0 6vw 30px;scrollbar-width:thin;scrollbar-color:#444 transparent}
.reel a{scroll-snap-align:start;text-decoration:none}.reel img{width:100%;aspect-ratio:3/4;object-fit:cover;filter:brightness(.92);transition:filter .5s}
.reel a:hover img{filter:none}.reel h3{font-size:24px;margin-top:16px;letter-spacing:.02em}.reel span{color:var(--mute);font-size:15px}
.reel-nav{display:flex;justify-content:center;gap:12px;margin-top:24px}
.reel-nav button{background:none;color:var(--ink);border:1px solid #555;width:48px;height:48px;font-size:20px;cursor:pointer}
.film{display:grid;grid-template-columns:repeat(4,1fr);gap:2px;margin-top:70px;text-align:right}
.film li{list-style:none;background:#171715;padding:36px 30px 40px}
.film b{font:400 13px Heebo;color:var(--warm);letter-spacing:.3em}.film h3{font-size:28px;margin:14px 0 12px}.film p{margin:0;color:#C9C2B7;font-size:16px}
.strip{display:grid;grid-template-columns:repeat(6,1fr);gap:2px}.strip img{width:100%;aspect-ratio:1;object-fit:cover}
.quote{padding:150px 0;text-align:center}
.quote blockquote{margin:0 auto;max-width:880px;font:300 clamp(28px,3vw,44px)/1.45 "Frank Ruhl Libre",serif}
.quote small{display:block;margin-top:24px;font-size:13px;color:var(--warm);letter-spacing:.12em}
.contact{background:#F2EEE7;color:#1A1917;padding:130px 0}
.contact-in{display:grid;grid-template-columns:5fr 6fr;gap:80px}
.contact h2{font-size:clamp(40px,4.4vw,70px)}.contact p{color:#5E5951}
.wa{display:inline-flex;gap:10px;align-items:center;color:#1A1917;margin-top:16px;text-decoration:none;border-bottom:1px solid #BDB3A4;padding-bottom:4px}
.lead{display:grid;grid-template-columns:1fr 1fr;gap:24px 26px}
.lead label{display:flex;flex-direction:column;gap:6px;font-size:14px;color:#6B655C}.lead .wide{grid-column:1/-1}
.lead input,.lead textarea{font:inherit;font-size:18px;color:#1A1917;background:transparent;border:0;border-bottom:1px solid #B7AD9E;padding:9px 0;border-radius:0}
.lead input:focus,.lead textarea:focus{outline:0;border-color:#1A1917}
.lead button{grid-column:1/-1;justify-self:start;background:#1A1917;color:#F2EEE7;border:0;font:400 16px Heebo;padding:18px 46px;cursor:pointer;letter-spacing:.06em}
.msg{grid-column:1/-1;margin:0;min-height:1.4em}
.ftr{padding:80px 0 46px;text-align:center}
.ftr-in{width:min(1240px,100% - 48px);margin:auto}.ftr-brand{display:inline-flex;flex-direction:column;align-items:center}
.ftr-line{color:var(--mute);margin:18px 0 28px}.ftr-nav,.ftr-social{display:flex;justify-content:center;gap:28px;flex-wrap:wrap;margin-bottom:14px}
.ftr a{text-decoration:none}.ftr-copy{color:var(--mute);font-size:14px;margin-top:30px}
@media (max-width:900px){
 .hdr{background:rgba(15,15,14,.88)}.hdr-in{height:66px}
 .nav{position:fixed;inset:66px 0 0;background:var(--bg);flex-direction:column;justify-content:center;gap:24px;opacity:0;visibility:hidden;transition:.35s}
 .nav a{font:300 30px "Frank Ruhl Libre",serif}.nav-cta{font:400 18px Heebo!important}
 .nav-open .nav{opacity:1;visibility:visible}
 .menu-btn{display:flex;flex-direction:column;gap:7px;background:none;border:0;padding:12px;cursor:pointer}
 .menu-btn span{width:26px;height:1px;background:var(--ink);transition:.3s}
 .nav-open .menu-btn span:first-child{transform:translateY(4px) rotate(45deg)}.nav-open .menu-btn span:last-child{transform:translateY(-4px) rotate(-45deg)}
 .hero{height:92svh}.chap{padding:90px 0}.full{height:80vh}.reel{grid-auto-columns:72vw}
 .film{grid-template-columns:1fr 1fr}.strip{grid-template-columns:repeat(3,1fr)}
 .contact{padding:80px 0}.contact-in{grid-template-columns:1fr;gap:40px}.lead{grid-template-columns:1fr}.lead button{justify-self:stretch}
 .quote{padding:100px 0}}
@media (max-width:520px){.film{grid-template-columns:1fr}}
'''
    full = ''.join(f'<section class="full">{pic(i, 1920, 1200, n, sizes="100vw")}<div class="t rv"><h3>{n}</h3><p>{t}</p>'
                   f'<a class="l" href="{l}">למלונות ולחתונות ב{n}</a></div></section>' for k, n, i, t, l in DEST)
    reel = ''.join(f'<a href="{l}">{pic(i, 600, 800, nm, sizes="(max-width:900px) 72vw,30vw")}<h3 dir="ltr">{nm}</h3><span>{pl}</span></a>'
                   for nm, pl, i, l in ALBUMS)
    steps = ''.join(f'<li class="rv"><b>פרק 0{n}</b><h3>{t}</h3><p>{d}</p></li>' for n, (t, d) in enumerate(STEPS, 1))
    strip = ''.join(pic(i, 400, 400, '', sizes='(max-width:900px) 33vw,17vw') for i in DETAILS)
    body = f'''{header()}
<main id="main"><span id="top"></span>
<section class="hero">{pic(HERO, 1920, 1080, 'שדרת טקס חתונה מול הים בשקיעה', 'poster', True, '100vw')}
<video class="vid" muted loop playsinline preload="none" poster="{img(HERO, 1600, 900)}" aria-hidden="true"
 data-src-d="{VIDEO.format(q='720p')}" data-src-m="{VIDEO.format(q='480p')}"></video>
<div class="hero-in"><h1>{H1}</h1><p>{LEAD}</p></div>
<button class="vctl" type="button" aria-label="עצירת הווידאו">❚❚ עצירה</button><span class="scroll" aria-hidden="true"></span></section>
<section class="chap"><div class="wrap rv"><span class="no">פרק ראשון</span><h2>חתונה שמרגישה כמו סרט</h2><p>{INTRO[0]}</p></div></section>
<div id="destinations">{full}</div>
<section class="chap" id="weddings"><div class="wrap rv"><span class="no">החתונות שלנו</span><h2>סיפורים אמיתיים, מקומות אמיתיים</h2></div></section>
<div class="reel" id="reel">{reel}</div>
<div class="reel-nav"><button type="button" data-d="1" aria-label="הקודם">→</button><button type="button" data-d="-1" aria-label="הבא">←</button></div>
<p style="text-align:center;margin-top:30px"><a href="{LIVE}/galleries" style="text-decoration:none;border-bottom:1px solid #666">לכל החתונות</a></p>
<section class="chap" id="process"><div class="wrap"><div class="rv"><span class="no">התהליך</span><h2>ארבעה פרקים עד הרגע הגדול</h2></div><ol class="film" style="padding:0">{steps}</ol></div></section>
<div class="strip" aria-hidden="true">{strip}</div>
<section class="quote" id="about"><div class="wrap rv"><blockquote>״{TESTI_NOTE}״</blockquote><small>טקסט זמני – יוחלף בהמלצה אמיתית</small>
<p style="max-width:56ch;margin:60px auto 0;color:#C9C2B7">{INTRO[1]} {INTRO[2]}</p></div></section>
<section class="contact" id="contact"><div class="wrap contact-in"><div class="rv"><h2>בואו נדבר</h2><p>רוצים לשמוע עוד על חתונה בחו"ל? השאירו פרטים ונחזור אליכם בהקדם.</p>
<a class="wa" href="{WA}" rel="noopener">{WA_ICON} WhatsApp</a></div>{form('f-cine')}</div></section></main>
{footer()}'''
    js = '''var h=document.querySelector('.hdr');function s(){h.classList.toggle('solid',scrollY>60)}addEventListener('scroll',s,{passive:true});s();
var v=document.querySelector('.vid'),c=document.querySelector('.vctl'),red=matchMedia('(prefers-reduced-motion: reduce)').matches,
 save=navigator.connection&&navigator.connection.saveData;
if(v&&!red&&!save){v.src=innerWidth<768?v.dataset.srcM:v.dataset.srcD;v.addEventListener('playing',function(){document.querySelector('.poster').style.opacity=0});
 var p=v.play();if(p&&p.catch)p.catch(function(){})}else if(c){c.hidden=true}
c&&c.addEventListener('click',function(){if(v.paused){v.play();c.textContent='❚❚ עצירה'}else{v.pause();c.textContent='► הפעלה'}});
document.querySelectorAll('.reel-nav button').forEach(function(b){b.addEventListener('click',function(){var r=document.getElementById('reel');
 r.scrollBy({left:(+b.dataset.d)*r.clientWidth*.8,behavior:'smooth'})})});'''
    return page('redesign-4-cinematic', 'Cinematic Storytelling', F, css, body, js)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for name, fn in (('01-editorial.html', editorial), ('02-mediterranean.html', mediterranean),
                     ('03-bespoke.html', bespoke), ('04-cinematic.html', cinematic)):
        h = fn()
        open(os.path.join(OUT, name), 'w', encoding='utf-8').write(h)
        print(name, len(h))

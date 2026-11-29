#!/usr/bin/env python3
"""Builds the new KAI site (Hebrew, RTL) into ./out. Texts are copied unchanged from www.kaiwedd.com."""
import json, os, html, shutil
ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, 'out')
ALB = json.load(open('/home/claude/ref/opt2/KAI-Option-2-Wix/research/albums.json'))
NOINDEX = True  # preview only; switch off at launch
WA = 'https://wa.me/972528344374'
EMAIL = 'Kaiwedd1@gmail.com'
IG = 'https://www.instagram.com/kai_wedding_planners/'
e = html.escape

def mid(t):
    """'abc' -> full wix media name. '!' marks no ~mv2; extension kept if given."""
    if t.startswith('cb7da2_'): return t
    ext = 'jpg'
    if '.' in t: t, ext = t.split('.')
    if t.endswith('!'): return f'cb7da2_{t[:-1]}.{ext}'
    return f'cb7da2_{t}~mv2.{ext}'

def img(t, w, h=None, fit=False):
    m = mid(t); base = f'https://static.wixstatic.com/media/{m}'
    if fit: return f'{base}/v1/fit/w_{w},h_{w},q_80,enc_auto/{m.split(".")[0][-8:]}.jpg'
    return f'{base}/v1/fill/w_{w},h_{h},al_c,q_80,enc_auto/{m.split(".")[0][-8:]}.jpg'

def pic(t, w, h, alt='', cls='', eager=False, sizes='100vw'):
    srcset = ', '.join(f'{img(t, int(w*k), int(h*k))} {int(w*k)}w' for k in (0.5, 1, 1.6))
    lz = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return f'<img class="{cls}" src="{img(t,w,h)}" srcset="{srcset}" sizes="{sizes}" width="{w}" height="{h}" alt="{e(alt)}" {lz}>'

COUNTRY = {'Greece': 'יוון', 'Cyprus': 'קפריסין', 'Italy': 'טוסקנה', 'France': 'צרפת', 'Israel': 'ישראל'}
HE_NAMES = {'gal-adar': 'גל ואדר', 'yuval-tal': 'טל ויובל', 'lee-roi': 'לי ורועי', 'may-dor': 'מאי ודור', 'brit-omer': 'ברית ועומר'}
for a in ALB:
    a['page'] = a['source'].rsplit('/', 1)[1]
    a['title'] = HE_NAMES.get(a['slug'], a['names'].upper())
    a['he_country'] = COUNTRY[a['country']]

NAV = [('index', 'ראשי'), ('galleries', 'גלריה'), ('greece', 'יוון'), ('cyprus-hotels', 'קפריסין')]

CSS = r"""
/* VOICE elegant, quiet, photo-led. IDEA a printed wedding album: white pages, big photos, calm type.
   PICTURE real KAI wedding photography. COLOUR white + charcoal #2b2b2b, grey #6f6f6b, hairlines #e4e4e0.
   TYPE Assistant 300/400/600. LAYOUT centered 1180px column, full-bleed hero, generous air. */
:root{--ink:#2b2b2b;--mute:#6f6f6b;--line:#e4e4e0;--bg:#fff;--soft:#f6f6f4;--w:1180px}
*{box-sizing:border-box;min-width:0}
html{scroll-behavior:smooth;scroll-padding-top:80px}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.7 'Assistant',Arial,sans-serif;font-weight:400;overflow-x:clip}
img{display:block;max-width:100%;height:auto}
a{color:inherit}
h1,h2,h3{font-weight:300;line-height:1.15;margin:0 0 .4em;text-wrap:balance}
h1{font-size:clamp(32px,4.6vw,52px)}h2{font-size:clamp(28px,3.4vw,40px)}h3{font-size:22px;font-weight:400}
p{margin:0 0 1em}
.wrap{max-width:var(--w);margin:0 auto;padding:0 max(5vw,20px)}
.band{padding:clamp(48px,7vw,96px) 0}
.rule{border:0;border-top:1px solid var(--line);max-width:var(--w);margin:0 auto}
.skip{position:absolute;inset-inline-start:-999px}.skip:focus{inset-inline-start:12px;top:12px;z-index:99;background:#fff;padding:8px 12px}
:focus-visible{outline:2px solid var(--ink);outline-offset:3px}
/* header */
.hd{position:sticky;top:0;z-index:50;background:rgba(255,255,255,.97);border-bottom:1px solid var(--line)}
.hd .wrap{display:flex;align-items:center;gap:28px;height:72px}
.logo{font-size:24px;letter-spacing:.04em;text-decoration:none;white-space:nowrap;font-weight:400}
.nav{display:flex;gap:26px;margin-inline-start:auto;list-style:none;padding:0;margin-block:0}
.nav a{text-decoration:none;font-size:16px;padding:10px 0;border-bottom:1px solid transparent}
.nav a:hover,.nav a[aria-current]{border-color:var(--ink)}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:46px;padding:0 26px;background:var(--ink);color:#fff;border:1px solid var(--ink);text-decoration:none;font:inherit;font-size:16px;cursor:pointer;white-space:nowrap;transition:background .2s}
.btn:hover{background:#000}.btn.ghost{background:transparent;color:var(--ink)}.btn.ghost:hover{background:var(--ink);color:#fff}
.menu{display:none;margin-inline-start:auto;background:none;border:0;width:46px;height:46px;cursor:pointer;padding:0}
.menu span{display:block;width:24px;height:1.5px;background:var(--ink);margin:6px auto}
@media(max-width:860px){
 .hd .wrap{height:62px;gap:12px}.logo{font-size:21px}
 .menu{display:block}.hd .btn{display:none}
 .nav{display:none;position:absolute;top:62px;inset-inline:0;flex-direction:column;gap:0;background:#fff;border-bottom:1px solid var(--line);padding:8px max(5vw,20px) 20px}
 .nav.open{display:flex}.nav a{display:block;padding:14px 0;font-size:18px;border-bottom:1px solid var(--line)}
 .nav li:last-child{padding-top:16px}.nav .navcta{display:flex}
}
@media(min-width:861px){.nav .navcta{display:none}}
/* hero */
.hero{position:relative;height:min(78vh,760px);min-height:420px;overflow:hidden;background:#ddd}
.hero img{width:100%;height:100%;object-fit:cover}
@media(max-width:600px){.hero{height:62vh;min-height:380px}}
.intro{text-align:center;max-width:760px;margin:0 auto}
.intro .lead{font-size:clamp(18px,2vw,21px);color:var(--ink);font-weight:300}
.intro p{color:#444}
.more{margin-top:8px}
.more summary{cursor:pointer;color:var(--mute);text-decoration:underline;text-underline-offset:4px;list-style:none;min-height:44px;display:inline-flex;align-items:center}
.more summary::-webkit-details-marker{display:none}
/* forms */
form .row{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px}
label{display:block;font-size:15px;color:var(--mute);margin-bottom:6px}
input,textarea,select{width:100%;font:inherit;font-size:16px;color:var(--ink);padding:12px 14px;min-height:48px;border:1px solid #cfcfca;background:#fff;border-radius:0}
input:focus,textarea:focus{border-color:var(--ink);outline:none}
textarea{min-height:120px;resize:vertical}
.quick{display:flex;flex-wrap:wrap;gap:12px;justify-content:center;align-items:flex-end;margin-top:20px}
.quick div{flex:1 1 200px;max-width:260px;text-align:start}
.ok{display:none;margin-top:14px;color:var(--ink)}.ok.show{display:block}
/* cards */
.sec-head{display:flex;justify-content:space-between;align-items:end;gap:20px;flex-wrap:wrap;margin-bottom:28px}
.sec-head p{max-width:620px;color:#444}
.cards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}
.card{text-decoration:none;display:block}
.card .ph{overflow:hidden;background:var(--soft);aspect-ratio:4/5}
.card img{width:100%;height:100%;object-fit:cover;transition:transform .6s ease}
.card:hover img{transform:scale(1.03)}
.card h3{margin:14px 0 0;font-size:19px;letter-spacing:.03em}
.card small{color:var(--mute);font-size:15px}
.link{display:inline-flex;min-height:44px;align-items:center;text-decoration:underline;text-underline-offset:5px}
@media(max-width:860px){.cards{grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}}
@media(max-width:520px){.cards.c3{grid-template-columns:1fr}.cards.c3 .ph{aspect-ratio:4/3}}
/* collage */
.collage{display:grid;grid-template-columns:1.25fr 1fr;grid-template-rows:1fr 1fr;gap:12px;height:clamp(360px,48vw,600px)}
.collage>*:first-child{grid-row:span 2}.collage img{width:100%;height:100%;object-fit:cover}
@media(max-width:600px){.collage{grid-template-columns:1fr 1fr;grid-template-rows:auto;height:auto}.collage>*:first-child{grid-column:span 2;grid-row:auto;aspect-ratio:4/3}.collage>*{aspect-ratio:1}}
/* services */
.split{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:clamp(28px,6vw,80px);align-items:start}
.svc{list-style:none;padding:0;margin:0;border-top:1px solid var(--line)}
.svc li{border-bottom:1px solid var(--line)}
.svc details summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;align-items:center;gap:12px;padding:18px 0;font-size:21px;font-weight:300;min-height:44px}
.svc summary::-webkit-details-marker{display:none}
.svc summary::after{content:'+';font-size:24px;color:var(--mute)}
.svc details[open] summary::after{content:'–'}
.svc details p{color:#444;padding-bottom:12px}
.svc-img{aspect-ratio:4/5;overflow:hidden}.svc-img img{width:100%;height:100%;object-fit:cover}
@media(max-width:860px){.split{grid-template-columns:1fr}.svc-img{aspect-ratio:16/10}}
/* about */
.about{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(28px,6vw,80px);align-items:center}
.about .txt p{color:#444}.about .ph{aspect-ratio:4/5;overflow:hidden}.about .ph img{width:100%;height:100%;object-fit:cover}
@media(max-width:860px){.about{grid-template-columns:1fr}.about .ph{aspect-ratio:4/3;order:-1}}
/* instagram */
.ig{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:8px}.ig a{aspect-ratio:1;overflow:hidden;display:block}.ig img{width:100%;height:100%;object-fit:cover}
@media(max-width:600px){.ig{grid-template-columns:repeat(3,minmax(0,1fr))}.ig a:nth-child(n+4){display:none}}
/* cta */
.cta{text-align:center}.cta .box{max-width:720px;margin:0 auto}
.contact-alt{display:flex;flex-wrap:wrap;gap:12px;justify-content:center;margin-top:22px}
/* destination rows */
.rows{display:grid;gap:clamp(48px,7vw,96px)}
.hrow{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:clamp(24px,5vw,64px);align-items:center}
.hrow:nth-child(even) .ph{order:2}
.hrow .ph{aspect-ratio:4/3;overflow:hidden;display:block}.hrow .ph img{width:100%;height:100%;object-fit:cover;transition:transform .6s}
.hrow .ph:hover img{transform:scale(1.03)}.hrow p{color:#444}
@media(max-width:760px){.hrow{grid-template-columns:1fr}.hrow:nth-child(even) .ph{order:0}}
/* gallery */
.crumb{font-size:15px;color:var(--mute);margin-bottom:10px}.crumb a{color:var(--mute)}
.masonry{columns:3 280px;column-gap:12px}
.masonry button{display:block;width:100%;margin:0 0 12px;padding:0;border:0;background:var(--soft);cursor:zoom-in;break-inside:avoid}
.masonry img{width:100%}
.filters{display:flex;gap:8px;flex-wrap:wrap;justify-content:center;margin:0 0 32px}
.filters button{font:inherit;font-size:16px;min-height:44px;padding:0 18px;border:1px solid var(--line);background:#fff;cursor:pointer}
.filters button[aria-pressed=true]{background:var(--ink);color:#fff;border-color:var(--ink)}
.pager{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap}
/* lightbox */
.lb{position:fixed;inset:0;background:rgba(18,18,18,.96);display:none;z-index:100;align-items:center;justify-content:center}
.lb.open{display:flex}.lb img{max-width:92vw;max-height:86vh;width:auto;height:auto}
.lb button{position:absolute;background:none;border:0;color:#fff;font-size:34px;width:56px;height:56px;cursor:pointer}
.lb .x{top:10px;left:10px}.lb .pv{right:10px;top:50%;transform:translateY(-50%)}.lb .nx{left:10px;top:50%;transform:translateY(-50%)}
.lb .cnt{position:absolute;bottom:14px;color:#ccc;font-size:15px}
/* footer */
.ft{border-top:1px solid var(--line);padding:32px 0 40px;font-size:15px}
.ft .wrap{display:flex;justify-content:space-between;align-items:center;gap:18px;flex-wrap:wrap}
.ft ul{display:flex;gap:22px;list-style:none;margin:0;padding:0;flex-wrap:wrap}.ft a{text-decoration:none;display:inline-flex;min-height:44px;align-items:center}
.ft a:hover{text-decoration:underline}
.wa{position:fixed;bottom:18px;left:18px;z-index:60;width:56px;height:56px;border-radius:50%;background:var(--ink);display:flex;align-items:center;justify-content:center;box-shadow:0 4px 14px rgba(0,0,0,.2)}
.wa svg{width:28px;height:28px;fill:#fff}

/* v2 */
.nav .dd{position:relative}
.nav .dd>ul{display:none;position:absolute;top:100%;inset-inline-start:-16px;background:#fff;border:1px solid var(--line);list-style:none;padding:8px 0;margin:0;min-width:150px;box-shadow:0 8px 24px rgba(0,0,0,.06)}
.nav .dd>ul a{display:block;padding:8px 16px;border:0}.nav .dd>ul a:hover{background:var(--soft)}
.nav .dd:hover>ul,.nav .dd:focus-within>ul{display:block}
@media(max-width:860px){.nav .dd>ul{display:block;position:static;border:0;box-shadow:none;padding:0 16px 0 0}.nav .dd>ul a{font-size:16px;color:var(--mute)}}
.hero2{position:relative;height:100svh;min-height:560px;max-height:980px;overflow:hidden;margin-top:-72px;color:#fff}
.hero2 img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.hero2::after{content:'';position:absolute;inset:0;background:linear-gradient(to top,rgba(0,0,0,.62),rgba(0,0,0,.12) 55%,rgba(0,0,0,.28))}
.hero2 .in{position:absolute;inset:auto 0 0 0;z-index:1;padding:0 max(5vw,20px) clamp(48px,9vh,96px);text-align:center}
.hero2 h1{font-size:clamp(38px,6vw,72px);font-weight:300;margin-bottom:.25em;text-shadow:0 2px 24px rgba(0,0,0,.25)}
.hero2 p{font-size:clamp(17px,2vw,21px);font-weight:300;max-width:640px;margin:0 auto 26px;opacity:.95}
.hero2 .btns{display:flex;gap:12px;justify-content:center;flex-wrap:wrap}
.btn.light{background:#fff;color:var(--ink);border-color:#fff}.btn.light:hover{background:#eee}
.btn.line{background:transparent;color:#fff;border-color:rgba(255,255,255,.8)}.btn.line:hover{background:rgba(255,255,255,.12)}
.pg-index .hd{background:transparent;border-color:transparent;transition:background .3s,border-color .3s}
.pg-index .hd .logo,.pg-index .hd .nav>li>a{color:#fff}.pg-index .hd .menu span{background:#fff}
.pg-index .hd .btn{background:#fff;color:var(--ink);border-color:#fff}
.pg-index .hd.solid{background:rgba(255,255,255,.97);border-color:var(--line)}
.pg-index .hd.solid .logo,.pg-index .hd.solid .nav>li>a{color:var(--ink)}.pg-index .hd.solid .menu span{background:var(--ink)}
.pg-index .hd.solid .btn{background:var(--ink);color:#fff;border-color:var(--ink)}
@media(max-width:860px){.pg-index .hd .nav.open>li>a{color:var(--ink)}.hero2{margin-top:-62px}}
.places{border-bottom:1px solid var(--line);padding:18px 0;text-align:center;color:var(--mute);letter-spacing:.06em;font-size:15px}
.places span+span::before{content:'·';margin:0 14px}
.eyebrow{display:block;color:var(--mute);font-size:15px;margin-bottom:8px}
.dest{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:12px}
.dest a{position:relative;display:block;overflow:hidden;text-decoration:none;color:#fff;grid-column:span 2;aspect-ratio:4/5}
.dest a.big{grid-column:span 3;aspect-ratio:16/11}
.dest img{width:100%;height:100%;object-fit:cover;transition:transform .8s ease}
.dest a:hover img{transform:scale(1.04)}
.dest a::after{content:'';position:absolute;inset:0;background:linear-gradient(to top,rgba(0,0,0,.55),transparent 55%)}
.dest b{position:absolute;bottom:18px;inset-inline-start:20px;z-index:1;font-weight:300;font-size:clamp(22px,2.4vw,30px)}
.dest small{position:absolute;bottom:22px;inset-inline-end:20px;z-index:1;font-size:14px;opacity:.9}
@media(max-width:700px){.dest{grid-template-columns:1fr 1fr;gap:8px}.dest a{grid-column:span 1;aspect-ratio:4/5}.dest a.big,.dest a:last-child{grid-column:span 2;aspect-ratio:16/10}.dest small{display:none}.dest b{bottom:12px;inset-inline-start:14px}}
.steps{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:clamp(18px,3vw,40px);counter-reset:s;list-style:none;padding:0;margin:0}
.steps li{border-top:1px solid var(--ink);padding-top:18px}
.steps li::before{counter-increment:s;content:counter(s,decimal-leading-zero);display:block;font-size:14px;color:var(--mute);margin-bottom:10px}
.steps h3{margin-bottom:8px}.steps p{color:#444;font-size:16px}
@media(max-width:860px){.steps{grid-template-columns:1fr 1fr}}@media(max-width:520px){.steps{grid-template-columns:1fr}}
.quote{position:relative;min-height:clamp(420px,60vw,640px);display:grid;place-items:center;overflow:hidden;color:#fff;text-align:center}
.quote img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.quote::after{content:'';position:absolute;inset:0;background:rgba(0,0,0,.42)}
.quote blockquote{position:relative;z-index:1;margin:0;max-width:820px;padding:0 24px;font-size:clamp(24px,3.2vw,40px);font-weight:300;line-height:1.35;text-wrap:balance}
.quote cite{display:block;font-style:normal;font-size:16px;margin-top:18px;opacity:.85}
.pending{border:1px dashed #bdbdb8;padding:28px;text-align:center;color:var(--mute);background:#fafaf8}
.dark{background:#222;color:#f2f2f0}.dark h2{color:#fff}.dark p{color:#cfcfcb}
.dark label{color:#bdbdb8}.dark input,.dark textarea,.dark select{background:#2c2c2c;border-color:#4a4a4a;color:#fff}
.dark input:focus,.dark textarea:focus,.dark select:focus{border-color:#fff}
.dark .btn{background:#fff;color:#222;border-color:#fff}.dark .btn:hover{background:#e9e9e6}
.dark .btn.ghost{background:transparent;color:#fff;border-color:#777}
.dark .ok{color:#fff}
.btn.wide{width:100%}
.formbox{max-width:760px;margin:0 auto}.formbox .row{grid-template-columns:repeat(auto-fit,minmax(180px,1fr))}
select{appearance:none;background-image:linear-gradient(45deg,transparent 50%,currentColor 50%),linear-gradient(135deg,currentColor 50%,transparent 50%);background-position:16px 50%,22px 50%;background-size:6px 6px;background-repeat:no-repeat}
.ft{padding:56px 0 24px}.ftg{display:grid!important;grid-template-columns:2fr 1fr 1fr;gap:32px;align-items:start!important}
.ftg p{color:var(--mute);max-width:320px;margin-top:10px}.ft h4{font-weight:600;font-size:15px;margin:0 0 6px}
.ft ul{flex-direction:column;gap:0!important}.ftb{margin-top:32px;padding-top:18px;border-top:1px solid var(--line);color:var(--mute);font-size:14px}
@media(max-width:700px){.ftg{grid-template-columns:1fr 1fr}.ftg>div:first-child{grid-column:span 2}}
.mbar{display:none}
@media(max-width:700px){
 .wa{display:none}.mbar{display:grid;grid-template-columns:1fr 1fr;position:fixed;bottom:0;inset-inline:0;z-index:60;background:#fff;border-top:1px solid var(--line);padding-bottom:env(safe-area-inset-bottom)}
 .mbar a{display:flex;align-items:center;justify-content:center;gap:8px;min-height:54px;text-decoration:none;font-size:16px}
 .mbar a:last-child{background:var(--ink);color:#fff}.mbar svg{width:20px;height:20px;fill:currentColor}
 body{padding-bottom:56px}
}
@media(prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}
"""

WA_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2c0 1.3 1 2.6 1.1 2.7.1.2 1.9 2.9 4.6 4 1.7.7 2.4.8 3.2.6.5-.1 1.5-.6 1.8-1.2.2-.6.2-1.1.1-1.2l-.5-.3z"/></svg>'

JS = r"""
{
const hd=document.querySelector('.hd');if(document.body.classList.contains('pg-index')){const t=()=>hd.classList.toggle('solid',scrollY>40||document.querySelector('.nav.open'));t();addEventListener('scroll',t,{passive:true});document.querySelector('.menu').addEventListener('click',()=>setTimeout(t))}
const m=document.querySelector('.menu'),n=document.querySelector('.nav');
m&&m.addEventListener('click',()=>{const o=n.classList.toggle('open');m.setAttribute('aria-expanded',o)});
for(const f of document.querySelectorAll('form.lead')){f.addEventListener('submit',ev=>{ev.preventDefault();
 const d=new FormData(f),lines=['פנייה חדשה מהאתר'];for(const [k,v] of d){if(v)lines.push(k+': '+v)}
 const url='https://wa.me/972528344374?text='+encodeURIComponent(lines.join('\n'));
 f.querySelector('.ok').classList.add('show');window.open(url,'_blank','noopener')||(location.href=url)})}
const lb=document.querySelector('.lb');
if(lb){const big=lb.querySelector('img'),cnt=lb.querySelector('.cnt');let items=[...document.querySelectorAll('.masonry button')],i=0,last;
 const show=k=>{const vis=items.filter(b=>b.offsetParent);i=(k+vis.length)%vis.length;big.src=vis[i].dataset.full;big.alt=vis[i].querySelector('img').alt;cnt.textContent=(i+1)+' / '+vis.length};
 items.forEach(b=>b.addEventListener('click',()=>{last=b;const vis=items.filter(x=>x.offsetParent);show(vis.indexOf(b));lb.classList.add('open');lb.querySelector('.x').focus()}));
 const close=()=>{lb.classList.remove('open');last&&last.focus()};
 lb.querySelector('.x').onclick=close;lb.querySelector('.nx').onclick=()=>show(i+1);lb.querySelector('.pv').onclick=()=>show(i-1);
 lb.addEventListener('click',ev=>{if(ev.target===lb)close()});
 document.addEventListener('keydown',ev=>{if(!lb.classList.contains('open'))return;if(ev.key==='Escape')close();if(ev.key==='ArrowLeft')show(i+1);if(ev.key==='ArrowRight')show(i-1)});
 let sx=0;lb.addEventListener('touchstart',ev=>sx=ev.touches[0].clientX,{passive:true});lb.addEventListener('touchend',ev=>{const dx=ev.changedTouches[0].clientX-sx;if(Math.abs(dx)>50)show(dx>0?i+1:i-1)})}
for(const fb of document.querySelectorAll('.filters button')){fb.addEventListener('click',()=>{const c=fb.dataset.c;
 document.querySelectorAll('.filters button').forEach(x=>x.setAttribute('aria-pressed',x===fb));
 document.querySelectorAll('[data-country]').forEach(x=>x.hidden=!(c==='all'||x.dataset.country===c))})}
}
"""

DESC = {
 'index': 'KAI Wedding Planners – הפקת חתונות בחו"ל: יוון, קפריסין, איטליה, צרפת וישראל. ליווי אישי מהכרות ועד יום החתונה.',
 'galleries': 'גלריית חתונות של KAI בחו"ל – חתונות אמיתיות ביוון, קפריסין, טוסקנה, צרפת וישראל.',
 'greece': 'חתונה ביוון עם KAI – מלונות וחופים, טקס על הים והפקה מלאה מא׳ ועד ת׳.',
 'cyprus-hotels': 'חתונה בקפריסין עם KAI – מלונות לחתונה על החוף, בכפר או בספא, והפקה מלאה.',
}
OG_IMG = img('5696842646e54c50adb3041f05c7ee6c', 1200, 630)
FAV = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' fill='%232b2b2b'/%3E%3Ctext x='32' y='44' font-family='Arial' font-size='34' fill='white' text-anchor='middle'%3EK%3C/text%3E%3C/svg%3E"

import hashlib
CSSV = hashlib.md5(CSS.encode()).hexdigest()[:8]

def page(name, title, body, desc=''):
    cur = lambda k: ' aria-current="page"' if k == name else ''
    nav = (f'<li><a href="index.html"{cur("index")}>ראשי</a></li>'
           f'<li><a href="galleries.html"{cur("galleries")}>חתונות</a></li>'
           f'<li class="dd"><a href="index.html#destinations">יעדים</a><ul>'
           f'<li><a href="cyprus-hotels.html"{cur("cyprus-hotels")}>קפריסין</a></li><li><a href="greece.html"{cur("greece")}>יוון</a></li>'
           f'<li><a href="album11.html">טוסקנה</a></li><li><a href="album17.html">צרפת</a></li><li><a href="galleries.html">ישראל</a></li></ul></li>'
           f'<li class="navcta"><a class="btn" href="index.html#contact">צור קשר</a></li>')
    robots = '<meta name="robots" content="noindex,nofollow">' if NOINDEX else ''
    canon = 'https://www.kaiwedd.com/' + ('' if name in ('index', 'v1') else name)
    desc = desc or DESC.get(name, '')
    return f'''<!DOCTYPE html>
<html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>{robots}<link rel="canonical" href="{canon}">
{f'<meta name="description" content="{e(desc)}"><meta property="og:description" content="{e(desc)}">' if desc else ''}
<meta property="og:title" content="{e(title)}"><meta property="og:type" content="website"><meta property="og:image" content="{OG_IMG}"><meta property="og:locale" content="he_IL">
<meta name="theme-color" content="#2b2b2b"><link rel="icon" href="{FAV}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="preconnect" href="https://static.wixstatic.com">
<link href="https://fonts.googleapis.com/css2?family=Assistant:wght@300;400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css?v={CSSV}"></head><body class="pg-{name}">
<a class="skip" href="#main">דלג לתוכן</a>
<header class="hd"><div class="wrap"><a class="logo" href="index.html">KAI EVENTS</a>
<button class="menu" aria-label="תפריט" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
<ul class="nav" id="nav">{nav}</ul><a class="btn" href="index.html#contact">צור קשר</a></div></header>
<main id="main">{body}</main>
<footer class="ft"><div class="wrap ftg">
<div><a class="logo" href="index.html">KAI EVENTS</a><p>הפקת חתונות בחו"ל – יוון, קפריסין, איטליה, צרפת וישראל.</p></div>
<div><h4>האתר</h4><ul><li><a href="index.html">ראשי</a></li><li><a href="galleries.html">חתונות</a></li><li><a href="cyprus-hotels.html">קפריסין</a></li><li><a href="greece.html">יוון</a></li></ul></div>
<div><h4>דברו איתנו</h4><ul><li><a href="{WA}" rel="noopener">WhatsApp</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="{IG}" rel="noopener">Instagram</a></li></ul></div>
</div><div class="wrap ftb"><span>© KAI Events</span></div></footer>
<a class="wa" href="{WA}" rel="noopener" aria-label="שלחו לנו הודעה בוואטסאפ">{WA_SVG}</a>
<nav class="mbar" aria-label="יצירת קשר מהירה"><a href="{WA}" rel="noopener">{WA_SVG}<span>WhatsApp</span></a><a href="index.html#contact">צור קשר</a></nav>
<script>{JS}</script></body></html>'''

def lead_form(full=False):
    if not full:
        return '''<form class="lead quick" aria-label="השאירו פרטים">
<div><label for="q-name">שם מלא</label><input id="q-name" name="שם" autocomplete="name" required></div>
<div><label for="q-tel">טלפון</label><input id="q-tel" name="טלפון" type="tel" autocomplete="tel" inputmode="tel" required></div>
<button class="btn" type="submit">שלח</button><p class="ok" role="status">תודה! ההודעה נפתחת בוואטסאפ – לחצו שם על שליחה.</p></form>'''
    return '''<form class="lead" aria-label="טופס יצירת קשר">
<div class="row"><div><label for="c-name">שם מלא *</label><input id="c-name" name="שם" autocomplete="name" required></div>
<div><label for="c-tel">טלפון *</label><input id="c-tel" name="טלפון" type="tel" autocomplete="tel" inputmode="tel" required></div></div>
<div class="row" style="margin-top:14px"><div><label for="c-dest">יעד מבוקש</label><select id="c-dest" name="יעד"><option value="">עדיין לא החלטנו</option><option>קפריסין</option><option>יוון</option><option>איטליה</option><option>צרפת</option><option>ישראל</option><option>אחר</option></select></div>
<div><label for="c-date">מועד משוער</label><input id="c-date" name="מועד" type="month"></div>
<div><label for="c-guests">מספר אורחים משוער</label><input id="c-guests" name="אורחים" type="number" inputmode="numeric" min="2" step="1"></div></div>
<div style="margin-top:14px"><label for="c-msg">ספרו לנו קצת על החלום שלכם</label><textarea id="c-msg" name="הודעה"></textarea></div>
<div style="margin-top:18px"><button class="btn wide" type="submit">שלח</button></div>
<p class="ok" role="status">תודה! ההודעה נפתחת בוואטסאפ – לחצו שם על שליחה.</p></form>'''

def album_card(a, cls=''):
    return f'''<a class="card" href="{a['page']}.html" data-country="{a['country']}">
<div class="ph">{pic(a['cover'], 480, 600, a['names'] + ' – ' + a['he_country'], sizes='(max-width:520px) 100vw,(max-width:860px) 50vw,33vw')}</div>
<h3>{e(a['title'])}</h3><small>{a['he_country']}</small></a>'''

A = {a['page']: a for a in ALB}

# ---------- HOME ----------
SERVICES = [
 ('טקס חתונה', 'אנו ערוכים לתת מענה לכל טקס שתבחרו בין אם הוא דתי, אזרחי, רפורמי או סימלי. נסייע לכם להבין את הדרישות המקומיות ונדאג לכל הרישיונות הנדרשים כך שתוכלו להתמקד בהכנות לחתונה שלכם.'),
 ('ספקים', 'עם קשרים טובים שנרקמו לאורך השנים נוכל להמליץ לכם על ספקים איכותיים, שיהפכו את האירוע שלכם למושלם -קייטרינג ברמה גבוהה עם תפריטים מותאמים אישית, מיתוג ועיצוב בהתאמה אישית לכל חופשת החתונה, צלמים מוכשרים, איפור ושיער, מוסיקה חיה או די.ג\'יי ועוד.'),
 ('מלונות', 'אנו מציעים מגוון אפשרויות של מלונות מרהיבים ביוון, קפריסין ובמגוון יעדים נוספים ברחבי העולם. בין אם אתם חולמים על חתונה על חוף הים, מלון מוקף בטבע או אתר מושלם הצופה להרים, נמצא את המקום המושלם עבורכם.'),
 ('הפקה בפועל', 'במהלך חופשת החתונה, אנו נדאג שהכל יתנהל בצורה חלקה וללא תקלות, בהתאם ללוח הזמנים שבנינו יחד. הצוות המקצועי שלנו יהיה נוכח לכל אורך החופשה, כדי להבטיח שיום החתונה שלכם יהיה חוויה בלתי נשכחת, ואתם תוכלו ליהנות מכל רגע!'),
 ('כשרות', 'אנו ערוכים לתת פתרונות לחתונות כשרות כך שתוכלו לחגוג את היום המיוחד שלכם בהתאם לערכים שלכם. נדאג לכל הפרטים הקולינריים, כולל בחירת ספקי מזון כשרים והקפדה על כל הדרישות ההלכתיות, כדי להבטיח שהחתונה שלכם תהיה מושלמת בכל פרט.'),
]
svc = ''.join(f'<li><details{" open" if i == 0 else ""}><summary>{t}</summary><p>{d}</p></details></li>' for i, (t, d) in enumerate(SERVICES))
featured = ''.join(album_card(A[p]) for p in ('album50', 'album12', 'album11'))
ig = ''.join(f'<a href="{IG}" rel="noopener" aria-label="KAI באינסטגרם">{pic(t, 360, 360, "תמונה מהאינסטגרם של KAI", sizes="20vw")}</a>' for t in ('0da820a56a534870b18af473064a0d36', 'f9b00ae67aa54652a5cac8ba45fc3b6f', '37186afe199f48028af133977b1e2cfd', '0cd023f996ec4fbe839895e39d551ac5', '6500b0689ed04a3dac41219a20662ad5'))

home = f'''
<section class="hero">{pic('5696842646e54c50adb3041f05c7ee6c', 1600, 900, 'שדרת טקס חתונה עם פרחים לבנים על חוף הים בשקיעה', eager=True)}</section>
<section class="band"><div class="wrap intro">
<h1>חולמים על חתונה מושלמת בחו"ל?</h1>
<p class="lead">ברוכים הבאים ל-KAI WEDDING PLANNERS הבית שלכם לחתונה בלתי נשכחת מעבר לים.</p>
<p>אנו מתמחים בהפקת חתונות בלתי נשכחות במדינות כמו יוון, קפריסין, איטליה, צרפת ובכל מקום בעולם שבו אתם חולמים לחגוג את האהבה שלכם.</p>
<a class="btn" href="galleries.html">החתונות שלנו</a>
<details class="more"><summary>קראו עוד</summary>
<p>עם ניסיון עשיר בתחום האירועים מסביב לעולם, אנו נלווה אתכם ונעניק לכם את כל הכלים הדרושים להפקת חופשת חתונה מושלמת,</p>
<p>החל מבחירת המלון, דרך עיצוב ייחודי ועד בחירת הספקים – צוות המומחים שלנו יעבוד יחד אתכם כדי להפוך את החזון שלכם למציאות.</p>
<p>עם רקע מקומי וניסיון רב, נוודא שהכל יתנהל בצורה חלקה ושהאורחים שלכם יהנו מחוויה ייחודית בסביבה עוצרת נשימה.</p>
<p>בואו נצא יחד למסע המרגש הזה ונגשים את חלום החתונה שלכם ביעד המושלם!</p></details>
</div></section>
<hr class="rule">
<section class="band"><div class="wrap">
<div class="sec-head"><div><h2>מחפשים השראה לחתונה המושלמת?</h2>
<p>בגלריות שלנו תמצאו את הרגעים המרגשים והמיוחדים ביותר שיצרנו עבור הזוגות שלנו.</p></div>
<a class="link" href="galleries.html">גלריות נוספות</a></div>
<div class="cards c3">{featured}</div></div></section>
<section class="band" style="padding-top:0"><div class="wrap collage">
{pic('51c15d92a7074a129a2dcdd264798fd8', 900, 1000, 'טקס חתונה על צוק מעל הים', sizes='(max-width:600px) 100vw,55vw')}
{pic('c7564c4223f0425fba329748f8294a2c', 700, 500, 'שדרת טקס עם קשתות זהב ונברשות ליד הים', sizes='(max-width:600px) 50vw,45vw')}
{pic('4c7c1b4ae7824e59bd47411a9f196c8d', 700, 500, 'עריכת שולחן חתונה עם פרחים לבנים ונרות מול הים', sizes='(max-width:600px) 50vw,45vw')}
</div></section>
<hr class="rule">
<section class="band"><div class="wrap split">
<div><h2>השירותים שאנו מציעים</h2>
<p style="color:#444">ב-KAI WEDDING PLANNERS, אנו מתמחים בתכנון חופשות חתונה חלומיות בכל רחבי העולם. צוות המומחים שלנו כאן כדי להגשים את החלום שלכם ולהעניק לכם את כל השירותים הנדרשים לבניית חופשת חתונה מושלמת:</p>
<ul class="svc">{svc}</ul></div>
<div class="svc-img">{pic('714c00c2ba224a239f172a663f9a65e8', 700, 875, 'טקס חתונה בחו"ל', sizes='(max-width:860px) 100vw,50vw')}</div>
</div></section>
<section class="band" style="background:var(--soft)"><div class="wrap about">
<div class="txt"><h2>חתונה מעבר לים</h2>
<p>נשמח לספר את הסיפור האישי שלכם ונוכל לעשות זאת על ידי הכרות עמכם ויצירת בסיס לשיתוף פעולה מלא וליווי צמוד ואישי לכל אורך הדרך. הדרך המשותפת והמרגשת שלנו תתחיל בהכרות בה נלמד על החלומות שלכם, העדפותיכם, סגנון האירוע, מספר האורחים, הגדרת תקציב ועוד.</p>
<p>בהמשך, נוכל להמליץ לכם על מספר יעדים ולוקישניים שיענו על הציפיות שלכם.. יחד נהפוך חלום למציאות. ברשותינו רשימה מגוונת ומרשימה של ריזורטים, וילות, אתרי נופש, מלונות פאר ומלונות בוטיק בכל אחת ממדינות היעד – יוון, קפריסין ואיטליה ולכל סגנון אירוע.</p>
<details class="more"><summary>קראו עוד</summary>
<p>השירות אותו אנו מציעים הוא שרות מלא מא' ועד ת' ולשם כך מלווים אותנו בכל יעד ויעד ובשיתוף פעולה מלא, צוות מקצועי מקומי שנבחר על ידינו בקפידה. נשמח ללוות אתכם בכל התחנות המרגשות שבדרך ונדאג לכל פרט מגדול ועד קטן.</p>
<p>אנחנו מזמינים אתכם להגיד כן בחתונה בלתי נשכחת בלוקיישן אקזוטי מעבר לים.</p>
<p>אחרי שנים רבות של עשייה וניסיון עשיר ומוצלח בהפקות אירועים בכל רחבי הארץ החלטנו לרתום את המוניטין שצברנו, הידע והניסיון ולהציע אירועים אטרקטיביים ומרגשים בלוקיישנים מדהימים מחוץ לגבולות ישראל.</p>
<p>התפקיד שלנו הוא להוביל וללוות אתכם לאירוע הגדול של חייכם - חתונה ייחודית ובעלת חותם אישי. התפקיד שלכם הוא להיות רגועים ולהנות.</p>
<p>המטרה העיקרית שאנו רואים לנגד עינינו היא יצירת אירוע מותאם אישית המביא לידי ביטוי את טעמם, סגנונם ואישיותם של לקוחותינו. בין אם מדובר בחתונה מפוארת ומרובת משתתפים במלון אקסקלוסיבי על הים ובין אם מדובר בחתונה קטנה, אינטימית ומושקעת בוילה מפנקת, אנחנו מבטיחים ליצור את אירוע חייכם תוך שמירה והקפדה על סטנדרטים גבוהים במיוחד.</p></details></div>
<div class="ph">{pic('99145527932c4198b5c8b951639e8832', 700, 875, 'חתונה מעבר לים', sizes='(max-width:860px) 100vw,50vw')}</div>
</div></section>
<section class="band"><div class="wrap">
<div class="sec-head"><h2>עקבו אחרינו באינסטגרם</h2><a class="link" href="{IG}" rel="noopener" dir="ltr">@Kai_wedding_planners</a></div>
<div class="ig">{ig}</div></div></section>
<hr class="rule">
<section class="band cta" id="contact"><div class="wrap box">
<h2>בוא נדבר</h2>
<p>רוצים לשמוע עוד פרטים על חתונה בחו"ל? השאירו פרטים ונחזור אליכם בהקדם:</p>
{lead_form(True)}
<div class="contact-alt"><a class="btn ghost" href="{WA}" rel="noopener">WhatsApp</a><a class="btn ghost" href="mailto:{EMAIL}">{EMAIL}</a></div>
</div></section>'''


# ---------- HOME v2 ----------
STEPS = [
 ('הכרות', 'הדרך המשותפת שלנו מתחילה בהכרות בה נלמד על החלומות שלכם, העדפותיכם, סגנון האירוע, מספר האורחים והתקציב.'),
 ('יעד ולוקיישן', 'נמליץ לכם על מספר יעדים ולוקיישנים שיענו על הציפיות שלכם – ריזורטים, וילות, מלונות פאר ומלונות בוטיק.'),
 ('תכנון וספקים', 'מבחירת המלון, דרך עיצוב ייחודי ועד בחירת הספקים – צוות המומחים שלנו יעבוד יחד אתכם כדי להפוך את החזון שלכם למציאות.'),
 ('הפקה בפועל', 'הצוות המקצועי שלנו נוכח לכל אורך החופשה, כדי שהכל יתנהל בצורה חלקה ואתם תוכלו ליהנות מכל רגע.'),
]
steps = ''.join(f'<li><h3>{t}</h3><p>{d}</p></li>' for t, d in STEPS)
DEST = [('greece.html', 'יוון', 'ae2a79684c9a42d1bf8595f41dbeb5bc', 'מלונות וחתונות', True),
        ('cyprus-hotels.html', 'קפריסין', 'f7f31101c93040c8a9ec41bbb3e3afa2', 'מלונות וחתונות', True),
        ('album11.html', 'טוסקנה', 'd4f8718d7b9041f586938d564254a056', 'חתונה בווילה', False),
        ('album17.html', 'צרפת', 'deab291248f1439c8a91561d2d03de54', 'חתונה בשאטו', False),
        ('galleries.html', 'ישראל', '3fa3da7e48a045529dd9eb00afccb49a', 'חתונות בארץ', False)]
dest = ''.join(f'<a href="{h}" class="{"big" if big else ""}">{pic(i, 900 if big else 600, 620 if big else 750, n, sizes="(max-width:700px) 50vw,33vw")}<b>{n}</b><small>{sm}</small></a>' for h, n, i, sm, big in DEST)
featured2 = ''.join(album_card(A[p]) for p in ('album12', 'album18', 'album16'))
home2 = f'''
<section class="hero2">{pic('5696842646e54c50adb3041f05c7ee6c', 1920, 1080, 'שדרת טקס חתונה עם פרחים לבנים על חוף הים בשקיעה', eager=True)}
<div class="in"><h1>חולמים על חתונה מושלמת בחו"ל?</h1>
<p>ברוכים הבאים ל-KAI WEDDING PLANNERS הבית שלכם לחתונה בלתי נשכחת מעבר לים.</p>
<div class="btns"><a class="btn light" href="#contact">צור קשר</a><a class="btn line" href="galleries.html">החתונות שלנו</a></div></div></section>
<div class="places"><span>יוון</span><span>קפריסין</span><span>איטליה</span><span>צרפת</span><span>ישראל</span></div>
<section class="band"><div class="wrap intro">
<p class="lead">אנו מתמחים בהפקת חתונות בלתי נשכחות במדינות כמו יוון, קפריסין, איטליה, צרפת ובכל מקום בעולם שבו אתם חולמים לחגוג את האהבה שלכם.</p>
<p>עם ניסיון עשיר בתחום האירועים מסביב לעולם, אנו נלווה אתכם ונעניק לכם את כל הכלים הדרושים להפקת חופשת חתונה מושלמת. עם רקע מקומי וניסיון רב, נוודא שהכל יתנהל בצורה חלקה ושהאורחים שלכם יהנו מחוויה ייחודית בסביבה עוצרת נשימה.</p>
</div></section>
<section class="band" id="destinations" style="padding-top:0"><div class="wrap">
<div class="sec-head"><div><span class="eyebrow">היעדים שלנו</span><h2>איפה תתחתנו?</h2></div><a class="link" href="galleries.html">כל החתונות</a></div>
<div class="dest">{dest}</div></div></section>
<hr class="rule">
<section class="band"><div class="wrap">
<div class="sec-head"><div><span class="eyebrow">חתונות אמיתיות</span><h2>מחפשים השראה לחתונה המושלמת?</h2>
<p>בגלריות שלנו תמצאו את הרגעים המרגשים והמיוחדים ביותר שיצרנו עבור הזוגות שלנו.</p></div>
<a class="link" href="galleries.html">גלריות נוספות</a></div>
<div class="cards c3">{featured2}</div></div></section>
<section class="band" style="background:var(--soft)"><div class="wrap">
<div class="sec-head"><div><span class="eyebrow">איך זה עובד</span><h2>חתונה מעבר לים</h2>
<p>השירות אותו אנו מציעים הוא שרות מלא מא' ועד ת' – ליווי צמוד ואישי לכל אורך הדרך.</p></div>
<a class="btn" href="#contact">בואו נתחיל</a></div>
<ol class="steps">{steps}</ol></div></section>
<section class="band"><div class="wrap split">
<div><span class="eyebrow">מה אנחנו עושים</span><h2>השירותים שאנו מציעים</h2>
<p style="color:#444">ב-KAI WEDDING PLANNERS, אנו מתמחים בתכנון חופשות חתונה חלומיות בכל רחבי העולם. צוות המומחים שלנו כאן כדי להגשים את החלום שלכם ולהעניק לכם את כל השירותים הנדרשים לבניית חופשת חתונה מושלמת:</p>
<ul class="svc">{svc}</ul></div>
<div class="svc-img">{pic('714c00c2ba224a239f172a663f9a65e8', 700, 875, 'עריכת שולחן חתונה עם נרות ופרחים מול הים', sizes='(max-width:860px) 100vw,50vw')}</div>
</div></section>
<section class="quote">{pic('51c15d92a7074a129a2dcdd264798fd8', 1920, 1080, 'טקס חתונה על צוק מעל הים', sizes='100vw')}
<blockquote>התפקיד שלנו הוא להוביל וללוות אתכם לאירוע הגדול של חייכם. התפקיד שלכם הוא להיות רגועים ולהנות.<cite>KAI WEDDING PLANNERS</cite></blockquote></section>
<section class="band"><div class="wrap about">
<div class="txt"><span class="eyebrow">עלינו</span><h2>מי אנחנו</h2>
<p>אחרי שנים רבות של עשייה וניסיון עשיר ומוצלח בהפקות אירועים בכל רחבי הארץ החלטנו לרתום את המוניטין שצברנו, הידע והניסיון ולהציע אירועים אטרקטיביים ומרגשים בלוקיישנים מדהימים מחוץ לגבולות ישראל.</p>
<p>המטרה העיקרית שאנו רואים לנגד עינינו היא יצירת אירוע מותאם אישית המביא לידי ביטוי את טעמם, סגנונם ואישיותם של לקוחותינו. בין אם מדובר בחתונה מפוארת ומרובת משתתפים במלון אקסקלוסיבי על הים ובין אם מדובר בחתונה קטנה, אינטימית ומושקעת בוילה מפנקת, אנחנו מבטיחים ליצור את אירוע חייכם תוך שמירה והקפדה על סטנדרטים גבוהים במיוחד.</p></div>
<div class="ph">{pic('c7564c4223f0425fba329748f8294a2c', 700, 875, 'שדרת טקס עם קשתות זהב ונברשות ליד הים', sizes='(max-width:860px) 100vw,50vw')}</div>
</div></section>
<section class="band" style="padding-top:0"><div class="wrap">
<div class="sec-head"><div><span class="eyebrow">מה הזוגות אומרים</span><h2>המלצות</h2></div></div>
<div class="pending">כאן יופיעו 3 המלצות אמיתיות מזוגות (שם, יעד ומשפט אחד) – ממתין לתוכן ממך.</div></div></section>
<section class="band dark" id="contact"><div class="wrap formbox">
<div class="intro" style="margin-bottom:28px"><h2>בוא נדבר</h2><p>רוצים לשמוע עוד פרטים על חתונה בחו"ל? השאירו פרטים ונחזור אליכם בהקדם:</p></div>
{lead_form(True)}
<div class="contact-alt"><a class="btn ghost" href="{WA}" rel="noopener">WhatsApp</a><a class="btn ghost" href="mailto:{EMAIL}">{EMAIL}</a></div>
</div></section>'''

# ---------- DESTINATIONS ----------
CY = dict(title='מלונות לחתונה בקפריסין | חתונה בקפריסין במלון | Kai Wedding', h1='חתונה קסומה בקפריסין', label='מלונות בקפריסין', hero='f7f31101c93040c8a9ec41bbb3e3afa2',
 intro=['מחפשים מקום קסום ומיוחד לחגוג את היום הגדול שלכם? קפריסין היא היעד המושלם לחתונה בלתי נשכחת! עם חופים מדהימים, נופים עוצרי נשימה ומזג אוויר מושלם לאורך כל השנה, קפריסין מציעה את כל מה שדרוש לחתונה חלומית.',
  'חתונה על החוף, טקסים אינטימיים באתרים היסטוריים, או אירועים מרהיבים במלונות יוקרתיים – בקפריסין תוכלו למצוא את המקום המושלם לכל סוגי החתונות.',
  'הצוות המקצועי שלנו ילווה אתכם בכל התהליך, מהתכנון ועד לרגע הגדול, כדי להבטיח שכל פרט יהיה מושלם.\nהפכו את חתונתכם ביעד לחוויה שאין שני לה – חוויית חתונה בקפריסין שמספקת זיכרונות לכל החיים!'],
 hotels=[
 ('hotel1', 'חתונה מהאגדות', None, ['צמוד לחוף ים פרטי ויפהפה מצוי אתר נופש קסום אשר מציע לאורחיו וילות גדולות ומפנקות בריכה מרכזית, בריכות פרטיות מרכז כושר, בר וגינה מטופחת. חדרי המלון מרווחים במיוחד והמלון מתאים לזוגות ומשפחות שמבקשות לחגוג בחתונות קטנות או גדולות על החוף או מסביב לבריכה והבונוס - את טקס החופה ניתן לערוך על החוף עצמו.']),
 ('hotel2', 'טוסקנה בקפריסין', 'f7f31101c93040c8a9ec41bbb3e3afa2', ['מלון זה, הממוקם בלב האזור הפסטורלי של קפריסין המזכיר את טוסקנה באווירתו הכפרית והירוקה, מציע את המקום המושלם לחתונה חלומית. עם נופים עוצרי נשימה של ההרים והים, מרחבים פתוחים ומרהיבים לטקס החופה, ושירות מותאם אישית לכל זוג, מלון זה הוא היעד האידיאלי לחתונה אינטימית ויוקרתית. בנוסף, המלון מציע ספא, בריכה יוקרתית ומסעדות איכותיות, והכל בתוך סביבה טבעית ומרגיעה שמבטיחה חווית חתונה בלתי נשכחת.']),
 ('hotel5', 'חתונת שמש, ים וטברנה', None, ['במפרץ פרטי בתוך גנים מטופחים ורחבי ידיים ממוקם אתר נופש מרהיב ובו בריכת לגונה עוצרת נשימה, מסעדות וברים. לכל חדרי המלון יש מרפסת ממנה נשקף נוף מהפנט לגנים או לים. האורחים שלכם ישמחו לבלות במסעדות המלון, בבר ובספא ויוכלו לקחת חלק בשיעורי יוגה ופילאטיס המתקיימים בו מדי יום. כל חתונה במלון זה, גדולה או קטנה, מבטיחה חוויה יוצאת דופן לאורחים.']),
 ('hotel4', 'חתונה קטנה וחלומית', '59d2f6eeb4fc405ab8fe447a9b785930.jpeg', ['אם אתם מחפשים מקום אינטימי ומרגיע לחתונה,מלון זה הוא היעד המושלם בשבילכם. המלון, הממוקם בכפר ציורי בלב הרי הטרודוס, מציע אווירה פסטורלית עם נופים עוצרי נשימה, שילוב של מסורת ויוקרה, וחוויה אותנטית של חתונה כפרית. תיהנו מטקס חופה אינטימי בלב הטבע, חדרים מפנקים, ספא איכותי, ואירוח ברמה גבוהה – כל מה שצריך כדי להפוך את יום החתונה שלכם לבלתי נשכח.']),
 ('hotel6', 'חתונת ספא בין כרמים ומעיינות', '8730afea36b549de840483db1665fafa.webp', ['בסמוך למעיינות המרפא של קפריסין, בין כרמים, פרדסים ומעיינות שוכן אתר ספא אקסלוסיבי ומיוחד שבו האורחים שלכם יזכו להנות מחופשה חלומית בכל קנה מידה ואתם תזכו בחתונת בוטיק אלגנטית ומוקפדת. במלון זה ניתן לערוך חתונות לאורך כל חודשי השנה.']),
 ('hotel3', 'חתונת הכל כלול מפנקת', '272a1aa8ad954dbbb4f43bbb0537e480.jpeg', ['על אחד החופים היפים בקפריסין ממוקם מלון הכל כלול יוקרתי ומפנק.', 'מחדרי המלון נשקף נוף פנורמי לים. החדרים מרווחים וכוללים מרפסת הפונה אל הנוף. המלון מציע מתקנים רבים שהאורחים שלכם ישמחו לגלות כמו ספא. המלון מתאים לכל סוגי החתונות והיתרון הגדול שלו הוא בכך שזהו מלון הכל כלול עובדה שמצמצמת באופן משמעותי את עלויות החתונה.'])])
GR = dict(title='חתונה ביוון | הפקת חתונה ביוון וכרתים | Kai Wedding', h1='חתונה ביוון', label='מלונות ביוון', hero='6a4b95969f9549aa840fab32417396e3',
 intro=['חתונה ביוון היא חוויה בלתי נשכחת, המשלבת יופי טבעי, היסטוריה עשירה ומסורת תרבותית.', 'מאיים קסומים ועד אתרים היסטוריים מרהיבים, יוון מציעה מגוון בלתי נגמר של מקומות מושלמים לחתונה.',
  'טקס חופה על חוף ים בהיר, מסעדות עם נוף פנורמי או גנים יווניים קסומים – כל זאת מלווה באוכל טעים, שירות מעולה ואווירה רומנטית שאין שני לה.', 'חתונה ביוון היא לא רק אירוע – זו חוויה של נופש, תרבות ואהבה במקום אחד.'],
 hotels=[
 ('hotel21', 'חתונה פרטית', 'de0b9d968a6440248877f5643e104b13', ['אם אתם מחפשים מלון שניתן לסגור את כולו רק לאורחים שלכם, ולהמשיך את המסיבה ללא מגבלה, מלון זה הוא המלון המושלם בשבילכם. המקום מציע פרטיות מוחלטת, גני נוי מהממים ומתחמים מיוחדים לטקס החופה.', 'בנוסף, ניתן לארגן מסיבת בריכה פרטית, ללא מגבלת זמן, כך שתוכלו לחגוג את האירוע שלכם בצורה חופשית ומפנקת. עם שירות מותאם אישית והאווירה המיוחדת, זו הבחירה האידיאלית לחתונה בלתי נשכחת.']),
 ('hotel20', 'חתונת סטייל', '6a4b95969f9549aa840fab32417396e3', ['חופשת חתונה במלון זה היא חוויה יוקרתית, שונה ובלתי נשכחת. עם מיקום קסום וייחודי על חוף ים מדהים, המלון מציע אווירה אלגנטית ומלאה בסטייל לכל זוג שמחפש לחגוג את היום הגדול שלו בצורה שונה והכי מרשימה שיש. תוכלו לערוך את טקס החופה ממש על המזח, ולהמשיך את החגיגות במסיבת בריכה עם מוזיקה עד השעות המאוחרות, ללא מגבלו זמן.', 'החדרים המפנקים והענקיים מספקים נוחות מירבית לאורחים, והאוכל המעולה במלון – המשלב טעמים מקומיים ובינלאומיים – יבטיח חווית אירוח מושלמת.', 'זו הבחירה המושלמת עבור זוגות שמעוניינים בחתונה בלתי נשכחת במיקום ועם הרבה סטייל.']),
 ('copy-of-kaminos', 'חתונה בלב ההר', '31c127f5b19a4e2f9286c6721ca04302', ['עם מיקום קסום באי אביה, המלון מציע נופים עוצרי נשימה של הים וההרים, מה שהופך אותו לתפאורה מושלמת לטקס חופה. המקום מציע פרטיות מוחלטת, כך שתוכלו לסגור את כל המלון לרשותכם ולהרגיש בבית, מבלי להדאיג את פרטיותכם.', 'העיצוב המודרני והאלגנטי של המלון, לצד חדרים מרווחים ומפנקים, מספקים חווית נופש רמה גבוהה לאורחים. השירות המותאם אישית והצוות המקצועי דואגים לכל פרט קטן כדי להבטיח שהחתונה שלכם תהיה מושלמת.', 'המלון מציע גם שירותי ספא, בריכה, מסעדות וברים, כך שתוכלו לשלב בין החתונה לחוויית נופש איכותית לאורחים שלכם.']),
 ('hotel28', 'הכל כלול ביוון', '068c17bad7b14d16a8e31cbbaf53760d', ['חופשת חתונה במלון זה היא חוויה של יוקרה ועידון, המשלבת עיצוב מודרני תוך שמירה על אווירה אינטימית. המלון מציע את השילוב המושלם של אוכל מצויין, חוף פרטי, שירות ברמה גבוהה ומתקנים מהשורה הראשונה, כל זאת תוך כדי שמירה על תחושת קלאסיות ואלגנטיות.', 'מלון זה מציע את החתונה המושלמת לאורחים המחפשים חווית נישואין ברמה הגבוהה ביותר, עם ייחודיות ואלגנטיות חסרת תחרות, במיקום אטרקטיבי שמזמין לחגוג את היום הגדול עם תחושת קסם ונוכחות בלתי נשכחת.']),
 ('hotel30', 'חתונה בכרתים', 'dfb007ee250e4e99a3423e5f0261dd75', ['מלון בוטיק המציע חוויה יוקרתית ובלתי נשכחת, בזכות מספר וילות פרטיות ומפוארות, הממוקמות בנוף קסום של הים. כל וילה מעניקה פרטיות מוחלטת, ומספקת את האווירה המושלמת לחתונה אינטימית עד 50 אורחים, עם שירות ברמה הגבוהה ביותר.\nעם נוף עוצר נשימה ומרחק נסיעה קצר משדה התעופה בכרתים, מדובר במקום אידיאלי לחגוג את היום הגדול שלכם באווירה אקסקלוסיבית ומיוחדת.']),
 ('hotel24', 'אלגנטיות בטבע', 'e4aff8d86c264ada9c12e8f468752cf0.jpeg', ['חופשת חתונה במלון זה היא חוויה יוקרתית ומרגיעה המשלבת את כל המרכיבים שצריך כדי להפוך את היום הגדול לבלתי נשכח: מיקום עוצר נשימה על חוף ים פרטי, פרטיות מוחלטת, שירות אישי ברמה גבוהה ועיצוב אלגנטי. תוכלו להינשא בטקס חופה מול הים, להמשיך לחגוג מסיבת חתונה באווירה אינטימית ולקבל את כל תשומת הלב שהיום הזה דורש, עם מתקנים יוקרתיים, חדרים ענקיים ומפנקים, בריכה, מסעדות גורמה ופעילויות מותאמות אישית לאורחים.'])])

GAL = {}
for f in ('hotels_cy.txt', 'hotels_gr.txt'):
    for line in open(os.path.join(ROOT, 'data', f), encoding='utf-8'):
        k, *ids = line.split(); GAL[k] = ids

def paras(ps): return ''.join(f'<p>{e(p).replace(chr(10), "<br>")}</p>' for p in ps)

def masonry(ids, alt):
    out = []
    for n, t in enumerate(ids, 1):
        out.append(f'<button type="button" data-full="{img(t, 1800, fit=True)}" aria-label="הגדלת תמונה {n}">'
                   f'<img src="{img(t, 600, fit=True)}" srcset="{img(t, 600, fit=True)} 600w, {img(t, 1000, fit=True)} 1000w" sizes="(max-width:600px) 100vw,33vw" alt="{e(alt)} – תמונה {n}" loading="lazy" decoding="async"></button>')
    return '<div class="masonry">' + ''.join(out) + '</div>'

LB = '<div class="lb" role="dialog" aria-modal="true" aria-label="תצוגת תמונה"><button class="x" aria-label="סגירה">×</button><button class="pv" aria-label="הקודמת">›</button><button class="nx" aria-label="הבאה">‹</button><img alt=""><span class="cnt"></span></div>'

def cta_band():
    return f'''<hr class="rule"><section class="band cta"><div class="wrap box"><h2>בוא נדבר</h2>
<p>רוצים לשמוע עוד פרטים על חתונה בחו"ל? השאירו פרטים ונחזור אליכם בהקדם:</p>{lead_form()}</div></section>'''

def dest(name, D, parent_title):
    rows = []
    for slug, t, cover, ps in D['hotels']:
        cover = cover or GAL[slug][0]
        rows.append(f'''<article class="hrow"><a class="ph" href="{slug}.html" aria-label="{e(t)} – תמונות נוספות">{pic(cover, 900, 675, t, sizes='(max-width:760px) 100vw,55vw')}</a>
<div><h2>{e(t)}</h2>{paras(ps)}<a class="link" href="{slug}.html">תמונות נוספות ›</a></div></article>''')
        body = f'''<div class="crumb"><a href="{name}.html">{parent_title}</a> / {e(t)}</div><h1>{e(t)}</h1>'''
        hp = f'''<section class="band"><div class="wrap"><div class="intro" style="margin-bottom:36px">{body}{paras(ps)}</div>
{masonry(GAL[slug], t)}</div></section>{LB}{cta_band()}'''
        write(slug, page(slug, f'{t} | {D["label"]} | Kai Wedding', hp))
    b = f'''<section class="hero">{pic(D['hero'], 1600, 900, D['h1'], eager=True)}</section>
<section class="band"><div class="wrap intro"><h1>{D['h1']}</h1>{paras(D['intro'])}</div></section><hr class="rule">
<section class="band"><div class="wrap rows">{''.join(rows)}</div></section>{cta_band()}'''
    write(name, page(name, D['title'], b))

def write(name, s):
    open(os.path.join(OUT, name + '.html'), 'w', encoding='utf-8').write(s)

os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, 'style.css'), 'w').write(CSS)
write('index', page('index', 'חתונה בקפריסין וביוון | ארגון חתונות בחו״ל | KAI Wedding', home2))
write('v1', page('v1', 'גרסה קודמת | KAI Wedding', home))
dest('cyprus-hotels', CY, 'קפריסין')
dest('greece', GR, 'יוון')

# galleries
order = ['Greece', 'Cyprus', 'Italy', 'France', 'Israel']
present = [c for c in order if any(a['country'] == c for a in ALB)]
flt = '<button type="button" data-c="all" aria-pressed="true">הכל</button>' + ''.join(f'<button type="button" data-c="{c}" aria-pressed="false">{COUNTRY[c]}</button>' for c in present)
cards = ''.join(album_card(a) for c in order for a in ALB if a['country'] == c)
write('galleries', page('galleries', 'Portfolio | Kai wedding', f'''<section class="band"><div class="wrap"><div class="intro" style="margin-bottom:32px">
<h1>החתונות שלנו</h1><p class="lead">יוצרים זיכרונות בלתי נשכחים</p></div><div class="filters" role="group" aria-label="סינון לפי יעד">{flt}</div>
<div class="cards">{cards}</div></div></section>{cta_band()}'''))

# albums
seq = [a for c in order for a in ALB if a['country'] == c]
for i, a in enumerate(seq):
    nx, pv = seq[(i + 1) % len(seq)], seq[i - 1]
    ids = [p['media'] for p in a['photos']]
    b = f'''<section class="band"><div class="wrap"><div class="intro" style="margin-bottom:36px">
<div class="crumb"><a href="galleries.html">גלריה</a> / {e(a['title'])}</div><h1>{e(a['title'])}</h1><p class="lead">{a['he_country']}</p></div>
{masonry(ids, a['names'])}
<div class="pager" style="margin-top:40px"><a class="link" href="{pv['page']}.html">› {e(pv['title'])}</a><a class="link" href="{nx['page']}.html">{e(nx['title'])} ‹</a></div>
</div></section>{LB}{cta_band()}'''
    write(a['page'], page(a['page'], f"{a['names']} | Kai wedding", b))
print('pages:', len([f for f in os.listdir(OUT) if f.endswith('.html')]))

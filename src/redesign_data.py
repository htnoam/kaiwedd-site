"""Shared real content for the four KAI homepage concepts (texts taken from kaiwedd.com)."""
import json, html

IM = json.load(open('/home/claude/ref/opt2/KAI-Option-2-Wix/research/images.json'))
_FULL = {k.split('~')[0].split('.')[0].replace('cb7da2_', ''): k for k in IM}
e = html.escape

LIVE = 'https://www.kaiwedd.com'
LEADS = ('https://script.google.com/macros/s/AKfycbwZ1-ooNy5xLTPk2Pvdji6R8fbxPRf0Ho6gLYecYK5JOjTq1YoPMAF1emL4LKTlXg8lYQ/exec')
WA = 'https://wa.me/972528344374'
IG = 'https://www.instagram.com/kai_wedding_planners/'
MAIL = 'Kaiwedd1@gmail.com'
VIDEO = 'https://video.wixstatic.com/video/cb7da2_eb0756903cbb4650a9f227d4a885603b/{q}/mp4/file.mp4'


def media(i):
    return _FULL.get(i, 'cb7da2_%s~mv2.jpg' % i)


def img(i, w, h=None):
    m = media(i)
    tail = m.split('.')[0][-8:]
    if h is None:
        return f'https://static.wixstatic.com/media/{m}/v1/fit/w_{w},h_{w},q_82,enc_auto/{tail}.jpg'
    return f'https://static.wixstatic.com/media/{m}/v1/fill/w_{w},h_{h},al_c,q_82,enc_auto/{tail}.jpg'


def pic(i, w, h, alt='', cls='', eager=False, sizes='100vw'):
    ss = ', '.join(f'{img(i, int(w * k), int(h * k))} {int(w * k)}w' for k in (0.5, 1, 1.5))
    lz = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ''
    return (f'<img{c} src="{img(i, w, h)}" srcset="{ss}" sizes="{sizes}" width="{w}" height="{h}" '
            f'alt="{e(alt)}" {lz}>')


HERO = '5696842646e54c50adb3041f05c7ee6c'   # ceremony aisle by the sea at sunset
H1 = 'חולמים על חתונה מושלמת בחו"ל?'
LEAD = 'ברוכים הבאים ל-KAI — הבית שלכם לחתונה בלתי נשכחת מעבר לים.'
INTRO = ['אנו מתמחים בהפקת חתונות בלתי נשכחות במדינות כמו יוון, קפריסין, איטליה, צרפת ובכל מקום בעולם שבו אתם חולמים לחגוג את האהבה שלכם.',
         'עם ניסיון עשיר בתחום האירועים מסביב לעולם, אנו נלווה אתכם ונעניק לכם את כל הכלים הדרושים להפקת חופשת חתונה מושלמת – מבחירת המלון, דרך עיצוב ייחודי ועד בחירת הספקים.',
         'עם רקע מקומי וניסיון רב, נוודא שהכל יתנהל בצורה חלקה ושהאורחים שלכם יהנו מחוויה ייחודית בסביבה עוצרת נשימה.']

DEST = [  # (key, name, image, short text, link)
    ('cy', 'קפריסין', 'fa845ebc0396428b95a2a68862e8d85e',
     'חופים מדהימים, נופים עוצרי נשימה ומזג אוויר מושלם לאורך כל השנה. חתונה על החוף, טקס אינטימי או אירוע במלון יוקרה.',
     LIVE + '/cyprus-hotels'),
    ('gr', 'יוון', 'ebbe545542b94f3ca835defe63b17710',
     'יופי טבעי, היסטוריה עשירה ומסורת. טקס על חוף ים בהיר, נוף פנורמי או גנים יווניים קסומים.',
     LIVE + '/greece'),
]
MORE_DEST = [('איטליה', 'd4f8718d7b9041f586938d564254a056'), ('צרפת', 'deab291248f1439c8a91561d2d03de54')]

ALBUMS = [  # (names, place, cover, link)
    ('Osher & Netanel', 'יוון', 'ae2a79684c9a42d1bf8595f41dbeb5bc', LIVE + '/album50'),
    ('Michal & Ilan', 'קפריסין', '5b92f91dd28c4c569d7c19a7825296cc', LIVE + '/album12'),
    ('Lorene & Amir', 'טוסקנה, איטליה', 'd4f8718d7b9041f586938d564254a056', LIVE + '/album11'),
    ('Tamar & Amit', 'צרפת', 'deab291248f1439c8a91561d2d03de54', LIVE + '/album17'),
    ('Moriah & Daniel', 'יוון', '7c69f8cf64054e48b4f2972eaf269177', LIVE + '/album18'),
    ('Betty & Barak', 'קפריסין', 'c33635441df046f78a964644d834bd03', LIVE + '/album16'),
]

STEPS = [
    ('היכרות', 'הדרך המשותפת מתחילה בשיחה שבה נלמד על החלומות שלכם, הסגנון, מספר האורחים והתקציב.'),
    ('יעד ולוקיישן', 'נמליץ על יעדים ולוקיישנים שעונים על הציפיות שלכם – ריזורטים, וילות, מלונות פאר ומלונות בוטיק.'),
    ('תכנון וספקים', 'מבחירת המלון, דרך עיצוב ייחודי ועד בחירת הספקים – נעבוד יחד אתכם כדי להפוך את החזון למציאות.'),
    ('הפקה בפועל', 'הצוות שלנו נוכח לאורך כל החופשה, כדי שהכל יתנהל בצורה חלקה ואתם תוכלו ליהנות מכל רגע.'),
]

# Real testimonials do not exist on the site yet: the block is designed, the text is a marked placeholder.
TESTI_NOTE = 'מקום להמלצה אמיתית מזוג – תתווסף לפני העלייה לאוויר'

DETAILS = ['0c655c7fc57942b49cf21247d4ab7dc5', 'd0b87fc1deee4eb293f1df03e343af9e', 'a8260d0209e44c6e978f6c48523c6690',
           'ebbe545542b94f3ca835defe63b17710', '2310e89df5524063ab8103561ece4bd5', 'ddce088cfe3f45aab9f80e3101c87d86']

FIELDS = [('name', 'שם מלא', 'text', True, 'name'), ('phone', 'טלפון', 'tel', True, 'tel'),
          ('email', 'אימייל', 'email', False, 'email'), ('place', 'מיקום החתונה (אם ידוע)', 'text', False, 'off'),
          ('guests', 'מספר אורחים משוער', 'text', False, 'off')]


def form(fid, cls=''):
    f = ''.join(f'<label><span>{l}{" *" if r else ""}</span><input name="{n}" type="{t}" autocomplete="{a}"'
                f'{" required" if r else ""}{" dir=ltr" if t in ("tel", "email") else ""}></label>' for n, l, t, r, a in FIELDS)
    return (f'<form class="lead {cls}" id="{fid}" novalidate>{f}<label class="wide"><span>הודעה</span>'
            f'<textarea name="message" rows="3"></textarea></label>'
            f'<input type="text" name="website" tabindex="-1" autocomplete="off" class="hp" aria-hidden="true">'
            f'<button type="submit">שליחה</button><p class="msg" role="status" aria-live="polite"></p></form>')


FORM_JS = '''
document.querySelectorAll('form.lead').forEach(function(f){f.addEventListener('submit',function(e){e.preventDefault();
 var m=f.querySelector('.msg');if(!f.checkValidity()){f.reportValidity();return}
 var b=f.querySelector('button');b.disabled=true;m.textContent='שולח...';
 var d=new URLSearchParams(new FormData(f));d.append('_page',document.body.dataset.concept||'redesign');d.append('_form',f.id);
 fetch('%s',{method:'POST',mode:'no-cors',body:d}).then(function(){f.reset();m.textContent='תודה! נחזור אליכם בהקדם.'})
 .catch(function(){m.textContent='השליחה נכשלה. אפשר לכתוב לנו בוואטסאפ.'}).finally(function(){b.disabled=false})})});
''' % LEADS

REVEAL_JS = '''
if(!matchMedia('(prefers-reduced-motion: reduce)').matches&&'IntersectionObserver' in window){
 var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}})},{rootMargin:'0px 0px -8% 0px'});
 document.querySelectorAll('.rv').forEach(function(el){el.classList.add('pre');io.observe(el)})}
'''

MENU_JS = '''
var mb=document.querySelector('.menu-btn'),nv=document.querySelector('.nav');
if(mb){mb.addEventListener('click',function(){var o=document.body.classList.toggle('nav-open');mb.setAttribute('aria-expanded',o)});
 nv.querySelectorAll('a').forEach(function(a){a.addEventListener('click',function(){document.body.classList.remove('nav-open');mb.setAttribute('aria-expanded','false')})})}
'''

WA_ICON = ('<svg viewBox="0 0 32 32" width="20" height="20" aria-hidden="true"><path fill="currentColor" d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6c-2 0-3.9-.5-5.6-1.5l-.4-.2-3.9 1 1-3.8-.3-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1-.3-.1-.5-.2-.7.2-.2.3-.8 1-1 1.2-.2.2-.4.2-.7.1a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.7.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4-.3.3-1.2 1.2-1.2 2.9s1.2 3.3 1.4 3.6c.2.2 2.4 3.7 5.8 5.1 2.2.9 3 1 4.1.8.7-.1 1.9-.8 2.2-1.5.3-.8.3-1.4.2-1.5-.1-.1-.3-.2-.6-.3z"/></svg>')


def page(concept_id, title, fonts, css, body, extra_js=''):
    return f'''<!DOCTYPE html>
<html lang="he" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>{e(title)} | KAI – קונספט עיצובי</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://static.wixstatic.com">
<link href="https://fonts.googleapis.com/css2?{fonts}&display=swap" rel="stylesheet">
<style>
*,*::before,*::after{{box-sizing:border-box}}html{{-webkit-text-size-adjust:100%;scroll-behavior:smooth}}
@media (prefers-reduced-motion:reduce){{html{{scroll-behavior:auto}}*{{animation:none!important;transition:none!important}}}}
body{{margin:0}}img,video{{display:block;max-width:100%;height:auto}}a{{color:inherit}}
.hp{{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);opacity:0}}html,body{{overflow-x:clip}}
.skip{{position:absolute;top:8px;right:8px;z-index:200;padding:10px 16px;background:#000;color:#fff;clip-path:inset(50%)}}.skip:focus{{clip-path:none}}
:focus-visible{{outline:2px solid currentColor;outline-offset:3px}}
.rv.pre{{opacity:0;transform:translateY(18px);transition:opacity .9s ease,transform .9s ease}}.rv.in{{opacity:1;transform:none}}
.concept-bar{{position:fixed;inset:auto auto 12px 12px;z-index:150;font:500 12px/1 system-ui,sans-serif;background:rgba(20,20,20,.86);color:#fff;
 padding:9px 12px;border-radius:2px;text-decoration:none;letter-spacing:.02em}}
{css}
</style></head>
<body data-concept="{concept_id}"><a class="skip" href="#main">דלג לתוכן</a>
{body}
<a class="concept-bar" href="index.html" dir="ltr">← All concepts</a>
<script>{MENU_JS}{FORM_JS}{REVEAL_JS}{extra_js}</script>
</body></html>'''

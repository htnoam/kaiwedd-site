# Builds 10 visual variants of the clone homepage. Layout untouched: only colour, type, buttons, header.
import os, re, shutil, glob, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CL = os.path.join(ROOT, 'clone')
FS = '/tmp/fs/node_modules/@fontsource'

FONTS = {  # family -> (pkg, weights)
    'Frank Ruhl Libre': ('frank-ruhl-libre', [300, 400, 500]),
    'Heebo': ('heebo', [300, 400, 500]),
    'Bellefair': ('bellefair', [400]),
    'Noto Serif Hebrew': ('noto-serif-hebrew', [300, 400, 500]),
    'David Libre': ('david-libre', [400, 500]),
    'Rubik': ('rubik', [300, 400, 500]),
    'Suez One': ('suez-one', [400]),
    'Assistant': ('assistant', [300, 400, 500]),
    'Cormorant Garamond': ('cormorant-garamond', [300, 400, 500]),
}

def font_face(fam):
    pkg, ws = FONTS[fam]
    out = []
    for w in ws:
        for sub in ('hebrew', 'latin'):
            f = f'{pkg}-{sub}-{w}-normal.woff2'
            src = os.path.join(FS, pkg, 'files', f)
            if not os.path.exists(src):
                continue
            os.makedirs(os.path.join(CL, 'fonts'), exist_ok=True)
            shutil.copy(src, os.path.join(CL, 'fonts', f))
            rng = 'U+0590-05FF,U+200C-2010,U+20AA,U+25CC,U+FB1D-FB4F' if sub == 'hebrew' else 'U+0000-00FF,U+2000-206F,U+20AC'
            out.append(f"@font-face{{font-family:'{fam}';font-weight:{w};font-display:swap;src:url(fonts/{f}) format('woff2');unicode-range:{rng}}}")
    return '\n'.join(out)

# bg, alt (light boxes), foot, hdr, hdrtxt, text, head, accent, btn, btntxt, line, radius, hf (heading font), hw, bf (body font), lf (logo font), ls (logo spacing), up (heading caps/letterspacing)
V = [
 dict(slug='charcoal', he='פחם קלאסי', en='Charcoal Classic',
      d='הכיוון של המוקאפ המחייב: לבן נקי, טקסט פחם, כותרות סריף עדינות, כפתורים מלבניים כהים.',
      bg='#ffffff', alt='#f4f3f1', foot='#f4f3f1', hdr='#ffffff', hdrtxt='#282626', text='#4a4747', head='#282626',
      accent='#282626', btn='#282626', btntxt='#ffffff', line='#c9c6c2', radius='0', hf='Frank Ruhl Libre', hw=400,
      bf='Assistant', lf='Cormorant Garamond', ls='.18em'),
 dict(slug='sand', he='חול ים תיכוני', en='Mediterranean Sand',
      d='רקע חול חמים, הדגשות טרקוטה, כותרות Bellefair אלגנטיות. מרגיש קיץ בקפריסין.',
      bg='#f6f0e7', alt='#ece2d3', foot='#ece2d3', hdr='#f6f0e7', hdrtxt='#3d2f27', text='#5b4a3f', head='#3d2f27',
      accent='#b5654a', btn='#b5654a', btntxt='#ffffff', line='#cdb9a3', radius='2px', hf='Bellefair', hw=400,
      bf='Heebo', lf='Cormorant Garamond', ls='.2em'),
 dict(slug='aegean', he='כחול אגאי', en='Aegean Blue',
      d='לבן עם כחול ים עמוק, כותרות סריף עבריות. מתאים במיוחד לחתונות ביוון.',
      bg='#ffffff', alt='#edf2f6', foot='#1f3a5f', hdr='#ffffff', hdrtxt='#1f3a5f', text='#44556b', head='#1f3a5f',
      accent='#1f3a5f', btn='#1f3a5f', btntxt='#ffffff', line='#b9c7d6', radius='0', hf='Noto Serif Hebrew', hw=300,
      bf='Heebo', lf='Cormorant Garamond', ls='.16em', footdark=True),
 dict(slug='olive', he='מטע זיתים', en='Olive Grove',
      d='שמנת וירוק זית, טיפוגרפיה ספרותית (David Libre). שקט, טבעי ובוגר.',
      bg='#f5f3ea', alt='#e7e4d4', foot='#e7e4d4', hdr='#f5f3ea', hdrtxt='#3b4226', text='#565c45', head='#3b4226',
      accent='#5e6b3c', btn='#5e6b3c', btntxt='#ffffff', line='#c3c2a6', radius='0', hf='David Libre', hw=400,
      bf='Assistant', lf='Cormorant Garamond', ls='.2em'),
 dict(slug='midnight', he='חצות יוקרתי', en='Midnight Luxe',
      d='אתר כהה כולו עם זהב שמפניה. דרמטי ויוקרתי, התמונות "קופצות" מהמסך.',
      bg='#141414', alt='#1f1e1c', foot='#0d0d0d', hdr='#0d0d0d', hdrtxt='#e9dfc9', text='#c9c2b4', head='#f1e9d6',
      accent='#c8a96a', btn='#c8a96a', btntxt='#141414', line='#4a4436', radius='0', hf='Frank Ruhl Libre', hw=300,
      bf='Heebo', lf='Cormorant Garamond', ls='.22em', dark=True),
 dict(slug='blush', he='ורוד אבקתי', en='Blush Romance',
      d='ורוד עדין וחום-ורד, כפתורים מעוגלים. רומנטי ורך, מדבר ישר לכלות.',
      bg='#fbf4f2', alt='#f3e4e0', foot='#f3e4e0', hdr='#fbf4f2', hdrtxt='#5a3f3f', text='#6e5656', head='#5a3f3f',
      accent='#b07a7a', btn='#b07a7a', btntxt='#ffffff', line='#dcc0ba', radius='40px', hf='Bellefair', hw=400,
      bf='Assistant', lf='Cormorant Garamond', ls='.16em'),
 dict(slug='gallery', he='גלריה מינימלית', en='Minimal Gallery',
      d='שחור-לבן טהור, אות אחת (Heebo) בכל האתר, כפתורי מסגרת. נותן לתמונות לדבר.',
      bg='#ffffff', alt='#ffffff', foot='#ffffff', hdr='#ffffff', hdrtxt='#000000', text='#333333', head='#000000',
      accent='#000000', btn='transparent', btntxt='#000000', btnborder='#000000', line='#000000', radius='0',
      hf='Heebo', hw=300, bf='Heebo', lf='Heebo', ls='.3em', up=True),
 dict(slug='santorini', he='סנטוריני', en='Santorini',
      d='לבן בוהק וכחול קובלט חזק, Rubik מודרני. נקי, בהיר ועכשווי.',
      bg='#ffffff', alt='#eef3fb', foot='#eef3fb', hdr='#ffffff', hdrtxt='#1e4fa3', text='#3f4a5c', head='#1e4fa3',
      accent='#1e4fa3', btn='#1e4fa3', btntxt='#ffffff', line='#b5c6e4', radius='6px', hf='Rubik', hw=400,
      bf='Rubik', lf='Rubik', ls='.12em', lw=500, bw=300),
 dict(slug='sunset', he='שקיעה בקפריסין', en='Cyprus Sunset',
      d='שמנת חמה עם כתום שקיעה וכותרות Suez One בולטות. אנרגטי ושמח.',
      bg='#fff8f0', alt='#fbe8d6', foot='#3a2a22', hdr='#fff8f0', hdrtxt='#3a2a22', text='#5e4a3e', head='#3a2a22',
      accent='#d9783b', btn='#d9783b', btntxt='#ffffff', line='#e8c7a8', radius='4px', hf='Suez One', hw=400,
      bf='Heebo', lf='Suez One', ls='.08em', footdark=True),
 dict(slug='linen', he='אבן ופשתן', en='Stone & Linen',
      d='אפור-בז\' ופשתן, טקסט טאופ, כותרות סריף קלות ומרווחות. רגוע ומתוחכם.',
      bg='#f2efea', alt='#e6e0d7', foot='#6f6259', hdr='#f2efea', hdrtxt='#4b413a', text='#6f6259', head='#4b413a',
      accent='#6f6259', btn='#4b413a', btntxt='#f2efea', line='#c8bfb3', radius='0', hf='Frank Ruhl Libre', hw=300,
      bf='Assistant', lf='Cormorant Garamond', ls='.24em', footdark=True),
    dict(slug='champagne', he='שמפניה וקרם', en='Champagne & Cream',
      d='בהשראת overseas.events: תמונה מובילה במסך מלא עם כותרת ושני כפתורים, כרטיסי יעדים (קפריסין/יוון), המלצות זוגות, "נעים להכיר", כפתור זהב אחד שחוזר, קרם וזהב שמפניה, צמדי כותרות ופינות מעוגלות.',
      bg='#ffffff', alt='#f0ede4', foot='#f0ede4', hdr='#ffffff', hdrtxt='#424242', text='#5a5650', head='#424242',
      accent='#ceae7d', btn='#ceae7d', btntxt='#ffffff', line='#d9cfbe', radius='40px', hf='Frank Ruhl Libre', hw=300,
      bf='Assistant', lf='Cormorant Garamond', ls='.22em',
      layout=True, extra='''.kv-eyebrow{display:block;margin:0 0 10px!important;text-align:center!important}
.kv-eyebrow,.kv-eyebrow *{font-family:Assistant,sans-serif!important;font-size:14px!important;letter-spacing:.32em!important;color:#ceae7d!important;font-weight:500!important;line-height:1.4!important}
@media (max-width:767px){.kv-eyebrow,.kv-eyebrow *{font-size:12px!important;letter-spacing:.24em!important}}
#PAGES_CONTAINER wow-image img,#PAGES_CONTAINER .wixui-image img{border-radius:8px}
.gallery-item-container,.gallery-item-wrapper{border-radius:8px!important;overflow:hidden!important}
#comp-m33ec63n2 [data-testid=colorUnderlay],#comp-m33ec63y2 [data-testid=colorUnderlay]{border-radius:8px}
#SITE_HEADER{box-shadow:none!important;border-bottom:1px solid #eee6d8}
@media (max-width:767px){html body #SITE_CONTAINER #comp-m2lwb6yi,html body #SITE_CONTAINER #comp-m2lwb6yi *{letter-spacing:.04em!important;font-size:19px!important}}''',
      js='''(function(){var P=location.pathname.split('/').pop().replace(/\\.(m\\.)?html$/,'').replace(/\\.m$/,'');var EB={'cyprus-hotels':'יעדים · קפריסין','greece':'יעדים · יוון','galleries':'גלריה','copy-of-kaminos':'המלונות שלנו'};var eb=EB[P]||(/^hotel/.test(P)?'המלונות שלנו':/^album/.test(P)?'מהחתונות שלנו':'');
if(eb){var h1=document.querySelector('#PAGES_CONTAINER .wixui-rich-text h1');if(h1&&!h1.parentNode.querySelector('.kv-eyebrow')){var q=document.createElement('p');q.className='kv-eyebrow';q.textContent=eb;h1.parentNode.insertBefore(q,h1);}}
var M=[["חולמים על","קפריסין · יוון"],["השירותים","מה אנחנו עושים"],["השראה","החתונות שלנו"],["מעבר לים","למה בחו״ל"],["אינסטגרם","הצטרפו אלינו"],["נדבר","צרו קשר"]];
document.querySelectorAll('#PAGES_CONTAINER .wixui-rich-text, #SITE_FOOTER .wixui-rich-text').forEach(function(e){var h=e.querySelector('h1,h2,h3');if(!h)return;var t=h.textContent;
for(var i=0;i<M.length;i++){if(t.indexOf(M[i][0])>=0&&!e.querySelector('.kv-eyebrow')){if(h.tagName=='H3'&&M[i][0]!='אינסטגרם')return;var p=document.createElement('p');p.className='kv-eyebrow';p.textContent=M[i][1];h.parentNode.insertBefore(p,h);M.splice(i,1);return}}});})();'''),
]


CH_CSS = """
*:has(> #comp-m33ec62i){display:flex!important;flex-direction:column!important}
*:has(> #comp-m33ec62i) > *{grid-area:auto!important;align-self:stretch!important;width:auto!important}
#comp-m33cpzxu4{position:relative!important;height:86vh!important;min-height:560px!important;max-height:900px}
#comp-m33cpzxu4 > :not(.kv-hero){visibility:hidden!important}
.kv-hero{position:absolute;inset:0;z-index:5;background:url(%(hero)s) center 40%%/cover no-repeat;display:flex;align-items:flex-end;justify-content:center;direction:rtl}
.kv-hero::before{content:"";position:absolute;inset:0;background:linear-gradient(to top,rgba(30,24,16,.62) 0%%,rgba(30,24,16,.18) 45%%,rgba(30,24,16,0) 70%%)}
.kv-hero .in{position:relative;text-align:center;color:#fff;padding:0 24px 12vh;max-width:900px}
.kv-hero .eb{font:500 14px/1.4 Assistant,sans-serif;letter-spacing:.34em;color:#f0e2c6}
.kv-hero h2{font:300 clamp(34px,5.4vw,64px)/1.15 'Frank Ruhl Libre',serif;margin:14px 0 30px;color:#fff;letter-spacing:.01em}
.kv-btns{display:flex;gap:14px;justify-content:center;flex-wrap:wrap}
.kv-btn{display:inline-flex;align-items:center;justify-content:center;height:44px;padding:0 26px;border-radius:40px;font:500 15px/1 Assistant,sans-serif;letter-spacing:.04em;text-decoration:none;border:1px solid #ceae7d;background:#ceae7d;color:#fff;cursor:pointer}
.kv-btn.o{background:transparent;border-color:#fff;color:#fff}
.kv-btn.o.d{border-color:#424242;color:#424242}
.kv-sec{direction:rtl;padding:80px 20px;text-align:center;font-family:Assistant,sans-serif;color:#5a5650}
.kv-sec.cr{background:#f0ede4}
.kv-sec .eb{font:500 14px/1.4 Assistant,sans-serif;letter-spacing:.32em;color:#ceae7d}
.kv-sec h2{font:300 32px/1.3 'Frank Ruhl Libre',serif;color:#424242;margin:10px 0 16px}
.kv-sec .lead{max-width:680px;margin:0 auto 40px;font-size:17px;line-height:1.7}
.kv-dest{display:grid;grid-template-columns:repeat(2,minmax(0,420px));gap:32px;justify-content:center}
.kv-dest a{display:block;background:#f0ede4;padding:16px 16px 22px;border-radius:10px;text-decoration:none;color:#424242;transition:transform .3s}
.kv-dest a:hover{transform:translateY(-4px)}
.kv-dest img{width:100%%;aspect-ratio:4/5;object-fit:cover;border-radius:8px;display:block}
.kv-dest .pill{display:inline-block;margin-top:-22px;position:relative;background:#fff;border-radius:40px;padding:10px 30px;font:500 15px/1 Assistant,sans-serif;letter-spacing:.2em}
.kv-dest p{margin:16px 8px 0;font-size:16px;line-height:1.6;color:#5a5650}
.kv-tst{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:28px;max-width:1100px;margin:0 auto}
.kv-tst figure{margin:0;background:#fff;border-radius:10px;padding:36px 28px;text-align:center}
.kv-tst blockquote{margin:0 0 20px;font:300 19px/1.6 'Frank Ruhl Libre',serif;color:#424242}
.kv-tst figcaption{font:500 14px/1.5 Assistant,sans-serif;letter-spacing:.12em;color:#ceae7d}
.kv-ph{display:inline-block;background:#fff6e3;color:#9a7b45;border:1px dashed #ceae7d;border-radius:4px;font:500 12px/1 Assistant,sans-serif;padding:6px 10px;margin-bottom:14px;letter-spacing:0}
.kv-about{display:grid;grid-template-columns:minmax(0,420px) minmax(0,520px);gap:56px;justify-content:center;align-items:center;text-align:start;max-width:1100px;margin:0 auto}
.kv-about .photo{aspect-ratio:4/5;border-radius:10px;background:#f0ede4 url(%(about)s) center/cover;display:flex;align-items:flex-end;justify-content:center;padding:18px}
.kv-about h2{text-align:start}
.kv-about p{font-size:17px;line-height:1.7;margin:0 0 16px}
@media (max-width:767px){
 #comp-m33cpzxu4{height:78vh!important;min-height:480px!important}
 .kv-hero .in{padding-bottom:9vh}.kv-hero h2{font-size:24px;margin:10px 0 20px}.kv-hero .in{padding-left:16px;padding-right:16px}.kv-hero .kv-btns{flex-wrap:nowrap;gap:8px}.kv-hero .kv-btn{height:36px;padding:0 16px;font-size:13px;letter-spacing:.02em;white-space:nowrap}.kv-hero .eb{font-size:12px;letter-spacing:.26em}
 .kv-btn{height:40px;padding:0 22px;font-size:14px}
 .kv-sec{padding:48px 20px}.kv-sec h2{font-size:24px}.kv-sec .lead{font-size:16px;margin-bottom:28px}
 .kv-dest,.kv-tst{grid-template-columns:1fr;gap:20px}
 .kv-dest img{aspect-ratio:4/3}
 .kv-about{grid-template-columns:1fr;gap:28px;text-align:center}.kv-about h2{text-align:center}
 .kv-about .photo{aspect-ratio:4/3}
 .kv-tst blockquote{font-size:17px}
}
""" % dict(hero='https://static.wixstatic.com/media/cb7da2_45834e28b5594334966d3ea204ed52cf~mv2.jpg/v1/fill/w_1920,h_1280,al_c,q_85,enc_auto/cb7da2_45834e28b5594334966d3ea204ed52cf.jpg', about='')

WA = 'https://wa.me/972528344374'
CH_HERO = '<div class="kv-hero"><div class="in"><div class="eb">חתונות יעד · קפריסין · יוון</div><h2>החתונה שחלמתם עליה,<br>מתוכננת עד הפרט האחרון</h2><div class="kv-btns"><a class="kv-btn" href="#comp-m35t6h80" data-kv-go>לתיאום שיחת היכרות</a><a class="kv-btn o" href="' + WA + '" target="_blank" rel="noopener">וואטסאפ</a></div></div></div>'
CH_DEST = ('<section class="kv-sec"><div class="eb">היעדים שלנו</div><h2>איפה נחגוג?</h2><p class="lead">מלונות ואחוזות שבחרנו בקפידה בשני היעדים האהובים עלינו, עם צוות מקומי שמכיר כל פינה.</p>'
  '<div class="kv-dest"><a href="cyprus-hotels"><img loading="lazy" src="' + 'https://static.wixstatic.com/media/cb7da2_f585b28fca68427a8c066f501e24b3b3~mv2.jpg/v1/fill/w_840,h_1050,al_c,q_85,enc_auto/cb7da2_92443caef7614496934e9282ef4a0c64.jpg' + '" alt="חתונה בקפריסין"><span class="pill">קפריסין</span><p>חופים, צוקים ושקיעות, שעה טיסה מהבית.</p></a>'
  '<a href="greece"><img loading="lazy" src="' + 'https://static.wixstatic.com/media/cb7da2_55412f6fe9f64aad83b9d7ad181b1483~mv2.jpg/v1/fill/w_840,h_1050,al_c,q_85,enc_auto/cb7da2_55412f6fe9f64aad83b9d7ad181b1483.jpg' + '" alt="חתונה ביוון"><span class="pill">יוון</span><p>איים, כפרים לבנים ומים בצבע טורקיז.</p></a></div></section>')
_q = '<figure><span class="kv-ph">ציטוט לדוגמה – ימולא בהמלצה אמיתית</span><blockquote>כאן יופיע ציטוט קצר של זוג על החוויה איתכם.</blockquote><figcaption>שם הזוג · מקום · מספר אורחים</figcaption></figure>'
CH_TST = '<section class="kv-sec cr"><div class="eb">מה הזוגות אומרים</div><h2>זיכרונות מהחתונות</h2><p class="lead">שלוש המלצות קצרות של זוגות אמיתיים.</p><div class="kv-tst">' + _q * 3 + '</div></section>'
CH_ABOUT = ('<section class="kv-sec"><div class="kv-about"><div class="photo"><span class="kv-ph">כאן תמונה שלך</span></div><div><div class="eb">נעים להכיר</div><h2>אני נעם, ואני אתכם מהשיחה הראשונה ועד הריקוד האחרון</h2>'
  '<p><span class="kv-ph">טקסט טיוטה – לעריכה שלך</span><br>מאחוריי שנים של הפקת אירועים, והיום אני מתכנן חתונות יעד בקפריסין וביוון. אני בוחר איתכם את המקום, מחבר את הספקים הנכונים ומנהל את כל הפרטים, כדי שאתם פשוט תגיעו ותיהנו.</p>'
  '<div class="kv-btns" style="justify-content:flex-start"><a class="kv-btn" href="#comp-m35t6h80" data-kv-go>לתיאום שיחת היכרות</a><a class="kv-btn o d" href="' + WA + '" target="_blank" rel="noopener">וואטסאפ</a></div></div></div></section>')
CH_JS = "document.addEventListener('click',function(e){var a=e.target.closest('[data-kv-go]');if(!a)return;e.preventDefault();var t=document.getElementById('comp-m35t6h80')||document.getElementById('SITE_FOOTER');if(t)t.scrollIntoView({behavior:'smooth'});});"


def css(v):
    fams = {v['hf'], v['bf'], v['lf']}
    ff = '\n'.join(font_face(f) for f in fams)
    bb = v.get('btnborder')
    fd = v.get('footdark') or v.get('dark')
    hf = f"'{v['hf']}',serif" if 'Heebo' not in v['hf'] and 'Rubik' not in v['hf'] else f"'{v['hf']}',sans-serif"
    up = 'letter-spacing:.06em;' if v.get('up') else ''
    return ff + v.get('extra', '') + f"""
:root{{--kv-bg:{v['bg']};--kv-text:{v['text']};--kv-head:{v['head']};--kv-acc:{v['accent']}}}
html,body,#SITE_CONTAINER,#site-root,#masterPage{{background:{v['bg']}!important}}
#PAGES_CONTAINER [data-testid=colorUnderlay],#site-root>div>[data-testid=colorUnderlay]{{background:{v['bg']}!important}}
#comp-m33ec63n2 [data-testid=colorUnderlay],#comp-m33ec63y2 [data-testid=colorUnderlay],[data-kv-alt] [data-testid=colorUnderlay]{{background:{v['alt']}!important}}
#comp-l765io40 [data-testid=colorUnderlay],#SITE_FOOTER [data-testid=colorUnderlay]{{background:{v['foot']}!important}}
#SITE_HEADER [data-testid=colorUnderlay],#SITE_HEADER nav{{background:{v['hdr']}!important}}
#SITE_HEADER{{box-shadow:{'none' if v.get('dark') else '0 1px 0 '+v['line']}!important}}
#SITE_HEADER .wixui-horizontal-menu__item-label,#SITE_HEADER .wixui-horizontal-menu__item *{{color:{v['hdrtxt']}!important;font-family:'{v['bf']}',sans-serif!important}}
#SITE_HEADER [aria-current=page],#SITE_HEADER .wixui-horizontal-menu__item [data-selected]{{border-color:{v['accent']}!important}}
#comp-m2lwb6yi,#comp-m2lwb6yi *{{font-family:'{v['lf']}',serif!important;letter-spacing:{v['ls']}!important;color:{v['hdrtxt']}!important;font-weight:{v.get('lw',400)}!important}}
html #SITE_CONTAINER :is(p,span,a,li,button,label,input,textarea,div){{font-family:'{v['bf']}',sans-serif!important}}
html #SITE_CONTAINER :is(b,strong){{font-family:'{v['bf']}',sans-serif!important;font-weight:500!important}}
@media (max-width:767px){{html #SITE_CONTAINER #comp-m2lwb6yi *{{letter-spacing:.04em!important}}}}
.wixui-rich-text,.wixui-rich-text *{{font-family:'{v['bf']}',sans-serif!important;font-weight:{v.get('bw',300)}}}
.wixui-rich-text [data-kv=h],.wixui-rich-text [data-kv=h] *,.wixui-rich-text h1,.wixui-rich-text h2,.wixui-rich-text h3,.wixui-rich-text h1 *,.wixui-rich-text h2 *,.wixui-rich-text h3 *{{font-family:{hf}!important;font-weight:{v['hw']}!important;{up}}}
#comp-m2lwb6yi .wixui-rich-text *{{font-family:'{v['lf']}',serif!important}}
#comp-m2lwb6yi,#comp-m2lwb6yi a{{background:transparent!important;border:0!important}}
#comp-m35xug77 button[data-testid=buttonElement],#comp-l6nizfe21 button[data-testid=buttonElement],.wixui-button,#SITE_HEADER a[class*=StylableButton],a[class*=StylableButton]:not(#comp-m2lwb6yi a){{background:{v['btn']}!important;border-radius:{v['radius']}!important;{'border:1px solid '+bb+'!important;' if bb else 'border:0!important;'}}}
.wixui-button *,a[class*=StylableButton] *{{color:{v['btntxt']}!important;font-family:'{v['bf']}',sans-serif!important;letter-spacing:.06em}}
.wixui-text-input__input,.wixui-text-box__input{{border-color:{v['line']}!important;color:{v['text']}!important;font-family:'{v['bf']}',sans-serif!important;border-radius:{'20px' if v['radius']=='40px' else '0'}!important;background:transparent!important}}
input::placeholder,textarea::placeholder{{color:{v['text']}!important;opacity:.8}}
.wixui-horizontal-line{{border-color:{v['line']}!important}}
.gallery-item-hover.item-overlay-regular{{background:linear-gradient(to top,rgba(0,0,0,.55),rgba(0,0,0,0) 60%)!important}}
.info-element-title *,.info-element-description *{{font-family:'{v['bf']}',sans-serif!important}}
.info-element-title *{{font-family:{hf}!important;letter-spacing:.08em}}
""" + (f"""
#comp-l765io40 .wixui-rich-text *,#SITE_FOOTER .wixui-rich-text *{{color:#f3ede4!important}}
#comp-l765io40 .wixui-text-input__input,#comp-l765io40 .wixui-text-box__input{{color:#f3ede4!important;border-color:rgba(255,255,255,.35)!important}}
#comp-l765io40 input::placeholder,#comp-l765io40 textarea::placeholder{{color:#f3ede4!important}}
#comp-l765io40 svg path{{fill:#f3ede4}}
""" if fd else '') + (f"""
.kai-vbtn{{background:rgba(0,0,0,.6)!important}}
#SITE_HEADER svg *{{fill:{v['hdrtxt']}!important;stroke:{v['hdrtxt']}!important}}
""" if v.get('dark') else '') + (f"""
#SITE_HEADER [data-testid=hamburger-open-button] *,#MENU_AS_CONTAINER_TOGGLE *{{stroke:{v['hdrtxt']}}}
""")

# Runtime: map Wix's two text greys to the theme's text/heading colours (white overlay text untouched)
JS = """<script>(function(){function go(){var dk=%s;document.querySelectorAll('.wixui-rich-text *').forEach(function(e){var c=getComputedStyle(e).color,s=parseFloat(getComputedStyle(e).fontSize);
if(c=='rgb(96, 94, 94)'||c=='rgb(0, 0, 0)'||c=='rgb(40, 38, 38)')e.style.setProperty('color','var(--kv-text)','important');
else if(c=='rgb(47, 46, 46)')e.style.setProperty('color','var(--kv-head)','important');
else if(dk&&(c=='rgb(26, 45, 243)'||c=='rgb(0, 0, 238)'))e.style.setProperty('color','var(--kv-acc)','important');
if(s>=22&&e.closest('.wixui-rich-text')&&!e.closest('#comp-m2lwb6yi'))e.setAttribute('data-kv','h')});}
if(document.readyState=='loading')document.addEventListener('DOMContentLoaded',go);else go();})();</script>"""

BADGE = """<a href="../mockups/" style="position:fixed;z-index:99999;bottom:14px;left:14px;background:rgba(20,20,20,.82);color:#fff;font:500 12px/1 Heebo,Arial,sans-serif;padding:9px 12px;text-decoration:none;direction:rtl;border-radius:2px">מוקאפ %02d · %s ← כל המוקאפים</a>"""

def boost(c):
    out=[]
    for line in c.split('\n'):
        if 'font-family' in line and '{' in line and not line.startswith('@font-face'):
            sel,rest=line.split('{',1)
            sel=','.join(x if x.strip().startswith(('html',':root')) else 'html #SITE_CONTAINER '+x.strip() for x in sel.split(','))
            line=sel+'{'+rest
        out.append(line)
    return '\n'.join(out)

def inject_home(h):
    h = h.replace('</head>', '<style id="kv-layout">' + CH_CSS + '</style></head>', 1)
    h = re.sub(r'(<section[^>]*id="comp-m33cpzxu4"[^>]*>)', lambda m: m.group(1) + CH_HERO, h, count=1)
    h = re.sub(r'(<section[^>]*id="comp-m33ec62i")', lambda m: CH_DEST + m.group(1), h, count=1)
    h = re.sub(r'(<section[^>]*id="comp-m33cq0085")', lambda m: CH_TST + CH_ABOUT + m.group(1), h, count=1)
    return h.replace('</body>', '<script>' + CH_JS + '</script></body>', 1)


def build():
    for i, v in enumerate(V, 1):
        for src, suf in (('index.html', ''), ('index.m.html', '.m')):
            h = open(os.path.join(ROOT, 'src', 'cache', src), encoding='utf-8').read()
            name = f'v{i:02d}-{v["slug"]}'
            # this page's own device switch: index -> v01 / v01.m
            h = re.sub(r'<title>[^<]*</title>', f'<title>KAI Events · מוקאפ {i:02d} · {v["he"]}</title>', h, count=1)
            h = h.replace('</head>', f'<style id="kv-theme">{boost(css(v))}</style>\n</head>', 1)
            h = h.replace('</body>', JS % ('true' if v.get('dark') else 'false') + ('<script>' + v['js'] + '</script>' if v.get('js') else '') + BADGE % (i, v['he']) + '</body>', 1)
            if v.get('layout'):
                h = inject_home(h)
            open(os.path.join(CL, name + suf + '.html'), 'w', encoding='utf-8').write(h)
    json.dump([{k: v[k] for k in ('slug', 'he', 'en', 'd', 'bg', 'accent', 'head', 'hf', 'bf')} for v in V],
              open(os.path.join(ROOT, 'src', 'variants.json'), 'w'), ensure_ascii=False)

if __name__ == '__main__':
    build()

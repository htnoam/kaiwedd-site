"""Audit fixes for the copied KAI site (applied at build time; the copy keeps the Wix design).
Each block is tagged with its audit id (P0-2, P1-1 ...)."""
import hashlib, os, re

BRAND = 'KAI Events'
CY = {'hotel1': 'חתונה מהאגדות', 'hotel2': 'טוסקנה בקפריסין', 'hotel5': 'חתונת שמש, ים וטברנה', 'hotel4': 'חתונה קטנה וחלומית',
      'hotel6': 'חתונת ספא בין כרמים ומעיינות', 'hotel3': 'חתונת הכל כלול מפנקת'}
GR = {'hotel21': 'חתונה פרטית', 'hotel20': 'חתונת סטייל', 'copy-of-kaminos': 'חתונה בלב ההר', 'hotel28': 'הכל כלול ביוון',
      'hotel30': 'חתונה בכרתים', 'hotel24': 'אלגנטיות בטבע'}
ALB = {'album50': ('Osher & Netanel', 'יוון'), 'album12': ('Michal & Ilan', 'קפריסין'), 'album11': ('Lorene & Amir', 'טוסקנה'),
       'album13': ('Diana & Idan', 'קפריסין'), 'album14': ('Angi & Dor', 'קפריסין'), 'album18': ('Moriah & Daniel', 'יוון'),
       'album17': ('Tamar & Amit', 'צרפת'), 'album16': ('Betty & Barak', 'קפריסין'), 'album15': ('Talya & Noam', 'קפריסין'),
       'album34': ('Lee & Roi', 'ישראל'), 'album1': ('Gal & Adar', 'ישראל'), 'album33': ('Yuval & Tal', 'ישראל'),
       'album32': ('May & Dor', 'ישראל'), 'album30': ('Brit & Omer', 'ישראל')}
CHARCOAL = '#282626'


def page_meta(page):
    """(title, description or None, photo alt prefix) per page — P1-8, P2-4."""
    if page in CY:
        n = CY[page]; return f'{n} – מלון לחתונה בקפריסין | {BRAND}', None, f'{n}, קפריסין'
    if page in GR:
        n = GR[page]; return f'{n} – מלון לחתונה ביוון | {BRAND}', None, f'{n}, יוון'
    if page in ALB:
        n, pl = ALB[page]; return f'החתונה של {n} ב{pl} | {BRAND}', None, f'החתונה של {n} ב{pl}'
    if page == 'galleries':
        return (f'גלריית חתונות בחו״ל | {BRAND}',
                f'חתונות שהפקנו בקפריסין, ביוון, באיטליה, בצרפת ובישראל – גלריית החתונות של {BRAND}.', 'חתונה')
    return None, None, 'חתונה'


CSS_ALL = '''
/* P2-1 one text family (Assistant); Raleway kept for the logo and couple names */
#SITE_CONTAINER :is(p,span,a,li,h1,h2,h3,h4,h5,h6,button,label,input,textarea,div){font-family:assistant-light,"Assistant",sans-serif!important}
#SITE_CONTAINER :is(b,strong){font-family:assistant-semibold,"Assistant",sans-serif!important;font-weight:normal!important}
#comp-m2lwb6yi, #comp-m2lwb6yi *{font-family:raleway,sans-serif!important}
/* P2-5 hotel names: no script font */
#SITE_CONTAINER h2.font_2 *, #SITE_CONTAINER h2.font_2{font-family:assistant-semibold,"Assistant",sans-serif!important}
/* P1-3 gallery captions: dark gradient, text in the lower third */
.gallery-item-hover.item-overlay-regular{background:linear-gradient(to top,rgba(0,0,0,.5) 0%,rgba(0,0,0,.18) 45%,rgba(0,0,0,0) 70%)!important}
.gallery-item-hover .info-element-text{justify-content:flex-end!important;padding-bottom:26px!important}
.info-element-title, .info-element-title *{font-family:raleway,sans-serif!important;letter-spacing:.08em!important;text-shadow:0 1px 8px rgba(0,0,0,.35)}
.info-element-description, .info-element-description *{text-shadow:0 1px 6px rgba(0,0,0,.4)}
/* P2-6 one button colour for both forms */
#comp-m35xug77 button[data-testid=buttonElement], #comp-l6nizfe21 button[data-testid=buttonElement]{background:CHARCOAL!important;border-color:CHARCOAL!important;border-radius:0!important}
/* P1-6 video pause control */
.kai-vbtn{position:absolute;z-index:5;bottom:16px;left:16px;background:rgba(0,0,0,.45);color:#fff;border:1px solid rgba(255,255,255,.6);font:14px/1 assistant-light,sans-serif;padding:8px 14px;cursor:pointer}
.kai-vbtn:focus-visible{outline:2px solid #fff;outline-offset:2px}
'''.replace('CHARCOAL', CHARCOAL)

CSS_DESKTOP = '''
/* P1-2 desktop header: 96px, one centre line, menu centred between logo and button, single contact button */
#SITE_HEADER [data-mesh-id="SITE_HEADERinlineContent"]{height:96px!important;min-height:96px!important}
#SITE_HEADER [data-mesh-id="SITE_HEADERinlineContent-gridContainer"]{position:relative!important;display:block!important;height:96px!important;min-height:96px!important}
#comp-m2lwb6yi,#comp-m2oenjv8,#comp-m2lwvh3s{position:absolute!important;top:50%!important;margin:0!important;transform:translateY(-50%)!important;grid-area:auto!important}
#comp-m2lwb6yi{left:calc(50% - 490px)!important;right:auto!important}
#comp-m2oenjv8{left:50%!important;right:auto!important;width:auto!important;transform:translate(-50%,-50%)!important}
#comp-m2lwvh3s{right:calc(50% - 490px)!important;left:auto!important;width:auto!important;height:auto!important}
#comp-m2lwvh3s a{height:44px!important;width:auto!important;padding:0 28px!important;display:inline-flex!important;align-items:center!important;justify-content:center!important;background:CHARCOAL!important}
#comp-m2lwvh3s a span{font-size:15px!important;color:#fff!important}
#comp-m2oenjv8 li:has(> div > a[data-anchor="SCROLL_TO_BOTTOM"]){display:none!important}
'''.replace('CHARCOAL', CHARCOAL)

CSS_MOBILE = '''
/* P1-1 phone header: button centred with the logo, real touch size */
#SITE_HEADER [data-mesh-id="SITE_HEADERinlineContent-gridContainer"]{position:relative!important}
#comp-m2lwvh3s{position:absolute!important;top:50%!important;transform:translateY(-50%)!important;right:10px!important;left:auto!important;margin:0!important;width:auto!important;height:auto!important;grid-area:auto!important}
#comp-m2lwvh3s a{height:32px!important;width:auto!important;min-width:76px!important;padding:0 12px!important;display:inline-flex!important;align-items:center!important;justify-content:center!important;background:CHARCOAL!important}
#comp-m2lwvh3s a span{font-size:13px!important;color:#fff!important}
#comp-m2lwb6yi{position:absolute!important;top:50%!important;left:146px!important;right:auto!important;margin:0!important;transform:translate(-50%,-50%)!important;grid-area:auto!important}
/* P1-9 no fixed Phone/WhatsApp/Instagram bar */
#QUICK_ACTION_BAR{display:none!important}
/* P1-3 / P2-3 caption sizes on the 320px phone layout (≈ ×1.2 on a real phone) */
.info-element-title, .info-element-title *{font-size:16px!important;line-height:1.25!important}
.info-element-description, .info-element-description *{font-size:13px!important}
'''.replace('CHARCOAL', CHARCOAL)

CSS_MOBILE_HOME = '''
/* P2-7 phone homepage: no white band above the hero, 32px to the headline */
#comp-m33cpzxs{margin-top:-10px!important}
#comp-m33cpzzl8{margin-top:-33px!important}
'''

TABLET = ('<script>(function(){var s=Math.min(screen.width,screen.height);if(s>=768&&screen.width<1000){'
          'var m=document.getElementById("wixDesktopViewport");if(m)m.setAttribute("content","width=1000")}})();</script>')  # P0-2

JS_ALL = r'''<script>(function(){
var MOBP=/\.m(\.html)?$/.test(location.pathname),red=matchMedia('(prefers-reduced-motion: reduce)').matches;
/* P1-6 pause button on autoplaying background videos; no motion when the visitor asks for less */
document.querySelectorAll('wix-video video').forEach(function(v){var w=v.closest('wix-video');if(!w||w.querySelector('.kai-vbtn'))return;
 var b=document.createElement('button');b.type='button';b.className='kai-vbtn';
 function lab(){b.textContent=v.paused?'► הפעלת וידאו':'❚❚ עצירת וידאו';b.setAttribute('aria-label',b.textContent)}
 b.addEventListener('click',function(e){e.preventDefault();e.stopPropagation();v.paused?v.play():v.pause();lab()});
 v.addEventListener('play',lab);v.addEventListener('pause',lab);if(red){v.removeAttribute('autoplay');v.pause()}
 var host=w.parentElement;if(getComputedStyle(host).position==='static')host.style.position='relative';host.appendChild(b);lab()});
/* P2-4 Instagram tiles need a name */
document.querySelectorAll('a[href*="instagram.com"]').forEach(function(a){if(!a.textContent.trim()&&!a.getAttribute('aria-label'))a.setAttribute('aria-label','KAI באינסטגרם')});
/* P2-3 no text below 12px on the 320px phone layout (14px+ on a real phone) */
if(MOBP){document.querySelectorAll('#SITE_CONTAINER span,#SITE_CONTAINER p,#SITE_CONTAINER a,#SITE_CONTAINER h1,#SITE_CONTAINER h2,#SITE_CONTAINER h3,#SITE_CONTAINER h4').forEach(function(e){
 if(e.closest('#QUICK_ACTION_BAR'))return;var s=parseFloat(getComputedStyle(e).fontSize);if(s&&s<12)e.style.setProperty('font-size','12px','important')})}
})();</script>'''


def _scale_gallery(h, mobile):
    """P1-4: gallery photos at the size they are shown, lazy below the first rows."""
    if mobile:
        # phone pages were captured in a wide window: Wix asked for ~5x the shown width. Bring 1x back to shown size x1.25.
        def fix_url(m):
            w, hh = int(m.group(1)), int(m.group(2))
            return f'/fill/w_{max(1, round(w / 4.1))},h_{max(1, round(hh / 4.1))},'
        def fix_block(b):
            return re.sub(r'/fill/w_(\d+),h_(\d+),', fix_url, b.group(0))
        h = re.sub(r'<picture>.*?</picture>', fix_block, h, flags=re.S)
        h = re.sub(r'<img[^>]*data-hook="gallery-item-image-img"[^>]*>', fix_block, h)
    n = [0]
    def lazy(m):
        n[0] += 1
        tag = m.group(0)
        if n[0] > 6:
            tag = tag.replace('loading="eager"', 'loading="lazy" decoding="async"')
        return tag
    return re.sub(r'<img[^>]*data-hook="gallery-item-image-img"[^>]*>', lazy, h)


def _externalize_css(h, root):
    """P1-5: Wix's big style blocks become shared, cacheable files (same order, same rules)."""
    os.makedirs(os.path.join(root, 'css'), exist_ok=True)
    def rep(m):
        css = m.group(2)
        if 'kai-fixes' in m.group(1) or len(css) < 3000:
            return m.group(0)
        k = hashlib.md5(css.encode('utf-8')).hexdigest()[:12]
        p = os.path.join(root, 'css', k + '.css')
        if not os.path.exists(p):
            open(p, 'w', encoding='utf-8').write(css)
        return f'<link rel="stylesheet" href="css/{k}.css">'
    return re.sub(r'<style([^>]*)>(.*?)</style>', rep, h, flags=re.S)


def _headings(h, page):
    """P2-2 / P3-1: one H1 per page, sections H2, items H3 (Wix styles these by class, so looks do not change)."""
    def retag(m, new):
        s = m.group(0)
        return '<' + new + s[3:-5] + '</' + new + '>'
    if page == 'index':
        def f(m):
            size = re.search(r'font-size:\s*(\d+)px', m.group(0))
            return retag(m, 'h2' if size and int(size.group(1)) >= 28 else 'h3')
        h = re.sub(r'<h4\b.*?</h4>', f, h, flags=re.S)
    elif page == 'galleries' or page in CY or page in GR:
        h = re.sub(r'<h4\b.*?</h4>', lambda m: retag(m, 'h1'), h, count=1, flags=re.S)
    elif page in ('cyprus-hotels', 'greece'):
        # the one hotel title set as H4 (and in script) becomes an H2 like its siblings
        h = re.sub(r'<h4 class="font_4([^"]*)"(.*?)</h4>', lambda m: '<h2 class="font_2' + m.group(1) + '"' + m.group(2) + '</h2>', h, count=1, flags=re.S)
    if page in ALB:
        hs = list(re.finditer(r'<h1\b.*?</h1>', h, flags=re.S))
        if len(hs) > 1:
            m = hs[1]
            new = '<p' + m.group(0)[3:-5].replace('// ', '').replace('//', '') + '</p>'
            h = h[:m.start()] + new + h[m.end():]
    return h


def apply(h, page, mobile, root):
    title, desc, alt = page_meta(page)
    # P1-8 titles and P3-2 one brand name
    if title:
        h = re.sub(r'<title>.*?</title>', '<title>%s</title>' % title, h, count=1, flags=re.S)
        h = re.sub(r'(<meta property="og:title" content=")[^"]*', r'\g<1>' + title, h)
    else:
        h = re.sub(r'(<title>[^<]*?)(?:KAI|Kai) [Ww]edding(?: [Pp]lanners)?', r'\1' + BRAND, h, count=1)
    if desc:
        h = re.sub(r'(<meta name="description" content=")[^"]*', r'\g<1>' + desc, h)
        h = re.sub(r'(<meta property="og:description" content=")[^"]*', r'\g<1>' + desc, h)
    h = re.sub(r'(content="[^"]*?)(?:KAI|Kai) Wedding Planners', r'\1' + BRAND, h)
    h = h.replace('KAI WEDDING PLANNERS', 'KAI EVENTS')
    # P1-3 typo
    h = h.replace('LOERENE', 'LORENE')
    # P2-5 consistent link text
    h = h.replace('תמונות נוספות&gt;', 'תמונות נוספות &gt;').replace('תמונות נוספות>', 'תמונות נוספות >')
    h = h.replace('תמונות נוספות &gt;', '<span style="white-space:nowrap">תמונות נוספות &gt;</span>')
    # P2-4 photo descriptions and Instagram link names
    n = [0]
    def alt_fix(m):
        n[0] += 1
        return m.group(0).replace('alt=""', f'alt="{alt} – תמונה {n[0]}"', 1)
    h = re.sub(r'<img[^>]*data-hook="gallery-item-image-img"[^>]*alt=""[^>]*>', alt_fix, h)
    # P1-6 lighter hero video on desktop
    h = h.replace('/1080p/mp4/', '/720p/mp4/')
    h = _headings(h, page)
    h = _scale_gallery(h, mobile)
    # P0-2 tablets
    if not mobile:
        h = re.sub(r'(<meta name="viewport"[^>]*id="wixDesktopViewport"[^>]*>)', r'\1' + TABLET, h, count=1)
    css = CSS_ALL + (CSS_MOBILE if mobile else CSS_DESKTOP) + (CSS_MOBILE_HOME if mobile and page == 'index' else '')
    h = h.replace('</head>', '<style id="kai-fixes">' + css + '</style></head>', 1)
    h = h.replace('</body>', JS_ALL + '</body>', 1)
    import ds
    h = ds.apply(h, page + ('.m' if mobile else '') + '.html', mobile)
    import theme
    h = theme.apply(h, page, mobile)
    h = _externalize_css(h, root)
    return h

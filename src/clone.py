#!/usr/bin/env python3
"""Turn captured Wix pages (raw/*.b64, gzip+base64 of the rendered DOM) into
static pages in clone/. Usage: clone.py <raw-name> <out-name>"""
import base64, gzip, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fixes

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIVE = 'https://www.kaiwedd.com'

# Wix page path -> clone file (desktop). Mobile file = name with .m before .html
PAGES = {'': 'index.html'}
for _p in ['galleries', 'greece', 'cyprus-hotels', 'album50', 'album12', 'album13', 'album15', 'album16', 'album11', 'album14', 'album17', 'album18', 'album34', 'album1', 'album33', 'album32', 'album30',
           'hotel1', 'hotel2', 'hotel3', 'hotel4', 'hotel5', 'hotel6', 'hotel20', 'hotel21', 'hotel24', 'hotel28',
           'hotel30', 'copy-of-kaminos', 'stav-and-tal', 'copy-2-of-gil-gal', 'gilandgal', 'inquiry-services-page']:
    PAGES[_p] = _p + '.html'

HEAD = '''<meta name="robots" content="noindex,nofollow">
<script>(function(){if(/[?&]stay/.test(location.search))return;
var m=Math.min(screen.width,screen.height)<768||/iPhone|iPod|Android.+Mobile|Mobi/i.test(navigator.userAgent),
f=location.pathname.split('/').pop().replace(/\\.html$/,'')||'index',isM=/\\.m$/.test(f),t=null;
if(m&&!isM)t=f+'.m';if(!m&&isM){t=f.slice(0,-2);if(t==='index')t='./'}
if(t)location.replace(t+location.search+location.hash);})();</script>
<style>
/* desktop dropdown (Wix opens it with JS) */
.wixui-horizontal-menu__item{position:relative}
.wixui-horizontal-menu__item:hover>.itemDepth02233374943__positionBox,
.wixui-horizontal-menu__item.kai-open>.itemDepth02233374943__positionBox{display:block!important;visibility:visible!important;position:absolute!important;top:100%;right:0;left:auto;min-width:100%}
.wixui-horizontal-menu__item:hover>.itemDepth02233374943__positionBox .itemDepth02233374943__animationBox,
.wixui-horizontal-menu__item.kai-open>.itemDepth02233374943__positionBox .itemDepth02233374943__animationBox{opacity:1!important}
/* footer form send button: charcoal like desktop */
#comp-l6nizfe21 button[data-testid=buttonElement]{background:rgb(96,94,94)!important;border-radius:0!important;border-color:rgb(96,94,94)!important}
</style>'''

JS = '''<script>(function(){
var q=function(s,r){return (r||document).querySelector(s)},qa=function(s,r){return [].slice.call((r||document).querySelectorAll(s))};
function go(a){var t=a.getAttribute('data-anchor');if(!t)return false;
 if(t==='SCROLL_TO_TOP'){scrollTo({top:0,behavior:'smooth'});return true}
 if(t==='SCROLL_TO_BOTTOM'){scrollTo({top:document.body.scrollHeight,behavior:'smooth'});return true}
 var id=a.getAttribute('data-anchor-comp-id')||'comp-m35t6h80',el=document.getElementById(id);
 if(el){el.scrollIntoView({behavior:'smooth'});return true}return false}
document.addEventListener('click',function(e){var a=e.target.closest('a[data-anchor]');if(a&&go(a)){e.preventDefault();closeMenu()}},true);
/* mobile menu */
var M=document.getElementById('MENU_AS_CONTAINER'),T=document.getElementById('MENU_AS_CONTAINER_TOGGLE');
function openMenu(){M.setAttribute('data-undisplayed','false');M.classList.add('I_VSKP');T.classList.add('d0L2ow');T.setAttribute('aria-expanded','true');
 ['container-MENU_AS_CONTAINER','overlay-MENU_AS_CONTAINER'].forEach(function(i){var x=document.getElementById(i);if(x){x.style.visibility='visible';x.style.opacity='1'}});document.body.style.overflow='hidden'}
function closeMenu(){if(!M)return;M.classList.remove('I_VSKP');T.classList.remove('d0L2ow');T.setAttribute('aria-expanded','false');document.body.style.overflow=''}
if(M&&T){T.addEventListener('click',function(){M.classList.contains('I_VSKP')?closeMenu():openMenu()});
 var ov=document.getElementById('overlay-MENU_AS_CONTAINER');if(ov)ov.addEventListener('click',closeMenu);
 qa('[data-testid="expandablemenu-toggle"]',M).forEach(function(b){b.addEventListener('click',function(e){e.preventDefault();e.stopPropagation();
  var ul=b.closest('li').querySelector('ul'),o=b.getAttribute('aria-expanded')==='true';b.setAttribute('aria-expanded',o?'false':'true');
  if(ul){ul.style.display=o?'none':'block';ul.style.opacity=o?'0':'1'}})});}
/* desktop dropdown keyboard/touch */
qa('.wixui-horizontal-menu__item [aria-haspopup="true"]').forEach(function(b){b.addEventListener('click',function(){b.closest('li').classList.toggle('kai-open')})});
/* forms -> Google Apps Script (Sheet + email to the owner) */
var LEADS='https://script.google.com/macros/s/AKfycbwZ1-ooNy5xLTPk2Pvdji6R8fbxPRf0Ho6gLYecYK5JOjTq1YoPMAF1emL4LKTlXg8lYQ/exec';
function send(f,btn){if(f.__busy)return;if(!f.reportValidity())return;f.__busy=true;
 var d=new URLSearchParams();d.append('_page',location.pathname.split('/').pop()||'index.html');d.append('_form',f.id);
 qa('input,textarea,select',f).forEach(function(i){var k=i.name||i.getAttribute('placeholder')||i.id;if(i.type==='checkbox'||i.type==='radio'){if(i.checked)d.append(k,i.value)}else if(i.value)d.append(k,i.value)});
 var lbl=btn&&(btn.querySelector('.wixui-button__label')||btn),old=lbl&&lbl.textContent;if(lbl)lbl.textContent='...';
 fetch(LEADS,{method:'POST',mode:'no-cors',body:d}).then(function(){f.reset();if(lbl)lbl.textContent='\u05ea\u05d5\u05d3\u05d4! \u05e0\u05d7\u05d6\u05d5\u05e8 \u05d0\u05dc\u05d9\u05db\u05dd \u05d1\u05e7\u05e8\u05d5\u05d1';setTimeout(function(){if(lbl)lbl.textContent=old;f.__busy=false},6000)})
 .catch(function(){if(lbl)lbl.textContent=old;f.__busy=false;alert('\u05d4\u05e9\u05dc\u05d9\u05d7\u05d4 \u05e0\u05db\u05e9\u05dc\u05d4, \u05e0\u05e1\u05d5 \u05e9\u05d5\u05d1 \u05d0\u05d5 \u05e4\u05e0\u05d5 \u05d1\u05d5\u05d5\u05d0\u05d8\u05e1\u05d0\u05e4')})}
qa('form').forEach(function(f){f.addEventListener('submit',function(e){e.preventDefault();send(f,q('[data-testid="buttonElement"]',f))});
 qa('button[type=submit],[data-testid="buttonElement"]',f).forEach(function(b){b.addEventListener('click',function(e){e.preventDefault();send(f,b)})})});
/* background videos (some were captured before Wix loaded them) */
var MOB=/\\.m(\\.html)?$/.test(location.pathname);
qa('wix-video[data-video-info]').forEach(function(w){var v=q('video',w);if(!v)return;try{var info=JSON.parse(w.getAttribute('data-video-info'))}catch(e){return}
 if(!v.getAttribute('src')&&info.qualities&&info.qualities.length){var ql=info.qualities,pick=ql[ql.length-1];
  ql.forEach(function(x){if(x.quality===(MOB?'480p':'720p'))pick=x});v.src='https://video.wixstatic.com/'+pick.url}
 v.muted=true;v.loop=true;v.setAttribute('playsinline','');v.style.cssText+=';height:100%;width:100%;object-fit:cover;object-position:center center;opacity:1';
 var p=v.play();if(p&&p.catch)p.catch(function(){})});
/* gallery tiles open their album (Wix links these with JS) */
var ALB={ae2a7968:'album50','5b92f91d':'album12',d4f8718d:'album11',fa845ebc:'album13','737b2ecf':'album14','7c69f8cf':'album18',deab2912:'album17',c3363544:'album16','6573f48f':'album15','6b1ba776':'album34','3fa3da7e':'album1',a8260d02:'album33',b5ef0c4d:'album32','2310e89d':'album30'};
var LOCAL=__LOCAL__;
document.addEventListener('click',function(e){var it=e.target.closest('[data-hook="item-container"]');if(!it)return;var im=q('img',it);if(!im)return;
 var m=(im.getAttribute('src')||'').match(/cb7da2_([0-9a-f]{8})/);var a=m&&ALB[m[1]];if(!a)return;
 e.preventDefault();e.stopImmediatePropagation();location.href=LOCAL.indexOf(a)>-1?(a+(MOB?'.m':'')):'https://www.kaiwedd.com/'+a},true);
qa('[data-hook="item-container"]').forEach(function(it){var im=q('img',it),m=im&&(im.getAttribute('src')||'').match(/cb7da2_([0-9a-f]{8})/);if(m&&ALB[m[1]])it.style.cursor='pointer'});
/* gallery lightbox (Wix opens images full screen) */
var LB=null,LI=[],LX=0;
function big(s){return s.replace(/\\/v1\\/(fill|fit|crop)\\/[^/]+\\//,'/v1/fit/w_1920,h_1920,q_90/')}
function lbShow(){LB.querySelector('img').src=big(LI[LX].getAttribute('src')||'')}
function lbOpen(list,i){LI=list;LX=i;if(!LB){LB=document.createElement('div');LB.style.cssText='position:fixed;inset:0;z-index:2147483646;background:rgba(255,255,255,.97);display:flex;align-items:center;justify-content:center';
 LB.innerHTML='<img style="max-width:94vw;max-height:90vh;object-fit:contain"><button data-a="x" style="position:absolute;top:14px;right:18px;font-size:34px;background:none;border:0;cursor:pointer">&times;</button><button data-a="p" style="position:absolute;right:10px;top:50%;font-size:44px;background:none;border:0;cursor:pointer">&#8250;</button><button data-a="n" style="position:absolute;left:10px;top:50%;font-size:44px;background:none;border:0;cursor:pointer">&#8249;</button>';
 LB.addEventListener('click',function(e){var a=e.target.getAttribute('data-a');if(a==='p'){LX=(LX-1+LI.length)%LI.length;lbShow()}else if(a==='n'){LX=(LX+1)%LI.length;lbShow()}else{LB.style.display='none';document.body.style.overflow=''}});
 var sx=0;LB.addEventListener('touchstart',function(e){sx=e.touches[0].clientX},{passive:true});LB.addEventListener('touchend',function(e){var dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>50){LX=(LX+(dx>0?1:-1)+LI.length)%LI.length;lbShow()}});
 document.addEventListener('keydown',function(e){if(!LB||LB.style.display==='none')return;if(e.key==='Escape')LB.click();if(e.key==='ArrowLeft'){LX=(LX+1)%LI.length;lbShow()}if(e.key==='ArrowRight'){LX=(LX-1+LI.length)%LI.length;lbShow()}});
 document.body.appendChild(LB)}LB.style.display='flex';document.body.style.overflow='hidden';lbShow()}
document.addEventListener('click',function(e){var it=e.target.closest('[data-hook="item-container"]');if(!it)return;var a=e.target.closest('a[href]');if(a&&!/^javascript/.test(a.getAttribute('href')))return;
 var g=it.closest('.pro-gallery')||it.parentNode,imgs=qa('[data-hook="item-container"] img[data-hook="gallery-item-image-img"]',g);var im=q('img[data-hook="gallery-item-image-img"]',it);if(!im)return;
 e.preventDefault();e.stopPropagation();lbOpen(imgs,Math.max(0,imgs.indexOf(im)))},true);
/* images that were still blurry placeholders when captured */
qa('wow-image[data-image-info] img').forEach(function(im){var s=im.getAttribute('src')||'';if(s.indexOf('blur_')<0)return;
 try{var info=JSON.parse(im.closest('wow-image').getAttribute('data-image-info'))}catch(e){return}var d=info.imageData||{};if(!d.uri)return;
 var W=Math.round((info.targetWidth||d.width)*2),H=Math.round((info.targetHeight||d.height)*2),u=d.uri;
 im.removeAttribute('srcset');im.src='https://static.wixstatic.com/media/'+u+'/v1/fill/w_'+W+',h_'+H+',al_c,q_85,enc_avif,quality_auto/'+u;im.style.filter='none'});
})();</script>'''


def load(name):
    b = open(os.path.join(ROOT, 'raw', name + '.b64')).read()
    return gzip.decompress(base64.b64decode(re.sub(r'\s+', '', b))).decode('utf-8')


def fix_links(h, mobile):
    """Point <a> links at copied pages, using the same extensionless addresses as Wix."""
    def rep(m):
        url = m.group(2)
        path = url[len(LIVE):].split('#')[0].split('?')[0].strip('/')
        frag = '#' + url.split('#', 1)[1] if '#' in url else ''
        if path in PAGES:
            base = PAGES[path][:-5]  # drop .html
            if mobile:
                f = base + '.m'
            else:
                f = './' if base == 'index' else base
            return m.group(1) + 'href="%s%s"' % (f, frag)
        return m.group(0)  # not copied yet: keep live Wix link
    return re.sub(r'(<a\b[^>]*?)href="(%s[^"]*)"' % re.escape(LIVE), rep, h)


def seo_links(h, path, mobile):
    """Separate mobile URLs: canonical on mobile points to desktop; desktop declares the mobile alternate."""
    url = LIVE + ('/' + path if path else '')
    h = re.sub(r'<link rel="canonical"[^>]*>', '', h)
    tag = '<link rel="canonical" href="%s">' % url
    if not mobile:
        m = (path or 'index') + '.m'
        tag += '<link rel="alternate" media="only screen and (max-width: 640px)" href="%s/%s">' % (LIVE, m)
    return h.replace('<head>', '<head>\n' + tag, 1)


def build(raw, out, html=None):
    mobile = out.endswith('.m.html')
    h = html if html is not None else load(raw)
    h = fix_links(h, mobile)
    page = out.replace('.m.html', '.html')[:-5]
    h = seo_links(h, '' if page == 'index' else page, mobile)
    h = fixes.apply(h, page, mobile, os.path.join(ROOT, 'clone'))
    h = h.replace('<head>', '<head>\n' + HEAD, 1)
    loc = sorted(k for k in PAGES if k.startswith('album'))
    h = h.replace('</body>', JS.replace('__LOCAL__', repr(loc)) + '</body>', 1)
    open(os.path.join(ROOT, 'clone', out), 'w', encoding='utf-8').write(h)
    print(out, len(h))


def build_bundle(name):
    """raw/<name>.b64 = gzip(JSON {styles:{id:css}, out:{'/path|d': html}})"""
    import json
    data = json.loads(load(name))
    st = data['styles']
    for key, h in data['out'].items():
        path, dev = key.split('|')
        h = re.sub(r'<style([^>]*?) data-kai="([0-9a-f]+)"([^>]*)></style>',
                   lambda m: '<style%s%s>%s</style>' % (m.group(1), m.group(3), st[m.group(2)]), h)
        f = PAGES[path.strip('/')]
        if dev == 'm':
            f = f.replace('.html', '.m.html')
        build(None, f, h)


if __name__ == '__main__':
    if sys.argv[1] == 'bundle':
        for n in sys.argv[2:]:
            build_bundle(n)
    else:
        build(sys.argv[1], sys.argv[2])

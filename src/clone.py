#!/usr/bin/env python3
"""Turn captured Wix pages (raw/*.b64, gzip+base64 of the rendered DOM) into
static pages in clone/. Usage: clone.py <raw-name> <out-name>"""
import base64, gzip, re, sys, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIVE = 'https://www.kaiwedd.com'

# Wix page path -> clone file (desktop). Mobile file = name with .m before .html
PAGES = {'': 'index.html'}
for _p in ['galleries', 'greece', 'cyprus-hotels', 'album50', 'album12', 'album13', 'album15', 'album16',
           'hotel1', 'hotel2', 'hotel3', 'hotel4', 'hotel5', 'hotel6', 'hotel20', 'hotel21', 'hotel24', 'hotel28',
           'hotel30', 'copy-of-kaminos', 'stav-and-tal', 'copy-2-of-gil-gal', 'gilandgal', 'inquiry-services-page']:
    PAGES[_p] = _p + '.html'

HEAD = '''<meta name="robots" content="noindex,nofollow">
<script>(function(){var m=Math.min(screen.width,screen.height)<768||/iPhone|iPod|Android.+Mobile|Mobi/i.test(navigator.userAgent),f=location.pathname.split('/').pop()||'index.html',isM=/\\.m\\.html$/.test(f);if(/[?&]stay/.test(location.search))return;
if(m&&!isM)location.replace(f.replace(/\\.html$/,'.m.html')+location.search+location.hash);
if(!m&&isM)location.replace(f.replace(/\\.m\\.html$/,'.html')+location.search+location.hash);})();</script>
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
/* hero video */
qa('video[autoplay]').forEach(function(v){v.muted=true;var p=v.play();if(p&&p.catch)p.catch(function(){})});
})();</script>'''


def load(name):
    b = open(os.path.join(ROOT, 'raw', name + '.b64')).read()
    return gzip.decompress(base64.b64decode(re.sub(r'\s+', '', b))).decode('utf-8')


def fix_links(h, mobile):
    def rep(m):
        url = m.group(1)
        path = url[len(LIVE):].split('#')[0].strip('/')
        if path in PAGES:
            f = PAGES[path]
            if mobile:
                f = f.replace('.html', '.m.html')
            return 'href="%s"' % f
        return m.group(0)  # not copied yet: keep live Wix link
    return re.sub(r'href="(%s[^"]*)"' % re.escape(LIVE), rep, h)


def build(raw, out, html=None):
    mobile = out.endswith('.m.html')
    h = html if html is not None else load(raw)
    h = fix_links(h, mobile)
    h = h.replace('<head>', '<head>\n' + HEAD, 1)
    h = h.replace('</body>', JS + '</body>', 1)
    open(os.path.join(ROOT, 'clone', out), 'w', encoding='utf-8').write(h)
    print(out, len(h))


def build_bundle(name):
    """raw/<name>.b64 = gzip(JSON {styles:{id:css}, out:{'/path|d': html}})"""
    import json
    data = json.loads(load(name))
    st = data['styles']
    for key, h in data['out'].items():
        path, dev = key.split('|')
        h = re.sub(r'<style([^>]*?) data-kai="(\d+)"([^>]*)></style>',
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

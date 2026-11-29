# Measures every Wix mesh container on every clone page (desktop + mobile) and records
# its children in visual order with a role. Output: src/ds_layout.json (input for ds.py).
import asyncio, json, os, re, sys
sys.path.insert(0, '/home/claude/audit')
from vis import route
from playwright.async_api import async_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CL = os.path.join(ROOT, 'clone')

JS = r"""(()=>{
const vis=k=>{const b=k.getBoundingClientRect();return b.width>2&&b.height>2&&getComputedStyle(k).display!='none'&&getComputedStyle(k).visibility!='hidden'};
function role(k){
  if(k.matches('.wixui-rich-text,[data-testid=richTextElement]')||k.querySelector(':scope > .wixui-rich-text, :scope > [data-testid=richTextElement]')){
    const t=(k.innerText||'').trim(); const blk=k.querySelector('h1,h2,h3,h4,h5,h6,p,ul,ol');
    const tag=blk?blk.tagName.toLowerCase():'p';
    if(/^h[1-6]$/.test(tag))return tag;
    if(t.length<34&&k.querySelector('a'))return 'link';
    return 'p';}
  if(k.tagName=='FORM'||k.querySelector('form'))return 'form';
  if(k.matches('.wixui-gallery,[data-testid=gallery]')||k.querySelector('.pro-gallery,[data-hook=gallery-margin-container],.wixui-gallery'))return 'gallery';
  if(k.matches('.wixui-button,[class*=StylableButton]')||k.querySelector(':scope > a[class*=StylableButton], :scope > [class*=StylableButton]'))return 'btn';
  if(k.matches('.wixui-section,.wixui-column-strip,.wixui-box,.wixui-column-strip__column')||k.querySelector('[data-mesh-id]')){const h=k.querySelector('h1,h2,h3,h4,h5,h6');return (h&&(k.innerText||'').trim().length<90&&!k.querySelector('img,form'))?'box'+h.tagName.toLowerCase():'box';}
  if(k.querySelector('video'))return 'video';
  if(k.matches('wow-image,.wixui-image')||k.querySelector('wow-image,img'))return (k.innerText||'').trim()?'other':'img';
  return 'other';}
const out=[];
document.querySelectorAll('[data-mesh-id$="inlineContent-gridContainer"]').forEach(g=>{
  if(g.closest('#SITE_HEADER'))return;
  const mesh=g.getAttribute('data-mesh-id');
  const kids=[...g.children].map(k=>k.tagName=='INTERACT-ELEMENT'?k.firstElementChild:k).filter(k=>k&&k.id&&vis(k));
  if(kids.length<2)return;
  const items=kids.map(k=>{const b=k.getBoundingClientRect();return {id:k.id,wrap:k.parentElement.tagName=='INTERACT-ELEMENT',t:Math.round(b.top+scrollY),b:Math.round(b.bottom+scrollY),l:Math.round(b.left),w:Math.round(b.width),h:Math.round(b.height),role:role(k),bg:!!k.querySelector(':scope > [data-hook=bgLayers] [data-testid=colorUnderlay]')&&(getComputedStyle(k.querySelector(':scope > [data-hook=bgLayers] [data-testid=colorUnderlay]')).backgroundColor||'').indexOf('0)')<0}}).sort((a,b)=>a.t-b.t||b.l-a.l);
  let mx=-1e9,stack=true;items.forEach(x=>{if(x.t<mx-4)stack=false;mx=Math.max(mx,x.b)});
  const owner=document.getElementById(mesh.replace(/inlineContent-gridContainer$/,''));
  const top=!!owner&&(owner.matches('.wixui-section')||owner.id=='SITE_FOOTER');
  const gb=g.getBoundingClientRect();
  const obg=owner?owner.querySelector(':scope > [data-hook=bgLayers] [data-testid=colorUnderlay]'):null;const ownbg=!!obg&&getComputedStyle(obg).backgroundColor!='rgba(0, 0, 0, 0)'&&getComputedStyle(obg).backgroundColor!='rgb(255, 255, 255)';
  out.push({mesh,owner:owner?owner.id:'',ownbg,top,stack,gw:Math.round(gb.width),gl:Math.round(gb.left),gt:Math.round(gb.top+scrollY),gh:Math.round(gb.height),items});
});return out})()"""

async def main(files):
    res = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for f in files:
            mob = f.endswith('.m.html')
            c = await b.new_context(viewport={'width': 320 if mob else 1440, 'height': 900}, is_mobile=mob)
            pg = await c.new_page(); await pg.route('**/*', route)
            await pg.goto('file://' + os.path.join(CL, f) + '?stay=1'); await pg.wait_for_timeout(600)
            res[f] = await pg.evaluate(JS)
            await c.close()
        await b.close()
    return res

if __name__ == '__main__':
    files = sorted(f for f in os.listdir(CL) if f.endswith('.html') and not re.match(r'v\d\d-', f))
    res = asyncio.run(main(files))
    json.dump(res, open(os.path.join(ROOT, 'src', 'ds_layout.json'), 'w'), ensure_ascii=False)
    for f, cs in res.items():
        ns = [c for c in cs if not c['stack']]
        print(f, len(cs), 'containers;', 'non-stack:', [(c['mesh'][:22], [i['role'] for i in c['items']]) for c in ns][:6])

# KAI design system for the clone: one type scale, one button, one spacing scale, one alignment rule.
# Layout part is data-driven from src/ds_layout.json (produced by ds_analyze.py on a build without it).
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LAYOUT_F = os.path.join(ROOT, 'src', 'ds_layout.json')
_L = None

# ---- tokens ---------------------------------------------------------------
D = dict(h1=40, hs=32, hc=24, lead=22, p=17, link=16, small=15, lh=1.7,
         pad=80, btn_h=48, btn_f=16, btn_px=32, btn_min=180, in_h=48, pmax=680, hmax=900, side=0)
M = dict(h1=26, hs=22, hc=19, lead=18, p=15, link=14, small=13, lh=1.65,
         pad=48, btn_h=40, btn_f=14, btn_px=24, btn_min=150, in_h=40, pmax=280, hmax=280, side=20)
# gap[(above, below)] desktop / mobile; roles: h (heading), p, lead, link, img, gallery, form, btn, box, row, video
GAP_D = {('h', 'line'): 16, ('line', 'p'): 24, ('line', 'lead'): 24, ('h', 'p'): 24, ('h', 'lead'): 24, ('h', 'h'): 16, ('p', 'p'): 16, ('p', 'lead'): 40, ('lead', 'form'): 24, ('lead', 'btn'): 24,
         ('img', 'h'): 24, ('img', 'p'): 16, ('p', 'link'): 16, ('link', 'img'): 72, ('h', 'link'): 16,
         ('gallery', 'btn'): 48, ('gallery', 'link'): 48, ('p', 'btn'): 32, ('h', 'btn'): 32}
GAP_M = {k: max(8, round(v * 0.66 / 4) * 4) for k, v in GAP_D.items()}
DEF_D, DEF_M = 40, 24
FOOTER = ('comp-l765io7y', 'comp-l6nizfe')   # heading/text -> media/form, and anything not listed


def norm(role):
    if role in ('h1', 'h2', 'h3', 'h4', 'h5', 'h6') or role.startswith('boxh'):
        return 'h'
    return role


def gap(a, b, mob):
    g = (GAP_M if mob else GAP_D).get((a, b))
    return g if g is not None else (DEF_M if mob else DEF_D)


def rows_of(items):
    rows = []
    for it in items:
        if rows:
            r = rows[-1]
            lo, hi = max(r['t'], it['t']), min(r['b'], it['b'])
            hov = max(0, min(it['l'] + it['w'], max(x['l'] + x['w'] for x in r['items'])) - max(it['l'], min(x['l'] for x in r['items'])))
            side = all(min(it['l'] + it['w'], x['l'] + x['w']) - max(it['l'], x['l']) < 0.3 * min(it['w'], x['w']) for x in r['items'])
            if side and hi - lo > 0.5 * min(it['h'], r['b'] - r['t']):
                r['items'].append(it); r['t'] = min(r['t'], it['t']); r['b'] = max(r['b'], it['b']); continue
        rows.append({'t': it['t'], 'b': it['b'], 'items': [it]})
    return rows


def contains(a, b):
    return a['l'] <= b['l'] + 2 and a['l'] + a['w'] >= b['l'] + b['w'] - 2 and a['t'] <= b['t'] + 2 and a['b'] >= b['b'] - 2


def sel(mesh, cid, wrap):
    base = f'[data-mesh-id="{mesh}"]'
    return f'{base} > [id="{cid}"],{base} > interact-element > [id="{cid}"]'


def type_only(its, c, T, mob):
    o = []
    narrow = c['gw'] < (600 if not mob else 9999) and not c['top']
    for it in its:
        r, cid = it['role'], it['id']
        if r in ('h2', 'h3', 'h4', 'h5', 'h6'):
            sz = T['hc'] if narrow else T['hs']
            o.append(f'#{cid} :is(h1,h2,h3,h4,h5,h6,p):not(.kai-sub),#{cid} :is(h1,h2,h3,h4,h5,h6,p):not(.kai-sub) *{{font-size:{sz}px!important;line-height:1.3!important}}')
        elif r in ('p', 'link'):
            sz = T['link'] if r == 'link' else T['p']
            o.append(f'#{cid} :is(p,li),#{cid} :is(p,li) *{{font-size:{sz}px!important;line-height:{1.4 if r == "link" else T["lh"]}!important}}')
    return o


def layout_css(fname, mob):
    global _L
    if os.environ.get('KAI_DS_LAYOUT') == '0' or not os.path.exists(LAYOUT_F):
        return ''
    if _L is None:
        _L = json.load(open(LAYOUT_F))
    T = M if mob else D
    out = []
    for c in _L.get(fname, []):
        anchors = [i for i in c['items'] if i['role'] == 'other' and i['h'] <= 30 and i['w'] >= c['gw'] - 10]
        its = [i for i in c['items'] if i not in anchors]
        for i in its:
            if i['role'] == 'other' and i['h'] <= 30:
                i['role'] = 'line'
        if len(its) < 2 or sum(i['role'] in ('other', 'line') for i in its) * 2 > len(its):
            continue
        # layered designs (an element sitting on top of another) are left exactly as designed
        if any(a is not b and contains(a, b) for a in its for b in its):
            out += type_only(its, c, T, mob)
            continue
        rows = rows_of(sorted(its, key=lambda i: (i['t'], -i['l'])))
        if any(len(r['items']) > 1 for r in rows):
            out += type_only(its, c, T, mob)
            continue   # side-by-side compositions (album header, icon rows) keep their designed positions
        roles = [norm(r['items'][0]['role']) if len(r['items']) == 1 else 'row' for r in rows]
        # a short paragraph introducing a form/button is a lead line
        for k in range(len(rows) - 1):
            it = rows[k]['items'][0]
            if roles[k] == 'p' and roles[k + 1] in ('form', 'btn') and it['h'] < (90 if not mob else 120):
                roles[k] = 'lead'
        foot = c['mesh'].startswith(FOOTER)
        tblock = rows[0]['items'][0]['role'] == 'h1' and len(rows) <= 3 and not c['top']
        card = not foot and ((not mob and not c['top'] and c['gw'] < 600 and any(r in ('h', 'p') for r in roles))
                             or any(roles[k] == 'img' and roles[k + 1] == 'h' and not rows[k + 1]['items'][0]['role'].endswith('h1') for k in range(len(roles) - 1))
                             or (mob and not c['top'] and c.get('ownbg'))) and not tblock
        mesh = c['mesh']
        first = its and min(i['t'] for i in its) - c['gt']
        last = its and c['gt'] + c['gh'] - max(i['b'] for i in its)
        pad = T['pad'] if c['top'] else (min(max(first, 24), T['pad']) if not card else None)
        padb = T['pad'] if c['top'] else (min(max(last, 24), T['pad']) if not card else None)
        if pad is None:
            pad = padb =  (40 if (c.get('ownbg') and card and not mob) else (24 if c.get('ownbg') and card else 0))
        out.append(f'[data-mesh-id="{mesh}"]{{display:grid!important;grid-template-columns:100%!important;'
                   f'grid-template-rows:repeat({len(rows)},auto)!important;height:auto!important;min-height:0!important;'
                   f'padding-bottom:{padb}px!important;box-sizing:border-box}}')
        if c['top']:
            out.append(f'[data-mesh-id="{mesh.replace("-gridContainer", "")}"]{{height:auto!important;min-height:0!important}}')
        for a in anchors:
            out.append(f'{sel(mesh, a["id"], a.get("wrap"))}{{grid-area:1/1/2/2!important;margin:0!important;height:0!important;overflow:hidden}}')
        for k, r in enumerate(rows):
            g = pad if k == 0 else gap(roles[k - 1], roles[k], mob)
            for it in r['items']:
                role = roles[k] if len(r['items']) == 1 else norm(it['role'])
                rules = [f'grid-area:{k + 1}/1/{k + 2}/2!important', f'margin-top:{g + (it["t"] - r["t"])}px!important',
                         'margin-bottom:0!important', 'align-self:start!important']
                label = card and it['role'].startswith('boxh') and it['role'] != 'boxh1' and k > 0 and roles[k - 1] == 'img'
                if label:
                    rules[1] = f'margin-top:-{40 if not mob else 28}px!important'
                    rules += ['justify-self:center!important', 'margin-left:0!important', 'margin-right:0!important',
                              f'width:calc(100% - {120 if not mob else 64}px)!important', 'left:0!important', 'z-index:2']
                elif len(r['items']) == 1:
                    text = role in ('h', 'p', 'lead', 'link')
                    if card:
                        if text or role == 'box':
                            rules += ['justify-self:stretch!important', f'margin-left:{T["side"]}px!important',
                                      f'margin-right:{T["side"]}px!important', 'width:auto!important', 'left:0!important']
                    else:
                        rules += ['justify-self:center!important', 'margin-left:0!important', 'margin-right:0!important', 'left:0!important']
                        if text:
                            mx = T['hmax'] if role == 'h' else T['pmax']
                            rules += [f'width:min({mx}px,calc(100% - {2 * max(T["side"], 20)}px))!important']
                out.append(f'{sel(mesh, it["id"], it.get("wrap"))}{{{";".join(rules)}}}')
                # typography by context
                cid = it['id']
                if role == 'h' and it['role'] == 'boxh1':
                    pass
                elif role == 'h':
                    lvl = it['role'][-2:]
                    size = ((T['hc'] + 4) if (card or (tblock and c['gw'] < 600)) else T['h1']) if lvl == 'h1' else (T['hc'] if (card or (lvl in ('h3', 'h4', 'h5', 'h6') and not c['top'])) else T['hs'])
                    wt = 'assistant-semibold' if (card and lvl != 'h1') else 'assistant-light'
                    out.append(f'#{cid} :is(h1,h2,h3,h4,h5,h6,p):not(.kai-sub),#{cid} :is(h1,h2,h3,h4,h5,h6,p):not(.kai-sub) *{{font-size:{size}px!important;line-height:1.3!important;'
                               f'font-family:{wt},"Assistant",sans-serif!important;text-align:{"start" if card else "center"}!important;letter-spacing:0!important}}')
                    if lvl == 'h1' and tblock and c['gw'] < 600 and not mob:
                        out.append(f'#{c["owner"]}{{width:{c["gw"] + 120}px!important;transform:translateX(-120px)}}[data-mesh-id="{c["owner"]}inlineContent"]{{width:100%!important}}')
                    if lvl == 'h1' and tblock and c['gw'] < 600:
                        out.append(f'#{cid} h1,#{cid} h1 *{{font-size:{22 if not mob else 18}px!important;font-family:raleway,sans-serif!important;letter-spacing:.12em!important;text-align:center!important}}')
                    if it['role'].startswith('box'):
                        out.append(f'#{cid}{{width:{"calc(100% - " + ("120" if not mob else "64") + "px)" if label else "auto"}!important}}#{cid} [data-mesh-id$="inlineContent-gridContainer"] > [id],#{cid} [data-mesh-id$="inlineContent-gridContainer"] > interact-element > [id]'
                                   f'{{margin-left:0!important;margin-right:0!important;width:100%!important;justify-self:stretch!important;left:0!important}}' +
                                   (f'#{cid} [data-mesh-id$="inlineContent-gridContainer"]{{min-height:0!important;padding:{"14px 24px" if not mob else "10px 16px"}!important;box-sizing:border-box}}'
                                   f'#{cid} :is(h1,h2,h3,h4,h5,h6),#{cid} :is(h1,h2,h3,h4,h5,h6) *{{text-align:center!important;color:#424242!important;letter-spacing:.06em!important}}'
                                   f'#{cid} > [data-testid=container-bg],#{cid} [data-testid=colorUnderlay]{{background:#fff!important;border-radius:40px!important;box-shadow:0 6px 20px rgba(60,45,20,.12)!important;border:0!important}}' if label else f'#{cid} [data-mesh-id$="inlineContent-gridContainer"]{{min-height:0!important}}'))
                elif role in ('p', 'lead', 'link'):
                    size = T['lead'] if role == 'lead' else T['link'] if role == 'link' else T['p']
                    long_txt = it['h'] > (440 if not mob else 640)
                    al = 'start' if ((card and not tblock) or long_txt) else 'center'
                    lh = 1.4 if role in ('lead', 'link') else T['lh']
                    out.append(f'#{cid} :is(p,li,h1,h2,h3,h4,h5,h6),#{cid} :is(p,li,h1,h2,h3,h4,h5,h6) *{{font-size:{size}px!important;line-height:{lh}!important;text-align:{al}!important}}')
                    if role == 'link':
                        out.append(f'#{cid} *{{font-family:assistant-semibold,"Assistant",sans-serif!important}}')
    return '\n'.join(out)


def base_css(mob):
    T = M if mob else D
    return f"""
/* KAI design system: type */
#PAGES_CONTAINER .wixui-rich-text :is(h1,h2,h3,h4,h5,h6,p,li),#SITE_FOOTER .wixui-rich-text :is(h1,h2,h3,h4,h5,h6,p,li){{unicode-bidi:plaintext!important}}
#PAGES_CONTAINER .wixui-rich-text :is(p,li),#PAGES_CONTAINER .wixui-rich-text :is(p,li) *,#SITE_FOOTER .wixui-rich-text :is(p,li),#SITE_FOOTER .wixui-rich-text :is(p,li) *{{font-size:{T['p']}px;line-height:{T['lh']}}}
#PAGES_CONTAINER .wixui-rich-text h1,#PAGES_CONTAINER .wixui-rich-text h1 *{{font-size:{T['h1']}px!important;line-height:1.25!important}}
#SITE_FOOTER .wixui-rich-text :is(h1,h2,h3),#SITE_FOOTER .wixui-rich-text :is(h1,h2,h3) *{{font-size:{T['hs']}px!important;line-height:1.3!important;font-family:assistant-light,"Assistant",sans-serif!important}}
#SITE_FOOTER .wixui-rich-text p,#SITE_FOOTER .wixui-rich-text p *{{font-size:{T['small']}px!important;line-height:1.6!important}}
#PAGES_CONTAINER .kai-sub,#PAGES_CONTAINER .kai-sub *{{font-size:{T['link']}px!important;letter-spacing:.2em!important;line-height:1.6!important;color:#605e5e!important;text-align:center!important;margin-top:8px!important;font-family:assistant-light,"Assistant",sans-serif!important}}
/* KAI design system: one button */
#PAGES_CONTAINER .wixui-button,#SITE_FOOTER .wixui-button{{height:{T['btn_h']}px!important;width:auto!important;min-width:{T['btn_min']}px!important}}
#PAGES_CONTAINER .wixui-button a,#PAGES_CONTAINER a.wixui-button,#SITE_FOOTER .wixui-button a,#SITE_FOOTER a.wixui-button{{height:{T['btn_h']}px!important;padding:0 {T['btn_px']}px!important;box-sizing:border-box!important;display:flex!important;align-items:center!important;justify-content:center!important;background:#282626!important;border:0!important;border-radius:0!important}}
#PAGES_CONTAINER .wixui-button *,#SITE_FOOTER .wixui-button *{{font-size:{T['btn_f']}px!important;letter-spacing:.04em!important;color:#fff!important;font-family:assistant-semibold,"Assistant",sans-serif!important;text-transform:none!important}}
#PAGES_CONTAINER button[data-testid=buttonElement],#SITE_FOOTER button[data-testid=buttonElement]{{height:{T['btn_h']}px!important;min-height:{T['btn_h']}px!important;border-radius:0!important}}
#PAGES_CONTAINER button[data-testid=buttonElement] *,#SITE_FOOTER button[data-testid=buttonElement] *{{font-size:{T['btn_f']}px!important;letter-spacing:.04em!important;font-family:assistant-semibold,"Assistant",sans-serif!important}}
#PAGES_CONTAINER form input,#SITE_FOOTER form input{{height:{T['in_h']}px!important;min-height:{T['in_h']}px!important;font-size:{T['btn_f']}px!important;border-radius:0!important}}
#PAGES_CONTAINER form textarea,#SITE_FOOTER form textarea{{font-size:{T['btn_f']}px!important;border-radius:0!important}}
"""


def _split_sub(h):
    def f(m):
        body = m.group(2)
        i = body.find('<br class="wixui-rich-text__text">')
        if i < 0 or not re.sub(r'<[^>]+>', '', body[i:]).strip():
            return m.group(0)
        return m.group(1) + body[:i] + '</h1><p class="kai-sub font_8 wixui-rich-text__text">' + body[i + 34:] + '</p>'
    return re.sub(r'(<h1[^>]*>)(.*?)</h1>', f, h, flags=re.S)


def apply(h, fname, mob):
    h = _split_sub(h)
    h = h.replace('>?חולמים על חתונה מושלמת בחו"ל<', '>חולמים על חתונה מושלמת בחו"ל?<')
    # one language for navigation links
    h = h.replace('>BACK TO HOTELS<', '>חזרה למלונות<').replace('aria-label="BACK TO HOTELS"', 'aria-label="חזרה למלונות"')
    h = h.replace('>Back to albums &gt;<', '>חזרה לגלריות ←<')
    h = h.replace('תמונות נוספות &gt;', 'תמונות נוספות ←')
    css = base_css(mob) + layout_css(fname, mob)
    if fname.startswith('album'):
        css += (f'html body #PAGES_CONTAINER .wixui-rich-text h1,html body #PAGES_CONTAINER .wixui-rich-text h1 *{{font-size:{28 if not mob else 22}px!important;'
                'font-family:raleway,sans-serif!important;letter-spacing:.12em!important;line-height:1.3!important;text-align:center!important}}')
    return h.replace('</head>', '<style id="kai-ds">' + css + '</style></head>', 1)

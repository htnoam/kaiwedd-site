# Applies the chosen site look (mockup 11, Champagne & Cream) to every clone page.
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def apply(h, page, mobile):
    import variants
    if page == 'index':   # keep an un-themed copy as the base for the mockup pages
        open(os.path.join(ROOT, 'src', 'cache', 'index' + ('.m' if mobile else '') + '.html'), 'w', encoding='utf-8').write(h)
    v = next(x for x in variants.V if x['slug'] == 'champagne')
    h = h.replace('</head>', '<style id="kv-theme">' + variants.boost(variants.css(v)) + '</style>\n</head>', 1)
    h = h.replace('</body>', variants.JS % 'false' + '<script>' + v['js'] + '</script></body>', 1)
    if page == 'index':
        h = variants.inject_home(h)
    return h

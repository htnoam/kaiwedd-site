import json, os, html
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V=json.load(open(os.path.join(ROOT,'src','variants.json')))
cards=[]
for i,v in enumerate(V,1):
    n=f'v{i:02d}-{v["slug"]}'
    sw=''.join(f'<i style="background:{c}"></i>' for c in (v['bg'],v['head'],v['accent']))
    cards.append(f'''<article class="card" id="{v['slug']}">
<div class="meta"><span class="no">{i:02d}</span><div><h2>{v['he']}</h2><p class="en">{v['en']}</p></div><span class="sw">{sw}</span></div>
<p class="d">{html.escape(v['d'])}</p>
<p class="f">כותרות: {v['hf']} · טקסט: {v['bf']}</p>
<div class="shots"><img loading="lazy" src="img/{n}-m.jpg" class="m" alt="{v['he']} – מובייל"><div class="dk"><img loading="lazy" src="img/{n}-1.jpg" alt="{v['he']} – פתיחה"><img loading="lazy" src="img/{n}-2.jpg" alt="{v['he']} – שירותים"><img loading="lazy" src="img/{n}-3.jpg" alt="{v['he']} – גלריות"></div></div>
<div class="go"><a class="b" href="../clone/{n}">פתיחת המוקאפ</a><a href="../clone/{n}?stay=1">דסקטופ</a><a href="../clone/{n}.m?stay=1">מובייל</a></div>
</article>''')
page=f'''<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>KAI Events · 11 מוקאפים על הלייאוט הקיים</title>
<style>
@font-face{{font-family:Heebo;font-weight:300;src:url(../clone/fonts/heebo-hebrew-300-normal.woff2)}}
@font-face{{font-family:Heebo;font-weight:500;src:url(../clone/fonts/heebo-hebrew-500-normal.woff2)}}
@font-face{{font-family:Frank;font-weight:400;src:url(../clone/fonts/frank-ruhl-libre-hebrew-400-normal.woff2)}}
*{{box-sizing:border-box}}body{{margin:0;background:#f4f3f1;color:#282626;font:300 16px/1.6 Heebo,Arial,sans-serif}}
header{{max-width:1180px;margin:0 auto;padding:56px 20px 24px}}h1{{font:400 clamp(30px,5vw,46px)/1.15 Frank,serif;margin:0 0 12px}}
header p{{margin:0 0 8px;max-width:760px;color:#5a5656}}.pick{{background:#282626;color:#fff;padding:14px 18px;margin-top:18px;max-width:760px}}
.pick b{{font-weight:500}}nav{{display:flex;flex-wrap:wrap;gap:8px;margin-top:22px}}nav a{{color:#282626;border:1px solid #c9c6c2;padding:6px 12px;text-decoration:none;font-size:14px;background:#fff}}
main{{max-width:1180px;margin:0 auto;padding:0 20px 80px;display:grid;gap:28px}}
.card{{background:#fff;padding:24px;border:1px solid #e4e1dc}}.meta{{display:flex;align-items:center;gap:16px}}
.no{{font:400 40px/1 Frank,serif;color:#b0aba4}}h2{{margin:0;font:400 26px/1.2 Frank,serif}}.en{{margin:0;color:#8a8580;font-size:13px;letter-spacing:.12em;text-transform:uppercase}}
.sw{{margin-inline-start:auto;display:flex;gap:6px}}.sw i{{width:26px;height:26px;border-radius:50%;border:1px solid #ddd;display:block}}
.d{{margin:14px 0 4px}}.f{{margin:0 0 16px;font-size:13px;color:#8a8580}}
.shots{{display:flex;gap:12px;align-items:flex-start}}.shots img{{display:block;width:100%;border:1px solid #e4e1dc}}
.shots .m{{width:150px;flex:none}}.dk{{flex:1;display:grid;grid-template-columns:repeat(3,1fr);gap:12px;min-width:0}}
.go{{display:flex;gap:10px;margin-top:16px;flex-wrap:wrap}}.go a{{color:#282626;padding:10px 16px;border:1px solid #282626;text-decoration:none;font-size:14px}}
.go a.b{{background:#282626;color:#fff;font-weight:500}}
@media(max-width:760px){{.shots{{flex-direction:column}}.shots .m{{width:60%;margin:0 auto}}.dk{{grid-template-columns:1fr;width:100%}}.card{{padding:16px}}}}
</style></head><body>
<header><h1>11 מוקאפים על הלייאוט הקיים</h1>
<p>כל מוקאפ הוא דף הבית האמיתי של KAI Events — אותם סקשנים, אותן תמונות, אותו טקסט ואותם טפסים עובדים. מה שמשתנה: צבעים, פונטים, כפתורים, הדר ופוטר.</p>
<p>בטלפון, "פתיחת המוקאפ" מציגה אוטומטית את גרסת המובייל. בכל מוקאפ יש תגית בפינה שמחזירה לכאן.</p>
<div class="pick"><b>חדש: 11 שמפניה וקרם</b> (בהשראת overseas.events). <b>ההמלצה שלי:</b> 01 פחם קלאסי (הכי קרוב למוקאפ המחייב ובטוח למותג), או 02 חול ים תיכוני אם רוצים יותר חום ואופי של קפריסין ויוון.</div>
<nav>{''.join(f'<a href="#{v["slug"]}">{i:02d} {v["he"]}</a>' for i,v in enumerate(V,1))}</nav></header>
<main>{''.join(cards)}</main></body></html>'''
open(os.path.join(ROOT,'mockups','index.html'),'w',encoding='utf-8').write(page)

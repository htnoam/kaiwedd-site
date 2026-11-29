#!/usr/bin/env python3
"""Hub page for the KAI redesign: concepts, comparison, research, audit. Writes redesign/index.html"""
import html, os
e = html.escape
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'redesign', 'index.html')

RESEARCH = [  # name, country, url, screenshots, observations, lesson
 ('Mindy Weiss', 'USA', 'https://www.mindyweiss.com', ['mindy-1', 'mindy-2'],
  'Script-and-serif wordmark, a five-item menu, and one full-bleed photo with no text over it. Below, a split image/text block in a large serif with generous line height; links are small tracked capitals ("MEET MINDY →") instead of buttons.',
  'One strong photo and almost no words above the fold reads as confident, not empty.'),
 ('Colin Cowie Lifestyle', 'USA', 'https://www.colincowie.com', ['colin-1', 'colin-2'],
  'Didot uppercase at 64px over a dark video ("PRIVATE CELEBRATIONS"), olive-green headings. But the menu has seven items with double-chevron dropdowns, and the intro is a long, small, justified paragraph.',
  'Big serif over video works; overloaded menus and small grey paragraphs undo it. Counter-example for navigation.'),
 ('Easton Events', 'USA', 'https://www.eastonevents.com', ['easton-1', 'easton-2'],
  'A single full-screen rotating slideshow (Lake Como, a French château) with only a centred wordmark and a hamburger icon. The page is one screen tall (757px).',
  'Maximum cinema, minimum message: a first-time visitor is not told what the company does or how to enquire.'),
 ('Lisa Vorce Co', 'USA', 'https://www.lisavorce.com', ['vorce-1', 'vorce-2'],
  'Tracked Futura wordmark, one flash-lit party photo, three lines of text ("held in confidence"), and inquiry by Instagram or phone only. Body text is 17px light grey at 60% opacity.',
  'Discretion signals luxury, but the low-contrast text fails accessibility and there is no portfolio. Right for a referral-only studio, not for KAI.'),
 ('Jove Meyer', 'USA', 'https://www.jovemeyerevents.com', ['jove-1', 'jove-2'],
  'Colourful personality brand: illustrated logo, vertical coloured tabs (Events / Weddings / Interiors), eight menu items, a pale-pink button with white text.',
  'Highly distinctive, but loud colour and the low-contrast button are the opposite of understated luxury.'),
 ('Sarah Haywood', 'UK', 'https://www.sarahhaywood.com', ['haywood-1', 'haywood-2', 'haywood-3'],
  'Navy intro with a swan monogram that holds for several scroll lengths, then a warm off-white page: a small "— LUXURY DESTINATIONS" eyebrow, a large serif "Destinations", split image and text, and a press line ("US Vogue\'s ultimate wedding planner master list") over a full-width photo.',
  'Eyebrow + serif heading + press proof is a strong trust pattern. The pinned intro delays content and hijacks scrolling: avoid.'),
 ('Niemierko', 'UK', 'https://www.niemierko.com', ['niemierko-1'],
  'Full-screen slideshow with a dot pager (eight slides). Each slide pairs a category with a short Vogue quote in 13px italic serif over the photo.',
  'Press quotes as trust work, but 13px italic over a photo is hard to read.'),
 ('Snapdragon', 'UK', 'https://www.snapdragonparties.com', ['snapdragon-1', 'snapdragon-2'],
  'Near-black background, uppercase Caslon captions in dark bands over photos, seven dropdown menus, and a cookie modal that blocks the first view. The homepage is about 12,000px long.',
  'The dark-band caption boxes are close to KAI\'s current Cyprus-page labels; KAI\'s homepage text also contained this company\'s name ("Snapdragon\'s"), which shows text was copied from here.'),
 ('Italian Wedding Designer', 'Italy', 'https://www.italianweddingdesigner.com', ['iwd-1', 'iwd-2'],
  'A hero of three tall photos side by side, Butler (Bodoni-style) uppercase headings in deep navy, Work Sans 16px body, a dark "Request a private consultation" button, and explicit positioning for multicultural couples.',
  'A triptych hero shows range immediately. "Private consultation" is a better call to action than "send". Ten menu items is too many.'),
 ('Italian Lakes Wedding', 'Italy', 'https://www.italianlakeswedding.com', ['ilw-1', 'ilw-2'],
  'Pink script logo, turquoise links, Raleway at weight 100, a carousel with arrows and dots whose main call to action is "Browse our blog". Destination blocks pair a large photo with a thin heading.',
  'Shows how quickly a site dates: template carousel, decorative script, thin type. The destination split block is worth keeping.'),
 ('The Lake Como Wedding Planner', 'Italy', 'https://www.thelakecomoweddingplanner.com', ['lcwp-1', 'lcwp-2'],
  'Fashion-house look: full-screen video, Baskervville serif, a ruled grid with small labels in the right-hand column (About, Services, Team, Press), and a row of venue logos (Passalacqua, Villa d\'Este, Grand Hotel Tremezzo, Mandarin Oriental) as "trusted partners".',
  'The ruled label grid reads as precise and editorial. Venue logos are the strongest trust device seen in this research. KAI can use its hotel partners the same way, with permission.'),
 ('Fête in France', 'France', 'https://www.feteinfrance.com', ['fete-1', 'fete-2'],
  'Centred wordmark with the menu split three left / three right, an almost-white (#FCFCFA) background, a framed full-width photo, and an asymmetric photo collage around the heading "DESTINATION WEDDING PLANNING and DESIGN" (italic "and"). Menu text is 9px and body 12px.',
  'The most editorial site in the set: mixed upright and italic serif, asymmetric collage. But the type is far too small, which is a usability mistake to avoid.'),
 ('Aman (hotel group)', 'Hospitality', 'https://www.aman.com', ['aman-1', 'aman-2'],
  'Warm stone background (#F3EEE7), Lyon serif headings at 31px, tiny uppercase eyebrows, "Menu" plus one solid "Reserve" button always in the header, and an asymmetric two-column photo grid with eyebrow, title and short text under each photo.',
  'The benchmark for understated luxury: one persistent call to action, captions under photos rather than on them, a warm neutral palette and no gold.'),
 ('Six Senses (hotel group)', 'Hospitality', 'https://www.sixsenses.com', ['sixsenses-1', 'sixsenses-2'],
  'Black video hero with a feeling rather than a feature as the headline ("Some places you visit. Others, you feel...") in Canto Roman at 58px, a "Play full video" control, and only two header buttons (Login, Book now). Below, a carousel that shows the edge of the next slide, with arrow buttons.',
  'Lead with the feeling, give the visitor control over video, and keep the header to one booking action. The peeking carousel tells people there is more to swipe.'),
 ('Marry Me in France', 'France', 'https://www.marrymeinfrance.com', ['mmif-1', 'mmif-2'],
  'Venue-led planner (closest business model to KAI: venues plus planning). Four menu items split around a round monogram (Venues, Planning, Recent events, Contact), a hero of musicians performing, a 61px Suranna serif heading "The Venues", a "Watch showreel" button, and venue photos in circles. Cookie buttons are gold.',
  'The four-item menu and the venues-first structure fit KAI almost exactly. Avoid the decorative watermark script, circular crops and gold.'),

]

NOT_REACHED = [('Bruce Russell (UK)', 'the domain is a jewellery shop, not the wedding planner'),
               ('Alice Wilkes Design (UK)', 'site "under construction"'),
               ('Valentina Ricci (Italy)', 'shop unavailable'),
               ('Aneia Events (France)', 'error page'),
               ('Le Sirenuse (hotel, Italy)', 'the page froze the browser twice'), ('Borgo Egnazia (hotel, Italy)', 'blocked by a robot check'), ('Belmond (hotel group)', 'only the cookie screen loaded before the page froze')]

AUDIT = [
 ('Brand name is inconsistent', 'The header says "KAI EVENTS", the intro says "KAI WEDDING PLANNERS", page titles say "Kai wedding" / "Kai Wedding planners" / "Portfolio | Kai wedding", and Facebook/Instagram now use "KAI Event Planners".',
  'Choose one name and one logo and use it everywhere: header, page titles, footer and social.', ['kai-desk-1']),
 ('Copied text', 'The homepage paragraph contained another company\'s name ("Snapdragon\'s"). It was fixed today, but it shows parts of the copy came from a competitor (Snapdragon, London).',
  'Rewrite all marketing text in KAI\'s own voice before launch. Copied text hurts credibility and Google can treat it as duplicate content.', []),
 ('The first screen does not say what KAI does', 'The desktop hero is a video of close-ups (a saxophone, macramé). The message "destination weddings in Cyprus and Greece" only appears further down.',
  'Put a KAI wedding or destination image and a one-line promise with a single call to action above the fold.', ['kai-hero-video', 'kai-desk-1']),
 ('Heavy page', 'Measured on the live homepage: 1.65 MB of HTML, 107 script tags and 39 style blocks. The hero video is served at 1080p (about 10.9 MB) and autoplays with no pause control.',
  'Static pages with self-hosted, sized images; video at 720p/480p with a poster, a pause button, and none on data-saver.', []),
 ('Calls to action are inconsistent', 'Three button styles on one page: terracotta "שלח" on the short form, a charcoal header button, and a grey footer button on mobile. Two forms on the homepage, plus "צור קשר" both in the menu and as a button.',
  'One primary call to action ("בואו נדבר" / private consultation), one form, and one button style.', ['kai-desk-2', 'kai-desk-3']),
 ('Phone number exposed', 'The footer and the mobile bar show 052-8344374.',
  'A WhatsApp button without the number, which is the stated preference. Keep the email.', ['kai-mob-1']),
 ('Small and low-contrast text', 'Footer contact text was about 11–12px on mobile (partly fixed today). Cyprus and Greece hotel cards use script headings inside dark boxes, and "מידע נוסף" links are small.',
  'Body 17–18px, captions no smaller than 14px, no script fonts for information.', ['kai-cyprus']),
 ('Few trust signals', 'No testimonials, no team photo or story, no press or partner logos, no description of the process on the homepage.',
  'Add real testimonials, the four-step process, a short "who we are", and partner hotels (with permission).', []),
 ('Gallery is good but hidden', 'The portfolio has strong real weddings (e.g. Michal & Ilan, 81 photos), but tiles do not look clickable and the homepage shows only a small grid.',
  'Feature 4–6 named weddings on the homepage with place names, and make every tile clearly lead to its album.', ['kai-gal-1', 'kai-album']),
 ('Mobile header and footer', 'Fixed today: the header fits on one row and the "להשארת פרטים" button is charcoal, but the footer "שלח" is still grey on phones. The Wix bottom bar (Phone / WhatsApp / Instagram) still takes space on every screen.',
  'A slim sticky header with one "בואו נדבר" button replaces the bottom bar.', ['kai-mob-2', 'kai-phone-user']),
]

CONCEPTS = [
 dict(n='01', file='01-editorial.html', name='Editorial Elegance',
  idea='A wedding magazine: an asymmetric photo pair, a large light serif, numbered sections (01 — Destinations), a staggered magazine grid of weddings, thin rules.',
  palette=[('#FAF8F4', 'paper'), ('#1D1B19', 'ink'), ('#6B655E', 'muted'), ('#DCD6CC', 'rule'), ('#7A5C48', 'accent')],
  fonts='Frank Ruhl Libre 300 (Hebrew headings) · Assistant 300/400 (body) · Cormorant Garamond italic (Latin names)',
  sizes='H1 44–84px · H2 34–54px · body 18px / 1.75 · captions 13–14px',
  spacing='110px between sections (76px on mobile), 12-column grid, 140px label column',
  hero='Headline and copy beside two photos of different heights, with captions under the photos, not on them.',
  buttons='Solid ink rectangle; secondary actions are underlined text links. No rounded corners.',
  nav='Sticky, translucent paper background; centred stacked KAI wordmark; drop-down panel on mobile.',
  portfolio='Staggered 12-column magazine grid with couple names in Cormorant and the place underneath.',
  testimonials='One large serif quote on a slightly darker paper band.',
  contact='Underline-style form fields in two columns, WhatsApp as a text link.',
  footer='Centred wordmark, one line of destinations, links.',
  mobile='Photo first, then headline; grid becomes two columns with every third item full width.',
  pros='Most "international magazine" feel; timeless; strong typography; differentiates from planners using stock templates.',
  cons='Needs consistently excellent photography for the staggered grid. More text-led than the others, so conversion depends on good copy.',
  insp='Fête in France, Sarah Haywood, Mindy Weiss'),
 dict(n='02', file='02-mediterranean.html', name='Mediterranean Minimalism',
  idea='A boutique hotel: warm limestone and sea tones, a calm full-bleed hero, the two destinations as large photo panels, soft whitespace, captions under images.',
  palette=[('#F3EEE6', 'limestone'), ('#FBF9F5', 'paper'), ('#2B2A27', 'ink'), ('#4F6A6E', 'sea'), ('#DED6CA', 'sand line')],
  fonts='Bellefair (Hebrew + Latin display) · Heebo 300/400 (body)',
  sizes='H1 42–78px · H2 34–52px · body 18px / 1.8 · eyebrows 13px tracked',
  spacing='120px sections, centred introductions, 3-column portfolio with an offset middle column',
  hero='Full-screen Mediterranean bay at dusk, headline bottom-right, two buttons; the header turns solid on scroll.',
  buttons='Paper-coloured solid button on photos, outline secondary; sea-green submit button.',
  nav='Transparent over the hero, solid limestone after scrolling; full-screen menu on mobile.',
  portfolio='Three columns of 4:5 photos with the middle column offset, names under the photos.',
  testimonials='Centred Bellefair quote on paper.',
  contact='Sand band; form on a white card with boxed fields (easiest to fill in).',
  footer='Centred, calm, one line of destinations.',
  mobile='Destination panels stack full-width; two-column wedding grid; large tap targets.',
  pros='Best match for KAI\'s actual offer (Cyprus and Greece hotels) and photo library; warm, readable, easiest form; closest to Aman-level restraint.',
  cons='Less bold typographically; could feel familiar if the photography is average.',
  insp='Aman, Italian Lakes Wedding (destination split), Sarah Haywood'),
 dict(n='03', file='03-bespoke.html', name='Modern Bespoke',
  idea='A precise studio: white, black and stone, one type family in strong weights, a ruled label column, and a numbered index of weddings with photo thumbnails.',
  palette=[('#FFFFFF', 'white'), ('#161616', 'ink'), ('#6E6E6E', 'muted'), ('#EFEDEA', 'stone'), ('#E4E4E4', 'rule')],
  fonts='Assistant 400/600/700 (everything) · Frank Ruhl Libre (statements and the quote only)',
  sizes='H1 46–92px bold · body 18px · labels 14px tracked uppercase',
  spacing='220px label column + content, 110px between rows, ruled dividers',
  hero='Split screen: big bold headline, a "book an intro call" button and three facts beside a tall photo.',
  buttons='Black rectangle with an arrow that moves on hover.',
  nav='White sticky bar; underline-on-hover links; black call-to-action button.',
  portfolio='Numbered index list (01 Osher & Netanel – Greece) with thumbnails that turn from grey to colour on hover.',
  testimonials='Stone band with a serif quote and a side label.',
  contact='Black section with a white submit button.',
  footer='Compact three-column footer.',
  mobile='Photo first, labels above each block; index rows keep a thumbnail.',
  pros='Clearest hierarchy, fastest to scan, strongest brand presence, scales well to many weddings and hotels.',
  cons='Cooler and more corporate; less romance unless the photography carries it.',
  insp='The Lake Como Wedding Planner, Italian Wedding Designer, Aman'),
 dict(n='04', file='04-cinematic.html', name='Cinematic Storytelling',
  idea='A short film: a dark full-screen video, chapters ("פרק ראשון"), full-height destination scenes, a sideways reel of weddings, a strip of detail shots.',
  palette=[('#0F0F0E', 'night'), ('#F2EEE7', 'ivory'), ('#A8A196', 'muted'), ('#C9B8A0', 'warm'), ('#171715', 'panel')],
  fonts='Frank Ruhl Libre 300 (headings) · Heebo 300/400 (body)',
  sizes='H1 40–88px · H2 34–58px · body 18–20px',
  spacing='140px chapters, full-height (92vh) scenes',
  hero='KAI video (720p on desktop, 480p on mobile) with a poster image, a pause button, and none on data-saver or reduced-motion.',
  buttons='Thin outline on dark; solid ink on the light contact section.',
  nav='Transparent over the video, blurred dark after scrolling; full-screen menu on mobile.',
  portfolio='Horizontal reel with snap scrolling and arrow buttons.',
  testimonials='Large quote on night background.',
  contact='Switches to ivory so the form is easy to read.',
  footer='Dark, centred.',
  mobile='Scenes 80vh; reel cards 72% wide so the next one peeks in.',
  pros='Most emotional and memorable; makes the most of video.',
  cons='Heaviest page; dark sites read less "clean"; depends on high-quality video, and the current video clips are generic.',
  insp='Easton Events, Niemierko, The Lake Como Wedding Planner'),
]

CRIT = ['Design quality', 'Brand fit', 'Differentiation', 'International level', 'Usability', 'Mobile experience',
        'Readability', 'Speed and performance', 'Conversion potential', 'Resistance to trends']
SCORES = {'01': [9, 7, 8, 9, 7, 8, 8, 8, 7, 9], '02': [8, 9, 7, 8, 9, 9, 9, 8, 9, 9],
          '03': [8, 7, 8, 8, 9, 9, 9, 9, 8, 8], '04': [8, 8, 8, 8, 7, 7, 7, 6, 7, 7]}


def shots(names):
    return ''.join(f'<a href="img/{n}.{"png" if n.startswith("kai-mob") else "jpg"}"><img src="img/{n}.{"png" if n.startswith("kai-mob") else "jpg"}" alt="" loading="lazy"></a>' for n in names)


def build():
    cards = ''.join(f'''<article class="card"><a href="{c['file']}" class="thumbs"><img src="img/c{c['n']}-d.jpg" alt="{c['name']} desktop" loading="lazy"><img class="m" src="img/c{c['n']}-m.jpg" alt="{c['name']} mobile" loading="lazy"></a>
<div class="ct"><span class="no">Option {c['n']}</span><h3>{c['name']}</h3><p>{c['idea']}</p><a class="open" href="{c['file']}">Open the working homepage →</a></div></article>''' for c in CONCEPTS)
    head = ''.join(f'<th>{c["name"]}</th>' for c in CONCEPTS)
    rows = ''.join(f'<tr><td>{k}</td>' + ''.join(f'<td>{SCORES[c["n"]][i]}</td>' for c in CONCEPTS) + '</tr>' for i, k in enumerate(CRIT))
    tot = '<tr class="tot"><td>Total (out of 100)</td>' + ''.join(f'<td>{sum(SCORES[c["n"]])}</td>' for c in CONCEPTS) + '</tr>'
    specs = ''
    for c in CONCEPTS:
        sw = ''.join(f'<span class="sw"><i style="background:{h}"></i>{h}<small>{l}</small></span>' for h, l in c['palette'])
        items = [('Fonts', c['fonts']), ('Text sizes', c['sizes']), ('Spacing', c['spacing']), ('Hero', c['hero']), ('Buttons', c['buttons']),
                 ('Navigation', c['nav']), ('Portfolio', c['portfolio']), ('Testimonials', c['testimonials']), ('Contact', c['contact']),
                 ('Footer', c['footer']), ('Mobile', c['mobile']), ('Strengths', c['pros']), ('Weaknesses', c['cons']), ('Inspired by', c['insp'])]
        specs += f'<details class="spec"><summary>Option {c["n"]} · {c["name"]}</summary><div class="pal">{sw}</div><dl>' + ''.join(f'<dt>{k}</dt><dd>{e(v)}</dd>' for k, v in items) + '</dl></details>'
    res = ''.join(f'''<article class="site"><div class="shots">{shots(s)}</div><div><h3><a href="{u}" rel="noopener">{n}</a> <small>{c}</small></h3>
<p>{e(o)}</p><p class="lesson"><b>Lesson for KAI:</b> {e(l)}</p></div></article>''' for n, c, u, s, o, l in RESEARCH)
    nr = ''.join(f'<li>{e(a)}: {e(b)}</li>' for a, b in NOT_REACHED)
    aud = ''.join(f'''<article class="find"><div><h3>{i}. {e(t)}</h3><p>{e(f)}</p><p class="lesson"><b>Fix:</b> {e(r)}</p></div><div class="shots">{shots(s)}</div></article>''' for i, (t, f, r, s) in enumerate(AUDIT, 1))
    page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>KAI redesign: four concepts, research and audit</title>
<style>
*{{box-sizing:border-box}}body{{margin:0;font:16px/1.6 system-ui,-apple-system,"Segoe UI",sans-serif;color:#1c1c1c;background:#f6f4f1}}
.w{{width:min(1180px,100% - 40px);margin:auto}}header{{padding:56px 0 24px}}h1{{font:400 40px/1.15 Georgia,serif;margin:0 0 10px}}
h2{{font:400 30px/1.2 Georgia,serif;margin:64px 0 18px;padding-top:24px;border-top:1px solid #d8d2c8}}h3{{margin:0 0 8px;font-size:19px}}
.lead{{font-size:18px;color:#555;max-width:70ch}}nav.toc{{display:flex;flex-wrap:wrap;gap:6px 18px}}nav.toc a{{color:#1c1c1c}}
.cards{{display:grid;grid-template-columns:1fr 1fr;gap:28px}}.card{{background:#fff;border:1px solid #e3ded6}}
.thumbs{{display:flex;gap:8px;padding:12px;background:#ece8e2}}.thumbs img{{width:76%;height:auto;border:1px solid #ddd}}.thumbs img.m{{width:22%}}
.ct{{padding:18px 20px 22px}}.no{{font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:#888}}.ct p{{color:#555}}
.open{{font-weight:600;color:#1c1c1c}}
table{{width:100%;border-collapse:collapse;background:#fff;font-size:15px}}th,td{{padding:10px 12px;border-bottom:1px solid #e6e1da;text-align:center}}
td:first-child,th:first-child{{text-align:left}}th{{font-weight:600;background:#efebe5}}.tot td{{font-weight:700;background:#f3efe9}}
.rec{{background:#fff;border-left:4px solid #4F6A6E;padding:20px 24px;margin-top:22px}}
.spec{{background:#fff;border:1px solid #e3ded6;margin:10px 0;padding:0 18px}}.spec summary{{cursor:pointer;padding:14px 0;font-weight:600}}
.pal{{display:flex;flex-wrap:wrap;gap:14px;margin:4px 0 14px}}.sw{{display:flex;align-items:center;gap:6px;font-size:13px}}.sw i{{width:28px;height:28px;border:1px solid #ccc;display:inline-block}}.sw small{{color:#888}}
dl{{display:grid;grid-template-columns:150px 1fr;gap:6px 18px;margin:0 0 18px}}dt{{font-weight:600}}dd{{margin:0;color:#444}}
.site,.find{{display:grid;grid-template-columns:420px 1fr;gap:24px;background:#fff;border:1px solid #e3ded6;padding:18px;margin-bottom:16px}}
.find{{grid-template-columns:1fr 360px}}.shots{{display:grid;gap:8px}}.shots img{{width:100%;height:auto;border:1px solid #e3e3e3}}
.site small{{font-weight:400;color:#888;font-size:14px}}.lesson{{background:#f6f4f1;padding:10px 12px;font-size:15px}}
.note{{color:#666;font-size:15px}}
@media(max-width:820px){{.cards,.site,.find{{grid-template-columns:1fr}}dl{{grid-template-columns:1fr}}h1{{font-size:30px}}table{{font-size:13px}}th,td{{padding:8px 6px}}}}
</style></head><body><div class="w">
<header><h1>KAI website redesign</h1><p class="lead">Four working homepage concepts built with KAI's real photos, texts and video, the research behind them, a review of the current site, and a recommendation. This is a separate test area: the live kaiwedd.com and the Wix copy are untouched. The contact forms in the concepts are live and send to the KAI leads sheet.</p>
<nav class="toc"><a href="#concepts">Concepts</a><a href="#compare">Comparison</a><a href="#specs">Design specs</a><a href="#research">Research</a><a href="#audit">Current site review</a></nav></header>
<h2 id="concepts">The four concepts</h2><div class="cards">{cards}</div>
<p class="note">Every concept is fully responsive (checked at 1440px and 390px). The testimonial is a marked placeholder because the site has no real testimonials yet; nothing was invented.</p>
<h2 id="compare">Comparison</h2><div style="overflow-x:auto"><table><tr><th>Criterion (1–10)</th>{head}</tr>{rows}{tot}</table></div>
<div class="rec"><h3>Recommendation: Option 02, Mediterranean Minimalism, with two elements from the others</h3>
<p>It fits what KAI actually sells: weddings in Cyprus and Greece hotels for couples who want the wedding to feel like a holiday. KAI's photo library is strongest on places, hotels and ceremonies by the sea, which is exactly what this layout puts first. It scored highest on usability, readability, mobile and conversion: one clear call to action, the easiest form, captions under the photos instead of over them, and warm neutrals with no gold.</p>
<p>Borrow two things: the <b>numbered wedding index from Option 03</b> for the full portfolio page (it scales to dozens of weddings and hotels), and the <b>optional hero video from Option 04</b>, only once there is a strong KAI-shot clip, at 720p with a pause button.</p>
<p>Option 01 is the most "international magazine", but it needs consistently editorial photography to hold up across the whole site. Option 04 is the most emotional, but it is the heaviest and depends on video KAI does not have yet.</p></div>
<h2 id="specs">Design specs per concept</h2>{specs}
<h2 id="research">Research: {len(RESEARCH)} leading sites, visited and measured</h2>
<p class="note">Each site was opened in a real browser. Fonts, sizes and colours were read from the live page styles, and the screenshots are from those visits. Not reached (not counted): </p><ul class="note">{nr}</ul>
<p class="note">Across the set, the best sites share five things: one or two fonts, a warm off-white or a single dark tone (no gold), captions under the photos, very short menus, and one persistent way to enquire. Most of them still get small text and contrast wrong, which is an easy way for KAI to do better.</p>
{res}
<h2 id="audit">Current site review (kaiwedd.com, Hebrew, desktop and mobile)</h2>{aud}
<p class="note">Screenshots are from today's checks of the live site and its copy. Some issues listed as fixed were corrected in Wix earlier today.</p>
</div></body></html>'''
    open(OUT, 'w', encoding='utf-8').write(page)
    print('hub', len(page))


build()

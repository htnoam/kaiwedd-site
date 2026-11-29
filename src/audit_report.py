#!/usr/bin/env python3
"""Writes audit/index.html: the professional review of the copied KAI site (no site files are changed)."""
import html, os
e = html.escape
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'audit', 'index.html')

# (id, priority, page/section, screenshot, issue, why it matters, fix with values, where, complexity)
F = [
 ('P0-1', 'P0', 'Greece page (word "אביה"), Cyprus page (words "לחוויה", "הגדול")', [],
  'Private couple pages are publicly reachable. A single word inside the body text links to "Stav and Tal" (wedding weekend 25–27/09/2025 at a named hotel in Evia, with schedule and RSVP form), and two words on the Cyprus page link to "Gil & Gal" pages.',
  'Couples\' event details are exposed to anyone and to Google. This is a privacy problem, not a design one.',
  'Remove the three hidden links, keep these pages out of the public copy (or behind a private link), and mark them noindex.', 'Both', 'Low'),
 ('P0-2', 'P0', 'All 34 desktop pages, at 768–979px width (iPad portrait, small laptops)', [],
  'Measured: at 768px the page is 980px wide, so the whole site scrolls sideways. Tablets get the desktop version (screen ≥768px), and the Wix desktop layout has a fixed 980px minimum.',
  'Every iPad visitor in portrait sees a cut-off page that wobbles horizontally.',
  'Give desktop pages a tablet viewport: <meta name="viewport" content="width=1000"> when the screen is 768–999px wide (the page then scales to fit), or send screens under 1000px to the phone version.', 'Tablet', 'Low'),
 ('P1-1', 'P1', 'Header, all pages, phone', ['home-mobile.jpg'],
  'The "צור קשר" button is 63×18px with 11px text and sits at the top edge (top 8px, centre 17px) while the logo and menu are centred at 33px. It is 16px out of line and far below the 44×44px minimum touch size.',
  'It looks stuck on rather than designed, and it is hard to tap. This is the misalignment you noticed.',
  'Button 104×36px (touch area 44px), text 14px, centred vertically at 33px (top 15px), 12px from the screen edge, same charcoal as the desktop button.', 'Phone', 'Low'),
 ('P1-2', 'P1', 'Header, all pages, desktop', ['hdr-desktop.png'],
  'Measured at 1440px: header is 115px tall. Logo centre 57px, menu centre 56px, button centre 59px (3px low); button height 44px vs menu items 49px. The menu sits 18px from the logo but 137px from the button, so the row is lopsided. "צור קשר" appears twice side by side (menu item and button).',
  'Small misalignments and an unbalanced row are what make a header read as "template".',
  'Header 96px; every item centred at 48px; logo–menu gap 48px; remove the "צור קשר" menu item (keep the button); button 44px high, padding 0 28px, text 15px.', 'Desktop', 'Low'),
 ('P1-3', 'P1', 'Gallery page and homepage gallery tiles', ['kai-gal-1.jpg', 'gallery-mobile.jpg'],
  'Couple names are white 18px Playfair placed on the photo with no overlay and no shadow. On light skies (e.g. Lorene & Amir, Osher & Netanel) they disappear. On the phone homepage the names drop to 12px and the place names to 9px.',
  'The portfolio is the main sales tool; if names cannot be read, the tiles look unfinished.',
  'Add a bottom gradient on every tile: linear-gradient(to top, rgba(0,0,0,.45), transparent 55%); move the text to the lower third; names 20px desktop / 16px phone, place 14px / 13px. Also fix the typo "LOERENE" → "LORENE".', 'Both', 'Low'),
 ('P1-4', 'P1', 'Album pages (measured: Moriah & Daniel, phone)', [],
  'PageSpeed (Lighthouse 13.6, Moto G Power, slow 4G): Performance 80, LCP 5.3s, "Improve image delivery: est. savings 17,840 KiB". Photos are delivered much larger than they are shown.',
  'Albums are the pages couples linger on; 5.3s to the main photo and ~18MB of excess images on mobile data is slow and expensive.',
  'Serve each photo at its displayed width (≈400px phone, ≈700px desktop, 1600px only in the full-screen view), lazy-load everything below the first screen.', 'Phone', 'Medium'),
 ('P1-5', 'P1', 'All pages', [],
  'Every page carries Wix\'s full style sheet inline: HTML averages 630 KB (355–1,138 KB), of which ~475 KB is CSS. The homepage declares 21 font families (156 @font-face rules). Homepage total transfer: 5.7 MB phone, 4.4 MB desktop (PageSpeed).',
  'Heavy pages hurt Core Web Vitals and mobile visitors abroad on roaming data.',
  'Strip unused CSS per page, keep 2 font families, share one cached CSS file between pages.', 'Both', 'Medium–High'),
 ('P1-6', 'P1', 'Homepage hero video', [],
  'Desktop plays the 1080p file (≈10.9 MB) automatically with no pause control.',
  'Weight on first load, and WCAG 2.2.2 requires a way to pause moving content longer than 5 seconds.',
  'Desktop 720p, phone 360p (already), add a small pause button, do not autoplay when "reduce motion" or data-saver is on.', 'Both', 'Low'),
 ('P1-7', 'P1', 'Cyprus and Greece pages, body text', [],
  'Single ordinary words inside paragraphs ("המושלם", "חופים", "חלומית"…) are links to albums. They are 20px-tall touch targets and do not look like links.',
  'Visitors click by accident or never find the albums; search engines treat hidden keyword links as low quality.',
  'Remove the in-text links; add one clear "לחתונות בקפריסין" / "לחתונות ביוון" link under each section.', 'Both', 'Low'),
 ('P1-8', 'P1', 'Page titles (SEO)', [],
  'All hotel pages use the same title "Kai Wedding planners". Others mix languages and casing: "Portfolio | Kai wedding", "tamar and amit | Kai wedding", "Michal and Ilan | Kai wedding". The Gallery description is in English on a Hebrew page.',
  'Duplicate titles compete with each other in Google; inconsistent naming weakens the brand.',
  'Unique Hebrew titles, e.g. "חתונה במלון בוטיק בקפריסין | KAI", "החתונה של מיכל ואילן בקפריסין | KAI"; one brand spelling.', 'Both', 'Low'),
 ('P1-9', 'P1', 'Phone bottom bar (all pages)', ['home-mobile.jpg'],
  'The Wix bar (Phone / WhatsApp / Instagram) is fixed over the bottom 70px of every screen, covers text while reading, and exposes the phone number.',
  'It permanently takes about 9% of a phone screen and contradicts the WhatsApp-only preference.',
  'Remove the bar; the header button and a WhatsApp link in the footer cover contact.', 'Phone', 'Low'),
 ('P2-1', 'P2', 'Typography, all pages', [],
  'Measured on rendered pages: up to 6 font families per page (Raleway, Rubik Light, Assistant Light, Assistant Semibold, Helvetica Light, Avenir Light; plus Gulash script on Cyprus/Greece, Playfair on gallery/albums, Heebo on the gallery).',
  'Too many families is the clearest sign of an unplanned type system.',
  'Two families: one for headings (e.g. Assistant Semibold or a serif), one for text (Assistant Light/Regular). Logo stays as an image or one Latin face.', 'Both', 'Medium'),
 ('P2-2', 'P2', 'Heading structure', [],
  'Homepage: H1 then H4s (no H2/H3). Gallery and hotel pages: no H1 (the page title is an H4). Album pages: two H1s ("MICHAL & ILAN" and "// קפריסין"). Cyprus page: one hotel title is H4 while the other five are H2 ("חתונת שמש, ים וטברנה"), Greece page the same ("חתונה בלב ההר").',
  'Screen readers and Google rely on headings; the H4 exceptions also look smaller than their siblings.',
  'One H1 per page, sections H2, cards H3; make the two odd hotel titles H2 like the others.', 'Both', 'Low'),
 ('P2-3', 'P2', 'Text smaller than 14px on phone', [],
  'Measured: 17 text elements under 14px on the phone homepage (place names 9px, couple names 12px, header button 11px); "BACK TO HOTELS" 11px on hotel pages; "// קפריסין" 12px on albums.',
  'Below 14px Hebrew is hard to read on a phone, especially light weights.',
  'Minimum 14px for captions, 16px for body, 13px only for legal lines.', 'Phone', 'Low'),
 ('P2-4', 'P2', 'Photos without descriptions', [],
  'Gallery and album photos have empty alt text (e.g. 81 of 83 on Michal & Ilan, 29 of 30 on a hotel page). 8 Instagram tiles on the homepage are links with no accessible name (axe-core: link-name).',
  'Blind visitors and image search get nothing; it is a WCAG 1.1.1 / 2.4.4 issue.',
  'Covers and first photos get a short description ("טקס חתונה על חוף הים בקפריסין"); Instagram links get aria-label="פוסט באינסטגרם".', 'Both', 'Low'),
 ('P2-5', 'P2', 'Hotel cards on Cyprus and Greece pages', ['kai-cyprus.jpg'],
  'Hotel names are set in a handwritten script (Gulash) inside dark boxes over the photo; links read "תמונות נוספות >" and "תמונות נוספות>" (inconsistent spacing).',
  'Script for information is hard to read and clashes with the rest of the type.',
  'Names in the heading font, 24px, under the photo; one link style "לפרטים ותמונות ←".', 'Both', 'Low'),
 ('P2-6', 'P2', 'Forms', ['kai-desk-2.jpg', 'kai-desk-3.jpg'],
  'Homepage has two different forms (short row with a terracotta button, long footer form with a charcoal button). Fields use placeholders instead of visible labels, so the label disappears while typing.',
  'Two styles of the same action look unplanned; placeholder-only fields fail usability tests.',
  'One form style site-wide; visible labels above fields (14px); one button colour.', 'Both', 'Low'),
 ('P2-7', 'P2', 'Homepage, phone, first screen', ['home-mobile.jpg'],
  'The hero image sits under a white band and is followed by a large empty gap before the headline.',
  'The first screen shows a landscape but no message or button.',
  'Headline and one button on or directly under the hero; gap between hero and text 32px.', 'Phone', 'Medium'),
 ('P3-1', 'P3', 'Album pages', [],
  'The place line is written "// קפריסין" and is a second H1.', 'Looks like code; duplicates the heading.', 'Show "קפריסין" as a small caption under the couple name.', 'Both', 'Low'),
 ('P3-2', 'P3', 'Brand spelling', [],
  'KAI EVENTS (logo), KAI WEDDING PLANNERS (text), Kai wedding / Kai Wedding planners (titles).', 'Small, but visible everywhere.', 'One name everywhere.', 'Both', 'Low'),
]

SCORES = [
 ('Copy – homepage, phone', '99', '95', '100', '1.4 s', '1.4 s', '0 ms', '0.042', '5.7 MB'),
 ('Copy – homepage, desktop', '100', '95', '100', '0.4 s', '0.4 s', '0 ms', '0.009', '4.4 MB'),
 ('Copy – album (Moriah & Daniel), phone', '80', '100', '100', '1.3 s', '5.3 s', '0 ms', '0', '—'),
]


def build():
    pr = {'P0': 'Critical bugs', 'P1': 'Usability and performance', 'P2': 'Design, readability, consistency', 'P3': 'Polish'}
    out = ''
    for p in ('P0', 'P1', 'P2', 'P3'):
        rows = ''
        for fid, pri, page, shots, issue, why, fix, where, cx in [x for x in F if x[1] == p]:
            im = ''.join(f'<a href="img/{s}"><img src="img/{s}" alt="" loading="lazy"></a>' for s in shots)
            rows += f'''<article class="f"><div class="h"><b>{fid}</b><span>{e(page)}</span><i>{where} · fix: {cx}</i></div>
<div class="b"><div><p><b>Issue.</b> {e(issue)}</p><p><b>Why it matters.</b> {e(why)}</p><p class="fix"><b>Fix.</b> {e(fix)}</p></div><div class="shots">{im}</div></div></article>'''
        out += f'<h2 id="{p}">{p} · {pr[p]} ({sum(1 for x in F if x[1] == p)})</h2>{rows}'
    sc = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in SCORES)
    plan = ''.join(f'<li><b>{x[0]}</b> {e(x[2])}: {e(x[6])}</li>' for x in F)
    page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>KAI site audit</title><style>
*{{box-sizing:border-box}}body{{margin:0;font:16px/1.6 system-ui,-apple-system,"Segoe UI",sans-serif;color:#1c1c1c;background:#f6f4f1}}
.w{{width:min(1100px,100% - 32px);margin:auto}}h1{{font:400 36px/1.2 Georgia,serif;margin:48px 0 8px}}h2{{font:400 26px Georgia,serif;margin:48px 0 14px;padding-top:18px;border-top:1px solid #d8d2c8}}
.f{{background:#fff;border:1px solid #e3ded6;margin:0 0 14px}}.h{{display:flex;flex-wrap:wrap;gap:6px 16px;padding:12px 16px;background:#f1ede7;align-items:baseline}}.h i{{margin-inline-start:auto;color:#777;font-style:normal;font-size:14px}}
.b{{display:grid;grid-template-columns:1fr 300px;gap:18px;padding:14px 16px}}.b p{{margin:0 0 8px}}.fix{{background:#eef3f2;padding:8px 10px}}
.shots img{{width:100%;border:1px solid #ddd;margin-bottom:6px}}table{{width:100%;border-collapse:collapse;background:#fff;font-size:14px}}td,th{{border-bottom:1px solid #e6e1da;padding:8px;text-align:center}}td:first-child,th:first-child{{text-align:left}}
.note{{color:#555}}ol li{{margin-bottom:6px}}@media(max-width:760px){{.b{{grid-template-columns:1fr}}table{{font-size:12px}}}}
</style></head><body><div class="w">
<h1>KAI website: professional audit</h1>
<p class="note">Audit of the copied site (identical in design to kaiwedd.com), before any fixes. Nothing on the site was changed. {len(F)} findings: {sum(1 for x in F if x[1]=="P0")} P0, {sum(1 for x in F if x[1]=="P1")} P1, {sum(1 for x in F if x[1]=="P2")} P2, {sum(1 for x in F if x[1]=="P3")} P3.</p>
<h2>How it was checked</h2><ul class="note">
<li>30 public pages (homepage, gallery, Cyprus, Greece, 12 hotel pages, 14 albums), each in its desktop and phone version. Four couple-specific pages were left out on purpose (see P0-1).</li>
<li>Real browser (Claude's built-in browser) at 1440px and 375px with the real fonts and images: header geometry, gallery captions, screenshots.</li>
<li>Automated Chrome run on all pages: sideways scrolling at 320, 375, 390, 430, 768, 1024, 1280, 1440, 1920px; text sizes; touch-target sizes; headings; alt text; console errors (none found); and WCAG 2.2 AA checks with axe-core.</li>
<li>Google PageSpeed Insights (Lighthouse 13.6) on three pages, and Google's real-user data (Chrome UX Report) for the live kaiwedd.com.</li>
<li>Not measured: INP from real users for the copy (it has no visitors yet; lab blocking time is 0 ms), Safari and Firefox (only Chromium was tested), full keyboard walk-through, and PageSpeed for the remaining pages (Google's daily limit was reached).</li></ul>
<h2>Measurements</h2><table><tr><th>Page</th><th>Performance</th><th>Accessibility</th><th>Best practices</th><th>FCP</th><th>LCP</th><th>TBT</th><th>CLS</th><th>Total size</th></tr>{sc}</table>
<p class="note">SEO scored 66 only because the copy is deliberately hidden from Google until launch. Live kaiwedd.com, real Chrome users, last 28 days (phone): Core Web Vitals <b>failed</b>; LCP 3.0 s, CLS 0, FCP 2.4 s, TTFB 0.8 s, INP not available.</p>
<p class="note">Compared with the 15 leading sites reviewed earlier, the gap is not taste but finish: they use 1–2 font families, one call to action, captions with a contrast layer or under the photo, and consistent spacing. The issues below are the specific places where KAI falls short of that.</p>
{out}
<h2>Fix plan, in order (for approval)</h2><ol class="note">{plan}</ol>
</div></body></html>'''
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, 'w', encoding='utf-8').write(page)
    print('ok', len(page))


build()

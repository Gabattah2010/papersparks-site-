import json, sys, html, os
DOMAIN = os.environ.get("SITE_DOMAIN","").rstrip("/")   # e.g. https://papersparksstudio.com ; blank until chosen
STORE="https://payhip.com/papersparksstudio"
P=[
 dict(slug="mothers-day-brunch-printables",k="mothersday",name="Mother's Day Brunch Printable Set: Banner, Table, Games & Coupons",short="Banner, place cards, bingo, coupons for Mom and love notes",price="6.99",url="https://payhip.com/b/tSujs",pages=20,
  desc="A soft floral Mother's Day kit in one printable PDF: Happy Mother's Day banner flags, welcome sign, table number tents 1-6, 20 fold-over place cards, brunch menu cards, 8 different bingo cards, a word scramble with answer key, Coupons for Mom and Why I Love You Mom cards, thank-you tags and a planning checklist.",
  inside=["Happy Mother's Day banner flags","Welcome sign","Table number tents 1 to 6","20 fold-over place cards","Brunch menu cards","8 different bingo cards","Word scramble with host answer key","Coupons for Mom cards","Why I Love You, Mom cards","Thank-you favor tags","Planning checklist and how-to page"],
  good="Mother's Day brunches and dinners, church and community events, and gifts from kids to moms, grandmas and aunts.",
  note="Names and notes are written by hand. The pages are not editable on a computer."),
 dict(slug="graduation-party-printables",k="graduation",name="Graduation Party Printable Set: Banner, Table, Games & Advice Cards",short="Banner, place cards, table tents, bingo and advice cards",price="6.99",url="https://payhip.com/b/EADfl",pages=20,
  desc="A navy and gold graduation party kit in one printable PDF: Congrats Grad banner flags, welcome sign, table number tents 1-6, 20 fold-over place cards, party menu cards, 8 different bingo cards, a word scramble with answer key, Wishes for the Graduate and Advice for the Graduate cards, thank-you tags and a planning checklist.",
  inside=["Congrats Grad banner flags","Welcome sign","Table number tents 1 to 6","20 fold-over place cards","Party menu cards","8 different bingo cards","Word scramble with host answer key","Wishes for the Graduate cards","Advice for the Graduate cards","Thank-you favor tags","Planning checklist and how-to page"],
  good="High school and college graduation parties, open houses, family dinners and kindergarten or preschool celebrations.",
  note="Names and wishes are written by hand. The pages are not editable on a computer."),
 dict(slug="valentines-day-party-class-cards-printables",k="valentines",name="Valentine's Day Party Printable Set: 24 Class Valentines, Banner & Games",short="24 class valentines, banner, place cards, bingo and love notes",price="6.99",url="https://payhip.com/b/AVcEo",pages=23,
  desc="A sweet Valentine's Day kit in one printable PDF: 24 fill-in valentine cards, Be My Valentine banner flags, welcome sign, table number tents 1-6, 20 fold-over place cards, menu cards, 8 different bingo cards, a word scramble with answer key, Love Note and Reasons I Love You cards, thank-you tags and a planning checklist.",
  inside=["24 fill-in valentine cards (8 messages)","Be My Valentine banner flags","Welcome sign","Table number tents 1 to 6","20 fold-over place cards","Menu cards","8 different bingo cards","Word scramble with host answer key","Love Note cards","Reasons I Love You cards","Thank-you favor tags","Planning checklist and how-to page"],
  good="Class valentine exchanges, Galentine's and Valentine's parties, family dinners and kids' activities. Pinks, reds and peach.",
  note="Names and notes are written by hand. The pages are not editable on a computer."),
 dict(slug="birthday-party-banner-table-games-printables",k="birthday",name="Birthday Party Printable Set: Banner, Table & Games",short="Banner, place cards, table tents, bingo and wish cards",price="6.99",url="https://payhip.com/b/3sbLx",pages=20,
  desc="A bright birthday party kit in one printable PDF: Happy Birthday banner flags, welcome sign, table number tents 1-6, 20 fold-over place cards, party menu cards, 8 different bingo cards, a word scramble with answer key, Birthday Wish and Favorite Memory cards, thank-you favor tags and a planning checklist.",
  inside=["Happy Birthday banner flags","Welcome sign","Table number tents 1 to 6","20 fold-over place cards","Party menu cards","8 different bingo cards","Word scramble with host answer key","Birthday Wish cards","Favorite Memory cards","Thank-you favor tags","Planning checklist and how-to page"],
  good="Kids parties, milestone birthdays, family dinners and surprise parties. Bright teal, coral, lavender and yellow.",
  note="Names and wishes are written by hand. The pages are not editable on a computer."),
 dict(slug="baby-shower-table-games-printables",k="baby",name="Baby Shower Table & Games Printable Set",short="Place cards, table tents, bingo, word scramble and wish cards",price="5.99",url="https://payhip.com/b/kFPUi",pages=17,
  desc="Everything for a sweet baby shower in one printable PDF: welcome sign, table number tents 1-6, 20 fold-over place cards, shower menu cards, 8 different bingo cards, a baby word scramble with answer key, Wishes for Baby and Advice for Mom and Dad cards, thank-you favor tags and a planning checklist.",
  inside=["Welcome sign","Table number tents 1 to 6","20 fold-over place cards","Shower menu cards","8 different bingo cards","Baby word scramble with host answer key","Wishes for Baby cards","Advice for Mom and Dad cards","Thank-you favor tags","Planning checklist and how-to page"],
  good="Baby showers, sip and sees, gender reveals and welcome-home parties. Soft gender neutral colors.",
  note="Names and wishes are written by hand. The pages are not editable on a computer."),
 dict(slug="easter-spring-table-printables",k="easter",name="Easter & Spring Table Printables",short="Place cards, table tents, menus and an egg hunt kit",price="5.99",url="https://payhip.com/b/oTkLB",pages=13,
  desc="Make an Easter brunch or spring party table look special: Happy Easter welcome sign, table number tents 1-6, 20 fold-over place cards, Easter menu cards, 8 egg hunt clue cards, a Golden Egg sign, thank-you favor tags and a brunch checklist.",
  inside=["Happy Easter welcome sign","Table number tents 1 to 6","20 fold-over place cards","Easter menu cards","8 egg hunt clue cards","Golden Egg sign","Thank-you favor tags","Brunch and party checklist","How-to page"],
  good="Easter dinners, brunches, church and family gatherings, and spring parties. Soft pastel eggs and flowers.",
  note="Names and menus are written by hand. The pages are not editable on a computer."),
 dict(slug="party-dinner-table-printables",k="party",name="Party & Dinner Table Printables",short="Table numbers, place cards, menus, welcome sign and more",price="5.99",url="https://payhip.com/b/rQJfX",pages=14,
  desc="Everything you need to set a nicely finished party or dinner table: welcome sign, table numbers 1-12, 20 fold-over place cards, menu cards, reserved signs, thank-you favor tags, a seating chart and a party planning checklist.",
  inside=["Welcome sign","Table numbers 1 to 12","20 fold-over place cards","Menu cards","Reserved signs","Thank-you favor tags","Seating chart for up to 12 tables","Party planning checklist","How-to page"],
  good="Birthdays, showers, holiday dinners, family gatherings, church and community events. The navy and gold design works for any occasion.",
  note="Names and menus are written by hand. The pages are not editable on a computer."),
 dict(slug="wildlife-explorer-activity-pack",k="animal",name="Wildlife Explorer Activity Pack",short="28 pages of animal puzzles for ages 5-10",price="4.99",url="https://payhip.com/b/nzGAy",pages=28,
  desc="Join Pip on an animal adventure: five animal word searches, four mazes, true-or-false animal facts, animal math, draw-the-other-half, pattern puzzles, a design-an-animal page, a scavenger hunt, a kindness challenge, a journal page and a certificate. Answer pages are included.",
  inside=["5 animal word searches","4 mazes with solutions","True or false animal facts","Animal math","Draw the other half","Pattern puzzles","Design an animal","Scavenger hunt","Certificate and answer keys"],
  good="School breaks, road trips, rainy days, classrooms and homeschool. Screen-free fun for ages 5 to 10.",
  note="Some mazes may be tricky for the youngest children. A grown-up helper is welcome."),
 dict(slug="kindness-challenge-printable-pack",k="kindness",name="30-Day Kindness Challenge Pack",short="Calendar, bingo and kindness jar cards for kids",price="3.99",url="https://payhip.com/b/ElaVt",pages=13,
  desc="A 30-day kindness challenge for kids and families: a calendar, 30 kindness ideas, kindness jar cards, bingo, a gratitude page, thank-you cards, conversation starters, a reflection page and a certificate.",
  inside=["30-day kindness calendar","30 kindness ideas","Kindness jar cards","Kindness bingo","Gratitude page","Thank-you cards","Conversation starters","Reflection page","Kindness Champion certificate"],
  good="Home, Sunday school, homeschool groups and classrooms. For ages 5 to 10 and their families.",
  note="Kindness ideas are general. Choose the ones that fit your family."),
 dict(slug="irregular-income-budget-planner",k="budget",name="Irregular Income Budget Planner",short="11 pages for pay that changes month to month",price="6.99",url="https://payhip.com/b/xNEaR",pages=11,
  desc="A planner for freelancers, tipped, commission and seasonal workers: plan your essentials around your lowest normal month, track every payment, decide what to do with a bigger-than-usual month, and keep a bills calendar.",
  inside=["Baseline budget","Income tracker","Windfall plan","Monthly bills calendar","Bills and subscriptions list","Savings goals","Slow-month plan","Monthly review","Weekly money check-in"],
  good="Anyone whose pay is not the same every month.",
  note="This is an organizing tool. It is not financial, tax or legal advice."),
]
NAV='<a href="/">Home</a><a href="/shop.html">Shop</a><a href="/free.html">Free sample</a><a href="/faq.html">How it works</a><a href="/about.html">About</a>'
CSS="""
:root{--navy:#1f2d4f;--gold:#c9a24b;--cream:#fbf6ea;--ink:#2b2b2b;--muted:#5f6670}
*{box-sizing:border-box}body{margin:0;color:var(--ink);background:#fff;font:17px/1.65 system-ui,-apple-system,Segoe UI,sans-serif}
a{color:var(--navy)}img{max-width:100%;height:auto}
header.top{background:var(--navy);color:#fff}header.top .in{max-width:1080px;margin:0 auto;padding:14px 20px;display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:space-between}
.brand{font-weight:800;font-size:1.15rem;color:#fff;text-decoration:none;letter-spacing:.3px}.brand span{color:var(--gold)}
nav a{color:#fff;text-decoration:none;margin-left:18px;font-size:.95rem}nav a:hover{color:var(--gold)}
.bar{height:4px;background:var(--gold)}
main{max-width:1080px;margin:0 auto;padding:28px 20px 50px}
.hero{background:var(--cream);border-radius:16px;padding:40px 28px;text-align:center;margin-bottom:34px}
.hero h1{font-size:2.3rem;line-height:1.15;color:var(--navy);margin:0 0 12px}.hero p{max-width:640px;margin:0 auto 20px;color:var(--muted)}
.btn{display:inline-block;background:var(--navy);color:#fff;text-decoration:none;padding:12px 22px;border-radius:10px;font-weight:700;border:2px solid var(--navy)}
.btn.gold{background:var(--gold);border-color:var(--gold);color:#1f2d4f}.btn.line{background:#fff;color:var(--navy)}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:22px}
.card{border:1px solid #e8e0cc;border-radius:14px;padding:16px;background:#fff;display:flex;flex-direction:column}
.card h3{margin:.7em 0 .2em;color:var(--navy);font-size:1.1rem}.card p{margin:.2em 0;font-size:.95rem;color:var(--muted)}
.price{font-weight:800;color:var(--navy);font-size:1.25rem;margin:.5em 0}.card .btn{margin-top:auto;text-align:center}
h2{color:var(--navy)}.cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:26px;align-items:start}
ul.tick{padding-left:0;list-style:none}ul.tick li{padding-left:26px;position:relative;margin:.35em 0}ul.tick li:before{content:"\\2713";position:absolute;left:0;color:var(--gold);font-weight:800}
.steps{counter-reset:s;padding:0;list-style:none}.steps li{counter-increment:s;margin:14px 0;padding-left:46px;position:relative}.steps li:before{content:counter(s);position:absolute;left:0;top:0;width:32px;height:32px;border-radius:50%;background:var(--navy);color:#fff;display:flex;align-items:center;justify-content:center;font-weight:800}
.note{font-size:.9rem;color:var(--muted)}.pill{display:inline-block;background:var(--cream);border:1px solid #e8e0cc;border-radius:999px;padding:3px 12px;font-size:.85rem;margin:2px}
footer{background:var(--cream);border-top:4px solid var(--gold)}footer .in{max-width:1080px;margin:0 auto;padding:26px 20px;font-size:.92rem;color:var(--muted)}footer a{margin-right:14px}
details{border:1px solid #e8e0cc;border-radius:10px;padding:12px 16px;margin:10px 0;background:#fff}summary{cursor:pointer;font-weight:700;color:var(--navy)}
"""
def page(path,title,desc,body,ld=None,og_img=None):
    canon=f'<link rel="canonical" href="{DOMAIN}{path}">' if DOMAIN else ""
    og=f'<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:type" content="website">'+(f'<meta property="og:image" content="{DOMAIN}{og_img}">' if DOMAIN and og_img else "")
    ldj=f'<script type="application/ld+json">{json.dumps(ld)}</script>' if ld else ""
    h=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}">{canon}<meta name="robots" content="index,follow,max-image-preview:large">{og}{ldj}<style>{CSS}</style></head><body>
<header class="top"><div class="in"><a class="brand" href="/">PAPER SPARKS <span>STUDIO GA</span></a><nav>{NAV}</nav></div></header><div class="bar"></div>
<main>{body}</main>
<footer><div class="in"><p><strong>Paper Sparks Studio GA</strong> · Georgia, USA</p><p><a href="/faq.html">How it works</a><a href="/policies.html">Policies</a><a href="/about.html">About</a><a href="{STORE}">Payhip shop</a></p></div></footer></body></html>'''
    full=os.path.join(*path.strip("/").split("/")) if path.strip("/") else ""
    if path.endswith("/"): out=os.path.join(full,"index.html")
    else: out=full
    os.makedirs(os.path.dirname(out) or ".",exist_ok=True); open(out,"w").write(h)
def card(p): return f'<article class="card"><a href="/products/{p["slug"]}.html"><img src="/assets/{p["k"]}.jpg" alt="{html.escape(p["name"])} cover" width="350" height="450" loading="lazy"></a><h3>{html.escape(p["name"])}</h3><p>{html.escape(p["short"])}</p><div class="price">${p["price"]}</div><a class="btn" href="/products/{p["slug"]}.html">See details</a></article>'
# home
orgld={"@context":"https://schema.org","@type":"Organization","name":"Paper Sparks Studio GA","url":DOMAIN or STORE,"sameAs":[STORE]}
page("/","Paper Sparks Studio GA | Printable Party Sets, Kids Activity Packs and Planners","Instant-download printable PDFs: party and dinner table sets, kids activity packs, a kindness challenge and a budget planner. Print at home.",
f'''<section class="hero"><h1>Printables for every table, party and busy week</h1><p>Instant PDF downloads you print at home. Party and dinner table sets, kids' activity packs, a kindness challenge and a budget planner.</p><a class="btn gold" href="/shop.html">Browse the shop</a> <a class="btn line" href="/free.html">Get a free sample</a></section>
<h2>Our printables</h2><div class="grid">{"".join(card(p) for p in P)}</div>
<section class="cols" style="margin-top:40px"><div><h2>How it works</h2><ol class="steps"><li>Choose a printable and check out securely on Payhip.</li><li>Download your PDF right away.</li><li>Print at home, cut, fold and fill in by hand.</li></ol></div><div><h2>Why people print them</h2><ul class="tick"><li>Party and dinner tables for any occasion</li><li>Screen-free activities for kids</li><li>Simple planners you can reuse</li><li>Print as many copies as you need for your own use</li></ul></div></section>''',orgld,"/assets/party.jpg")
# shop
page("/shop.html","Shop printable PDFs | Paper Sparks Studio GA","All printables: party and dinner table set, wildlife activity pack, kindness challenge and irregular income budget planner.",
f'<h1>Shop</h1><p>Instant downloads. Print at home.</p><div class="grid">{"".join(card(p) for p in P)}</div>')
# product pages
for p in P:
    ld={"@context":"https://schema.org","@type":"Product","name":p["name"].replace("&","and"),"description":p["desc"],"image":(DOMAIN+f'/assets/{p["k"]}.jpg') if DOMAIN else f'/assets/{p["k"]}.jpg',"brand":{"@type":"Brand","name":"Paper Sparks Studio GA"},"offers":{"@type":"Offer","price":p["price"],"priceCurrency":"USD","availability":"https://schema.org/InStock","url":p["url"]}}
    body=f'''<p><a href="/shop.html">&larr; Shop</a></p><div class="cols"><div><img src="/assets/{p["k"]}.jpg" alt="{html.escape(p["name"])} cover" width="350" height="450"><img src="/assets/{p["k"]}-preview.jpg" alt="Preview of pages inside {html.escape(p["name"])}" loading="lazy" style="margin-top:14px"></div>
<div><h1 style="color:var(--navy);margin-top:0">{html.escape(p["name"])}</h1><p><span class="pill">{p["pages"]} printable pages</span><span class="pill">US Letter PDF</span><span class="pill">Instant download</span></p><p>{html.escape(p["desc"])}</p><div class="price" style="font-size:1.7rem">${p["price"]}</div><p><a class="btn gold" href="{p["url"]}" rel="noopener">Buy now on Payhip</a></p><h2>What is inside</h2><ul class="tick">{"".join(f"<li>{html.escape(i)}</li>" for i in p["inside"])}</ul><h2>Good for</h2><p>{html.escape(p["good"])}</p></div></div>'''
    page(f'/products/{p["slug"]}.html',f'{p["name"]} (Printable PDF) | Paper Sparks Studio GA',p["desc"][:155],body,ld,f'/assets/{p["k"]}.jpg')
# free
page("/free.html","Free printable sample | Paper Sparks Studio GA","Download a free 5-page sample: place cards, a welcome sign, a maze, kindness bingo and a weekly money check-in.",
'''<h1>Free printable sample</h1><p>Try before you buy. This free PDF has five pages from our sets: fold-over place cards, a welcome sign, an animal maze, kindness bingo and a weekly money check-in.</p><p><a class="btn gold" href="/free/paper-sparks-free-sample.pdf" download>Download the free sample (PDF)</a></p>''')
# faq
page("/faq.html","How it works and FAQ | Paper Sparks Studio GA","How to buy, download and print our PDF printables, and answers to common questions.",
'''<h1>How it works</h1><ol class="steps"><li>Pick a printable in the shop and click Buy now. You check out securely on Payhip.</li><li>After payment you get your download link right away.</li><li>Print on US Letter paper at 100% (not "fit to page"). Card stock works best for cards and signs.</li><li>Cut, fold and write in your names by hand.</li></ol>
<h2>FAQ</h2>
<details><summary>Is anything shipped to me?</summary><p>No. These are digital downloads. You print them yourself.</p></details>
<details><summary>Can I edit the text on a computer?</summary><p>No. The pages are print-and-write PDFs. You fill them in by hand with a pen or marker.</p></details>
<details><summary>What paper size do I need?</summary><p>US Letter, 8.5 x 11 inches.</p></details>
<details><summary>Can I print more than one copy?</summary><p>Yes, as many as you need for your own use. Please do not resell or redistribute the files.</p></details>
<details><summary>I cannot open or download my file.</summary><p>Use the download link Payhip gives you after checkout, or contact us through the Payhip shop and we will help.</p></details>
<details><summary>Do the colors look the same when printed?</summary><p>Printers and screens differ a little, so colors can vary.</p></details>
<details><summary>Is the budget planner financial advice?</summary><p>No. It is an organizing tool only. For taxes or financial decisions, ask a qualified professional.</p></details>''')
# about
page("/about.html","About Paper Sparks Studio GA","Paper Sparks Studio GA is a small Georgia shop making printable PDFs for parties, kids and everyday planning.",
'''<h1>About Paper Sparks Studio GA</h1><p>We are a small Georgia shop making printable PDFs for parties, kids and everyday planning. We add new sets all the time, including seasonal and baby shower printables.</p><p>Every set is designed to be easy to print at home and easy to use. Tell us what you would like to see next through the <a href="https://payhip.com/papersparksstudio">Payhip shop</a>.</p>''')
# policies
page("/policies.html","Policies | Paper Sparks Studio GA","Digital download, license and refund information for Paper Sparks Studio GA.",
'''<h1>Policies</h1><h2>Digital downloads</h2><p>All products are instant digital downloads. Nothing is shipped.</p><h2>License</h2><p>Personal use only. You may print as many copies as you need for your own home, party, classroom or family. Please do not resell, share or redistribute the files.</p><h2>Refunds</h2><p>Because these are digital files, refunds are handled case by case. If there is a problem with your file, contact us through the <a href="https://payhip.com/papersparksstudio">Payhip shop</a> and we will make it right.</p><h2>Payments</h2><p>Payments and downloads are processed by Payhip. We do not see or store your card details.</p>''')
open("robots.txt","w").write("User-agent: *\nAllow: /\n"+(f"Sitemap: {DOMAIN}/sitemap.xml\n" if DOMAIN else ""))
urls=["/","/shop.html","/free.html","/faq.html","/about.html","/policies.html"]+[f"/products/{p['slug']}.html" for p in P]
open("sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{DOMAIN}{u}</loc></url>\n" for u in urls)+"</urlset>\n")
if DOMAIN: open("CNAME","w").write(DOMAIN.replace("https://","").replace("http://","")+"\n")
print("built",len(urls),"pages")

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
NAV='<a href="/">Home</a><a href="/shop.html">Shop</a><a href="/ideas.html">Ideas</a><a href="/free.html">Free sample</a><a href="/tools/">Free tools</a><a href="/faq.html">How it works</a><a href="/about.html">About</a>'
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
# guides appended to build_site.py at build time
GUIDES=[
dict(slug="baby-shower-games-you-can-print",title="Baby Shower Games You Can Print at Home",prod="baby-shower-table-games-printables",
 desc="Easy baby shower games to print at home: bingo, word scramble, wish cards and advice cards, with tips for running each one.",
 body="""<p>Baby shower games work best when they are short, easy to explain and do not embarrass anyone. These four are simple to print and run, and guests of any age can join in.</p>
<h2>1. Baby shower bingo</h2><p>Give each guest a bingo card filled with baby items. As the mom-to-be opens gifts, guests mark what they see. The first person with five in a row calls out bingo. Use different cards for each guest so there is not a tie every time.</p>
<h2>2. Baby word scramble</h2><p>Print one sheet per guest and set a timer for three to five minutes. Words like diaper, rattle, blanket and lullaby are familiar enough that most people can solve them. Keep an answer key for the host.</p>
<h2>3. Wishes for baby</h2><p>Each guest writes a short wish or hope for the baby on a card. Collect them in a box. Parents often keep these long after the shower is over.</p>
<h2>4. Advice for mom and dad</h2><p>Guests write one tip, serious or funny. Read a few aloud and give the rest to the parents. It works as a game and as a keepsake.</p>
<h2>Tips for a smooth shower</h2><ul><li>Print games on regular paper and cards on card stock.</li><li>Put pens on every table so guests can start as soon as they sit down.</li><li>Keep prizes small. A candle, a snack or a small plant is plenty.</li><li>Plan about 20 to 30 minutes of games so the party does not drag.</li></ul>"""),
dict(slug="easter-egg-hunt-clue-ideas",title="Easter Egg Hunt Clue Ideas for Kids",prod="easter-spring-table-printables",
 desc="Simple Easter egg hunt clue ideas for kids, with tips for hiding eggs indoors or outdoors and a golden egg finale.",
 body="""<p>A clue-based egg hunt turns a quick scramble into a small adventure. You need numbered clue cards, a few hiding spots and some plastic eggs.</p>
<h2>How a clue hunt works</h2><p>Number the clue cards from one to eight. Hide clue one where kids will start. Each clue points to the next hiding place, and each place holds an egg and the next clue. The last clue leads to the golden egg and a prize.</p>
<h2>Clue ideas for young kids</h2><ul><li>"I keep your food cold. Look inside me." (refrigerator)</li><li>"You sit on me when you eat. Look underneath." (kitchen chair)</li><li>"I have a pillow and a blanket. Check under me." (bed)</li><li>"Water comes out of me when you wash your hands." (sink)</li></ul>
<h2>Outdoor ideas</h2><ul><li>"Swing high and look low." (swing set)</li><li>"I have a lid and you take me to the curb." (trash can, if safe)</li><li>"Flowers grow in me." (flower pot)</li></ul>
<h2>Tips</h2><ul><li>For kids who cannot read yet, draw a small picture next to each clue.</li><li>Use one egg color per child if you have several kids, so everyone finds the same number.</li><li>Keep track of how many eggs you hid so none are left behind.</li><li>Make the golden egg prize something small the kids will like.</li></ul>"""),
dict(slug="class-valentines-ideas",title="Class Valentine Ideas Kids Can Fill In Themselves",prod="valentines-day-party-class-cards-printables",
 desc="Easy class valentine ideas: fill-in cards, kind messages and small extras that kids can help make.",
 body="""<p>Class valentine exchanges are easier when kids help. Printed cards with a short message give them something to fill in themselves, and take much less time than making cards from scratch.</p>
<h2>Plan the numbers first</h2><p>Count the students in the class, then add a few extra for the teacher and for mistakes. Most classes have between 20 and 30 kids.</p>
<h2>Let kids do the writing</h2><p>Each card has a To and From line. Younger kids can practice writing their own name, and older kids can write a short personal note on the back.</p>
<h2>Kind message ideas</h2><ul><li>You are sweet!</li><li>You are a great friend</li><li>Hugs and kisses</li><li>Be mine!</li><li>You rock!</li></ul>
<h2>Small extras to attach</h2><ul><li>A pencil or a small sticker sheet</li><li>A piece of wrapped candy (check the school's food rules first)</li><li>A bookmark the child colors</li></ul>
<h2>Check the rules</h2><p>Many schools limit candy or require that gifts are the same for every student. Ask the teacher before you buy supplies.</p>"""),
dict(slug="how-to-set-a-party-table",title="How to Set a Party Table with Place Cards and Table Numbers",prod="party-dinner-table-printables",
 desc="A simple guide to setting a party table: table numbers, place cards, menus and a welcome sign, with tips for cutting and folding.",
 body="""<p>A few printed details make a table look planned. Table numbers, place cards and a short menu are easy to print at home and take about an hour to cut and fold.</p>
<h2>What you need</h2><ul><li>Card stock for place cards and table numbers</li><li>Scissors or a paper trimmer</li><li>A pen or marker for names</li><li>A bone folder or the back of a spoon for crisp folds</li></ul>
<h2>Step by step</h2><ol><li>Print the pages at 100 percent on US Letter paper, not "fit to page".</li><li>Cut along the light dotted lines.</li><li>Fold the place cards on the middle line and press the crease.</li><li>Write each guest's name by hand.</li><li>Set one card at each seat, and stand the table number in the middle of each table.</li></ol>
<h2>Where things go</h2><p>Put the welcome sign at the door or on the food table. Place the menu card near the head of the table. A reserved sign marks seats for family or the host.</p>
<h2>Tips</h2><ul><li>Cut a few extra place cards in case of last-minute guests.</li><li>Write names in pencil first if your handwriting needs practice.</li><li>Do all the cutting the night before so the day goes smoothly.</li></ul>"""),
dict(slug="birthday-party-banner-and-games",title="Birthday Party Banner and Games You Can Print",prod="birthday-party-banner-table-games-printables",
 desc="How to make a printable birthday banner and run simple party games like bingo and word scramble.",
 body="""<p>A banner is the quickest way to make a room look like a party. You can print the letters at home, cut them out and hang them on ribbon in about 30 minutes.</p>
<h2>Making the banner</h2><ol><li>Print the flag pages on card stock.</li><li>Cut out each flag along the dotted lines.</li><li>Punch two holes at the top of each flag.</li><li>Thread the flags in order on ribbon or twine.</li></ol>
<p>Hang it where the cake will be, so it shows up in photos.</p>
<h2>Games that work for mixed ages</h2><ul><li><strong>Birthday bingo:</strong> guests mark items as they happen, such as singing or blowing out candles.</li><li><strong>Word scramble:</strong> a quick seat-based game while guests wait for food.</li><li><strong>Wish cards:</strong> each guest writes a birthday wish for the guest of honor.</li></ul>
<h2>Tips</h2><ul><li>Keep games under 20 minutes.</li><li>Have small prizes ready for winners.</li><li>Save the wish cards and give them to the birthday person after the party.</li></ul>"""),
dict(slug="mothers-day-brunch-ideas",title="Mother's Day Brunch Ideas for the Table",prod="mothers-day-brunch-printables",
 desc="Mother's Day brunch ideas: table setting, coupons for Mom, love notes and simple games for the family.",
 body="""<p>Mother's Day does not need to be fancy. A set table, a small menu and a few handwritten notes can make the morning feel special.</p>
<h2>Set the table the night before</h2><p>Put out place cards, a small vase of flowers and a menu card. It saves time in the morning and makes Mom feel looked after.</p>
<h2>Coupons for Mom</h2><p>Kids can fill in coupons such as "a hug on demand", "breakfast in bed" or "I will do the dishes". Mom can redeem them over the following weeks.</p>
<h2>Why I love you notes</h2><p>Ask each family member to write one reason they love Mom. Read them aloud at the table or leave them at her seat.</p>
<h2>Simple brunch menu</h2><ul><li>Pancakes or waffles with fruit</li><li>Egg dish or breakfast casserole</li><li>Muffins or pastries</li><li>Coffee, tea or juice</li></ul>
<h2>A short game</h2><p>Bingo or a word scramble keeps kids busy while the food finishes cooking.</p>"""),
dict(slug="graduation-party-ideas",title="Graduation Party Ideas: Table, Banner and Advice Cards",prod="graduation-party-printables",
 desc="Graduation party ideas: a Congrats Grad banner, table numbers, place cards and advice cards from guests.",
 body="""<p>A graduation party is mostly about celebrating the graduate, so keep the decorating simple and spend the energy on the people.</p>
<h2>Banner and welcome sign</h2><p>Hang a Congrats Grad banner behind the food table or at the entrance. Put a welcome sign with the graduate's name and class year by the door.</p>
<h2>Tables and seating</h2><p>If guests will sit at several tables, number them and add place cards. It helps family members who do not know each other sit together.</p>
<h2>Wishes and advice cards</h2><p>Leave a stack of cards and pens on each table. Guests write a wish or a tip for the next chapter. Collect them in a box for the graduate to read later.</p>
<h2>Easy games</h2><p>Bingo and a word scramble give guests something to do between eating and speeches.</p>
<h2>Timeline tips</h2><ul><li>Order food a week ahead.</li><li>Print and cut paper items two days before.</li><li>Set up the photo display the morning of the party.</li></ul>"""),
dict(slug="galentines-day-party-ideas",title="Galentine's Day Party Ideas You Can Plan in One Evening",prod="valentines-day-party-class-cards-printables",
 desc="Simple Galentine's Day party ideas: a decorated table, place cards, bingo and love notes for friends, with a short planning timeline.",
 body="""<p>Galentine's Day is a casual get-together for friends, usually held around February 13 or 14. You do not need a big budget. A nicely set table, a simple menu and one or two games are enough.</p>
<h2>Set a pretty table</h2><p>Hang a banner, put a welcome sign by the door and set a place card at each seat. Pink, red and peach paper looks cheerful even with plain plates.</p>
<h2>Keep the menu simple</h2><ul><li>A brunch dish or a one-pot dinner you can make ahead</li><li>A cheese or fruit board</li><li>Something sweet that friends can share</li><li>Coffee, tea or a sparkling drink, plus a non-alcohol option</li></ul>
<h2>Games that get everyone talking</h2><p>Bingo works well because guests can play while they chat. A word scramble gives people something to do while they wait for food. Give a small prize to the winner.</p>
<h2>Love notes for friends</h2><p>Hand each guest a few note cards and ask them to write something kind to another friend. Collect and hand them out at the end of the night. It is the part people tend to keep.</p>
<h2>A simple timeline</h2><ul><li>One week before: send invitations and decide the menu.</li><li>Two days before: print and cut the paper items.</li><li>The day before: shop and set the table.</li><li>The day of: cook, light a candle and enjoy your friends.</li></ul>"""),
dict(slug="valentines-day-party-games-for-kids",title="Valentine's Day Party Games for Kids You Can Print",prod="valentines-day-party-class-cards-printables",
 desc="Easy Valentine's Day party games for kids: bingo, word scramble and kindness notes, with tips for running them at home or in class.",
 body="""<p>Kids' Valentine's parties go best with short games and clear rules. These three need only paper, pens and a few small prizes.</p>
<h2>1. Valentine bingo</h2><p>Give each child a different bingo card. Call out words or hold up pictures, and children mark them. The first with five in a row says bingo. Using different cards stops everyone from winning at the same time.</p>
<h2>2. Valentine word scramble</h2><p>Print one sheet per child and set a timer for three to five minutes. Pair younger children with a helper. Keep the answer key handy so you can check the answers quickly.</p>
<h2>3. Love notes and kind words</h2><p>Each child fills in a short note for someone else, such as a classmate, a sibling or a grandparent. Talk about what makes a kind message before they start.</p>
<h2>Tips for a calm party</h2><ul><li>Run each game for 10 to 15 minutes at most.</li><li>Put pens or crayons on every table before the children sit down.</li><li>Give small prizes such as stickers or pencils, and make sure every child gets something.</li><li>Check allergy and candy rules before you plan snacks.</li></ul>"""),
dict(slug="classroom-valentines-party-checklist",title="Classroom Valentine's Party Checklist for Parents and Teachers",prod="valentines-day-party-class-cards-printables",
 desc="A practical checklist for a classroom Valentine's party: counting cards, school rules, games, snacks and cleanup.",
 body="""<p>A classroom party is easier when everything is planned ahead. Use this checklist and adjust it to your school's rules.</p>
<h2>Two weeks before</h2><ul><li>Ask the teacher for the class list, the date and the time slot.</li><li>Ask about school rules for food, candy and gifts.</li><li>Ask about allergies in the class.</li></ul>
<h2>One week before</h2><ul><li>Count the students and add a few extra cards and one for the teacher.</li><li>Print the cards and let children fill in the To and From lines at home.</li><li>Choose one or two games that fit in 20 minutes.</li></ul>
<h2>The day before</h2><ul><li>Pack cards, pens, small prizes, napkins and a trash bag.</li><li>Print and cut any table signs or place cards.</li><li>Confirm with the teacher what time you can arrive.</li></ul>
<h2>The day of</h2><ul><li>Set out cards so each child can deliver their own.</li><li>Run the games with clear, short instructions.</li><li>Have every child take home something small.</li><li>Clear the tables before you leave.</li></ul>
<h2>Keep it fair</h2><p>Make sure every child receives a card from every classmate who wants to take part, and check with the teacher if any child might feel left out.</p>"""),
dict(slug="30-day-kindness-challenge-ideas-for-kids",title="30-Day Kindness Challenge Ideas for Kids and Families",prod="kindness-challenge-printable-pack",
 desc="A list of simple kindness challenge ideas for kids and families, plus tips for keeping a 30-day challenge going.",
 body="""<p>A kindness challenge gives children one small thing to do each day, such as saying something nice or helping at home. The habit matters more than any one act, so keep each idea small and doable.</p>
<h2>Ideas to start with</h2><ul><li>Say thank you to a person who helps you.</li><li>Draw a picture for a neighbor.</li><li>Hold the door for someone.</li><li>Ask someone who is alone to play.</li><li>Help set or clear the table without being asked.</li><li>Write a thank-you note to a teacher.</li><li>Share a toy or a snack.</li><li>Give three compliments today.</li><li>Clean up something you did not make.</li><li>Call or write to a grandparent.</li></ul>
<h2>Keeping it going</h2><ul><li>Pick a set time, such as dinner, to talk about what each person did.</li><li>Use a calendar and tick off each day so children see their progress.</li><li>Skip a day without guilt and pick up the next one.</li></ul>
<h2>A kindness jar</h2><p>Write each idea on a slip and put them in a jar. Each day, a child draws one. It adds a little surprise and removes the need to decide.</p>
<h2>Talk about it</h2><p>After each act, ask how it felt and how the other person might have felt. These short chats are where the lesson sticks.</p>"""),
dict(slug="how-to-budget-with-irregular-income",title="How to Budget When Your Income Changes Every Month",prod="irregular-income-budget-planner",
 desc="General tips for budgeting with irregular income: plan around your lowest normal month, track payments and decide what to do with a good month.",
 body="""<p>If your pay changes from month to month, a regular budget can feel useless. These general ideas can help you organize things. This is not financial, tax or legal advice, so ask a qualified professional about your own situation.</p>
<h2>Start with your lowest normal month</h2><p>Look back at the last several months and find a low month that is normal, not a one-off disaster. Plan your essentials, such as housing, food, transport and minimum payments, around that amount.</p>
<h2>List your bills by date</h2><p>Write down every bill and its due date on one calendar. Irregular income is easier to manage when you can see exactly what is due and when.</p>
<h2>Track every payment</h2><p>Write down each payment as it arrives, with the date, the source and the amount. After a few months you can see patterns, such as a slow season or a busy one.</p>
<h2>Decide in advance what a bigger month means</h2><p>Before a good month arrives, decide what you would do with the extra. For example, cover upcoming bills first, set some aside for savings, then keep a small amount for yourself.</p>
<h2>Have a slow-month plan</h2><p>Write down what you would cut or delay if income drops, and who you would contact if a bill is at risk. Having the plan on paper makes a hard month less stressful.</p>
<h2>Review once a month</h2><p>Spend 20 minutes comparing what you planned to what happened. Adjust your baseline if your normal has changed.</p>"""),
dict(slug="valentines-day-dinner-at-home-table-ideas",title="Valentine's Day Dinner at Home: Table Setting Ideas",prod="valentines-day-party-class-cards-printables",
 desc="Table setting ideas for a Valentine's Day dinner at home with family: place cards, menus and love notes.",
 body="""<p>A Valentine's dinner at home can feel special without a reservation. A few printed details and a simple meal are enough to make the evening feel planned.</p>
<h2>Start with the table</h2><p>Use a plain tablecloth and add a few candles or a small vase. Place cards and a short menu card show that you took time to set the table.</p>
<h2>Plan a short menu</h2><ul><li>A starter that can be made ahead, such as soup or a salad</li><li>One main dish you already know how to cook</li><li>A dessert that is easy to serve</li></ul>
<h2>Love notes at each plate</h2><p>Put a short note at each place. Family members can write one thing they appreciate about the person who will sit there. Read them aloud or let each person open theirs after the meal.</p>
<h2>Include the kids</h2><p>Children can fill in their own cards, help fold the place cards and choose the music. A short game of bingo after dinner keeps the evening fun.</p>
<h2>Keep it relaxed</h2><p>Set the table early, cook what you are comfortable with and aim to enjoy the time together, not to make everything perfect.</p>"""),
dict(slug="valentines-day-bingo-how-to-play",title="How to Play Valentine's Day Bingo With Kids",prod="valentines-day-party-class-cards-printables",
 desc="How to run Valentine's Day bingo for a class or a family party: setup, rules, prizes and ways to keep every child included.",
 body="""<p>Bingo is an easy party game because everyone can play at the same time and almost nobody needs help. Here is how to run it for a group of kids.</p>
<h2>What you need</h2><ul><li>One different bingo card for each player</li><li>Markers such as candy hearts, paper scraps or crayons</li><li>A way to call items, such as slips of paper in a bowl</li></ul>
<h2>How to play</h2><ol><li>Give each child a card and some markers.</li><li>Pull one item at a time from the bowl and read it aloud.</li><li>Players mark the item if it is on their card.</li><li>The first player with a full row, column or diagonal says "Bingo!"</li><li>Check the card together, then clear the cards and play again.</li></ol>
<h2>Keep it fair and fun</h2><ul><li>Use different cards so several children do not win at once.</li><li>Play several short rounds so more children get a turn to win.</li><li>Give every child a small prize, not only the winners.</li><li>For younger kids, call the item and show a picture of it.</li></ul>
<h2>Ideas for prizes</h2><p>Stickers, pencils, a small treat or being the next caller all work well and cost very little.</p>"""),
dict(slug="how-to-plan-a-valentines-day-party-at-home",title="How to Plan a Valentine's Day Party at Home",prod="valentines-day-party-class-cards-printables",
 desc="A simple plan for a Valentine's Day party at home: timeline, decorations, games and activities for kids and families.",
 body="""<p>A Valentine's party at home does not need a big budget. A simple plan and a few printed pieces are enough for an afternoon people enjoy.</p>
<h2>Two weeks before</h2><p>Pick a date, decide who to invite and print what you need: banner, place cards, menu cards and games. Check how many guests are coming so you print enough cards.</p>
<h2>One week before</h2><p>Plan the food. Keep it simple, such as sandwiches, fruit and a dessert. Ask guests about allergies and plan around them.</p>
<h2>The day before</h2><p>Hang the banner, set up the tables and put a place card at each seat. Write out the menu and prepare bingo markers and pens.</p>
<h2>During the party</h2><ul><li>Greet guests and point them to the games table.</li><li>Run bingo or a word scramble while food is being served.</li><li>Hand out love notes and let guests write one for someone at the party.</li><li>Finish with a short activity, such as thank-you tags with a small treat.</li></ul>
<h2>Keep it relaxed</h2><p>A party works when guests feel welcome, not when everything is perfect. Plan the schedule, then enjoy it.</p>"""),
dict(slug="love-note-ideas-for-kids-to-write",title="Love Note Ideas Kids Can Write for Valentine's Day",prod="valentines-day-party-class-cards-printables",
 desc="Simple love note ideas and sentence starters that help kids write kind Valentine's Day messages for family and friends.",
 body="""<p>Writing a kind note teaches children to notice what they appreciate in other people. Many kids need a starter sentence to get going, so here are some.</p>
<h2>Sentence starters</h2><ul><li>"I like it when you..."</li><li>"You make me smile when..."</li><li>"One thing I am thankful for about you is..."</li><li>"You are good at..."</li><li>"My favorite time with you is..."</li></ul>
<h2>Notes for family</h2><p>Children can thank a parent for a regular thing, such as making breakfast or reading a bedtime story. Small, specific details make the note feel real.</p>
<h2>Notes for friends and classmates</h2><p>Encourage notes that are kind and specific, such as "You are a great teammate" or "I like sitting with you at lunch." Remind children that every note should be something they would be happy to receive.</p>
<h2>Tips for younger children</h2><ul><li>Let them dictate the note while an adult writes it.</li><li>Offer two or three sentence starters and let them choose.</li><li>Let them decorate the card after writing.</li></ul>
<h2>A keepsake</h2><p>Many families keep these notes in a box. Years later they are a record of what mattered to each person.</p>"""),
]

byslug={p["slug"]:p for p in P}
for g_ in GUIDES:
    p=byslug[g_["prod"]]
    cta=f'<div class="cols" style="margin-top:30px;background:var(--cream);border-radius:14px;padding:20px"><div><img src="/assets/{p["k"]}.jpg" alt="{html.escape(p["name"])} cover" width="260" loading="lazy"></div><div><h2 style="margin-top:0">{html.escape(p["name"])}</h2><p>{html.escape(p["short"])}</p><p class="price">${p["price"]}</p><a class="btn gold" href="/products/{p["slug"]}.html">See details</a></div></div>'
    ld={"@context":"https://schema.org","@type":"Article","headline":g_["title"],"author":{"@type":"Organization","name":"Paper Sparks Studio GA"},"publisher":{"@type":"Organization","name":"Paper Sparks Studio GA"}}
    page(f'/ideas/{g_["slug"]}.html',g_["title"]+" | Paper Sparks Studio GA",g_["desc"],f'<p><a href="/ideas.html">&larr; All ideas</a></p><h1>{html.escape(g_["title"])}</h1>'+g_["body"]+cta,ld,f'/assets/{p["k"]}.jpg')
items="".join(f'<li style="margin:14px 0"><a href="/ideas/{g_["slug"]}.html"><strong>{html.escape(g_["title"])}</strong></a><br><span style="color:var(--muted)">{html.escape(g_["desc"])}</span></li>' for g_ in GUIDES)
page("/ideas.html","Party and Printable Ideas | Paper Sparks Studio GA","Simple party ideas and how-to guides for baby showers, Easter, Valentine's Day, birthdays, graduation and Mother's Day.",f'<h1>Party and printable ideas</h1><p>Short, practical guides for planning parties and printing at home.</p><ul style="list-style:none;padding:0">{items}</ul>')
# about
page("/about.html","About Paper Sparks Studio GA","Paper Sparks Studio GA is a small Georgia shop making printable PDFs for parties, kids and everyday planning.",
'''<h1>About Paper Sparks Studio GA</h1><p>We are a small Georgia shop making printable PDFs for parties, kids and everyday planning. We add new sets all the time, including seasonal and baby shower printables.</p><p>Every set is designed to be easy to print at home and easy to use. Tell us what you would like to see next through the <a href="https://payhip.com/papersparksstudio">Payhip shop</a>.</p>''')
# policies
page("/policies.html","Policies | Paper Sparks Studio GA","Digital download, license and refund information for Paper Sparks Studio GA.",
'''<h1>Policies</h1><h2>Digital downloads</h2><p>All products are instant digital downloads. Nothing is shipped.</p><h2>License</h2><p>Personal use only. You may print as many copies as you need for your own home, party, classroom or family. Please do not resell, share or redistribute the files.</p><h2>Refunds</h2><p>Because these are digital files, refunds are handled case by case. If there is a problem with your file, contact us through the <a href="https://payhip.com/papersparksstudio">Payhip shop</a> and we will make it right.</p><h2>Payments</h2><p>Payments and downloads are processed by Payhip. We do not see or store your card details.</p>''')
open("robots.txt","w").write("User-agent: *\nAllow: /\n"+(f"Sitemap: {DOMAIN}/sitemap.xml\n" if DOMAIN else ""))
urls=["/","/shop.html","/ideas.html","/free.html","/faq.html","/about.html","/policies.html","/tools/"]+[f"/tools/{t}.html" for t in ["bingo-card-maker","days-between-dates","tip-calculator","invoice-maker","markup-margin-calculator","reseller-profit-calculator"]]+[f"/ideas/{g_['slug']}.html" for g_ in GUIDES]+[f"/products/{p['slug']}.html" for p in P]
open("sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{DOMAIN}{u}</loc></url>\n" for u in urls)+"</urlset>\n")
if DOMAIN: open("CNAME","w").write(DOMAIN.replace("https://","").replace("http://","")+"\n")
print("built",len(urls),"pages")

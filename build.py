"""Build index.html, the Pass the License bridge page (Pinterest bio link).

HARD CONSTRAINT: every state card keeps id="<slug>" and its Life & Health
href exactly as before. 230 Pinterest pins link to these anchors.
Run: python3 build.py  (writes index.html next to this file)
"""
import os
import re

SITE = "https://passthelicense.com"

# Live bank counts (verified Dec 1, 2026). Update here only.
LH_STATE = 1294
PC_STATE = 844
STATE_TOTAL = LH_STATE + PC_STATE  # 2,138
GENERAL = 647
SIE, S6, S7, NASAA = 348, 254, 610, 589
FLASHCARDS = 696
LIVE_EXAMS = 8

STATE_NAMES = {'AL':'Alabama','AK':'Alaska','AZ':'Arizona','AR':'Arkansas','CA':'California','CO':'Colorado','CT':'Connecticut','DE':'Delaware',
 'DC':'District of Columbia','FL':'Florida','GA':'Georgia','HI':'Hawaii','ID':'Idaho','IL':'Illinois','IN':'Indiana','IA':'Iowa','KS':'Kansas',
 'KY':'Kentucky','LA':'Louisiana','ME':'Maine','MD':'Maryland','MA':'Massachusetts','MI':'Michigan','MN':'Minnesota','MS':'Mississippi',
 'MO':'Missouri','MT':'Montana','NE':'Nebraska','NV':'Nevada','NH':'New Hampshire','NJ':'New Jersey','NM':'New Mexico','NY':'New York',
 'NC':'North Carolina','ND':'North Dakota','OH':'Ohio','OK':'Oklahoma','OR':'Oregon','PA':'Pennsylvania','RI':'Rhode Island',
 'SC':'South Carolina','SD':'South Dakota','TN':'Tennessee','TX':'Texas','UT':'Utah','VT':'Vermont','VA':'Virginia','WA':'Washington',
 'WV':'West Virginia','WI':'Wisconsin','WY':'Wyoming'}


def slugify(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


def n(x):
    return f"{x:,}"


states = sorted(STATE_NAMES.values())
tiles, options = [], []
for name in states:
    slug = slugify(name)
    lh = f"{SITE}/states/{slug}-life-and-health-practice-exam"
    pc = f"{SITE}/states/{slug}-property-and-casualty-practice-exam"
    tiles.append(
        f'<div class="state"><a class="card" id="{slug}" href="{lh}">'
        f'<span class="st">{name}</span><span class="go">Life &amp; Health &rarr;</span></a>'
        f'<a class="pc" href="{pc}">Property &amp; Casualty&nbsp;&rarr;</a></div>'
    )
    options.append(f'<option value="{slug}">{name}</option>')
grid = "\n".join(tiles)
opts = "\n".join(options)

EXAMS = [
    # (tag, title, count line, blurb, url)
    ("Insurance", "Life &amp; Health", f"{n(LH_STATE)} state questions + general bank",
     "Life, health, annuities and policy provisions, plus state law for all 50 states and DC.",
     f"{SITE}/life-health-practice-test"),
    ("Insurance", "Property &amp; Casualty", f"{n(PC_STATE)} state questions + general bank",
     "Homeowners, auto, commercial lines and liability, plus state law for all 50 states and DC.",
     f"{SITE}/property-casualty-practice-test"),
    ("FINRA", "SIE", f"{n(SIE)} questions",
     "Securities Industry Essentials - the entry exam that pairs with the Series 6 and 7.",
     f"{SITE}/sie-practice-test"),
    ("FINRA", "Series 6", f"{n(S6)} questions",
     "Investment company and variable contracts representative.",
     f"{SITE}/series-6-practice-test"),
    ("FINRA", "Series 7", f"{n(S7)} questions",
     "General securities representative, with a timed 125-question full exam.",
     f"{SITE}/series-7-practice-test"),
    ("NASAA", "Series 63", f"NASAA bank: {n(NASAA)} questions",
     "Uniform Securities Agent State Law exam.",
     f"{SITE}/series-63-practice-test"),
    ("NASAA", "Series 65", f"NASAA bank: {n(NASAA)} questions",
     "Uniform Investment Adviser Law exam.",
     f"{SITE}/series-65-practice-test"),
    ("NASAA", "Series 66", f"NASAA bank: {n(NASAA)} questions",
     "Uniform Combined State Law exam (taken with the Series 7).",
     f"{SITE}/series-66-practice-test"),
]
exam_cards = "\n".join(
    f'<a class="exam" href="{url}"><span class="tag">{tag}</span><b>{title}</b>'
    f'<span class="cnt">{cnt}</span><span class="blurb">{blurb}</span>'
    f'<span class="go">Start practice &rarr;</span></a>'
    for tag, title, cnt, blurb, url in EXAMS
)

FAQ = [
    ("Is it really free?",
     "Yes. Every exam, state page and flashcard deck is free with no account and no signup. "
     "Pass the License is a free study resource from Blackwater Digital Solutions."),
    ("What does each state page cover?",
     "Every state card links to two state-law exams: Life &amp; Health (the main card) and Property &amp; Casualty "
     "(the link under it). Both are live for all 50 states plus DC. Each state set is a focused group of "
     "state-specific questions, and each one links to the statute or regulation it comes from. "
     "The general (national) content for each line is on its main exam page. The securities exams "
     "(SIE, Series 6, 7, 63, 65, 66) are national, so they have no state step."),
    ("Where do the questions come from?",
     "Questions are written from official sources - state statutes, department of insurance regulations, "
     "producer licensing guides, FINRA and NASAA exam outlines and rules - and every explanation links back "
     "to its source."),
    ("How does scoring work?",
     "Short practice sets are for learning, with an explanation for every question. Exam mode is a timed, "
     "full-length test weighted like the official outline, with results broken down by topic. Scores are a raw "
     "percent correct. Official passing scores are set by each exam sponsor (and by the state for insurance), "
     "and FINRA reports a scaled score, so check the passing score listed on each exam page. Our own target "
     "before test day: 80% or better on several full-length Exam mode tests. That is a study benchmark, "
     "not a guarantee."),
    ("What should I study first?",
     "Insurance: take the general Life &amp; Health or Property &amp; Casualty exam first, then add your "
     "state's law questions once the core concepts stick. Securities: start with the SIE - it is a "
     "corequisite for the Series 6 and 7 - then move to your top-off exam, and the 63, 65 or 66 your firm "
     "requires. In every case, start with short sets, then switch to full timed exams, and use the topic "
     "breakdown to pick what to review next."),
    ("What if I fail and need to retake?",
     "FINRA exams (SIE, Series 6, Series 7) currently require a 30-day wait after a first or second failed "
     "attempt and 180 days after a third failure within two years. Starting January 19, 2027 those drop to "
     "15 days and 60 days. A wait applies only to the exam you failed. NASAA exams (63, 65, 66) and state "
     "insurance exams set their own retake rules - check your candidate handbook. Use the wait: retake our "
     "full exams, focus on your weakest topics, and read every explanation, including the ones you got right."),
    ("Can I keep my progress on another device?",
     "Yes. Scores, missed questions and marked flashcards stay in your browser - nothing is sent to us. "
     f'Use <a href="{SITE}/progress">Move my progress</a> to download a small file and load it on your '
     "phone or another computer."),
]
faq = "\n".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQ)

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Free Insurance &amp; Securities License Practice Exams | Pass the License</title>
<meta name="description" content="Free practice exams for 8 licensing exams: Life &amp; Health and Property &amp; Casualty with state law for all 50 states and DC, plus SIE, Series 6, 7, 63, 65 and 66. Explanations with sources, no signup.">
<meta name="p:domain_verify" content="6a43f7d412e6b9397fa7392e6b1dadfd"/>
<meta name="theme-color" content="#0d1330">
<style>
:root{{--navy:#0d1330;--navy2:#1b2552;--accent:#f5b83d;--blue:#2f5bd3;--ink:#1a2033;--muted:#5b6478;--line:#e3e7ef;--bg:#f5f7fb;--card:#fff;--hl:rgba(245,184,61,.45)}}
@media (prefers-color-scheme:dark){{:root{{--ink:#e7eaf3;--muted:#a3abc0;--line:#2a3354;--bg:#0a0f26;--card:#121a3a;--blue:#8fb0ff}}}}
*{{box-sizing:border-box;margin:0;padding:0}}
html{{scroll-padding-top:0}}
body{{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:var(--ink);background:var(--bg);line-height:1.55;-webkit-text-size-adjust:100%}}
a{{color:var(--blue)}}
.wrap{{max-width:1040px;margin:0 auto;padding:0 16px}}
.top{{background:var(--navy);color:#fff}}
.top .wrap{{display:flex;align-items:center;justify-content:space-between;height:56px}}
.brand{{color:#fff;text-decoration:none;font-weight:800;letter-spacing:.2px}}
.brand span{{color:var(--accent)}}
.top nav a{{color:#cdd5f3;text-decoration:none;font-size:.9rem;margin-left:16px}}
header{{background:linear-gradient(160deg,var(--navy) 0%,var(--navy2) 100%);color:#fff;padding:36px 0 44px}}
h1{{font-size:clamp(1.6rem,5.5vw,2.5rem);line-height:1.15;margin-bottom:12px;max-width:760px}}
.lede{{color:#d6dcf3;max-width:640px;font-size:1.05rem}}
.ctas{{display:flex;gap:10px;flex-wrap:wrap;margin-top:22px}}
.btn{{display:inline-block;font-weight:700;padding:13px 22px;border-radius:10px;text-decoration:none;background:var(--accent);color:#1a1a1a}}
.btn.ghost{{background:transparent;color:#fff;border:1.5px solid rgba(255,255,255,.4)}}
.stats{{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin-top:30px}}
.stat{{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:12px;padding:12px 14px}}
.stat b{{display:block;font-size:1.55rem;color:var(--accent);line-height:1.2}}
.stat span{{font-size:.82rem;color:#c3cbe8}}
section{{padding:40px 0 8px}}
h2{{font-size:1.45rem;margin-bottom:6px}}
.sub{{color:var(--muted);margin-bottom:18px;max-width:680px}}
.jump{{display:flex;gap:8px;margin-bottom:18px;max-width:420px}}
.jump select{{flex:1;font-size:1rem;padding:11px 12px;border-radius:10px;border:1px solid var(--line);background:var(--card);color:var(--ink)}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(160px,1fr));gap:10px}}
.card:target,.card:focus:not(:focus-visible){{outline:none}}
.state{{background:var(--card);border:1px solid var(--line);border-radius:12px;overflow:hidden;transition:border-color .15s,box-shadow .15s}}
.state:hover{{border-color:var(--blue)}}
.card{{display:flex;flex-direction:column;gap:2px;padding:13px 15px 10px;text-decoration:none;color:var(--ink);scroll-margin-top:24px}}
.st{{font-weight:700}}
.go{{color:var(--blue);font-size:.88rem;font-weight:600}}
.pc{{display:block;padding:8px 15px 11px;border-top:1px dashed var(--line);font-size:.85rem;font-weight:600;text-decoration:none;color:var(--muted)}}
.pc:hover{{color:var(--blue)}}
.card:target{{background:rgba(245,184,61,.14)}}
.state:has(.card:target){{border-color:var(--accent);box-shadow:0 0 0 3px var(--hl)}}
.exams{{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:12px}}
.exam{{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px;text-decoration:none;color:var(--ink);display:flex;flex-direction:column;gap:4px}}
.exam:hover{{border-color:var(--blue)}}
.exam b{{font-size:1.15rem}}
.tag{{align-self:flex-start;font-size:.7rem;font-weight:700;letter-spacing:.6px;text-transform:uppercase;background:var(--navy);color:var(--accent);padding:3px 8px;border-radius:6px}}
.cnt{{font-size:.88rem;font-weight:600;color:var(--muted)}}
.blurb{{font-size:.9rem;color:var(--muted);flex:1}}
.exam .go{{margin-top:6px}}
.band{{background:var(--navy);color:#fff;border-radius:16px;padding:22px;display:grid;grid-template-columns:1fr auto;gap:16px;align-items:center;margin-top:14px}}
.band h3{{font-size:1.2rem;margin-bottom:4px}}
.band p{{color:#c9d1ee;font-size:.95rem}}
.feats{{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px}}
.feat{{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:15px}}
.feat b{{display:block;margin-bottom:3px}}
.feat p{{font-size:.92rem;color:var(--muted)}}
details{{background:var(--card);border:1px solid var(--line);border-radius:12px;margin-bottom:10px}}
summary{{cursor:pointer;font-weight:700;padding:15px 44px 15px 16px;list-style:none;position:relative}}
summary::-webkit-details-marker{{display:none}}
summary::after{{content:"+";position:absolute;right:18px;top:12px;font-size:1.3rem;color:var(--blue)}}
details[open] summary::after{{content:"-"}}
details p{{padding:0 16px 16px;color:var(--muted)}}
.final{{text-align:center;padding:36px 0 20px}}
footer{{text-align:center;color:var(--muted);font-size:.85rem;padding:20px 0 40px}}
@media (max-width:560px){{.top nav a.hide-sm{{display:none}}.band{{grid-template-columns:1fr}}.btn{{flex:1;text-align:center}}}}
</style>
</head>
<body>
<div class="top"><div class="wrap">
<a class="brand" href="{SITE}/">Pass the <span>License</span></a>
<nav><a href="#states">States</a><a href="#exams">Exams</a><a class="hide-sm" href="#faq">FAQ</a></nav>
</div></div>
<header>
<div class="wrap">
<h1>Free license practice exams for insurance and securities</h1>
<p class="lede">State-law practice for Life &amp; Health and Property &amp; Casualty in all 50 states and DC, plus the SIE and Series 6, 7, 63, 65 and 66. Every answer is explained and linked to its official source. Free, no signup.</p>
<div class="ctas"><a class="btn" href="#states">Find your state</a><a class="btn ghost" href="#exams">See all 8 exams</a></div>
<div class="stats">
<div class="stat"><b>{n(STATE_TOTAL)}</b><span>state-law questions ({n(LH_STATE)} L&amp;H + {n(PC_STATE)} P&amp;C)</span></div>
<div class="stat"><b>{n(GENERAL)}</b><span>general exam questions</span></div>
<div class="stat"><b>{LIVE_EXAMS}</b><span>live exams, insurance + securities</span></div>
<div class="stat"><b>51</b><span>jurisdictions: 50 states + DC</span></div>
<div class="stat"><b>{n(FLASHCARDS)}</b><span>securities flashcards</span></div>
</div>
</div>
</header>
<main>
<section id="states-section">
<div class="wrap">
<h2 id="states">Pick your state</h2>
<p class="sub">Tap your state for the free Life &amp; Health state exam, or the Property &amp; Casualty link under it. Each question shows the answer, a plain-English explanation and the law it comes from.</p>
<form class="jump" onsubmit="return false"><label for="pick" style="position:absolute;left:-9999px">Jump to state</label>
<select id="pick" onchange="if(this.value)location.hash=this.value"><option value="">Jump to your state...</option>
{opts}
</select></form>
<div class="grid">
{grid}
</div>
</div>
</section>
<section>
<div class="wrap">
<h2 id="exams">All 8 live exams</h2>
<p class="sub">Short practice sets to learn, timed full exams to test yourself, and a topic breakdown after every exam.</p>
<div class="exams">
{exam_cards}
</div>
<div class="band">
<div><h3>{n(FLASHCARDS)} securities flashcards</h3><p>Quick review decks for the SIE, Series 6, 7, 63, 65 and 66 - mark the ones you miss and drill them later. Insurance decks too.</p></div>
<a class="btn" href="{SITE}/flashcards/">Open flashcards</a>
</div>
</div>
</section>
<section>
<div class="wrap">
<h2>Why study here</h2>
<div class="feats" style="margin-top:14px">
<div class="feat"><b>Sourced explanations</b><p>Every answer cites the statute, regulation or rule behind it, so you learn the why.</p></div>
<div class="feat"><b>Real exam pacing</b><p>Exam mode is timed and weighted like the official outline, with results by topic.</p></div>
<div class="feat"><b>Your progress, your device</b><p>Nothing to sign up for. Move progress between phone and computer with one small file.</p></div>
<div class="feat"><b>Free, no signup</b><p>No account, no paywall, no email required. Open a state or exam and start.</p></div>
</div>
</div>
</section>
<section>
<div class="wrap">
<h2 id="faq">Questions</h2>
<div style="margin-top:14px">
{faq}
</div>
<div class="final"><a class="btn" href="{SITE}/exams">Browse everything at PassTheLicense.com</a></div>
</div>
</section>
</main>
<footer>
<div class="wrap">
<p>A free study resource by <a href="{SITE}/">Pass the License</a> &middot; Blackwater Digital Solutions</p>
<p>Not affiliated with FINRA, NASAA, or any state department of insurance. Passing scores and rules are set by each exam sponsor.</p>
</div>
</footer>
</body>
</html>
"""

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "index.html")
with open(out, "w") as f:
    f.write(html)
print("wrote index.html,", len(html), "bytes,", html.count('class="card"'), "state cards")

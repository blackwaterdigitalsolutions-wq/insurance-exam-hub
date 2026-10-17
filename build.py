import re

STATE_NAMES = {'AL':'Alabama','AK':'Alaska','AZ':'Arizona','AR':'Arkansas','CA':'California','CO':'Colorado','CT':'Connecticut','DE':'Delaware',
 'DC':'District of Columbia','FL':'Florida','GA':'Georgia','HI':'Hawaii','ID':'Idaho','IL':'Illinois','IN':'Indiana','IA':'Iowa','KS':'Kansas',
 'KY':'Kentucky','LA':'Louisiana','ME':'Maine','MD':'Maryland','MA':'Massachusetts','MI':'Michigan','MN':'Minnesota','MS':'Mississippi',
 'MO':'Missouri','MT':'Montana','NE':'Nebraska','NV':'Nevada','NH':'New Hampshire','NJ':'New Jersey','NM':'New Mexico','NY':'New York',
 'NC':'North Carolina','ND':'North Dakota','OH':'Ohio','OK':'Oklahoma','OR':'Oregon','PA':'Pennsylvania','RI':'Rhode Island',
 'SC':'South Carolina','SD':'South Dakota','TN':'Tennessee','TX':'Texas','UT':'Utah','VT':'Vermont','VA':'Virginia','WA':'Washington',
 'WV':'West Virginia','WI':'Wisconsin','WY':'Wyoming'}

def slugify(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')

cards = []
for code in sorted(STATE_NAMES, key=lambda c: STATE_NAMES[c]):
    name = STATE_NAMES[code]
    slug = slugify(name)
    url = f"https://passthelicense.com/states/{slug}-life-and-health-practice-exam"
    cards.append(f'<a class="card" id="{slug}" href="{url}"><span class="st">{name}</span><span class="go">Start free practice &rarr;</span></a>')
grid = "\n".join(cards)

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Free Insurance License Practice Exams | Pass the License</title>
<meta name="description" content="Free state-specific practice exams for insurance licensing - Life & Health and Property & Casualty. Questions written from official state sources with instant explanations.">
<!-- PINTEREST_DOMAIN_VERIFY -->
<style>
:root{{--teal:#0f766e;--gold:#b45309;--ink:#1f2937;--bg:#f8fafc}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:var(--ink);background:var(--bg);line-height:1.6}}
.wrap{{max-width:960px;margin:0 auto;padding:0 20px}}
header{{background:#0b3b39;color:#fff;padding:56px 0 48px;text-align:center}}
header h1{{font-size:2rem;margin-bottom:12px}}
header p{{max-width:640px;margin:0 auto;opacity:.92;font-size:1.05rem}}
.stats{{display:flex;gap:16px;justify-content:center;margin-top:28px;flex-wrap:wrap}}
.stat{{background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.2);border-radius:10px;padding:12px 22px;text-align:center}}
.stat b{{display:block;font-size:1.4rem;color:#fbbf24}}
.stat span{{font-size:.85rem;opacity:.85}}
section{{padding:40px 0}}
h2{{font-size:1.4rem;margin-bottom:8px;color:#0b3b39}}
.sub{{color:#4b5563;margin-bottom:24px;max-width:640px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:12px}}
.card{{background:#fff;border:1px solid #e5e7eb;border-radius:10px;padding:16px 18px;text-decoration:none;color:var(--ink);display:flex;flex-direction:column;gap:6px;transition:border-color .15s,transform .15s}}
.card:hover{{border-color:var(--teal);transform:translateY(-2px)}}
.card:target{{border-color:var(--gold);box-shadow:0 0 0 3px rgba(180,83,9,.25)}}
.st{{font-weight:600}}
.go{{color:var(--teal);font-size:.9rem;font-weight:600}}
.faq{{background:#fff;border:1px solid #e5e7eb;border-radius:12px;padding:28px;margin-top:8px}}
.faq h3{{margin:18px 0 6px;color:#0b3b39}}
.faq h3:first-child{{margin-top:0}}
.faq p{{color:#4b5563}}
.cta{{text-align:center;padding:24px 0 48px}}
.btn{{display:inline-block;background:var(--teal);color:#fff;font-weight:700;font-size:1.05rem;padding:14px 34px;border-radius:10px;text-decoration:none}}
.btn:hover{{background:#0d655f}}
footer{{text-align:center;color:#6b7280;font-size:.85rem;padding:24px 0 40px}}
footer a{{color:var(--teal)}}
</style>
</head>
<body>
<header>
<div class="wrap">
<h1>Free Insurance License Practice Exams</h1>
<p>State-specific practice questions for Life &amp; Health and Property &amp; Casualty licensing exams - written from official state statutes and regulations, with instant explanations. Free, no signup.</p>
<div class="stats">
<div class="stat"><b>891</b><span>state-law questions</span></div>
<div class="stat"><b>51</b><span>jurisdictions covered</span></div>
<div class="stat"><b>600+</b><span>general exam questions</span></div>
</div>
</div>
</header>
<section>
<div class="wrap">
<h2>Pick your state</h2>
<p class="sub">Choose your state to start the free Life &amp; Health practice exam. Every question shows the correct answer and a plain-English explanation.</p>
<div class="grid">
{grid}
</div>
</div>
</section>
<section>
<div class="wrap">
<div class="faq">
<h2>About these practice exams</h2>
<h3>Are they really free?</h3>
<p>Yes. Every state exam on this page is free with no account and no signup. The exams are published by Pass the License, a free study resource from Blackwater Digital Solutions.</p>
<h3>Where do the questions come from?</h3>
<p>Each question is written from official state sources - state statutes, department of insurance regulations, and producer licensing guides - and reviewed against those sources.</p>
<h3>Which exams are covered?</h3>
<p>Life &amp; Health practice exams are live for all 50 states plus DC. Property &amp; Casualty exams are rolling out state by state.</p>
<h3>How should I use them?</h3>
<p>Take the exam for your state, read every explanation (including the ones you got right), and retake until you consistently score above your state's passing requirement.</p>
</div>
<div class="cta">
<a class="btn" href="https://passthelicense.com/">Browse all exams at PassTheLicense.com</a>
</div>
</div>
</section>
<footer>
<div class="wrap">
<p>A free study resource by <a href="https://passthelicense.com/">Pass the License</a> &middot; Blackwater Digital Solutions</p>
</div>
</footer>
</body>
</html>"""
open('/home/hatch/workspace/exam-bridge/index.html','w').write(html)
print("wrote index.html,", len(html), "bytes,", html.count('class="card"'), "state cards")

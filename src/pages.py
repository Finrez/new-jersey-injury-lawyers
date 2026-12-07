#!/usr/bin/env python3
"""Builds the inner pages from content.py and splits the homepage's CSS/JS into shared assets.
Run after build.py:  python3 build.py URL && python3 pages.py URL"""
import json, re, sys, html, os
sys.path.insert(0, os.path.dirname(__file__))
from content import PRACTICE, RESULTS_TOP, RESULTS_MORE, REVIEWS, FAQS, P, UL, OL, CLK

URL = sys.argv[1] if len(sys.argv) > 1 else 'https://new-jersey-injury-lawyers.vercel.app'
R = '/root/w/njil/'
LIVE = 'https://new-jersey-injury-lawyers.com/'
home = open(R + 'index.html').read()

# ---------- shared assets ----------
css = re.search(r'<style>\n(.*?)</style>', home, re.S).group(1)
js = re.search(r'<script>\n(\(function\(\)\{.*?\}\)\(\);)\n</script>', home, re.S).group(1)

def guard(a, b):
    global js
    assert js.count(a) == 1, ('js', a[:60], js.count(a)); js = js.replace(a, b)
guard("var y=now.getFullYear()-2015;d.getElementById('yrs').textContent=y+' years';",
      "var y=now.getFullYear()-2015;d.querySelectorAll('.yrs,#yrs').forEach(function(e){e.textContent=y+' years'});")
guard("tick();setInterval(tick,30000);", "if(nowEl){tick();setInterval(tick,30000);}")
a = js.index('  // pathfinder tabs'); b = js.index('  // "Talk about my case"')
js = js[:a] + "  if(d.querySelector('.pf')){\n" + js[a:b] + "  }\n" + js[b:]
guard("var tkr=d.querySelector('.ticker'),tp=d.querySelector('.tk-pause');\n  tp.addEventListener(",
      "var tkr=d.querySelector('.ticker'),tp=d.querySelector('.tk-pause');\n  if(tp)tp.addEventListener(")
guard("function bcheck(){if(flipped)return;", "function bcheck(){if(flipped)return;if(!bd){flipped=true;setTimeout(flip,500);return}")
guard("fn=d.getElementById('fo-n'),ft=d.getElementById('fo-t');", "fn=d.getElementById('fo-n'),ft=d.getElementById('fo-t'),spyIds=spies.map(function(a){return a.dataset.spy}).filter(function(id){return d.getElementById(id)});")
guard("fn.textContent=(fi<9?'0':'')+(fi+1);ft.textContent=secs[fi][1];", "if(fn){fn.textContent=(fi<9?'0':'')+(fi+1);ft.textContent=secs[fi][1];}")
guard("['deadlines','questions','review'].forEach(function(id){", "spyIds.forEach(function(id){")
a = js.index('  // form steps'); b = js.index('  render();\n})();') + len('  render();\n')
js = js[:a] + "  if(d.getElementById('caseform')){\n" + js[a:b] + "  }\n" + js[b:]
guard("var RV=['.board-sec .h2',", "var RV=['.art-sec','.toc','.dep','.rel-row li','.facts>div','.res-row','.more-col','.cards>div','.revs-grid li',")
# FAQ 'h2s' headings inside articles also reveal as headings
guard("el.setAttribute('data-r',el.classList.contains('h2')?'h':", "el.setAttribute('data-r',(el.classList.contains('h2'))?'h':")

INNER_CSS = r'''
/* ---------- inner pages ---------- */
.hero.ph{min-height:0;padding:clamp(28px,4vw,48px) 0 clamp(56px,7vw,96px)}
.ph .ph-grid{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:clamp(32px,5vw,72px);align-items:end}
.crumbs ol{list-style:none;display:flex;flex-wrap:wrap;gap:6px;margin:0 0 var(--s5);padding:0;font:600 13px/1.2 var(--board);letter-spacing:var(--track-label);text-transform:uppercase;color:var(--on-dark-2)}
.crumbs ol{align-items:center}
.crumbs li{display:inline-flex;align-items:center;min-height:24px;line-height:1}
.crumbs li+li::before{content:"/";margin-right:6px;color:rgba(245,241,232,.4)}
.crumbs [aria-current]{color:var(--on-dark-2)}
.crumbs a{color:var(--on-dark);text-decoration:none;display:inline-flex;min-height:24px;align-items:center}
.crumbs a:hover{color:var(--amber)}
.hero.ph h1{font:500 clamp(38px,5.4vw,82px)/1.04 var(--serif);letter-spacing:-.025em}
.ph .lede{margin-top:var(--s4);max-width:34em;font-size:clamp(17px,1.4vw,19px);line-height:1.55;color:var(--on-dark-2)}
.ph .ctas{display:flex;flex-wrap:wrap;gap:var(--s2);margin-top:var(--s5)}
.dep{background:var(--navy-2);border-radius:16px;overflow:hidden;box-shadow:0 0 0 1px rgba(242,162,12,.25),0 30px 70px rgba(0,0,0,.35)}
.dep-top{display:flex;justify-content:space-between;gap:12px;padding:12px 18px;background:var(--amber);color:var(--navy);font:700 12px/1.2 var(--board);letter-spacing:.12em;text-transform:uppercase}
.dep-pic{aspect-ratio:16/8;overflow:hidden}.dep-pic img{width:100%;height:100%;object-fit:cover}
.dep-body{padding:20px 22px 24px}
.dep-k{font:700 13px/1.2 var(--board);letter-spacing:var(--track-label);text-transform:uppercase;color:var(--amber)}
.dep .flaps{margin:10px 0 4px}.dep .flap{width:32px;height:46px;font-size:30px;line-height:46px}.dep .flap.sp{width:12px}
.dep dl{margin:16px 0 0;display:grid;gap:14px}
.dep dt{font:700 13px/1.2 var(--board);letter-spacing:var(--track-label);text-transform:uppercase;color:var(--amber)}
.dep dd{margin:4px 0 0;color:var(--on-dark-2);font-size:15px;line-height:1.55}
.art-grid{display:grid;grid-template-columns:minmax(0,3fr) minmax(0,8fr);gap:clamp(32px,6vw,96px);padding:var(--sec) var(--gut);max-width:var(--wrap);margin:0 auto}
.toc{position:sticky;top:100px;align-self:start}
.toc-h{font:700 13px/1.2 var(--board);letter-spacing:var(--track-label);text-transform:uppercase;color:var(--muted);margin-bottom:var(--s2)}
.toc ol{list-style:none;margin:0;padding:0;border-left:2px solid var(--rule)}
.toc a{display:flex;align-items:center;min-height:40px;padding:6px 0 6px 16px;margin-left:-2px;border-left:2px solid transparent;text-decoration:none;color:var(--muted);font-size:15px;line-height:1.35;transition:color .2s,border-color .2s}
.toc a:hover,.toc a[aria-current]{color:var(--ink);border-left-color:var(--amber-ink)}
.toc-call{margin-top:var(--s5);padding:var(--s4);border-radius:14px;background:var(--navy);color:var(--on-dark)}
.toc-call p{font:500 20px/1.25 var(--serif)}
.toc-call a{display:inline-flex;min-height:44px;align-items:center;margin-top:8px;font:700 20px/1 var(--board);letter-spacing:.03em;color:var(--amber);text-decoration:none}
.art{max-width:40em}
.art-sec{scroll-margin-top:100px}
.art-sec+.art-sec{margin-top:var(--s7)}
.art-sec h2{font:500 clamp(26px,2.6vw,38px)/1.12 var(--serif);letter-spacing:-.018em;margin-bottom:var(--s3)}
.art-sec p{margin-top:var(--s3)}
.art-sec>h2+p{margin-top:0}
.ticks{list-style:none;margin:var(--s4) 0 0;padding:0;display:grid;gap:10px}
.ticks li{position:relative;padding-left:32px;line-height:1.5}
.ticks li::before{content:"";position:absolute;left:0;top:.2em;width:20px;height:20px;border-radius:50%;background:var(--navy) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 20 20'%3E%3Cpath d='M5.5 10.5l3 3 6-7' fill='none' stroke='%23F2A20C' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/20px no-repeat}
.stepl{list-style:none;margin:var(--s4) 0 0;padding:0;counter-reset:s;position:relative}
.stepl::before{content:"";position:absolute;left:17px;top:10px;bottom:10px;width:2px;background:repeating-linear-gradient(var(--amber-ink) 0 8px,transparent 8px 14px)}
.stepl li{counter-increment:s;position:relative;padding:4px 0 18px 54px;line-height:1.5}
.stepl li::before{content:counter(s);position:absolute;left:0;top:0;width:36px;height:36px;border-radius:50%;background:var(--paper);border:2px solid var(--amber-ink);display:grid;place-items:center;font:700 16px/1 var(--board);color:var(--amber-ink)}
.kv{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:var(--s3);margin-top:var(--s4)}
.kv div{padding:var(--s4);border-radius:14px;background:var(--paper-2);border:1px solid var(--rule)}
.kv dt{font:700 13px/1.2 var(--board);letter-spacing:var(--track-label);text-transform:uppercase;color:var(--amber-ink)}
.kv dd{margin:8px 0 0;line-height:1.55}
.clock-card{display:grid;grid-template-columns:auto 1fr;gap:var(--s4);align-items:center;margin-top:var(--s4);padding:var(--s4);border-radius:14px;background:var(--navy);color:var(--on-dark)}
.clock-card p{margin:0;color:var(--on-dark-2);line-height:1.55}
.clock-card .flap{width:30px;height:42px;font-size:28px;line-height:42px}.clock-card .flap.sp{width:10px}
.rel{background:var(--navy);color:var(--on-dark)}
.rel-row{list-style:none;margin:var(--s6) 0 0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.rel-row a{display:flex;flex-direction:column;gap:12px;min-height:128px;padding:18px;border-radius:14px;border:1.5px solid rgba(245,241,232,.16);text-decoration:none;color:var(--on-dark);transition:border-color .2s,transform .3s var(--spring),background .2s}
.rel-row a:hover{border-color:var(--amber);transform:translateY(-3px);background:rgba(242,162,12,.06)}
.rel-row .nm{font:500 22px/1.15 var(--serif)}
.rel-row .flap{width:22px;height:30px;font-size:20px;line-height:30px}.rel-row .flap.sp{width:8px}
.rel-row .go{margin-top:auto;color:var(--amber);font:700 13px/1 var(--board);letter-spacing:var(--track-label);text-transform:uppercase}
.facts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.facts>div{padding:20px;border-radius:14px;background:var(--navy-2);box-shadow:0 0 0 1px rgba(242,162,12,.2)}
.facts b{display:block;font:500 34px/1 var(--serif);letter-spacing:-.02em;color:var(--on-dark)}
.facts span{display:block;margin-top:8px;font-size:14px;line-height:1.4;color:var(--on-dark-2)}
.big-fig{font:500 clamp(56px,7.5vw,108px)/.95 var(--serif);letter-spacing:-.035em;color:var(--on-dark)}
.big-fig sup{font-size:.4em;vertical-align:.95em;color:var(--amber)}
.big-cap{margin-top:var(--s3);color:var(--on-dark-2);max-width:24em}
.res-list{list-style:none;margin:0;padding:0;border-top:2px solid var(--ink)}
.res-row{display:grid;grid-template-columns:minmax(0,260px) minmax(0,1fr) auto;gap:var(--s4);align-items:baseline;padding:22px 0;border-bottom:1px solid var(--rule)}
.res-row .amt{font:700 clamp(28px,3vw,40px)/1 var(--board);letter-spacing:.01em}
.res-row .tag{font-size:14px;color:var(--muted);text-align:right}
.more{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:var(--s5);margin-top:var(--s6)}
.more-col h3{font:700 14px/1.2 var(--board);letter-spacing:var(--track-label);text-transform:uppercase;color:var(--amber-ink);padding-bottom:10px;border-bottom:2px solid var(--ink)}
.more-col ul{list-style:none;margin:0;padding:0}
.more-col li{display:flex;justify-content:space-between;gap:12px;padding:10px 0;border-bottom:1px solid var(--rule);font-size:15px}
.more-col li b{font:700 18px/1.2 var(--board);letter-spacing:.02em}
.cards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:var(--s3)}
.cards>div{padding:var(--s4);border-radius:14px;background:var(--paper);border:1px solid var(--rule)}
.cards h3{font:700 13px/1.2 var(--board);letter-spacing:var(--track-label);text-transform:uppercase;color:var(--amber-ink)}
.cards p,.cards address{margin-top:10px;font:500 20px/1.35 var(--serif);font-style:normal}
.cards a{overflow-wrap:anywhere;color:var(--ink);text-decoration-color:var(--amber-ink);text-underline-offset:3px;display:inline-flex;min-height:28px;align-items:center}
.revs-grid{list-style:none;margin:var(--s6) 0 0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:var(--s3)}
.revs-grid li{background:var(--paper);border-radius:14px;padding:var(--s4);display:flex;flex-direction:column;gap:var(--s3);border:1px solid var(--rule);transition:transform .35s var(--spring),box-shadow .3s}
.revs-grid li:hover{transform:translateY(-4px);box-shadow:0 18px 40px rgba(20,22,42,.1)}
.revs-grid blockquote{margin:0;font:500 18px/1.42 var(--serif)}
.revs-grid cite{margin-top:auto;font:600 14px/1.3 var(--sans);font-style:normal;color:var(--muted)}
.revs-grid .stars{font-size:14px}
.ph-photo{margin:0}.ph-photo img{width:100%;aspect-ratio:4/5;object-fit:cover;border-radius:16px;box-shadow:0 0 0 1px rgba(242,162,12,.3),0 30px 70px rgba(0,0,0,.35)}
.ph-photo figcaption{margin-top:12px;font:600 13px/1.3 var(--board);letter-spacing:var(--track-label);text-transform:uppercase;color:var(--on-dark-2)}
.spec-inline{margin:var(--s5) 0 0;border-top:2px solid var(--ink)}
.spec-inline div{display:grid;grid-template-columns:200px 1fr;gap:var(--s4);padding:14px 0;border-bottom:1px solid var(--rule)}
.spec-inline dt{font:700 13px/1.4 var(--board);letter-spacing:var(--track-label);text-transform:uppercase;color:var(--muted)}
.spec-inline dd{margin:0;font-weight:500}
html.js .dep[data-r]{transform:translate3d(0,24px,0) rotate(1.5deg)}
html.js .dep[data-r].in{transform:none}
@media (max-width:980px){
  .ph .ph-grid{grid-template-columns:1fr}
  .art-grid{grid-template-columns:minmax(0,1fr);padding-top:var(--s6)}
  .toc,.art{min-width:0}
  .toc{position:static}
  .toc ol{display:flex;gap:8px;overflow-x:auto;border-left:0;padding-bottom:6px;margin:0 calc(-1*var(--gut));padding-left:var(--gut);padding-right:var(--gut);scrollbar-width:none}
  .toc ol::-webkit-scrollbar{display:none}
  .toc li{flex:0 0 auto}
  .toc a{border:1.5px solid var(--rule);border-radius:999px;padding:0 14px;margin:0;min-height:40px;white-space:nowrap;color:var(--ink);font-size:14px;font-weight:600}
  .toc-call{display:none}
  .rel-row{grid-template-columns:repeat(2,minmax(0,1fr))}
  .more{grid-template-columns:1fr 1fr}
  .cards{grid-template-columns:repeat(2,minmax(0,1fr))}
  .revs-grid{grid-template-columns:1fr 1fr}
  .ph-photo{max-width:320px}
}
@media (max-width:560px){
  .hero.ph h1{font-size:clamp(34px,9.6vw,42px);line-height:1.05}
  .ph .ctas{display:none}
  .kv{grid-template-columns:1fr}
  .clock-card{grid-template-columns:1fr;gap:12px}
  .rel-row{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;margin-left:calc(-1*var(--gut));margin-right:calc(-1*var(--gut));padding:0 var(--gut) 8px;scroll-padding-inline:var(--gut);scrollbar-width:none}
  .rel-row li{flex:0 0 72%;scroll-snap-align:start}
  .res-row{grid-template-columns:1fr;gap:6px}.res-row .tag{text-align:left}
  .more{grid-template-columns:1fr}
  .cards{grid-template-columns:minmax(0,1fr)}
  .revs-grid{grid-template-columns:1fr}
  .spec-inline div{grid-template-columns:1fr;gap:4px}
  .facts b{font-size:28px}
}
'''
os.makedirs(R + 'assets', exist_ok=True)
open(R + 'assets/site.css', 'w').write(css + INNER_CSS)
open(R + 'assets/site.js', 'w').write(js)

# ---------- shared fragments from the homepage ----------
def cut(start, end):
    a = home.index(start); b = home.index(end, a) + len(end); return home[a:b]
SPRITE = cut('<svg width="0" height="0" style="position:absolute" aria-hidden="true">', '</svg>\n')
FOOTER = cut('<footer class="site">', '</footer>')
REVIEWFORM = cut('<section class="sec dark" id="review"', '</section>')
SLUGS = [p['slug'] for p in PRACTICE] + ['about-us', 'michael-f-boland', 'case-results', 'reviews', 'faqs', 'contact']

def localize(s, r):
    for sl in SLUGS:
        s = s.replace(LIVE + sl + '/', r + sl + '/')
    return s

# homepage: link shared assets, localize links, add About/Contact to menu + footer
h2 = home.replace('<style>\n' + css + '</style>', '<link rel="stylesheet" href="assets/site.css">')
h2 = re.sub(r'<script>\n\(function\(\)\{.*?\}\)\(\);\n</script>', '<script src="assets/site.js" defer></script>', h2, flags=re.S)
h2 = localize(h2, '')
h2 = h2.replace('<li><a href="#questions"><span class="mn">06</span>Questions</a></li>',
                '<li><a href="#questions"><span class="mn">06</span>Questions</a></li>\n          <li><a href="about-us/"><span class="mn">07</span>About the firm</a></li>\n          <li><a href="contact/"><span class="mn">08</span>Contact</a></li>')
h2 = h2.replace('<li><a href="faqs/">FAQs</a></li>', '<li><a href="faqs/">FAQs</a></li>\n        <li><a href="contact/">Contact</a></li>')
open(R + 'index.html', 'w').write(h2)

# ---------- page shell ----------
def flaps(t, cls='flaps'):
    return '<span class="%s" aria-hidden="true">' % cls + ''.join('<span class="flap sp"></span>' if c == ' ' else '<span class="flap">%s</span>' % c for c in t) + '</span>'
CLOCKREAD = {'2 YRS': 'two years', '90 DAYS': '90 days', 'EARLY': 'early in the lawsuit', 'ASK US': 'ask us', 'COMP': 'workers’ compensation'}

def header(r):
    nav = [('Cases', r + '#deadlines'), ('Results', r + 'case-results/'), ('Michael Boland', r + 'michael-f-boland/'), ('Reviews', r + 'reviews/'), ('FAQs', r + 'faqs/'), ('Contact', r + 'contact/')]
    menu = [('Cases &amp; deadlines', r + '#deadlines'), ('About the firm', r + 'about-us/'), ('Michael F. Boland', r + 'michael-f-boland/'), ('Results', r + 'case-results/'), ('Reviews', r + 'reviews/'), ('FAQs', r + 'faqs/'), ('Contact', r + 'contact/')]
    return f'''<a class="skip" href="#main">Skip to content</a>
<aside class="strip" aria-label="Firm details">
  <div class="wrap">
    <a href="tel:+18622274030"><span class="long">Free consultation, 24 hours:&nbsp;</span><span class="short">Free, 24 hours:&nbsp;</span>(862) 227-4030</a>
    <ul>
      <li><a href="{LIVE}es/" lang="es" hreflang="es">Hablamos español</a></li>
      <li><a href="https://www.google.com/maps?cid=10177333855470133326">One Gateway Center, Newark</a></li>
    </ul>
  </div>
</aside>
<header class="site">
  <div class="wrap">
    <a class="brand" href="{r or './'}" aria-label="New Jersey Injury Lawyers P.C., home">
      <svg aria-hidden="true"><use href="#mark"/></svg>
      <span><b>New Jersey <span class="nw">Injury Lawyers</span></b><small>P.C. · Newark</small></span>
    </a>
    <nav class="main" aria-label="Main"><ul>{''.join('<li><a href="%s">%s</a></li>' % (u, t) for t, u in nav)}</ul></nav>
    <div class="lang" role="group" aria-label="Language"><a href="#top" aria-current="true">EN</a><a href="{LIVE}es/" lang="es" hreflang="es">ES</a></div>
    <a class="btn btn-amber hdr-call" href="tel:+18622274030"><svg width="18" height="18" aria-hidden="true"><use href="#i-phone"/></svg>(862) 227-4030</a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu" aria-label="Open menu"><span class="mb-bars" aria-hidden="true"><i></i><i></i><i></i></span></button>
    <div id="menu" class="menu" role="dialog" aria-modal="true" aria-label="Menu" hidden>
      <div class="menu-in"><nav aria-label="Mobile"><ol class="menu-list">{''.join('<li><a href="%s"><span class="mn">%02d</span>%s</a></li>' % (u, i + 1, t) for i, (t, u) in enumerate(menu))}</ol></nav>
      <div class="menu-foot">
        <a class="btn btn-amber" href="tel:+18622274030"><svg width="18" height="18" aria-hidden="true"><use href="#i-phone"/></svg>Call (862) 227-4030</a>
        <a class="btn btn-ghost" href="#review">Request a free case review</a>
        <div class="menu-meta">
          <div class="lang lang-m" role="group" aria-label="Language"><a href="#top" aria-current="true">EN</a><a href="{LIVE}es/" lang="es" hreflang="es">ES</a></div>
          <p>One Gateway Center, Newark<br>Open 24 hours · Free consultation</p>
        </div>
      </div></div>
    </div>
  </div>
</header>'''

def tabbar(r, qid):
    q = '#' + qid if qid else r + 'faqs/'
    spy = ' data-spy="%s"' % qid if qid else ''
    return f'''<nav class="tabbar" aria-label="Quick actions">
  <a class="tb" href="tel:+18622274030"><svg aria-hidden="true"><use href="#i-phone"/></svg>Call</a>
  <a class="tb" href="{r}#deadlines"><svg aria-hidden="true"><use href="#i-clock"/></svg>Deadlines</a>
  <a class="tb" href="{q}"{spy}><svg aria-hidden="true"><use href="#i-q"/></svg>Questions</a>
  <a class="btn btn-amber pill" href="#review" data-spy="review"><span class="x">Free review</span><span class="y">Review</span></a>
</nav>'''

def page(slug, title, desc, crumbs, body, jsonld, chip=None, qid='faq'):
    r = '../'
    rf = localize(REVIEWFORM, r)
    if chip is not None:
        rf = rf.replace('id="t%d" value=' % chip, 'id="t%d" checked value=' % chip)
    canon = '%s/%s/' % (URL, slug)
    head = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{html.escape(desc, quote=True)}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<link rel="canonical" href="{canon}">
<meta name="theme-color" content="#0F1430">
<meta property="og:type" content="website"><meta property="og:site_name" content="New Jersey Injury Lawyers P.C.">
<meta property="og:url" content="{canon}"><meta property="og:title" content="{html.escape(title, quote=True)}"><meta property="og:description" content="{html.escape(desc, quote=True)}">
<meta property="og:image" content="{URL}/og/og-image.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{URL}/og/og-image.jpg">
<link rel="icon" href="../favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="../apple-touch-icon.png"><link rel="manifest" href="../site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&family=Besley:ital,wght@0,400..700;1,500..700&family=Public+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<script>document.documentElement.classList.add('js')</script>
<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False).replace('</', '<\\/')}</script>
<link rel="stylesheet" href="../assets/site.css">
<script src="../assets/site.js" defer></script>
</head>
<body>
'''
    crumb_html = '<nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="../">Home</a></li>' + ''.join(
        ('<li><a href="%s">%s</a></li>' % (u, t)) if u else '<li aria-current="page">%s</li>' % t for t, u in crumbs) + '</ol></nav>'
    out = head + SPRITE + header(r) + '\n<main id="main" tabindex="-1">\n' + body.replace('{{CRUMBS}}', crumb_html) + '\n' + rf + '\n</main>\n' + localize(FOOTER, r).replace('href="#top"', 'href="../"') + '\n' + tabbar(r, qid) + '\n<div class="grain" aria-hidden="true"></div>\n</body>\n</html>\n'
    os.makedirs(R + slug, exist_ok=True)
    open(R + slug + '/index.html', 'w').write(out)
    return out

def pic(img, alt, sizes='(max-width:980px) 100vw, 520px', eager=True):
    return '<picture><source type="image/webp" srcset="../img/%s-800.webp 800w, ../img/%s-1600.webp 1600w" sizes="%s"><img src="../img/%s-1600.jpg" alt="%s" width="1600" height="893" %s decoding="async"></picture>' % (img, img, sizes, img, alt, 'fetchpriority="high"' if eager else 'loading="lazy"')

def h1lines(h):
    return '<h1 id="h1"><span class="ln"><span style="--d:.12s">%s</span></span></h1>' % h

def block(b):
    k = b[0]
    if k == 'p': return '<p>%s</p>' % b[1]
    if k == 'ul': return '<ul class="ticks">' + ''.join('<li>%s</li>' % x for x in b[1]) + '</ul>'
    if k == 'ol': return '<ol class="stepl">' + ''.join('<li>%s</li>' % x for x in b[1]) + '</ol>'
    if k == 'kv': return '<dl class="kv">' + ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % x for x in b[1]) + '</dl>'
    if k == 'clock': return '<div class="clock-card">%s<span class="vh">Clock: %s.</span><p>%s</p></div>' % (flaps(b[1]), CLOCKREAD.get(b[1], b[1].lower()), b[2])
    raise ValueError(k)

def faq_section(faqs, heading='Common questions', side=None):
    items = ''.join('<details><summary><span class="n" aria-hidden="true">%02d</span><h3>%s</h3><span class="pm" aria-hidden="true"></span></summary><div class="a"><p>%s</p></div></details>' % (i + 1, q, a) for i, (q, a) in enumerate(faqs))
    side = side or 'Anything else, ask us directly at <a href="tel:+18622274030">(862) 227-4030</a>, any hour. More answers are on our <a href="../faqs/">FAQ page</a>.'
    return f'''<section class="sec alt" id="faq" aria-labelledby="faq-h"><div class="wrap faq"><div class="side"><h2 class="h2" id="faq-h">{heading}</h2><p>{side}</p></div><div class="qa">{items}</div></div></section>'''

def related(exclude):
    items = ''.join('<li><a href="../%s/"><span class="nm">%s</span>%s<span class="vh">Clock: %s.</span><span class="go">Read more</span></a></li>' % (p['slug'], p['short'], flaps(p['clock']), CLOCKREAD[p['clock']]) for p in PRACTICE if p['slug'] != exclude)
    return f'''<section class="sec dark rel" aria-labelledby="rel-h"><div class="wrap"><h2 class="h2" id="rel-h">Other cases we handle, <em>and their clocks.</em></h2><ul class="rel-row">{items}</ul></div></section>'''

def ld(slug, name, desc, crumbs, faqs=None):
    g = [{"@type": "WebPage", "@id": "%s/%s/#webpage" % (URL, slug), "url": "%s/%s/" % (URL, slug), "name": name, "description": desc, "isPartOf": {"@id": URL + "/#website"}, "about": {"@id": URL + "/#firm"}, "inLanguage": "en-US"},
         {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": URL + "/"}] + [{"@type": "ListItem", "position": i + 2, "name": re.sub('<[^>]+>', '', t).replace('&amp;', '&'), "item": (URL + '/' + u.replace('../', '') if u else "%s/%s/" % (URL, slug))} for i, (t, u) in enumerate(crumbs)]},
         {"@type": "LegalService", "@id": URL + "/#firm", "name": "New Jersey Injury Lawyers P.C.", "telephone": "+1-862-227-4030", "url": URL + "/",
          "address": {"@type": "PostalAddress", "streetAddress": "One Gateway Center, Suite 2600, PMB 100", "addressLocality": "Newark", "addressRegion": "NJ", "postalCode": "07102", "addressCountry": "US"}}]
    if faqs:
        g.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]})
    return {"@context": "https://schema.org", "@graph": g}

def strip(t): return re.sub('<[^>]+>', '', t)

# ---------- practice pages ----------
for p in PRACTICE:
    secs = p['sections']
    ids = ['s%d' % (i + 1) for i in range(len(secs))]
    toc = ''.join('<li><a href="#%s">%s</a></li>' % (ids[i], s[0]) for i, s in enumerate(secs)) + ('<li><a href="#faq">Questions</a></li>' if p['faqs'] else '')
    art = ''.join('<section class="art-sec" id="%s" aria-labelledby="%s-h"><h2 id="%s-h">%s</h2>%s</section>' % (ids[i], ids[i], ids[i], s[0], ''.join(block(b) for b in s[1])) for i, s in enumerate(secs))
    body = f'''<section class="hero ph dark" id="top" aria-labelledby="h1">
  <div class="hero-bg" aria-hidden="true"><picture><source type="image/webp" srcset="../img/platform-800.webp 800w, ../img/platform-1600.webp 1600w" sizes="(max-width:980px) 100vw, 62vw"><img src="../img/platform-1600.jpg" alt="" width="1600" height="893" decoding="async"></picture></div>
  <div class="wrap ph-grid">
    <div>
      {{{{CRUMBS}}}}
      {h1lines(p['h1'])}
      <p class="lede fade" style="--d:.35s">{p['lede']}</p>
      <div class="ctas fade" style="--d:.45s"><a class="btn btn-amber" href="tel:+18622274030"><svg width="18" height="18" aria-hidden="true"><use href="#i-phone"/></svg>Call (862) 227-4030</a><a class="btn btn-ghost" href="#review">Request a free case review</a></div>
    </div>
    <aside class="dep fade" style="--d:.5s" aria-label="At a glance">
      <div class="dep-top"><span>Departures · {p['short']}</span><span>Free review 24 hrs</span></div>
      <div class="dep-pic">{pic(p['img'], '')}</div>
      <div class="dep-body"><p class="dep-k">Your clock</p>{flaps(p['clock'])}<span class="vh">Clock: {CLOCKREAD[p['clock']]}.</span>
        <dl><div><dt>What to know</dt><dd>{p['know']}</dd></div><div><dt>What we do first</dt><dd>{p['first']}</dd></div></dl></div>
    </aside>
  </div>
</section>
<div class="art-grid">
  <nav class="toc" aria-label="On this page"><p class="toc-h">On this page</p><ol>{toc}</ol><div class="toc-call"><p>The first conversation is free.</p><a href="tel:+18622274030">(862) 227-4030</a></div></nav>
  <article class="art">{art}</article>
</div>
{faq_section(p['faqs']) if p['faqs'] else ''}
{related(p['slug'])}'''
    crumbs = [('Cases', '../#deadlines'), (p['short'], None)]
    page(p['slug'], p['title'], p['desc'], crumbs, body, ld(p['slug'], p['title'], p['desc'], crumbs, p['faqs']), chip=p['chip'], qid='faq' if p['faqs'] else None)

def simple_hero(h1, lede, aside, crumbs_name, ctas=True):
    c = '<div class="ctas fade" style="--d:.45s"><a class="btn btn-amber" href="tel:+18622274030"><svg width="18" height="18" aria-hidden="true"><use href="#i-phone"/></svg>Call (862) 227-4030</a><a class="btn btn-ghost" href="#review">Request a free case review</a></div>' if ctas else ''
    return f'''<section class="hero ph dark" id="top" aria-labelledby="h1"><div class="hero-bg" aria-hidden="true"><picture><source type="image/webp" srcset="../img/platform-800.webp 800w, ../img/platform-1600.webp 1600w" sizes="(max-width:980px) 100vw, 62vw"><img src="../img/platform-1600.jpg" alt="" width="1600" height="893" decoding="async"></picture></div><div class="wrap ph-grid"><div>{{{{CRUMBS}}}}{h1lines(h1)}<p class="lede fade" style="--d:.35s">{lede}</p>{c}</div>{aside}</div></section>'''

def article(secs):
    ids = ['s%d' % (i + 1) for i in range(len(secs))]
    toc = ''.join('<li><a href="#%s">%s</a></li>' % (ids[i], s[0]) for i, s in enumerate(secs))
    art = ''.join('<section class="art-sec" id="%s" aria-labelledby="%s-h"><h2 id="%s-h">%s</h2>%s</section>' % (ids[i], ids[i], ids[i], s[0], ''.join(block(b) if isinstance(b, tuple) else b for b in s[1])) for i, s in enumerate(secs))
    return f'''<div class="art-grid"><nav class="toc" aria-label="On this page"><p class="toc-h">On this page</p><ol>{toc}</ol><div class="toc-call"><p>The first conversation is free.</p><a href="tel:+18622274030">(862) 227-4030</a></div></nav><article class="art">{art}</article></div>'''

# ---------- about ----------
facts = '<div class="facts dep-like fade" style="--d:.5s"><div><b>$0</b><span>Free consultation, no fee unless we recover</span></div><div><b>24 hrs</b><span>(862) 227-4030 is answered around the clock</span></div><div><b>2015</b><span>Michael F. Boland, practicing since</span></div><div><b>ES</b><span>Spanish-speaking staff available</span></div></div>'
about_secs = [('Who we represent', [P('New Jersey Injury Lawyers P.C. is a personal injury firm in Newark, founded by attorney Michael F. Boland, Esq. We represent people hurt by someone else’s negligence and families who lost someone in a preventable accident.'),
                UL('Car, truck, Uber and Lyft, and NJ Transit accidents', 'Slip and fall and construction accidents', 'Workers’ compensation', 'Medical malpractice, birth injuries and brain injuries', 'Amputations, sexual harassment and wrongful death')]),
              ('How we work', [OL('A free consultation, where we explain your options at no cost.', 'We investigate: the police report, medical records, photos, witness statements and other evidence.', 'We identify every responsible party and handle the insurance companies.', 'We calculate the full value of the claim, including medical bills, lost wages and pain and suffering.', 'Most cases settle. If an insurer’s offer is unfair, we are prepared to sue.')]),
              ('Act before the deadline', [CLK('2 YRS', 'Most New Jersey personal injury claims must be filed in court within two years.'), CLK('90 DAYS', 'Claims against a public entity, such as a town or NJ Transit, need a written notice of claim within 90 days.'), P('Calling early helps preserve evidence and keeps you clear of missed deadlines.')]),
              ('Personal attention', [P('You get updates at every stage. Michael explains how a claim proceeds, what your role will be and how long each stage typically takes, and he prepares every case as though it may be tried. <a href="../michael-f-boland/">Meet Michael F. Boland</a>.')])]
crumbs = [('About the firm', None)]
desc = 'New Jersey Injury Lawyers P.C. is a Newark personal injury firm: free consultation, no fee unless we recover, and a phone answered 24 hours a day.'
page('about-us', 'About New Jersey Injury Lawyers P.C. | Newark Injury Firm', desc, crumbs,
     simple_hero('A Newark firm for people hurt by <em>someone else’s carelessness.</em>', 'Free consultations, contingency fees and a phone line answered at any hour. We investigate, handle the insurers and are ready for court.', facts, 'About') + article(about_secs) + related(''),
     ld('about-us', 'About New Jersey Injury Lawyers P.C.', desc, crumbs), chip=None, qid=None)

# ---------- michael ----------
photo = '<figure class="ph-photo fade" style="--d:.45s"><picture><source type="image/webp" srcset="../img/michael-360.webp 360w, ../img/michael-720.webp 720w" sizes="(max-width:980px) 320px, 420px"><img src="../img/michael-720.jpg" alt="Portrait of attorney Michael F. Boland in a dark suit and light tie" width="720" height="900" fetchpriority="high" decoding="async"></picture><figcaption>Founder and lead attorney</figcaption></figure>'
spec = '<dl class="spec-inline"><div><dt>Practicing since</dt><dd>2015 · <span class="yrs"></span></dd></div><div><dt>Admitted</dt><dd>New Jersey · New York · Pennsylvania · U.S. District Court, E.D. Pa.</dd></div><div><dt>Education</dt><dd>J.D., University of Pittsburgh School of Law · B.A. in Economics, Lock Haven University · MBA, The Wharton School (expected 2027)</dd></div><div><dt>Recognition</dt><dd>The National Trial Lawyers: Top 40 Under 40, 2023</dd></div><div><dt>Languages</dt><dd>English; Spanish-speaking staff available</dd></div></dl>'
mb_secs = [('Background', [P('Michael is admitted in New Jersey, New York and Pennsylvania and in the U.S. District Court for the Eastern District of Pennsylvania, and has practiced since 2015. His economics and business background shapes how he approaches damages, the part of a case that decides what a claim is worth.'), spec]),
           ('Practice', [UL('Car accidents', 'Truck and tractor-trailer accidents', 'Uber, Lyft and other rideshare accidents', 'NJ Transit bus and train accidents', 'Slip and fall accidents', 'Construction and workplace injuries', 'Wrongful death'),
                         P('New Jersey’s auto insurance system can be confusing, and the “limitation on lawsuit” option affects pain and suffering recovery, so Michael reviews each client’s policy at the start.')]),
           ('Damages', [P('Injured people may recover medical expenses, lost wages, future care costs and compensation for pain, suffering and lasting impairment. Michael works with treating physicians and other qualified professionals to document those losses.')]),
           ('Shared fault and deadlines', [P('Under New Jersey’s comparative negligence rule, an award is reduced by the injured person’s own share of fault, so Michael gathers evidence to counter an insurer’s attempts to shift blame. Deadlines can differ when a government agency, a child or a medical provider is involved; he identifies yours at the start.')]),
           ('Working with Michael', [P('He explains how the claim will proceed, what your role will be and how long each stage typically takes. He is thorough in investigation and persistent in negotiation, and prepares every case as though it may be tried, which strengthens your position whether it settles or goes to court.')])]
crumbs = [('About', '../about-us/'), ('Michael F. Boland', None)]
desc = 'Michael F. Boland, founder and lead attorney of New Jersey Injury Lawyers P.C. in Newark. Licensed in NJ, NY and PA since 2015; Top 40 Under 40, 2023.'
page('michael-f-boland', 'Michael F. Boland | New Jersey Personal Injury Lawyer', desc, crumbs,
     simple_hero('Michael F. Boland, <em>Esq.</em>', 'Founder and lead attorney of New Jersey Injury Lawyers P.C. He explains your options in plain terms and prepares every case as though it may be tried.', photo, 'Michael') + article(mb_secs),
     ld('michael-f-boland', 'Michael F. Boland', desc, crumbs) | {}, chip=None, qid=None)

# ---------- case results ----------
def money(n): return '${:,}'.format(int(n))
fig = '<div class="fade" style="--d:.45s"><p class="big-fig" aria-hidden="true"><sup>$</sup><span data-count="30" data-suf="M+">30M+</span></p><p class="big-cap"><span class="vh">More than $30,000,000. </span>A medical malpractice jury verdict for a client who lost a leg above the knee. Co-counsel matter.</p></div>'
rows = ''.join('<li class="res-row"><span class="amt"><span class="vh">%s%s</span><span aria-hidden="true" data-count="%s" data-pre="$" data-suf="%s">%s%s</span></span><span>%s</span><span class="tag">%s</span></li>' % (money(a), ' or more' if s else '', a, s, money(a), s, t, g) for a, s, t, g in RESULTS_TOP)
more = ''.join('<div class="more-col"><h3>%s</h3><ul>%s</ul></div>' % (h, ''.join('<li><span>%s</span><b>$%s</b></li>' % (t, a) for a, t in items)) for h, items in RESULTS_MORE)
res_body = simple_hero('Recoveries for <em>injured clients.</em>', 'Past results from New Jersey Injury Lawyers P.C. and its affiliated offices, whether we handled the matter, worked with co-counsel or referred it to outside trial counsel.', fig, 'Results') + f'''
<section class="sec" aria-labelledby="hl-h"><div class="wrap"><h2 class="h2" id="hl-h">Highlighted recoveries</h2><ol class="res-list" style="margin-top:var(--s6)">{rows}</ol>
<h2 class="h2" style="margin-top:var(--s7)">Additional recoveries</h2><p class="lede2">Originated by affiliated Pennsylvania firms. Outside trial counsel served as lead counsel on referral unless noted. The Pennsylvania offices also originated more than 300 other referred matters that settled for under $100,000.</p><div class="more">{more}</div>
<p class="fine">These results are representative and include matters handled directly, with co-counsel, referred to outside counsel or handled by affiliated firms. Figures reflect the total client recovery unless noted; a plus sign means the recovery exceeded the listed amount. Every case is unique. Prior results do not guarantee a similar outcome.</p></div></section>'''
crumbs = [('Results', None)]
desc = 'Representative verdicts and settlements from New Jersey Injury Lawyers P.C. and its affiliated offices. Prior results do not guarantee a similar outcome.'
page('case-results', 'Verdicts and Settlements | New Jersey Injury Lawyers P.C.', desc, crumbs, res_body, ld('case-results', 'Verdicts and Settlements', desc, crumbs), chip=None, qid=None)

# ---------- reviews ----------
score = '<div class="fade" style="--d:.45s"><p class="big-fig"><span data-count="4.9">4.9</span><sup>★</sup></p><p class="big-cap">On Google, from 34 reviews.</p></div>'
cards = ''.join('<li><span class="stars" aria-hidden="true">★★★★★</span><blockquote>“%s”</blockquote><cite>%s · Google review</cite></li>' % (t, n) for n, t in REVIEWS)
rev_body = simple_hero('What clients <em>say.</em>', 'Real Google reviews from clients across New Jersey. Excerpts are shown as they appear on Google; read them in full on our Google profile.', score, 'Reviews') + f'''
<section class="sec" aria-labelledby="rv-h"><div class="wrap"><h2 class="h2" id="rv-h">From our Google reviews</h2><ul class="revs-grid">{cards}</ul><p class="revs-link"><a href="https://www.google.com/maps?cid=10177333855470133326">Read every review on Google</a></p></div></section>'''
crumbs = [('Reviews', None)]
desc = 'Google reviews from clients of New Jersey Injury Lawyers P.C.: 4.9 from 34 reviews. Free consultation, no fee unless we recover. (862) 227-4030.'
page('reviews', 'Client Reviews | New Jersey Injury Lawyers P.C.', desc, crumbs, rev_body, ld('reviews', 'Client Reviews', desc, crumbs), chip=None, qid=None)

# ---------- faqs ----------
faq_aside = '<div class="dep fade" style="--d:.5s"><div class="dep-top"><span>The two clocks</span><span>New Jersey</span></div><div class="dep-body"><p class="dep-k">Most injury lawsuits</p>%s<span class="vh">Two years.</span><p class="dep-k" style="margin-top:18px">Public-entity notice</p>%s<span class="vh">90 days.</span></div></div>' % (flaps('2 YRS'), flaps('90 DAYS'))
crumbs = [('FAQs', None)]
desc = 'Answers to common New Jersey personal injury questions: what to do after an accident, the two-year deadline, the 90-day notice, damages and fees.'
page('faqs', 'New Jersey Personal Injury FAQs | New Jersey Injury Lawyers P.C.', desc, crumbs,
     simple_hero('Questions people ask <em>after they’re hurt.</em>', 'Short, plain answers about deadlines, damages, insurance and fees in New Jersey. If yours isn’t here, call us at any hour.', faq_aside, 'FAQs') + faq_section(FAQS, 'Common personal injury questions', 'Anything else, ask us directly at <a href="tel:+18622274030">(862) 227-4030</a>, any hour. The first conversation is free.'),
     ld('faqs', 'Personal Injury FAQs', desc, crumbs, FAQS), chip=None, qid='faq')

# ---------- contact ----------
contact_faqs = [('Why get an attorney?', 'A lawyer knows the law and the insurance process, gathers the evidence and negotiates for you.'), ('Is my case worth money?', 'A free consultation can assess your case and what it may be worth.'), ('How do I know if I have a case?', 'You may, if someone else’s carelessness caused your injury. A consultation clarifies this.'), FAQS[-1]]
cards = '''<section class="sec" aria-labelledby="ct-h"><div class="wrap"><h2 class="h2" id="ct-h">Reach us <em>any hour.</em></h2><div class="cards" style="margin-top:var(--s6)">
<div><h3>Call</h3><p><a href="tel:+18622274030">(862) 227-4030</a><br>Answered 24 hours a day</p></div>
<div><h3>Email</h3><p><a href="mailto:newjerseyinjurylawyers@gmail.com">newjerseyinjurylawyers@gmail.com</a></p></div>
<div><h3>Office</h3><address>One Gateway Center, Suite 2600, PMB 100<br>Newark, NJ 07102<br><a href="https://www.google.com/maps?cid=10177333855470133326">Directions on Google Maps</a></address></div>
<div><h3>Getting here</h3><p>Beside Newark Penn Station: NJ Transit, PATH and Newark Light Rail.</p></div>
<div><h3>Español</h3><p><a href="''' + LIVE + '''es/contacto/" lang="es" hreflang="es">Hablamos español</a><br>Spanish-speaking staff available</p></div>
<div><h3>Fees</h3><p>The consultation is free, and you pay no attorney’s fee unless we recover money for you.</p></div>
</div></div></section>'''
aside = '<div class="dep fade" style="--d:.5s"><div class="dep-top"><span>Newark · Open 24 hours</span><span>Free review</span></div><div class="dep-body"><p class="dep-k">Call now</p><p style="font:700 clamp(34px,4vw,48px)/1.05 var(--board);letter-spacing:.02em;margin-top:8px"><a href="tel:+18622274030" style="color:var(--on-dark);text-decoration:none">(862) 227-4030</a></p><dl><div><dt>Office</dt><dd>One Gateway Center, Suite 2600, PMB 100, Newark, NJ 07102</dd></div><div><dt>Email</dt><dd>newjerseyinjurylawyers@gmail.com</dd></div></dl></div></div>'
crumbs = [('Contact', None)]
desc = 'Contact New Jersey Injury Lawyers P.C. in Newark for a free case review: (862) 227-4030, answered 24 hours a day. One Gateway Center, beside Newark Penn Station.'
page('contact', 'Contact New Jersey Injury Lawyers P.C. | Free Case Review', desc, crumbs,
     simple_hero('Tell us what happened. <em>We’ll explain your options.</em>', 'Contact us about any personal injury, slip and fall or car accident case. The first conversation is free.', aside, 'Contact') + cards + faq_section(contact_faqs, 'Before you call'),
     ld('contact', 'Contact', desc, crumbs, contact_faqs), chip=None, qid='faq')
print('pages built:', len(PRACTICE) + 6)

#!/usr/bin/env python3
"""Small fish (app/sub/small-fish.html): an unlinked 16:9 page for screenshots. Six rows of ten Tier 2 and Tier 3 brands,
each row adding up to 400 US stores, drawn in the Explorer's tile style. Counts and tiers come from data/brands_womens,
the same record the Explorer builds from, and every row is checked here before the page is written.
Run:  python3 tools/build_small_fish.py   (build_womens.py --deploy copies the page to the deploy branch, nothing links to it)"""
import glob, json, os, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TARGET, FLOOR, CEIL = 400, 12, 200
REF = [('Lululemon', 382), ('American Eagle', 523)]          # for scale; neither is in the rows
ROWS = [
    "Reformation,Michael Kors,Eileen Fisher,Veronica Beard,Steve Madden,Kate Spade New York,Alice + Olivia,Marc Jacobs,Vera Bradley,Lafayette 148",
    "Tory Burch,Eileen Fisher,Veronica Beard,Steve Madden,GUESS,Kate Spade New York,Alice + Olivia,Marc Jacobs,Zimmermann,Jenni Kayne",
    "Aritzia,Tory Burch,Reformation,Eileen Fisher,Veronica Beard,GUESS,7 For All Mankind,True Religion,Roller Rabbit,STAUD",
    "Ann Taylor,Aritzia,Reformation,Michael Kors,GUESS,Max Mara,Hill House Home,NIC+ZOE,Lafayette 148,Roller Rabbit",
    "Evereve,Ann Taylor,Veronica Beard,Kate Spade New York,Alice + Olivia,Marc Jacobs,Lafayette 148,Roller Rabbit,STAUD,TWP",
    "Lilly Pulitzer,Ann Taylor,Aritzia,Alice + Olivia,Beyond Yoga,Anine Bing,Lafayette 148,Roller Rabbit,STAUD,TWP",
]
TIER = {'premium': 2, 'accessible': 3}

recs = {}
for f in glob.glob(os.path.join(ROOT, 'data/brands_womens/*.json')):
    d = json.load(open(f, encoding='utf8')); recs[d['name']] = d

rows = []
for r in ROWS:
    names = r.split(','); assert len(names) == 10 and len(set(names)) == 10, r
    row = []
    for n in names:
        d = recs[n]; k = d['doors']['n']; t = TIER[d['band']]
        assert FLOOR <= k < CEIL, (n, k)
        row.append({'n': n, 's': k, 't': t})
    assert sum(x['s'] for x in row) == TARGET, (r, sum(x['s'] for x in row))
    assert {x['t'] for x in row} == {2, 3}, r
    row.sort(key=lambda x: (-x['s'], x['n']))
    rows.append(row)

HTML = r'''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>Ten small fish</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Prata&family=Playfair+Display:wght@400;500&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>
:root{--cream:#F6F4EF;--ink:#1E1E1B;--ink-soft:#4E4C45;--ink-faint:#6B695F;--hairline:#DCD8CC;--green:#123B2B;
  --t2:#E9EFE7;--t3:#E6EAF0;--t2d:#A9BFA5;--t3d:#A5B6CC;--basic:#F2EEE2}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%;background:#E9E6DD}
body{overflow:hidden;font-family:'Inter',sans-serif;-webkit-font-smoothing:antialiased;color:var(--ink)}
#stage{position:absolute;left:50%;top:50%;width:1920px;height:1080px;background:var(--cream);transform-origin:center center;overflow:hidden;
  padding:54px 72px 40px;display:flex;flex-direction:column}
#stage::before{content:"";position:absolute;inset:0;pointer-events:none;opacity:.35;
  background:repeating-linear-gradient(0deg,rgba(43,36,30,.022) 0 1px,transparent 1px 3px),repeating-linear-gradient(90deg,rgba(43,36,30,.018) 0 1px,transparent 1px 3px)}
#stage>*{position:relative}
header{display:flex;align-items:flex-end;justify-content:space-between;gap:48px;padding-bottom:22px;border-bottom:1px solid var(--hairline)}
h1{font-family:'Prata',serif;font-weight:400;font-size:68px;line-height:1;letter-spacing:-.01em}
h1 .thin{color:var(--ink-faint)}
.lede{font-family:'Playfair Display',serif;font-size:23px;line-height:1.4;color:var(--ink-soft);margin-top:14px;max-width:1000px}
.scale{display:flex;flex-direction:column;align-items:flex-end;gap:9px;padding-bottom:4px}
.scale .lbl{font-size:12px;letter-spacing:.07em;text-transform:uppercase;color:var(--ink-faint)}
.scale .pills{display:flex;gap:10px}
.b{display:inline-flex;align-items:baseline;gap:9px;padding:9px 17px;border-radius:999px;border:1px solid transparent;background:#fff;font-size:20px;line-height:1.2;white-space:nowrap}
.b .n{font-weight:500}
.b .c{font-size:15px;color:var(--ink-faint);font-variant-numeric:tabular-nums}
.b.ref{background:var(--basic)}
.b.t2{background:var(--t2)} .b.t3{background:var(--t3)}
#grid{flex:1;display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(2,1fr);gap:26px;margin-top:26px;min-height:0}
.panel{background:rgba(255,255,255,.62);border:1px solid var(--hairline);border-radius:16px;padding:22px 24px 20px;display:flex;flex-direction:column;min-height:0}
.ph{display:flex;align-items:baseline;gap:14px;flex:none}
.ph .tot{font-family:'Prata',serif;font-size:38px;line-height:1}
.ph .tot small{font-family:'Inter',sans-serif;font-size:16px;color:var(--ink-faint);margin-left:7px}
.ph .mix{margin-left:auto;font-size:14px;color:var(--ink-faint)}
.bar{flex:none;display:flex;height:11px;border-radius:6px;overflow:hidden;margin:15px 0 16px;gap:2px}
.bar i{display:block;height:100%}
.bar i.t2{background:var(--t2d)} .bar i.t3{background:var(--t3d)}
.grid{display:flex;flex-wrap:wrap;gap:10px;align-content:flex-start}
.panel .b{font-size:20px;padding:9px 16px}
.panel .b .c{font-size:15px}
footer{display:flex;align-items:center;gap:26px;margin-top:20px;font-size:14px;color:var(--ink-faint)}
footer .sw{display:inline-block;width:16px;height:16px;border-radius:50%;vertical-align:-3px;margin-right:7px;border:1px solid var(--hairline)}
footer .src{margin-left:auto}
@media print{@page{size:1920px 1080px;margin:0}html,body{background:#fff}#stage{transform:none!important;left:0;top:0}}
</style></head>
<body>
<div id="stage">
<header>
 <div>
  <h1>Ten small fish <span class="thin">= 400 stores</span></h1>
  <p class="lede">Six ways to build 400 US stores from ten Tier 2 and Tier 3 brands, each with 12 to 199 stores of its own.</p>
 </div>
 <div class="scale"><span class="lbl">For scale</span><div class="pills" id="ref"></div></div>
</header>
<div id="grid"></div>
<footer>
 <span><span class="sw" style="background:var(--t2);border-color:var(--t2d)"></span>Tier 2</span>
 <span><span class="sw" style="background:var(--t3);border-color:var(--t3d)"></span>Tier 3</span>
 <span class="src">Full-price US stores as shown in the Cyprus Brand Explorer, /*BUILT*/</span>
</footer>
</div>
<script>
var ROWS=/*ROWS*/, REF=/*REF*/, T=/*TARGET*/;
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;')}
document.getElementById('ref').innerHTML=REF.map(function(r){return '<span class="b ref"><span class="n">'+esc(r[0])+'</span><span class="c">'+r[1]+'</span></span>'}).join('');
document.getElementById('grid').innerHTML=ROWS.map(function(row){
  var n2=row.filter(function(x){return x.t===2}).length, n3=row.length-n2;
  var bar=row.map(function(x){return '<i class="t'+x.t+'" style="flex:'+x.s+'" title="'+esc(x.n)+' '+x.s+'"></i>'}).join('');
  var tiles=row.map(function(x){return '<span class="b t'+x.t+'"><span class="n">'+esc(x.n)+'</span><span class="c">'+x.s+'</span></span>'}).join('');
  return '<section class="panel"><div class="ph"><span class="tot">'+T+'<small>stores</small></span><span class="mix">'+n2+' Tier 2 · '+n3+' Tier 3</span></div><div class="bar">'+bar+'</div><div class="grid">'+tiles+'</div></section>';
}).join('');
function fit(){var s=Math.min(innerWidth/1920,innerHeight/1080);var st=document.getElementById('stage');st.style.transform='translate(-50%,-50%) scale('+s+')'}
addEventListener('resize',fit);fit();
</script>
</body></html>
'''

out = HTML.replace('/*ROWS*/', json.dumps(rows, ensure_ascii=False)).replace('/*REF*/', json.dumps(REF)).replace('/*TARGET*/', str(TARGET)) \
          .replace('/*BUILT*/', datetime.date.today().strftime('%-d %B %Y'))
p = os.path.join(ROOT, 'app/sub/small-fish.html')
open(p, 'w', encoding='utf8').write(out)
print(f'{len(rows)} rows of 10, each {TARGET} stores -> {p} {os.path.getsize(p):,} bytes')

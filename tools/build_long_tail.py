#!/usr/bin/env python3
"""Long tail (app/sub/long-tail.html): an unlinked 16:9 page for screenshots. Every Tier 2 and Tier 3 brand ranked by
full-price US stores, one bar each, with the American Eagle and Lululemon store counts drawn as lines for scale.
Counts and tiers come from data/brands_womens, the same record the Explorer builds from; every figure on the page is
computed here from that record.
Run:  python3 tools/build_long_tail.py   (build_womens.py --deploy copies the page to the deploy branch, nothing links to it)"""
import glob, json, os, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEFT_OUT = {"chico's", 'talbots'}                              # left out on request, 21 Dec 2026 (the other four names are not Tier 2 or 3)
REF = [('Lululemon', 382), ('American Eagle', 523)]
TIER = {'premium': 2, 'accessible': 3}
HEAD, TAIL_N = 10, 66                                           # bands: the 10 largest, the 66 smallest (half the brands), the rest between

rows = []
for f in glob.glob(os.path.join(ROOT, 'data/brands_womens/*.json')):
    d = json.load(open(f, encoding='utf8'))
    if d['band'] in TIER and d['doors'].get('n') is not None and d['name'].lower() not in LEFT_OUT:
        rows.append({'n': d['name'], 's': d['doors']['n'], 't': TIER[d['band']]})
rows.sort(key=lambda x: (-x['s'], x['n']))
N = len(rows); TOT = sum(r['s'] for r in rows)
head = sum(r['s'] for r in rows[:HEAD]); tail = sum(r['s'] for r in rows[N - TAIL_N:]); mid = TOT - head - tail
single = sum(1 for r in rows if r['s'] == 1)
med = sorted(r['s'] for r in rows)[N // 2]
stats = {'N': N, 'TOT': TOT, 'head': head, 'mid': mid, 'tail': tail, 'headN': HEAD, 'midN': N - HEAD - TAIL_N, 'tailN': TAIL_N,
         'single': single, 'median': med, 'pct': [round(100 * x / TOT) for x in (head, mid, tail)]}
assert sum(stats['pct']) in (99, 100, 101)

HTML = r'''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>The long tail</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Prata&family=Playfair+Display:wght@400;500&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>
:root{--cream:#F6F4EF;--ink:#1E1E1B;--ink-soft:#4E4C45;--ink-faint:#6B695F;--hairline:#DCD8CC;--green:#123B2B;--t2:#7FA07A;--t3:#7E96B8}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%;background:#E9E6DD}
body{overflow:hidden;font-family:'Inter',sans-serif;-webkit-font-smoothing:antialiased;color:var(--ink)}
#stage{position:absolute;left:50%;top:50%;width:1920px;height:1080px;background:var(--cream);transform-origin:center center;overflow:hidden;
  padding:54px 72px 40px;display:flex;flex-direction:column}
#stage::before{content:"";position:absolute;inset:0;pointer-events:none;opacity:.35;
  background:repeating-linear-gradient(0deg,rgba(43,36,30,.022) 0 1px,transparent 1px 3px),repeating-linear-gradient(90deg,rgba(43,36,30,.018) 0 1px,transparent 1px 3px)}
#stage>*{position:relative}
header{padding-bottom:22px;border-bottom:1px solid var(--hairline)}
h1{font-family:'Prata',serif;font-weight:400;font-size:68px;line-height:1;letter-spacing:-.01em}
h1 .thin{color:var(--ink-faint)}
.lede{font-family:'Playfair Display',serif;font-size:23px;line-height:1.4;color:var(--ink-soft);margin-top:14px;max-width:1500px}
#chart{flex:1;min-height:0;margin-top:14px;display:flex;align-items:center}
svg{display:block}
footer{display:flex;align-items:center;gap:26px;margin-top:12px;font-size:14px;color:var(--ink-faint)}
footer .sw{display:inline-block;width:16px;height:16px;border-radius:50%;vertical-align:-3px;margin-right:7px}
footer .src{margin-left:auto}
@media print{@page{size:1920px 1080px;margin:0}html,body{background:#fff}#stage{transform:none!important;left:0;top:0}}
</style></head>
<body>
<div id="stage">
<header>
 <h1>The long tail <span class="thin">of store counts</span></h1>
 <p class="lede" id="lede"></p>
</header>
<div id="chart"></div>
<footer>
 <span><span class="sw" style="background:var(--t2)"></span>Tier 2</span>
 <span><span class="sw" style="background:var(--t3)"></span>Tier 3</span>
 <span class="src">Full-price US stores per brand, as shown in the Cyprus Brand Explorer, /*BUILT*/. Chico's and Talbots (Tier 2) are left out.</span>
</footer>
</div>
<script>
var R=/*ROWS*/, REF=/*REF*/, S=/*STATS*/;
var NS='http://www.w3.org/2000/svg';
function fmt(n){return n.toString().replace(/\B(?=(\d{3})+(?!\d))/g,',')}
document.getElementById('lede').textContent='Every Tier 2 and Tier 3 brand, ranked by US stores: '+S.N+' brands and '+fmt(S.TOT)+' stores. The ten largest hold '+S.pct[0]+'% of them. The '+S.tailN+' smallest hold '+S.pct[2]+'%, and the median brand has '+S.median+' stores.';
var W=1776,H=740,L=58,Rm=8,T=8,B=46,PW=W-L-Rm,PH=H-T-B,YMAX=560,slot=PW/R.length,bw=slot*0.78,sy=PH/YMAX;
var C={t2:'#7FA07A',t3:'#7E96B8',ink:'#1E1E1B',faint:'#6B695F',line:'#DCD8CC'};
var svg=document.createElementNS(NS,'svg');svg.setAttribute('width',W);svg.setAttribute('height',H);svg.setAttribute('viewBox','0 0 '+W+' '+H);
function el(n,a,txt){var e=document.createElementNS(NS,n);for(var k in a)e.setAttribute(k,a[k]);if(txt!=null)e.textContent=txt;svg.appendChild(e);return e}
function X(i){return L+i*slot}
function Y(v){return T+PH-v*sy}
// bands
el('rect',{x:X(0),y:T,width:S.headN*slot,height:PH,fill:'rgba(18,59,43,.06)'});
el('rect',{x:X(R.length-S.tailN),y:T,width:S.tailN*slot,height:PH,fill:'rgba(70,90,130,.06)'});
// grid and y axis
[0,100,200,300,400,500].forEach(function(v){
  el('line',{x1:L,x2:W-Rm,y1:Y(v),y2:Y(v),stroke:C.line,'stroke-width':v?1:1.5});
  el('text',{x:L-10,y:Y(v)+5,'text-anchor':'end','font-size':14,fill:C.faint,'font-family':'Inter,sans-serif'},v);
});
// bars
R.forEach(function(r,i){
  var h=Math.max(r.s*sy,1.2);
  var b=el('rect',{x:X(i)+(slot-bw)/2,y:Y(0)-h,width:bw,height:h,fill:r.t===2?C.t2:C.t3,rx:1});
  var t=document.createElementNS(NS,'title');t.textContent=r.n+': '+r.s+' stores (Tier '+r.t+')';b.appendChild(t);
});
// reference lines
REF.forEach(function(r){
  el('line',{x1:L,x2:W-Rm,y1:Y(r[1]),y2:Y(r[1]),stroke:C.ink,'stroke-width':1.6,'stroke-dasharray':'7 6',opacity:.75});
  el('text',{x:W-Rm-4,y:Y(r[1])-9,'text-anchor':'end','font-size':19,'font-weight':500,fill:C.ink,'font-family':'Inter,sans-serif'},'One '+r[0]+': '+r[1]+' stores');
});
// band labels
function label(x,y,cap,pct,line1,line2){
  el('text',{x:x,y:y,'font-size':13,'letter-spacing':'1.2','font-weight':600,fill:C.faint,'font-family':'Inter,sans-serif'},cap);
  el('text',{x:x,y:y+54,'font-size':56,fill:C.ink,'font-family':'Prata,serif'},pct+'%');
  el('text',{x:x,y:y+82,'font-size':19,fill:C.ink,'font-family':'Inter,sans-serif'},line1);
  if(line2)el('text',{x:x,y:y+106,'font-size':15,fill:C.faint,'font-family':'Inter,sans-serif'},line2);
}
label(X(0)+10,T+88,'THE '+S.headN+' LARGEST',S.pct[0],fmt(S.head)+' of '+fmt(S.TOT)+' stores','Led by '+R[0].n+' '+R[0].s+', '+R[1].n+' '+R[1].s);
label(X(S.headN)+14,T+250,'THE NEXT '+S.midN,S.pct[1],fmt(S.mid)+' stores',null);
label(X(R.length-S.tailN)+14,T+250,'THE '+S.tailN+' SMALLEST',S.pct[2],fmt(S.tail)+' stores','Half of all brands');
// single-store bracket
var sx0=X(R.length-S.single),sx1=X(R.length),by=Y(0)-52;
el('path',{d:'M'+sx0+' '+(by+10)+' V'+by+' H'+(sx1-2)+' V'+(by+10),fill:'none',stroke:C.ink,'stroke-width':1.4});
el('text',{x:(sx0+sx1)/2,y:by-12,'text-anchor':'middle','font-size':18,'font-weight':500,fill:C.ink,'font-family':'Inter,sans-serif'},S.single+' brands have a single store');
// x axis
[1,10,25,50,75,100,R.length].forEach(function(k){
  el('text',{x:X(k-1)+slot/2,y:Y(0)+22,'text-anchor':'middle','font-size':14,fill:C.faint,'font-family':'Inter,sans-serif'},k);
});
el('text',{x:L+PW/2,y:H-6,'text-anchor':'middle','font-size':14,fill:C.faint,'letter-spacing':'.6','font-family':'Inter,sans-serif'},'BRANDS, RANKED FROM MOST STORES TO FEWEST');
document.getElementById('chart').appendChild(svg);
function fit(){var s=Math.min(innerWidth/1920,innerHeight/1080);document.getElementById('stage').style.transform='translate(-50%,-50%) scale('+s+')'}
addEventListener('resize',fit);fit();
</script>
</body></html>
'''

out = HTML.replace('/*ROWS*/', json.dumps(rows, ensure_ascii=False)).replace('/*REF*/', json.dumps(REF)).replace('/*STATS*/', json.dumps(stats)) \
          .replace('/*BUILT*/', datetime.date.today().strftime('%-d %B %Y'))
p = os.path.join(ROOT, 'app/sub/long-tail.html')
open(p, 'w', encoding='utf8').write(out)
print(f'{N} brands, {TOT} stores; top {HEAD} = {head} ({stats["pct"][0]}%), middle {stats["midN"]} = {mid} ({stats["pct"][1]}%), smallest {TAIL_N} = {tail} ({stats["pct"][2]}%); {single} with one store; median {med} -> {p} {os.path.getsize(p):,} bytes')

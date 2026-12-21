#!/usr/bin/env python3
"""Long tail (app/sub/long-tail.html): an unlinked, interactive page. Every brand on the Cyprus Brand Explorer with more than
4 full-price US stores, ranked by store count, one bar each, coloured by tier. Hover for a brand, filter by tier, search,
switch to a log scale, overlay the cumulative share of stores, raise the minimum store count.
The brands are the Explorer's tiered brands (data in dist/womens_spectrum.html). The Explorer's "Other brands" shops
(Ulta, Sephora, Warby Parker and the rest of that list) have no tier and are not on this page.
Run:  python3 tools/build_womens.py   (refreshes dist/womens_spectrum.html), then  python3 tools/build_long_tail.py
build_womens.py --deploy copies the page to the deploy branch; nothing links to it."""
import json, os, re, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FLOOR = 5                                                      # more than 4 stores
TIERNO = {'Basic': 1, 'Premium': 2, 'Accessible': 3, 'True Luxury': 4, 'Pending': 0}

src = os.path.join(ROOT, 'dist/womens_spectrum.html')
h = open(src, encoding='utf8').read()
W = json.loads(re.search(r'const W = (\{.*?\});\n', h, re.S).group(1))
rows = []
for b in W['brands']:
    if isinstance(b.get('own'), int) and b['own'] >= FLOOR:
        rows.append({'n': b['n'], 's': b['own'], 't': TIERNO[b['band']], 'g': (b.get('sg') or '').strip(), 'm': 1 if b.get('mo') else 0})
rows.sort(key=lambda x: (-x['s'], x['n']))
tiers = {t: sum(1 for r in rows if r['t'] == t) for t in sorted({r['t'] for r in rows})}
print(f"{len(rows)} brands with {FLOOR}+ stores of {len(W['brands'])} on the Explorer; {sum(r['s'] for r in rows):,} stores; by tier {tiers}")

HTML = r'''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>The long tail</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Prata&family=Playfair+Display:wght@400;500&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>
:root{--cream:#F6F4EF;--ink:#1E1E1B;--ink-soft:#4E4C45;--ink-faint:#6B695F;--hairline:#DCD8CC;--green:#123B2B}
*{box-sizing:border-box;margin:0;padding:0}
body{background:var(--cream);color:var(--ink);font-family:'Inter',sans-serif;font-size:14px;line-height:1.5;-webkit-font-smoothing:antialiased;min-height:100vh;display:flex;flex-direction:column}
body::before{content:"";position:fixed;inset:0;pointer-events:none;opacity:.35;
  background:repeating-linear-gradient(0deg,rgba(43,36,30,.022) 0 1px,transparent 1px 3px),repeating-linear-gradient(90deg,rgba(43,36,30,.018) 0 1px,transparent 1px 3px)}
main{position:relative;flex:1;display:flex;flex-direction:column;min-height:100vh;padding:30px 48px 14px;max-width:2000px;width:100%;margin:0 auto}
header{display:flex;gap:40px;align-items:flex-end;justify-content:space-between;flex-wrap:wrap;padding-bottom:16px;border-bottom:1px solid var(--hairline)}
h1{font-family:'Prata',serif;font-weight:400;font-size:clamp(34px,4vw,54px);line-height:1;letter-spacing:-.01em}
h1 .thin{color:var(--ink-faint)}
.lede{font-family:'Playfair Display',serif;font-size:clamp(15px,1.3vw,19px);line-height:1.4;color:var(--ink-soft);margin-top:10px;max-width:980px}
.stats{display:flex;gap:26px;flex-wrap:wrap}
.stat b{display:block;font-family:'Prata',serif;font-weight:400;font-size:clamp(24px,2.4vw,34px);line-height:1.05}
.stat span{font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:var(--ink-faint)}
.controls{display:flex;gap:18px 26px;flex-wrap:wrap;align-items:center;margin:14px 0 4px}
.chips{display:flex;gap:6px;flex-wrap:wrap;align-items:center}
.lbl{font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:var(--ink-faint);margin-right:2px}
.chip{display:inline-flex;align-items:center;gap:7px;padding:6px 13px;border:1px solid var(--hairline);border-radius:999px;background:transparent;font:inherit;font-size:13px;font-weight:500;color:var(--ink-soft);cursor:pointer}
.chip i{width:11px;height:11px;border-radius:50%;display:inline-block}
.chip small{font-size:11px;color:var(--ink-faint);font-weight:400}
.chip.on{background:#fff;border-color:var(--ink);color:var(--ink)}
.chip:not(.on){opacity:.55}
.chip:hover{border-color:var(--ink)}
.seg{display:inline-flex;border:1px solid var(--hairline);border-radius:999px;overflow:hidden}
.seg button{padding:6px 14px;border:0;background:transparent;font:inherit;font-size:13px;font-weight:500;color:var(--ink-soft);cursor:pointer}
.seg button.on{background:var(--green);color:#fff}
.ck{display:inline-flex;gap:7px;align-items:center;font-size:13px;color:var(--ink-soft);cursor:pointer}
.ck input{accent-color:var(--green)}
.rng{display:inline-flex;gap:9px;align-items:center;font-size:13px;color:var(--ink-soft)}
.rng input{width:130px;accent-color:var(--green)}
.rng b{min-width:22px;color:var(--ink)}
.sr input{padding:7px 14px;border:1px solid var(--hairline);border-radius:999px;background:#fff;font:inherit;font-size:13px;width:210px}
#matches{font-size:12.5px;color:var(--ink-faint);min-height:19px;margin:2px 0 0}
#matches b{color:var(--ink);font-weight:600}
#chart{position:relative;flex:1 1 0;min-height:360px}
#chart svg{position:absolute;left:0;top:0;width:100%;height:100%;display:block}
#tip{position:absolute;pointer-events:none;background:#fff;border:1px solid var(--hairline);border-radius:10px;padding:9px 13px;font-size:13px;line-height:1.45;box-shadow:0 6px 22px rgba(30,30,27,.12);display:none;z-index:5;white-space:nowrap}
#tip b{font-size:14.5px}
#tip .sub{color:var(--ink-faint);font-size:12px}
footer{font-size:12px;color:var(--ink-faint);margin-top:8px;line-height:1.5}
</style></head>
<body>
<main>
<header>
 <div>
  <h1>The long tail <span class="thin">of store counts</span></h1>
  <p class="lede" id="lede"></p>
 </div>
 <div class="stats" id="stats"></div>
</header>
<div class="controls">
 <div class="chips" id="tiers"><span class="lbl">Tiers</span></div>
 <div class="chips"><span class="lbl">Scale</span><span class="seg" id="scale"><button data-v="lin" class="on">Linear</button><button data-v="log">Log</button></span></div>
 <label class="ck"><input type="checkbox" id="cum"> Cumulative share of stores</label>
 <label class="rng"><span class="lbl">Minimum stores</span><input type="range" id="min" min="5" max="100" step="1" value="5"><b id="minv">5</b></label>
 <span class="sr"><input id="q" type="search" placeholder="Find a brand" autocomplete="off"></span>
</div>
<div id="matches"></div>
<div id="chart"><div id="tip"></div></div>
<footer>Full-price US stores per brand, as shown in the Cyprus Brand Explorer, /*BUILT*/. Brands with 5 or more stores, tiered brands only: Ulta, Sephora, Warby Parker and the other untiered shops are not on this page. Tier 1 is mass market; Tier 4 is the luxury houses.</footer>
</main>
<script>
var ALL=/*ROWS*/;
var TN={1:'Tier 1',2:'Tier 2',3:'Tier 3',4:'Tier 4',0:'Unscored'};
var TC={1:'#BBA766',2:'#7FA07A',3:'#7E96B8',4:'#A9788A',0:'#A8A59A'};
var NS='http://www.w3.org/2000/svg';
var st={tiers:{},scale:'lin',cum:false,min:5,q:''};
var present=[];ALL.forEach(function(r){if(present.indexOf(r.t)<0)present.push(r.t)});present.sort();
present.forEach(function(t){st.tiers[t]=true});
function fmt(n){return String(n).replace(/\B(?=(\d{3})+(?!\d))/g,',')}
function pct(x){return Math.round(100*x)}
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;')}
var tw=document.getElementById('tiers');
present.forEach(function(t){
  var n=ALL.filter(function(r){return r.t===t}).length;
  var b=document.createElement('button');b.className='chip on';b.dataset.t=t;
  b.innerHTML='<i style="background:'+TC[t]+'"></i>'+TN[t]+' <small>'+n+'</small>';
  b.onclick=function(){st.tiers[t]=!st.tiers[t];b.classList.toggle('on',st.tiers[t]);draw()};
  tw.appendChild(b);
});
document.querySelectorAll('#scale button').forEach(function(b){b.onclick=function(){st.scale=b.dataset.v;document.querySelectorAll('#scale button').forEach(function(x){x.classList.toggle('on',x===b)});draw()}});
document.getElementById('cum').onchange=function(){st.cum=this.checked;draw()};
document.getElementById('min').oninput=function(){st.min=+this.value;document.getElementById('minv').textContent=this.value;draw()};
document.getElementById('q').oninput=function(){st.q=this.value.trim().toLowerCase();draw()};

var G={};
function draw(){
  var box=document.getElementById('chart');
  var W=Math.max(520,box.clientWidth),H=Math.max(360,box.clientHeight);
  var R=ALL.filter(function(r){return st.tiers[r.t]&&r.s>=st.min});
  var N=R.length,TOT=R.reduce(function(a,r){return a+r.s},0);
  var sEl=document.getElementById('stats'),lede=document.getElementById('lede');
  if(!N){sEl.innerHTML='';lede.textContent='No brands match these filters.';var o=box.querySelector('svg');if(o)o.remove();G={n:0};return}
  var top=Math.min(10,N),halfN=Math.floor(N/2);
  var head=R.slice(0,top).reduce(function(a,r){return a+r.s},0);
  var tail=R.slice(N-halfN).reduce(function(a,r){return a+r.s},0);
  var med=R.map(function(r){return r.s}).sort(function(a,b){return a-b})[Math.floor(N/2)];
  sEl.innerHTML=[[N,'brands'],[fmt(TOT),'stores'],[pct(head/TOT)+'%','held by the top '+top],[pct(tail/TOT)+'%','held by the smaller half'],[med,'median brand']].map(function(x){return '<div class="stat"><b>'+x[0]+'</b><span>'+x[1]+'</span></div>'}).join('');
  lede.textContent='Every Explorer brand with '+(st.min>5?st.min+' or more':'more than 4')+' US stores, ranked from most to fewest. The ten largest hold '+pct(head/TOT)+'% of the stores shown, and the smaller half of the brands hold '+pct(tail/TOT)+'%.';
  var L=58,Rt=st.cum?54:12,T=12,B=40,PW=W-L-Rt,PH=H-T-B,slot=PW/N,bw=Math.max(1.4,slot*0.78);
  var maxv=R[0].s,minv=R[N-1].s,Y,ticks,yb;
  if(st.scale==='lin'){
    var step=maxv>400?100:maxv>200?50:maxv>80?20:10,ymax=Math.ceil(maxv*1.04/step)*step;
    Y=function(v){return T+PH-v/ymax*PH};ticks=[];for(var v=0;v<=ymax;v+=step)ticks.push(v);yb=0;
  }else{
    var ymin=Math.max(1,Math.floor(minv*0.8)),ymax2=maxv*1.25,lo=Math.log(ymin),hi=Math.log(ymax2);
    Y=function(v){return T+PH-(Math.log(v)-lo)/(hi-lo)*PH};
    ticks=[1,2,5,10,20,50,100,200,500,1000].filter(function(v){return v>=ymin&&v<=ymax2});yb=ymin;
  }
  var X=function(i){return L+i*slot};
  var svg=document.createElementNS(NS,'svg');svg.setAttribute('viewBox','0 0 '+W+' '+H);svg.setAttribute('preserveAspectRatio','none');
  var old=box.querySelector('svg');if(old)old.remove();box.insertBefore(svg,box.firstChild);
  function el(n,a,txt){var e=document.createElementNS(NS,n);for(var k in a)e.setAttribute(k,a[k]);if(txt!=null)e.textContent=txt;svg.appendChild(e);return e}
  var F="Inter,sans-serif";
  if(halfN>=2){el('rect',{x:X(N-halfN),y:T,width:halfN*slot,height:PH,fill:'rgba(70,90,130,.06)'});
    el('text',{x:X(N-halfN)+10,y:T+PH-Math.min(PH*0.25,70),'font-size':13,'font-weight':600,'letter-spacing':'1.1',fill:'#6B695F','font-family':F},'THE SMALLER HALF: '+pct(tail/TOT)+'% OF STORES')}
  ticks.forEach(function(v){
    el('line',{x1:L,x2:W-Rt,y1:Y(v),y2:Y(v),stroke:'#DCD8CC','stroke-width':1});
    el('text',{x:L-9,y:Y(v)+4,'text-anchor':'end','font-size':12,fill:'#6B695F','font-family':F},v);
  });
  el('line',{x1:L,x2:W-Rt,y1:T+PH,y2:T+PH,stroke:'#C9C4B6','stroke-width':1.5});
  var q=st.q,hit=[],base=Y(yb);
  var bars=R.map(function(r,i){
    var m=q&&r.n.toLowerCase().indexOf(q)>=0;if(m)hit.push(i);
    var y=Y(r.s);
    return el('rect',{x:X(i)+(slot-bw)/2,y:y,width:bw,height:Math.max(base-y,1.2),fill:TC[r.t],rx:1,opacity:q&&!m?.22:1});
  });
  if(st.cum){
    var c=0,pts=R.map(function(r,i){c+=r.s;return [X(i)+slot/2,T+PH-(c/TOT)*PH]});
    el('path',{d:'M'+pts.map(function(p){return p[0].toFixed(1)+' '+p[1].toFixed(1)}).join(' L'),fill:'none',stroke:'#1E1E1B','stroke-width':2,opacity:.8});
    [0,25,50,75,100].forEach(function(p){el('text',{x:W-Rt+8,y:T+PH-p/100*PH+4,'font-size':12,fill:'#1E1E1B','font-family':F},p+'%')});
  }
  var idx=q?hit.slice(0,8):(st.scale==='lin'?R.slice(0,Math.min(10,N)).map(function(_,i){return i}):[]);
  var lastY=-99,lastX=-99,lastW=0;
  idx.forEach(function(i){
    var r=R[i],bx=X(i)+slot/2,topY=Y(r.s),ly=Math.max(T+13,topY-9);
    var t=el('text',{x:bx-2,y:ly,'font-size':13,'font-weight':500,fill:'#1E1E1B','font-family':F},r.n+' '+r.s);
    var len=t.getComputedTextLength();
    if(bx-2+len>W-Rt-2)t.setAttribute('x',W-Rt-2-len);
    var x0=+t.getAttribute('x');
    if(x0<lastX+lastW+4&&Math.abs(ly-lastY)<17){ly=lastY+17;t.setAttribute('y',ly)}
    if(topY-ly>12)el('line',{x1:bx,x2:bx,y1:ly+4,y2:topY-1,stroke:'#1E1E1B','stroke-width':1,opacity:.55});
    lastY=ly;lastX=x0;lastW=len;
    if(q)bars[i].setAttribute('stroke','#1E1E1B');
  });
  var xt=[1,10,25,50,100,150,200,250,300].filter(function(k){return k<=N});if(xt.indexOf(N)<0&&N-xt[xt.length-1]>N*0.06)xt.push(N);
  xt.forEach(function(k){el('text',{x:X(k-1)+slot/2,y:T+PH+19,'text-anchor':'middle','font-size':12,fill:'#6B695F','font-family':F},k)});
  el('text',{x:L+PW/2,y:H-5,'text-anchor':'middle','font-size':12,'letter-spacing':'.7',fill:'#6B695F','font-family':F},'BRANDS, RANKED FROM MOST STORES TO FEWEST');
  var cur=el('rect',{x:0,y:T,width:Math.max(slot,2),height:PH,fill:'rgba(30,30,27,.07)',visibility:'hidden'});
  G={n:N,R:R,L:L,slot:slot,PW:PW,T:T,PH:PH,TOT:TOT,svg:svg,cur:cur,W:W,H:H};
  var mt=document.getElementById('matches');
  mt.innerHTML=!q?'':(hit.length?hit.slice(0,6).map(function(i){return '<b>'+esc(R[i].n)+'</b> #'+(i+1)+', '+R[i].s+' stores'}).join(' · ')+(hit.length>6?' · +'+(hit.length-6)+' more':''):'No brand with that name in this view.');
}
var chart=document.getElementById('chart'),tip=document.getElementById('tip');
chart.addEventListener('mousemove',function(e){
  if(!G.n){return}
  var bb=G.svg.getBoundingClientRect(),x=(e.clientX-bb.left)*(G.W/bb.width),y=(e.clientY-bb.top)*(G.H/bb.height);
  var i=Math.floor((x-G.L)/G.slot);
  if(i<0||i>=G.n||y<G.T||y>G.T+G.PH){tip.style.display='none';G.cur.setAttribute('visibility','hidden');return}
  var r=G.R[i],c=0;for(var k=0;k<=i;k++)c+=G.R[k].s;
  tip.innerHTML='<b>'+esc(r.n)+'</b><br>'+r.s+' stores · #'+(i+1)+' of '+G.n+'<br><span class="sub">'+TN[r.t]+(r.g?' · '+esc(r.g):'')+(r.m?' · men\u2019s map brand':'')+'<br>Brands #1 to #'+(i+1)+' hold '+pct(c/G.TOT)+'% of stores</span>';
  tip.style.display='block';
  var cr=chart.getBoundingClientRect(),tx=e.clientX-cr.left+16,ty=e.clientY-cr.top+16;
  if(tx+tip.offsetWidth>cr.width-6)tx=e.clientX-cr.left-tip.offsetWidth-16;
  if(ty+tip.offsetHeight>cr.height-6)ty=e.clientY-cr.top-tip.offsetHeight-16;
  tip.style.left=tx+'px';tip.style.top=ty+'px';
  G.cur.setAttribute('x',G.L+i*G.slot);G.cur.setAttribute('visibility','visible');
});
chart.addEventListener('mouseleave',function(){tip.style.display='none';if(G.cur)G.cur.setAttribute('visibility','hidden')});
addEventListener('resize',draw);
draw();
</script>
</body></html>
'''

out = HTML.replace('/*ROWS*/', json.dumps(rows, ensure_ascii=False, separators=(',', ':'))).replace('/*BUILT*/', datetime.date.today().strftime('%-d %B %Y'))
p = os.path.join(ROOT, 'app/sub/long-tail.html')
open(p, 'w', encoding='utf8').write(out)
print(f'-> {p} {os.path.getsize(p):,} bytes')

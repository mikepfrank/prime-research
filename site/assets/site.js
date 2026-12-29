'use strict';
const $=id=>document.getElementById(id);
const {primes,series}=sampleData;
const prime=n=>primes.includes(n);
const teal='#007469', rust='#b65024', muted='#dce4dc';
const line=(x,y,u,v,col,thick=1,attr='')=>`<line x1="${x}" y1="${y}" x2="${u}" y2="${v}" stroke="${col}" stroke-width="${thick}" ${attr}/>`;
const label=(x,y,t,attr='')=>`<text x="${x}" y="${y}" text-anchor="middle" ${attr}>${t}</text>`;
const circle=(x,y,r,c,s='none',w=0)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}" stroke="${s}" stroke-width="${w}"/>`;
function drawWheel(){
 let s='';
 for(const r of [69,75,101,127,153,179,205,216])s+=circle(0,0,r,'none','#cbd6cc',.7);
 for(let i=0;i<150;i++){
   const n=101+i,p=prime(n);
   s+=`<g transform="rotate(${2.4*i})"><title>${n} · ${p?'prime':'composite'} · survives ${series.filter(r=>r.scores[i]!=null).length} of 5 sieves</title>`;
   s+=line(0,-208,0,n%5===0?-216:-211,'#799189',.9);
   for(let j=0;j<5;j++){
      const r=194-26*j,live=series[j].scores[i]!=null,width=live?Math.min(5.7,.031*r):.85;
      s+=line(0,-r-9,0,-r+9,live?(p?teal:rust):muted,width);
   }
   if(p)s+=circle(0,-69,1.8,teal);
   s+='</g>';
   if(n%10===0){
     const a=i*Math.PI/75;
     s+=label(230*Math.sin(a),-230*Math.cos(a)+4,n);
   }
 }
 s+=label(0,6,'28','class="middle"')+label(0,28,'PRIMES','class="kind"');
 $('radial').innerHTML='<svg viewBox="-248 -248 496 496" role="img" aria-label="Circular sieve chart of integers 101 to 250 clockwise. Outer to inner rings use moduli 1, 2, 6, 30 and 210. All 28 primes survive.">'+s+'</svg>';
}
let data=series[2],chosen=127,active=[],threshold=.75,plotGeom;
const mods=$('mods');
for(const row of series){
 const button=document.createElement('button');
 button.textContent=row.w;
 button.onclick=()=>{data=row;refresh()};
 mods.appendChild(button);
}
function refresh(){
 threshold=Number($('threshold').value);
 $('out').textContent=threshold.toFixed(2);
 series.forEach((r,i)=>mods.children[i].setAttribute('aria-pressed',String(r===data)));
 active=data.scores.map((v,i)=>v===null?null:i+101).filter(Boolean);
 const hits=active.filter(n=>data.scores[n-101]>threshold);
 const miss=primes.filter(n=>!hits.includes(n)),fp=hits.filter(n=>!prime(n));
 if(!active.includes(chosen))chosen=active[0];
 $('stats').innerHTML=[[active.length,'candidates'],[data.cap,'positive zeros'],[28-miss.length+' / 28','primes found'],[fp.length,'false positives']].map(([n,t])=>`<div><strong>${n}</strong>${t}</div>`).join('');
 const list=xs=>xs.slice(0,6).join(', ')+(xs.length>6?' and '+(xs.length-6)+' more':'');
 $('outcome').textContent=(miss.length?'Missed '+list(miss)+'. ':'Found all 28 primes. ')+(fp.length?'Composites above the threshold include '+list(fp)+'.':'No composite crossed the threshold.');
 drawChart();
}
function drawChart(){
 const plot=$('plot'),w=plot.clientWidth,h=plot.clientHeight,left=33,right=w-13;
 if(!w)return;
 plot.setAttribute('viewBox',`0 0 ${w} ${h}`);
 const x=n=>left+(n-100)*(right-left)/150;
 const low=Math.min(-.15,...active.map(n=>data.scores[n-101]-.08));
 const high=Math.max(1.26,...active.map(n=>data.scores[n-101]+.09));
 const y=v=>14+(high-v)*(h-42)/(high-low);
 plotGeom={left,right};
 let s='';
 for(let i=Math.ceil(low*4);i<=high*4;i++){
    s+=line(left,y(i/4),right,y(i/4),muted)+label(14,y(i/4)+4,i/4);
 }
 for(let n=100;n<=250;n+=w<530?50:25)s+=label(x(n),h-5,n);
 s+=line(left,y(threshold),right,y(threshold),'#465c58',1.2,'stroke-dasharray="5 4"');
 for(const n of active){
   const yes=prime(n),v=data.scores[n-101],r=w<500?2.65:3.9;
   if(n===chosen)s+=line(x(n),8,x(n),h-24,'#9bb1aa',1,'stroke-dasharray="2 3"')+circle(x(n),y(v),r+4,'none','#142d2c',1.4);
   s+=yes?circle(x(n),y(v),r,teal):`<rect x="${x(n)-r*.85}" y="${y(v)-r*.85}" width="${1.7*r}" height="${1.7*r}" fill="${rust}"/>`;
 }
 plot.innerHTML=s;
 const score=data.scores[chosen-101];
 $('readout').textContent=chosen+' · '+(prime(chosen)?'Prime':'Composite')+' · Score '+score.toFixed(4)+' · '+data.counts[chosen-101]+' zeros · '+((score>threshold)===prime(chosen)?'Correct':'Misclassified');
}
function selectPoint(ev){
 if(!plotGeom)return;
 const {left,right}=plotGeom,n=100+150*(ev.clientX-$('plot').getBoundingClientRect().left-left)/(right-left);
 const near=active.reduce((a,b)=>Math.abs(a-n)<=Math.abs(b-n)?a:b);
 if(near!==chosen){chosen=near;drawChart()}
}
$('plot').addEventListener('pointermove',e=>{if(e.pointerType==='mouse')selectPoint(e)});
$('plot').addEventListener('click',selectPoint);
for(const [id,d] of [['prev',-1],['next',1]])$(id).onclick=()=>{chosen=active[(active.indexOf(chosen)+d+active.length)%active.length];drawChart()};
$('threshold').addEventListener('input',refresh);
$('reset').onclick=()=>{chosen=127;data=series[2];$('threshold').value=.75;refresh()};
document.body.classList.add('ready');
drawWheel();refresh();
window.addEventListener('resize',drawChart);

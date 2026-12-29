#!/usr/bin/env node
/* node smoke.js /path/to/site
 * Dependency-free smoke checks for a trusted local site. A mock DOM cannot
 * test actual visual layout, browser accessibility or Netlify response headers.
 * node:vm is NOT a sandbox for running untrusted code.
 */
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const root = path.resolve(process.argv[2] || '.');
const read = p => fs.readFileSync(path.join(root,p),'utf8');
const html = read('index.html');
const ids = Array.from(html.matchAll(/\bid=["']([^"']+)["']/gi), m=>m[1]);
assert.equal(ids.length,new Set(ids).size,'duplicate ID');
let refs = 0;
function check(ref,dir='.') {
  if (/^(?:https?:|\/\/|mailto:)/i.test(ref)) throw Error('Unexpected external link/asset: '+ref);
  if (/^data:/i.test(ref)) return;
  if(ref.startsWith('#')) assert(ids.includes(ref.slice(1)), 'bad fragment '+ref);
  else {
    const p = path.resolve(root,dir,decodeURIComponent(ref.split(/[?#]/)[0]));
    assert(p.startsWith(root+path.sep),'nonportable reference: '+ref);
    const st=fs.statSync(p);
    assert(st.isFile() && st.size>0,'not a nonempty file: '+ref);
  }
  refs++;
}
for(const m of html.matchAll(/\b(?:src|href)=["']([^"']+)["']/gi)) {
  check(m[1]);
  if(m[1].endsWith('.css')) for(const u of read(m[1]).matchAll(/url\(\s*["']?([^"')]+)["']?\s*\)/g)) check(u[1],path.dirname(m[1]));
}
console.log('PASS: '+refs+' offline assets, links and anchor targets.');
class Element {
  constructor() {
    this.children=[]; this.attrs={}; this.events={};
    this.classList=new Set(); this.clientWidth=980; this.clientHeight=320;
  }
  appendChild(child) { this.children.push(child); }
  setAttribute(key,val) { this.attrs[key]=String(val); }
  getBoundingClientRect() { return {left:19,width:this.clientWidth}; }
  addEventListener(name,fn) { (this.events[name]??=[]).push(fn); }
  emit(name,obj={}) { for(const fn of this.events[name]||[]) fn(obj); }
}
const el=Object.fromEntries(ids.map(id=>[id,new Element()]));
const slider = html.match(/<input[^>]*\bid="threshold"[^>]*>/)[0];
const value = attr=>Number(slider.match(new RegExp(attr+'="([^"]+)"'))[1]);
el.threshold.value=String(value('value'));
assert.deepEqual(['min','max','step','value'].map(value),[0,1.1,0.01,0.75]);
const window = new Element();
const doc = {body:el.top, getElementById:id=>el[id]||null, createElement:()=>new Element()};
const scope = vm.createContext({document:doc,window,console});
for(const m of html.matchAll(/<script[^>]*\bsrc="([^"]+)"[^>]*>/gi))
  vm.runInContext(read(m[1]),scope,{filename:m[1],timeout:2000});
assert(doc.body.classList.has('ready'));
const data=JSON.parse(vm.runInContext('JSON.stringify(sampleData)',scope));
const moduli=[1,2,6,30,210], caps=[518,230,145,113,96], sizes=[150,75,50,40,35];
const numbers=Array.from({length:150},(_,i)=>101+i);
const prime=n=>{for(let d=2;d*d<=n;d++) if(n%d===0)return false;return n>=2};
const gcd=(a,b)=>b?gcd(b,a%b):a;
assert.deepEqual(data.primes,numbers.filter(prime));
assert.deepEqual(data.series.map(r=>r.w),moduli);
assert.deepEqual(el.mods.children.map(b=>Number(b.textContent)),moduli);
assert.equal((el.radial.innerHTML.match(/<title>/g)||[]).length,150);
assert(!/NaN|undefined|Infinity/.test(el.radial.innerHTML));
const table = read('files/scores.csv').trim().split(/\r?\n/).slice(1).map(l=>l.split(','));
assert.equal(table.length,750);
const rows=new Map(table.map(r=>[r[0]+','+r[1],r]));
const stats=()=>Array.from(el.stats.innerHTML.matchAll(/<strong>(.*?)<\/strong>/g), m=>m[1]);
function pressed(w) {
  assert.deepEqual(el.mods.children.map(b=>b.attrs['aria-pressed']),moduli.map(x=>String(x===w)));
}
function readout(n,r,t) {
  const v=r.scores[n-101], correct=(v>t)===prime(n);
  assert.equal(el.readout.textContent, n+' · '+(prime(n)?'Prime':'Composite')+' · Score '+v.toFixed(4)+' · '+r.counts[n-101]+' zeros · '+(correct?'Correct':'Misclassified'));
}
function initial() {
  pressed(6); assert.equal(el.out.textContent,'0.75');
  assert.deepEqual(stats(),['50','145','28 / 28','0']); readout(127,data.series[2],.75);
}
initial();
for(const [i,r] of data.series.entries()) {
  el.mods.children[i].onclick(); pressed(r.w);
  const active=numbers.filter(n=>gcd(n,r.w)===1);
  assert.equal(active.length,sizes[i]); assert.equal(r.cap,caps[i]);
  for(const n of numbers) {
    const row=rows.get(r.w+','+n), live=active.includes(n), v=r.scores[n-101];
    assert(row);
    assert.equal(+row[2],+prime(n)); assert.equal(+row[3],+live);
    assert.equal(v,live?Number(row[4]):null);
    assert.equal(+row[5],+(live&&v>.75));
    if(live) assert.equal(+row[6],r.counts[n-101]); else assert.equal(+row[6],0);
  }
  for(let step=0;step<=110;step++) {
    const t=step/100;
    el.threshold.value=String(t); el.threshold.emit('input');
    const hits=active.filter(n=>r.scores[n-101]>t);
    const tp=hits.filter(prime).length;
    assert.equal(el.out.textContent,t.toFixed(2));
    assert.deepEqual(stats(),[String(active.length),String(r.cap),tp+' / 28',String(hits.length-tp)]);
    if(step===75) {
      assert.equal(tp,r.w===210?26:28); assert.equal(hits.length,tp);
      if(r.w===210)assert.match(el.outcome.textContent,/107, 193/);
    }
    if(step===62&&r.w===210)assert.deepEqual(hits,data.primes);
    assert(!/NaN|Infinity|undefined/.test(el.plot.innerHTML));
    assert.equal((el.plot.innerHTML.match(/<(?:circle|rect) /g)||[]).length,active.length+1);
  }
  for(const w of [320,980]) {
    el.plot.clientWidth=w; window.emit('resize');
    assert.equal(el.plot.attrs.viewBox,'0 0 '+w+' 320');
    const x=n=>19+33+(n-100)*(w-46)/150;
    el.plot.emit('click',{clientX:x(active[0])}); readout(active[0],r,1.1);
    el.prev.onclick(); readout(active.at(-1),r,1.1);
    for(const n of active) { el.next.onclick(); readout(n,r,1.1); }
    el.plot.emit('pointermove',{clientX:x(101),pointerType:'touch'}); readout(active.at(-1),r,1.1);
    el.plot.emit('pointermove',{clientX:x(101),pointerType:'mouse'}); readout(101,r,1.1);
  }
  el.reset.onclick(); initial();
}
el.mods.children[0].onclick();
el.plot.emit('click',{clientX:19+33+2*(980-46)/150}); readout(102,data.series[0],.75);
el.mods.children[4].onclick(); readout(101,data.series[4],.75);
el.reset.onclick(); initial();
console.log('PASS: 750 CSV rows, all 555 modulus/threshold combinations, wheel and score marks, controls, wraparound, pointer and click selection, selection fallback, reset, two simulated widths.');

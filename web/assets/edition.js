'use strict';
(() => {
  const id = s => document.getElementById(s);
  const data = window.primeData, rows = data.rows, runs = data.runs;
  const palette = {prime:'#007469',power:'#b44b20',other:'#a7b9ad'};
  const group = n => rows[n][0]===1 ? 'prime' : rows[n][0]===0 ? 'other' : 'power';
  const names = {prime:'Prime',power:'Higher power',other:'Composite'};
  const type = n => names[group(n)];
  const fmt = x => Number(x).toFixed(3);
  const line = (x,y,u,v,col,sw=1,extra='') => `<line x1="${x}" y1="${y}" x2="${u}" y2="${v}" stroke="${col}" stroke-width="${sw}" ${extra}/>`;
  const circle = (x,y,r,fill,extra='') => `<circle cx="${x}" cy="${y}" r="${r}" fill="${fill}" ${extra}/>`;
  const label = (x,y,t,extra='',anchor='middle') => `<text x="${x}" y="${y}" text-anchor="${anchor}" ${extra}>${t}</text>`;

  // Addresses bookmarked on the first site still reach its original controls.
  function oldExperiment() {
    if (location.hash === '#experiment') location.replace('original.html#experiment');
  }
  oldExperiment();
  window.addEventListener('hashchange', oldExperiment);

  const wheel = id('wheel'), tau = 2*Math.PI;
  function wheelPlot() {
    let art = '';
    const coord = (r,x) => [fmt(r*Math.sin(x)),fmt(-r*Math.cos(x))].join(' ');
    for (let i=0;i<=10;i++) {
      art += circle(0,0,68+14.5*i,'none','stroke="#d5dfd3" stroke-width=".7"');
    }
    for (let i=0;i<50;i++) {
      const theta = (i+.5)*tau/50;
      const px = Math.sin(theta), py=-Math.cos(theta);
      const major = (i+1)%5===0;
      const radius = major ? 224 : 220;
      art += line(216*px,216*py,radius*px,radius*py,major?'#577870':'#91a89a',major?1.2:.8);
      if (major) art+=label(238*px,238*py+4,451+i);
    }
    for (let n=2;n<=500;n++) {
      const i=(n-1)%50, j=Math.floor((n-1)/50), theta=(i+.5)*tau/50;
      const R=75.25+j*14.5, kind=group(n), col=palette[kind];
      const live=kind!=='other', length=live?5.95:4.4;
      const delta=live?tau*.36/50:1.04/R;
      const path='M'+coord(R-length,theta-delta)+' A '+(R-length)+' '+(R-length)+' 0 0 1 '+coord(R-length,theta+delta)+' L '+coord(R+length,theta+delta)+' A '+(R+length)+' '+(R+length)+' 0 0 0 '+coord(R+length,theta-delta)+' Z';
      art+='<path d="'+path+'" fill="'+col+'"/>';
    }
    art += circle(0,0,56.5,'none','stroke="#bdd0c4" stroke-width=".85"');
    art += label(0,4,95,'id="dial-number" class="dial-number"');
    art += label(0,27,'PRIMES','id="dial-name" class="dial-name"');
    art += '<g id="spot" style="display:none">'+circle(0,0,9,'none','stroke="#173933" stroke-width="1.7"')+'</g>';
    wheel.innerHTML=art;
  }
  function wheelIndex(e) {
    const rect=wheel.getBoundingClientRect(), x=502*((e.clientX-rect.left)/rect.width-.5);
    const y=502*((e.clientY-rect.top)/rect.height-.5);
    const ring=Math.floor((Math.hypot(x,y)-68)/14.5);
    const angle=(Math.atan2(x,-y)+tau)%tau;
    const n=ring*50+1+Math.floor(50*angle/tau);
    return n>=2 && n<=500 ? n : 0;
  }
  function wheelSelect(n) {
    id('dial-number').textContent=n||95;
    id('dial-name').textContent=n ? (group(n)==='power'?'POWER':type(n).toUpperCase()) : 'PRIMES';
    id('spot').style.display=n?'':'none';
    if (n) {
      const R=75.25+14.5*Math.floor((n-1)/50), a=((n-1)%50+.5)*tau/50;
      id('spot').setAttribute('transform','translate('+fmt(R*Math.sin(a))+' '+fmt(-R*Math.cos(a))+')');
    }
  }
  wheel.addEventListener('pointermove',e=>{if(e.pointerType==='mouse') wheelSelect(wheelIndex(e))});
  wheel.addEventListener('pointerleave',()=>wheelSelect(0));
  function resultTarget(){
    return window.matchMedia('(max-width:760px)').matches ? '#proof' : '#table';
  }
  wheel.addEventListener('click',e=>{const n=wheelIndex(e);if(n) {choose(n);location.hash=resultTarget();}});

  const panel=id('numbers'), pages=id('pages'), field=id('jump');
  let current=348, range=-1;
  const rangeButtons=Array.from({length:5},(_,i)=>{
    const el=document.createElement('button');
    el.textContent=(i?100*i+1:2)+'–'+(100*i+100);
    el.setAttribute('aria-controls','numbers');
    el.addEventListener('click',()=>choose(Math.max(2,100*i+(current-1)%100+1)));
    pages.appendChild(el);
    return el;
  });
  function makeGrid(i) {
    range=i;
    rangeButtons.forEach((button,k)=>button.setAttribute('aria-pressed',String(k===i)));
    let html='';
    for(let j=0;j<10;j++){
      html+='<div role="row">';
      for(let k=0;k<10;k++) {
        const n=100*i+10*j+k+1;
        html+='<div role="gridcell">';
        if(n>1) html+='<button type="button" tabindex="-1" data-n="'+n+'" class="'+group(n)+'" aria-label="'+n+', '+type(n)+'">'+n+'</button>';
        html+='</div>';
      }
      html+='</div>';
    }
    panel.innerHTML=html;
  }
  // Convert a 12-place decimal endpoint to six places with directed rounding.
  function endpoint(s,upper){
    const raw=BigInt(s.replace('.','')), unit=1000000n;
    let value=raw/unit;
    if(raw%unit!==0n){if(upper&&raw>0n)value++;if(!upper&&raw<0n)value--}
    const digits=(value<0n?-value:value).toString().padStart(7,'0');
    return (value<0n?'−':'')+digits.slice(0,-6)+'.'+digits.slice(-6);
  }
  function choose(n,focus=false) {
    if(!Number.isInteger(n)||n<2||n>500)return;
    const i=Math.floor((n-1)/100);
    if(i!==range)makeGrid(i);
    const old=panel.querySelector('[aria-current=true]');
    if(old){old.removeAttribute('aria-current');old.tabIndex=-1}
    current=n;
    field.value=String(n);
    const active=panel.querySelector('[data-n="'+n+'"]');
    active.setAttribute('aria-current','true');active.tabIndex=0;
    if(focus){active.focus({preventScroll:true});active.scrollIntoView({block:'nearest'})}
    id('back').disabled=n===2;id('forward').disabled=n===500;
    document.querySelectorAll('[data-jump]').forEach(el=>el.setAttribute('aria-pressed',String(+el.dataset.jump===n)));
    const [e,lo,hi]=rows[n], L=Math.log(n), mass=e?L/e:0;
    const options=Array.from({length:Math.floor(Math.log2(n))+1},(_,j)=>j);
    const weight=j=>j?L/j:0;
    const rival=options.filter(j=>j!==e).sort((a,b)=>Math.abs(mass-weight(a))-Math.abs(mass-weight(b)))[0];
    const formula=j=>j?('log('+n+')'+(j>1?' / '+j:'')):'0';
    id('selected').textContent=n+' · '+(e>1?'Prime power':type(n));
    id('picked').textContent=id('selected').textContent;
    id('weight').textContent='Λ('+n+') = '+formula(e)+(e?' ≈ '+mass.toFixed(5):'');
    id('enclosure').textContent='['+endpoint(lo,false)+', '+endpoint(hi,true)+']';
    id('rival').textContent=formula(rival)+(rival?' ≈ '+weight(rival).toFixed(5):'');
    let info=e===0?'Only zero fits. This number has at least two different prime divisors.':
      e===1?'Only the full logarithm fits. That identifies a prime.':
      'Only exponent '+e+' fits. The recovered weight is the logarithm of the prime base, '+Math.round(n**(1/e))+'.';
    if(n===348)info='Only zero fits. The calculation has already accounted for 347, and the window gives 349 no weight.';
    if(n===256)info='Only exponent 8 fits. The calculation recovers 256 as the eighth power of 2. This row had the smallest margin to a rival.';
    id('explain').textContent=info;
  }
  panel.addEventListener('click', e=>{if(e.target.dataset.n)choose(+e.target.dataset.n,true)});
  panel.addEventListener('keydown',e=>{
    const delta={ArrowLeft:-1,ArrowRight:1,ArrowUp:-10,ArrowDown:10,PageUp:-100,PageDown:100}[e.key];
    if(delta || e.key==='Home'||e.key==='End') {
      e.preventDefault();
      const n=e.key==='Home'?2:e.key==='End'?500:current+delta;
      choose(Math.min(500,Math.max(2,n)),true);
    }
  });
  id('finder').addEventListener('submit',e=>{e.preventDefault();choose(field.valueAsNumber)});
  id('back').onclick=()=>choose(current-1);
  id('forward').onclick=()=>choose(current+1);
  document.querySelectorAll('[data-jump]').forEach(el=>el.onclick=()=>choose(+el.dataset.jump));
  id('inspect348').onclick=e=>{choose(348);e.currentTarget.hash=resultTarget()};

  const slider=id('bits'), plot=id('precision-chart');
  let pointX=[];
  function precision(){
    const idx=+slider.value, [bits,last,possible]=runs[idx];
    id('last').textContent=last;
    id('bit-value').textContent=bits;
    slider.setAttribute('aria-valuetext',bits+' fractional bits per ordinate');
    id('stop').textContent=last===500?'Every step in this range has a unique answer. The run ends at 500.':
      'At '+(last+1)+', '+possible.length+' possible weights still fit. The run stops there.';
    const w=plot.clientWidth,h=plot.clientHeight;
    if(!w||!h)return;
    plot.setAttribute('viewBox','0 0 '+w+' '+h);
    const left=37,right=w-19,top=29,bottom=h-51;
    const X=v=>left+(right-left)*v/800, Y=v=>bottom-(bottom-top)*v/500;
    pointX=runs.map(r=>X(r[0]));
    let art='';
    for(let y=0;y<=500;y+=100){
      art+=line(left,Y(y),right,Y(y),'#c2d4ca')+label(left-9,Y(y)+4,y,'','end');
    }
    for(let u=0;u<=800;u+=w<540?200:100){
      art+=line(X(u),bottom,X(u),bottom+5,'#899e92')+label(X(u),bottom+21,u);
    }
    art+=label((left+right)/2,h-4,'Fractional bits per ordinate');
    art+=line(X(bits),Y(last),X(bits),bottom,'#a34725',1.2,'stroke-dasharray="4 3"');
    art+='<polyline fill="none" stroke="#007469" stroke-width="2.25" points="'+runs.map(([v,n])=>X(v)+','+Y(n)).join(' ')+'"/>';
    runs.forEach(([v,n])=>{art+=circle(X(v),Y(n),w<500?3:4,'#007469','stroke="#f9f8f2" stroke-width="1.15"')});
    art+=circle(X(bits),Y(last),6.8,'#ad461d','stroke="#f9f8f2" stroke-width="2"');
    // Keep the annotation above the curve when the selected point is near the axis.
    const inset=w<540 || bits<=320;
    const lx=inset?left+9:X(bits)-11, ly=inset?Y(440):Y(last)-12;
    art+=label(lx,ly,bits+' bits · '+last,'class="selected-label"',inset?'start':'end');
    plot.innerHTML=art;
  }
  slider.addEventListener('input',precision);
  plot.addEventListener('click',e=>{
    const x=e.clientX-plot.getBoundingClientRect().left;
    slider.value=pointX.reduce((p,v,i)=>Math.abs(v-x)<Math.abs(pointX[p]-x)?i:p,0);
    precision();
  });
  function gaussian(){
    const X=n=>39+39*(n-343),Y=s=>196-92*s;
    let art='';
    for(const v of [0,.75,1.5]){
      art+=line(24,Y(v),447,Y(v),v===.75?'#f4bc8c':'#55746b',1,v===.75?'stroke-dasharray="5 5"':'');
      art+=label(24,Y(v)-8,v);
    }
    data.neighbors.forEach(([n,v])=>{
      const col=n===348?'#ffac74':group(n)==='prime'?'#80dec7':'#b5c9c0';
      art+=line(X(n),Y(0),X(n),Y(v),col,n===348?3:1.8);
      art+=circle(X(n),Y(v),n===348?6.6:4.7,col);
      art+=label(X(n),222,n,n===348?'style="fill:#ffbc8b;font-weight:bold"':'');
    });
    art+=label(X(348),Y(data.neighbors[5][1])-16,'1.6742','style="fill:#ffbc8b;font-weight:bold"');
    id('gaussian').innerHTML=art;
  }
  document.body.classList.add('ready');
  wheelPlot();choose(current);precision();gaussian();
  window.addEventListener('resize',precision);
  if(document.fonts)document.fonts.ready.then(precision);
})();

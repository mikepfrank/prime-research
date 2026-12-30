"use strict";
(() => {
  const by = id => document.getElementById(id);
  const mod = (n, q) => ((n % q) + q) % q;
  const num = x => x.toLocaleString("en-US");
  const word = (count, label) => num(count)+" "+label+(count === 1 ? "" : "s");
  function legacy() {
    const hash = location.hash;
    if (["#experiment"].includes(hash)) location.replace("original.html"+hash);
    if (["#table","#proof","#precision","#note","#files"].includes(hash)) location.replace("table.html"+hash);
  }
  legacy();
  window.addEventListener("hashchange", legacy);

  // Each column has one entry per d in {0,...,size-1}. Link equal residues.
  function plot(svg, size, slope, name) {
    const groups = new Map();
    const pos = n => (200*n/(size-1)).toFixed(3);
    for (let d=0; d<size; d++) {
      for (let u=0; u<size; u++) {
        const key = mod(u-d*slope, 729);
        if (!groups.has(key)) groups.set(key, []);
        groups.get(key).push([pos(d),pos(size-1-u)]);
      }
    }
    const r = Math.min(5, 47/size);
    const points = [], lines = [];
    for (const bucket of groups.values()) {
      let prev;
      for (const [x,y] of bucket) {
        if (prev) lines.push('<line x1="'+prev[0]+'" y1="'+prev[1]+'" x2="'+x+'" y2="'+y+'"/>');
        const style = bucket.length === 1 ? "single" : "multiple";
        points.push('<circle class="'+style+'" cx="'+x+'" cy="'+y+'" r="'+r+'"/>');
        prev = [x,y];
      }
    }
    svg.innerHTML = lines.join("")+points.join("");
    svg.setAttribute("aria-label", name+", "+word(size*size,"point")+", "+word(groups.size,"remainder"));
    return groups.size;
  }

  function updateBox() {
    const size = Number(by("side").value);
    by("size").value = size+" × "+size;
    by("side").setAttribute("aria-valuetext", size+" by "+size+" points");
    const a = plot(by("left-plot"), size, 367, "Five halves modulo 729");
    const b = plot(by("right-plot"), size, 175, "A square root of seven modulo 729");
    by("left-count").textContent = a;
    by("right-count").textContent = b;
    by("box-caption").textContent = a === size*size ?
      "No repeats yet. Try six points per side to see the first matching remainders on the left." :
      b === size*size ? "Lines link equal remainders. A step of 2 across and 5 up works on the left. Increase the grid until the right side repeats too." :
      "Both grids now have repeats. On the right a step of 25 across and 1 up works at this modulus. The fraction 1/25 still does not square to 7.";
  }
  by("side").addEventListener("input",updateBox);
  updateBox();

  // For integral m a primitive solution to Y^2 = m*b^2 mod 3^8 has b a unit.
  // The scalar pigeonhole bound is floor(sqrt(6561)) = 81.
  const q = 6561;
  const results = new Map();
  for (let x=-9; x<=64; x++) results.set(x, {x, root:null, size:Infinity});
  for (let root=0; root<q; root++) {
    const rem = root*root % q;
    const row = results.get(rem > q-10 ? rem-q : rem);
    if (!row) continue;
    for (let d=1; d<=Math.min(81,row.size); d++) {
      const u = mod(d*root+3280,q)-3280;
      const size = Math.max(d,Math.abs(u));
      if (size<row.size || (size===row.size && u>=0 && row.u<0)) {
        Object.assign(row,{root,u,d,size});
      }
    }
  }

  function buttons(parent, start, end, clicked) {
    const grid = new Map();
    for (let n=start; n<=end; n++) {
      const b = document.createElement("button");
      b.type="button";
      b.textContent=n;
      b.dataset.n=String(n);
      b.tabIndex=n===start?0:-1;
      b.addEventListener("click",() => { focusIndex(n,false); clicked(n); });
      grid.set(n,b);
      parent.appendChild(b);
    }
    function focusIndex(n, move) {
      grid.forEach((b,v) => { b.tabIndex = v===n?0:-1; });
      if (move) grid.get(n).focus();
    }
    parent.addEventListener("keydown", e => {
      if (e.altKey || e.ctrlKey || e.metaKey) return;
      const n = Number(e.target.dataset.n);
      const cols = getComputedStyle(parent).gridTemplateColumns.split(" ").length;
      const to = {ArrowUp:n-cols,ArrowDown:n+cols,ArrowLeft:n-1,ArrowRight:n+1,
        Home:start,End:end}[e.key];
      if (to === undefined) return;
      e.preventDefault();
      focusIndex(Math.min(end,Math.max(start,to)),true);
      if (parent.id==="numbers") clicked(Math.min(end,Math.max(start,to)));
    });
    return {grid,focusIndex};
  }

  function chooseRoot(x) {
    roots.focusIndex(x,false);
    roots.grid.forEach((b,n) => b.setAttribute("aria-pressed", String(n===x)));
    const {root,size,d,u} = results.get(x);
    const yes = size<=8;
    by("equation").textContent="y² = "+String(x).replace("-","−");
    by("real").textContent=x>=0?"Yes":"No";
    by("residue").textContent=root===null?"None":num(root);
    by("cost").textContent=root===null?"No match":num(size);
    by("decision").textContent=yes?"Yes, y = "+u/d:"No";
    by("decision").className=yes?"pass":"fail";
    let explanation="There is no root even modulo 6,561. Every rational square root of an integer would have to be an integer, so this rules one out.";
    if (yes) explanation="A numerator of "+u+" and a denominator of "+d+" solve the equation exactly. Both fit the size limit.";
    else if (root!==null) explanation="Multiplying "+num(root)+" by "+d+" gives remainder "+u+". This best match has size "+size+", beyond our limit. The cleared error is "+num(u*u-x*d*d)+", a nonzero multiple of 6,561.";
    by("why").textContent=explanation;
  }
  const roots = buttons(by("numbers"),-9,64,chooseRoot);
  for (const [x,b] of roots.grid) {
    const row=results.get(x);
    const tag=row.size<=8?"exact":row.root!==null?"local":"none";
    b.className=tag;
    b.setAttribute("aria-label",x+", "+({exact:"rational square",local:"local match only",none:"no local match"}[tag]));
  }
  by("reset-root").addEventListener("click",()=>chooseRoot(7));
  chooseRoot(7);


  // Scaled integer bounds, including rounding, are supplied for each entry.
  // The sum of absolute values in each column is below 2^52.
  const {scale, cells} = window.witnessCells;
  const selected = new Set();
  function count(lo,hi) {
    const k = Math.round((lo+hi)/(2*scale));
    if (!(lo<=k*scale && k*scale<=hi && hi-lo<scale))
      throw Error("Expected one integer in the count interval");
    return k;
  }
  function interval(lo,hi) {
    const step = scale/100000;
    const label = n => (n/100000).toFixed(5).replace("-","−");
    return "["+label(Math.floor(lo/step))+", "+label(Math.ceil(hi/step))+"]";
  }
  const total = cells.reduce((s,[n,lo,hi]) => s+count(lo,hi),0);
  const masks = {
    all:()=>true,
    local:n=>results.get(n).root!==null,
    square:n=>results.get(n).size<=8,
    plus:n=>results.get(n-1).size<=8,
    short:n=>n<=20,
    none:()=>false
  };
  let compare = false;
  const choices = buttons(by("choices"),8,64,n => {
    if (selected.has(n)) selected.delete(n);
    else selected.add(n);
    updateCount();
  });
  const presets = document.querySelectorAll("[data-mask]");
  function updateCount() {
    const sum = Array(6).fill(0);
    for (const [n,...bounds] of cells) {
      const included = selected.has(n);
      if (included) bounds.forEach((value,i) => {sum[i]+=value;});
      const b = choices.grid.get(n);
      const prime = count(bounds[0],bounds[1])===1;
      b.classList.toggle("miss",compare && prime && !included);
      b.classList.toggle("extra",compare && !prime && included);
      b.setAttribute("aria-pressed",String(included));
      b.setAttribute("aria-label", String(n)+(compare?(prime?", prime":", composite"):""));
    }
    for (const b of presets) {
      const test=masks[b.dataset.mask];
      b.setAttribute("aria-pressed",String(cells.every(([n]) => test(n)===selected.has(n))));
    }
    const [lo,hi,a,b,c,d] = sum;
    const hits = count(lo,hi);
    by("selected-count").textContent=selected.size+" of "+cells.length+" selected";
    by("prime-count").value=String(hits);
    by("prime-den").textContent="of "+total+" primes";
    by("meter-fill").style.width=100*hits/total+"%";
    by("interval").textContent="Count interval "+interval(lo,hi);
    by("missed").textContent=total-hits;
    by("extra").textContent=selected.size-hits;
    by("contrast").textContent="Weighted sum before the prime-power correction "+interval(c,d)+". After correction "+interval(a,b)+".";
    by("show-errors").setAttribute("aria-pressed",String(compare));
    by("show-errors").textContent=compare?"Hide mismatches":"Show mismatches";
    by("compare-hint").textContent=compare?
      "A ring marks each missed prime. A line crosses out each selected composite.":
      "Choose numbers individually to change the selection. The count uses all highlighted entries.";
  }
  function preset(key) {
    selected.clear();
    for (const [n] of cells) if (masks[key](n)) selected.add(n);
    updateCount();
  }
  by("show-errors").addEventListener("click",() => { compare=!compare; updateCount(); });
  for (const b of presets) b.addEventListener("click",()=>preset(b.dataset.mask));
  preset("local");
})();

/* labo.js : figures à manipuler. Une figure = {ch thème, ti titre, but, vue, ctl réglages, pts points à déplacer, d dessin, obs questions}
   d(s,G) dessine avec G et renvoie le texte affiché sous la figure (valeurs exactes uniquement). */

/* ---------- valeurs exactes en LaTeX ---------- */
const lbGcd=(a,b)=>b?lbGcd(b,a%b):Math.abs(a);
const lbQ=(p,q=1)=>{const g=lbGcd(p,q)||1;p/=g;q/=g;if(q<0){p=-p;q=-q}return q===1?String(p):(p<0?"-":"")+`\\dfrac{${Math.abs(p)}}{${q}}`};
/* nombre décimal à dénominateur puissance de 2 : 0,375 devient 3/8 */
const lbN=x=>{let q=1;while(q<1e6&&Math.abs(x*q-Math.round(x*q))>1e-9)q*=2;return lbQ(Math.round(x*q),q)};
/* carré extrait d'une racine : 12 donne [2,3] */
const lbSq=n=>{let a=1;for(let k=2;k*k<=n;k++)while(n%(k*k)===0){n/=k*k;a*=k}return[a,n]};
const lbR=n=>{if(n===0)return"0";const[a,b]=lbSq(n);return b===1?String(a):(a>1?a:"")+`\\sqrt{${b}}`};
const lbPi=(k,d=12)=>{if(!k)return"0";const g=lbGcd(k,d),p=k/g,q=d/g,n=(Math.abs(p)===1?"":Math.abs(p))+"\\pi";return(p<0?"-":"")+(q===1?n:`\\dfrac{${n}}{${q}}`)};
const lbCosT=["1","\\dfrac{\\sqrt6+\\sqrt2}{4}","\\dfrac{\\sqrt3}{2}","\\dfrac{\\sqrt2}{2}","\\dfrac12","\\dfrac{\\sqrt6-\\sqrt2}{4}","0"];
/* cos et sin de kπ/12 */
const lbCos=k=>{k=((k%24)+24)%24;if(k>12)k=24-k;return k<=6?lbCosT[k]:"-"+lbCosT[12-k]};
const lbSin=k=>lbCos(k-6);
const lbCx=(a,b)=>{if(!b)return String(a);const i=(Math.abs(b)===1?"":Math.abs(b))+"i";return a?a+(b<0?"-":"+")+i:(b<0?"-":"")+i};
const lbV=(...c)=>`\\begin{pmatrix}${c.join("\\\\")}\\end{pmatrix}`;
/* somme a·X + b·Y… écrite proprement : lbSum([[coef exact, coef numérique, "x"],…]) */
const lbSum=L=>{let r="";L.forEach(([t,v,x])=>{if(Math.abs(v)<1e-12)return;let a=t.replace(/^-/,"");if(a==="1"&&x)a="";r+=(v<0?"-":r?"+":"")+a+(x||"")});return r||"0"};
const lbT=(v,x)=>[lbN(v),v,x];

/* ---------- moteur ---------- */
const LBC={x:"var(--chalk)",dim:"var(--chalk-dim)",a:"#ffb347",b:"#8fb5ff",g:"#7ddfa8",r:"#ff8f85"};
function lbG(vue){
  const[x0,x1]=vue.x,[y0,y1]=vue.y,W=640,H=vue.h||Math.round(W*(y1-y0)/(x1-x0));let o="";
  const X=x=>+((x-x0)/(x1-x0)*W).toFixed(1),Y=y=>+((y1-y)/(y1-y0)*H).toFixed(1),C=c=>LBC[c]||c;
  const G={W,H,X,Y,
    out:()=>o,
    seg(a,b,c,d,col="x",w=2,dash){o+=`<line x1="${X(a)}" y1="${Y(b)}" x2="${X(c)}" y2="${Y(d)}" stroke="${C(col)}" stroke-width="${w}"${dash?' stroke-dasharray="7 6"':""} stroke-linecap="round"/>`},
    arr(a,b,c,d,col="x",w=3.5){const p=X(a),q=Y(b),r=X(c),s=Y(d),l=Math.hypot(r-p,s-q);if(l<3)return;const u=(r-p)/l,v=(s-q)/l,k=Math.min(15,l*.6),f=k*.42;
      o+=`<line x1="${p}" y1="${q}" x2="${(r-u*k*.8).toFixed(1)}" y2="${(s-v*k*.8).toFixed(1)}" stroke="${C(col)}" stroke-width="${w}" stroke-linecap="round"/><path d="M${r} ${s}L${(r-u*k-v*f).toFixed(1)} ${(s-v*k+u*f).toFixed(1)}L${(r-u*k+v*f).toFixed(1)} ${(s-v*k-u*f).toFixed(1)}Z" fill="${C(col)}"/>`},
    poly(P,fill,col,w=2,op=.25){o+=`<polygon points="${P.map(p=>X(p[0])+","+Y(p[1])).join(" ")}" fill="${fill?C(fill):"none"}" fill-opacity="${op}" stroke="${col?C(col):"none"}" stroke-width="${w}" stroke-linejoin="round"/>`},
    par(fx,fy,a,b,col="a",w=3,dash,n=240){let d="",up=true;for(let i=0;i<=n;i++){const t=a+(b-a)*i/n,x=fx(t),y=fy(t);
        if(!isFinite(x)||!isFinite(y)||y>y1+(y1-y0)*2||y<y0-(y1-y0)*2){up=true;continue}d+=(up?"M":"L")+X(x)+" "+Y(y);up=false}
      o+=`<path d="${d}" fill="none" stroke="${C(col)}" stroke-width="${w}"${dash?' stroke-dasharray="8 7"':""} stroke-linejoin="round"/>`},
    fn(f,col,w,dash,a=x0,b=x1){G.par(t=>t,f,a,b,col,w,dash,320)},
    dot(x,y,col="a",r=6){o+=`<circle cx="${X(x)}" cy="${Y(y)}" r="${r}" fill="${C(col)}"/>`},
    ring(x,y,r,col="dim",w=1.5){o+=`<ellipse cx="${X(x)}" cy="${Y(y)}" rx="${(r*W/(x1-x0)).toFixed(1)}" ry="${(r*H/(y1-y0)).toFixed(1)}" fill="none" stroke="${C(col)}" stroke-width="${w}"/>`},
    txt(x,y,t,col="x",dx=8,dy=-8,anc="start"){o+=`<text x="${X(x)+dx}" y="${Y(y)+dy}" fill="${C(col)}" text-anchor="${anc}">${t}</text>`},
    axes(px=1,py=1,grid=true){
      const T=(a,b,p)=>{const L=[];for(let v=Math.ceil(a/p);v*p<=b+1e-9;v++)L.push(v*p);return L},n=v=>String(+v.toFixed(3)).replace(".",",").replace("-","−");
      const ax=Math.max(x0,Math.min(x1,0)),ay=Math.max(y0,Math.min(y1,0));
      T(x0,x1,px).forEach(v=>{if(grid)o+=`<line x1="${X(v)}" y1="0" x2="${X(v)}" y2="${H}" class="gr"/>`;if(v&&v>x0+px*.3&&v<x1-px*.3)o+=`<text class="tk" x="${X(v)}" y="${Math.min(H-5,Y(ay)+17)}" text-anchor="middle">${n(v)}</text>`});
      T(y0,y1,py).forEach(v=>{if(grid)o+=`<line x1="0" y1="${Y(v)}" x2="${W}" y2="${Y(v)}" class="gr"/>`;if(v&&v>y0+py*.3&&v<y1-py*.3)o+=`<text class="tk" x="${Math.max(24,X(ax)-7)}" y="${Y(v)+5}" text-anchor="end">${n(v)}</text>`});
      G.seg(x0,ay,x1,ay,"dim",1.6);G.seg(ax,y0,ax,y1,"dim",1.6)},
    /* surface z=f(x,y) sur [-2,2]² vue sous l'angle az ; renvoie la projection */
    surf(f,az,k,hue){const c=Math.cos(az),s=Math.sin(az),P=(x,y,z)=>[(x*c-y*s),(x*s+y*c)*-.42+z*k],D=(x,y)=>x*s+y*c,Q=[],N=14,h=4/N;
      for(let i=0;i<N;i++)for(let j=0;j<N;j++){const a=-2+i*h,b=-2+j*h;Q.push([D(a+h/2,b+h/2),[[a,b],[a+h,b],[a+h,b+h],[a,b+h]],f(a+h/2,b+h/2)])}
      Q.sort((u,v)=>u[0]-v[0]);const m=Math.max(...Q.map(q=>Math.abs(q[2])))||1;
      Q.forEach(q=>{const l=Math.round(50+22*q[2]/m);o+=`<polygon points="${q[1].map(([a,b])=>{const p=P(a,b,f(a,b));return X(p[0])+","+Y(p[1])}).join(" ")}" fill="hsl(${hue||216} 62% ${l}%)" fill-opacity=".62" stroke="rgba(255,255,255,.22)" stroke-width=".8"/>`});
      return P},
    path3(P,L,col,w=3,dash){o+=`<path d="${L.map((p,i)=>{const q=P(...p);return(i?"L":"M")+X(q[0])+" "+Y(q[1])}).join("")}" fill="none" stroke="${C(col)}" stroke-width="${w}"${dash?' stroke-dasharray="7 6"':""} stroke-linecap="round"/>`}
  };
  return G}

/* texte avec formules : composé à part puis échangé, pour éviter le clignotement */
function lbSay(h,s){
  h._s=s;if(h._b)return;h._b=1;
  const f=()=>{const t=h._s,d=el("div","lbt wait",t);h.appendChild(d);typeset(d);
    mjq=mjq.then(()=>{if(!h.isConnected)return;[...h.children].forEach(x=>{if(x!==d){try{MathJax.typesetClear([x])}catch(e){}x.remove()}});d.classList.remove("wait");if(h._s!==t)f();else h._b=0})};
  f()}

function lbMount(host,id){
  const F=LABO[id];if(!F)return;const s={};(F.ctl||[]).forEach(c=>s[c.k]=c.v);(F.pts||[]).forEach(p=>s[p.k]=[...p.v]);
  const V=F.vue,G0=lbG(V),ns="http://www.w3.org/2000/svg";
  host.classList.add("labo");host.id="lb-"+id;
  host.innerHTML=`<div class="lbh"><b>${F.ti}</b><button type="button" class="fsb lbr">Remettre au départ</button></div><p class="lbb">${F.but}</p>
   <div class="lbf"><svg viewBox="0 0 ${G0.W} ${G0.H}" role="group" aria-label="${plText(F.ti)}"><g class="dr"></g><g class="hd"></g></svg><div class="lbc"></div></div><div class="lbo" role="status"></div>
   ${(F.obs||[]).map(o=>`<details class="lbq"><summary>${o[0]}</summary><p>${o[1]}</p></details>`).join("")}`;
  const dr=host.querySelector(".dr"),hd=host.querySelector(".hd"),box=host.querySelector(".lbc"),out=host.querySelector(".lbo"),svg=host.querySelector("svg");
  const up=[];let rq=0;
  const draw=()=>{rq=0;const G=lbG(V),t=F.d(s,G);dr.innerHTML=G.out();up.forEach(f=>f());lbSay(out,t)};
  const ask=()=>{if(!rq)rq=requestAnimationFrame(draw)};
  (F.ctl||[]).forEach(c=>{
    if(c.o){const w=el("div","lbk",`<span class="lbl2">${c.l}</span><div class="chips">${c.o.map((t,i)=>`<button type="button" class="chip" data-i="${i}">${t}</button>`).join("")}</div>`);
      w.querySelectorAll(".chip").forEach(b=>b.onclick=()=>{s[c.k]=+b.dataset.i;ask()});
      up.push(()=>w.querySelectorAll(".chip").forEach(b=>{const o=+b.dataset.i===s[c.k];b.classList.toggle("on",o);b.setAttribute("aria-pressed",o)}));box.appendChild(w)}
    else{const i=el("input");i.type="range";i.min=c.min;i.max=c.max;i.step=c.step||1;i.setAttribute("aria-label",c.a||plText(c.l));
      const w=el("div","lbk",`<div class="lbs"><span class="lbl2">${c.l}</span><span class="lbv"></span></div>`);w.appendChild(i);
      i.oninput=()=>{s[c.k]=+i.value;ask()};const v=w.querySelector(".lbv");let last=null;
      up.push(()=>{i.value=s[c.k];if(c.f){const t=c.f(s[c.k],s);i.setAttribute("aria-valuetext",t.replace(/\\[dt]?frac\{(.*?)\}\{(.*?)\}/g,"$1/$2").replace(/\\pi/g,"π").replace(/[\\{}]/g,""));if(t!==last){last=t;lbSay(v,"\\("+t+"\\)")}}});box.appendChild(w)}});
  if(F.pts&&F.pts.length)box.insertAdjacentHTML("afterbegin",`<p class="lbn">Déplacez ${F.pts.length>1?"les ronds":"le rond"} de la figure, au doigt, à la souris ou avec les flèches du clavier.</p>`);
  const cl=(p,q)=>{const st=p.st||1,r=p.lim||[[V.x[0],V.x[1]],[V.y[0],V.y[1]]];return q.map((x,i)=>Math.max(r[i][0],Math.min(r[i][1],Math.round(x/st)*st)))};
  (F.pts||[]).forEach(p=>{
    const g=document.createElementNS(ns,"g");g.setAttribute("class","hnd");g.setAttribute("tabindex","0");g.setAttribute("role","button");g.setAttribute("aria-label","Point "+p.n+" à déplacer avec les flèches");
    g.innerHTML=`<circle r="26" fill="transparent"/><circle class="h1" r="11" fill="${LBC[p.c]}" fill-opacity=".3" stroke="${LBC[p.c]}" stroke-width="3"/>`;hd.appendChild(g);
    up.push(()=>g.setAttribute("transform",`translate(${G0.X(s[p.k][0])} ${G0.Y(s[p.k][1])})`));
    const mv=e=>{const r=svg.getBoundingClientRect(),x=V.x[0]+(e.clientX-r.left)/r.width*(V.x[1]-V.x[0]),y=V.y[1]-(e.clientY-r.top)/r.height*(V.y[1]-V.y[0]),q=cl(p,[x,y]);if(q[0]!==s[p.k][0]||q[1]!==s[p.k][1]){s[p.k]=q;ask()}};
    g.addEventListener("pointerdown",e=>{g.setPointerCapture(e.pointerId);g.classList.add("on");g.focus({preventScroll:true});e.preventDefault()});
    g.addEventListener("pointermove",e=>{if(g.hasPointerCapture(e.pointerId))mv(e)});
    ["pointerup","pointercancel"].forEach(t=>g.addEventListener(t,()=>g.classList.remove("on")));
    g.addEventListener("keydown",e=>{const d={ArrowLeft:[-1,0],ArrowRight:[1,0],ArrowUp:[0,1],ArrowDown:[0,-1]}[e.key];if(!d)return;const st=p.st||1;s[p.k]=cl(p,[s[p.k][0]+d[0]*st,s[p.k][1]+d[1]*st]);ask();e.preventDefault();e.stopPropagation()})});
  host.querySelector(".lbr").onclick=()=>{(F.ctl||[]).forEach(c=>s[c.k]=c.v);(F.pts||[]).forEach(p=>s[p.k]=[...p.v]);ask()};
  host._s=s;host._draw=draw;draw()}

/* ---------- les figures ---------- */
const LABO={};
const lbTurn={k:"az",l:"Tourner la vue",min:0,max:35,v:4};

LABO.mult={th:"c01t1",ti:"Multiplier par un complexe",but:"Le drapeau orange part de \\(z\\). Le bleu est son image quand on multiplie par \\(w\\).",
  vue:{x:[-6,6],y:[-5,5]},pts:[{k:"z",n:"z",c:"a",v:[2,1],lim:[[-2,2],[-2,2]]}],
  ctl:[{k:"w",l:"Nombre \\(w\\)",v:0,o:["\\(i\\)","\\(-1\\)","\\(2\\)","\\(1+i\\)","\\(1-i\\)","\\(-2i\\)"]}],
  d(s,G){const W=[[0,1,"1","\\dfrac{\\pi}{2}"],[-1,0,"1","\\pi"],[2,0,"2","0"],[1,1,"\\sqrt2","\\dfrac{\\pi}{4}"],[1,-1,"\\sqrt2","-\\dfrac{\\pi}{4}"],[0,-2,"2","-\\dfrac{\\pi}{2}"]][s.w],[a,b]=s.z,m=(x,y)=>[x*W[0]-y*W[1],x*W[1]+y*W[0]],D=[[0,0],[a,b],[a-b*.5,b+a*.5],[a*.55-b*.5,b*.55+a*.5],[a*.55,b*.55]];
    G.axes();G.poly(D.slice(1),"a","a");G.arr(0,0,a,b,"a");const P=m(a,b);G.poly(D.slice(1).map(p=>m(...p)),"b","b");G.arr(0,0,...P,"b");if(a||b){G.txt(a,b,"z","a",14,-12);G.txt(...P,"zw","b",14,-12)}
    const n=a*a+b*b,k=W[0]*W[0]+W[1]*W[1];
    return`<p>\\(z=${lbCx(a,b)}\\), \\(\\;|z|=${lbR(n)}\\)</p><p>\\(w=${lbCx(W[0],W[1])}\\), \\(\\;|w|=${W[2]}\\), \\(\\;\\arg w=${W[3]}\\)</p><p class="big">\\(zw=${lbCx(...P)}\\), \\(\\;|zw|=${lbR(n*k)}\\)</p><p>${n?`La longueur est multipliée par \\(|w|\\) et la figure tourne de l'angle \\(\\arg w\\).`:`Avec \\(z=0\\), il n'y a rien à tourner : écartez le point de l'origine.`}</p>`},
  obs:[["Quel nombre \\(w\\) fait seulement tourner, sans changer les longueurs ?","Ceux de module \\(1\\), comme \\(i\\) et \\(-1\\). Un nombre \\(w=e^{i\\alpha}\\) est une rotation d'angle \\(\\alpha\\)."],["Que se passe-t-il si on multiplie deux fois par \\(1+i\\) ?","On tourne de \\(\\frac{\\pi}{4}\\) deux fois et on agrandit de \\(\\sqrt2\\) deux fois : c'est la multiplication par \\((1+i)^2=2i\\)."]]};

LABO.racines={th:"c01t4",ti:"Les racines \\(n\\)-ièmes sur le cercle",but:"Les points orange sont les solutions de \\(z^n=e^{i\\varphi}\\). Le point bleu est \\(e^{i\\varphi}\\).",
  vue:{x:[-1.6,1.6],y:[-1.35,1.35]},ctl:[{k:"n",l:"Exposant",a:"Exposant n",min:2,max:12,v:5,f:v=>"n="+v},{k:"p",l:"Angle",a:"Angle phi",min:0,max:11,v:2,f:v=>"\\varphi="+lbPi(v,6)}],
  d(s,G){const f=s.p*Math.PI/6,L=[...Array(s.n)].map((_,k)=>{const t=(f+2*k*Math.PI)/s.n;return[Math.cos(t),Math.sin(t)]});G.axes(1,1,false);G.ring(0,0,1);if(s.n>2)G.poly(L,"a","a");else G.seg(...L[0],...L[1],"a");L.forEach(p=>G.seg(0,0,...p,"dim",1.2,1));G.arr(0,0,Math.cos(f),Math.sin(f),"b",2.5);L.forEach((p,k)=>{G.dot(...p,"a",7);G.txt(p[0]*1.13,p[1]*1.13,"z"+String(k).replace(/\d/g,c=>"₀₁₂₃₄₅₆₇₈₉"[c]),"a",0,5,"middle")});
    return`<p class="big">\\(z_k=e^{i\\left(${s.p?lbPi(s.p,6*s.n).replace("dfrac","frac")+"+":""}\\frac{2k\\pi}{${s.n}}\\right)}\\), \\(\\;k\\in\\{0,\\dots,${s.n-1}\\}\\)</p><p>Angle entre deux solutions voisines : \\(${lbPi(2,s.n)}\\)</p><p>Somme des ${s.n} solutions : \\(0\\)</p>`},
  obs:[["Changez seulement \\(\\varphi\\). Que fait le polygone ?","Il tourne sans se déformer. Quand \\(\\varphi\\) augmente de \\(\\alpha\\), il tourne de \\(\\frac{\\alpha}{n}\\) seulement."],["Pour quelles valeurs de \\(n\\) les solutions vont-elles par paires opposées ?","Quand \\(n\\) est pair : \\((-z)^n=z^n\\), donc \\(-z\\) est solution en même temps que \\(z\\)."]]};

LABO.multip={th:"c02t2",ti:"Ce que l'ordre d'une racine change sur la courbe",but:"Courbe de \\(P(x)=(x-1)^m(x+2)^n\\). L'échelle verticale s'ajuste toute seule.",
  vue:{x:[-3,2],y:[-2.6,2.6],h:400},ctl:[{k:"m",l:"Ordre de la racine \\(1\\)",a:"Ordre de la racine 1",min:1,max:4,v:2,f:v=>"m="+v},{k:"n",l:"Ordre de la racine \\(-2\\)",a:"Ordre de la racine moins 2",min:1,max:4,v:1,f:v=>"n="+v}],
  d(s,G){const P=x=>(x-1)**s.m*(x+2)**s.n;let M=0;for(let x=-2;x<=1;x+=.01)M=Math.max(M,Math.abs(P(x)));G.axes(1,9);G.fn(x=>1.7*P(x)/M,"a",3.5);G.dot(1,0,"b",7);G.dot(-2,0,"g",7);
    const w=(k,r)=>k%2?`En \\(${r}\\), l'ordre est impair : la courbe <b>traverse</b> l'axe${k>1?" en s'aplatissant":""}.`:`En \\(${r}\\), l'ordre est pair : la courbe <b>touche</b> l'axe et repart du même côté.`;
    const e=(k,r)=>k===1?`\\(P(${r})=0\\) et \\(P'(${r})\\neq0\\)`:`\\(P(${r})=P'(${r})${k>2?"=P''("+r+")":""}${k>3?"=P^{(3)}("+r+")":""}=0\\) et \\(P${k===2?"''":"^{("+k+")}"}(${r})\\neq0\\)`;
    return`<p>${w(s.m,"1")} ${e(s.m,"1")}.</p><p>${w(s.n,"-2")} ${e(s.n,"-2")}.</p>`},
  obs:[["Peut-on deviner l'ordre exact d'une racine sur un graphique ?","On lit seulement la parité, et si la courbe est aplatie. Pour l'ordre exact, on calcule \\(P\\), \\(P'\\), \\(P''\\)… jusqu'à la première dérivée non nulle."]]};

LABO.base={th:"c03t1",ti:"Fabriquer un vecteur avec deux autres",but:"Le quadrillage montre toutes les combinaisons entières de \\(\\vec u\\) et \\(\\vec v\\). On cherche à atteindre \\(\\vec w\\).",
  vue:{x:[-6,6],y:[-5,5]},pts:[{k:"u",n:"u",c:"a",v:[2,1],lim:[[-5,5],[-4,4]]},{k:"v",n:"v",c:"b",v:[-1,2],lim:[[-5,5],[-4,4]]},{k:"w",n:"w",c:"g",v:[3,4],lim:[[-5,5],[-4,4]]}],
  d(s,G){const{u,v,w}=s,D=u[0]*v[1]-u[1]*v[0],A=w[0]*v[1]-w[1]*v[0],B=u[0]*w[1]-u[1]*w[0];G.axes(1,1,false);
    if(D){for(let k=-12;k<=12;k++){const q=14;G.seg(k*u[0]-q*v[0],k*u[1]-q*v[1],k*u[0]+q*v[0],k*u[1]+q*v[1],"rgba(143,181,255,.22)",1.2);G.seg(k*v[0]-q*u[0],k*v[1]-q*u[1],k*v[0]+q*u[0],k*v[1]+q*u[1],"rgba(255,179,71,.22)",1.2)}
      const a=A/D;G.seg(0,0,a*u[0],a*u[1],"a",2,1);G.seg(a*u[0],a*u[1],...w,"b",2,1)}
    else{const d=u[0]||u[1]?u:v;if(d[0]||d[1])G.seg(-9*d[0],-9*d[1],9*d[0],9*d[1],"dim",2,1)}
    [["u","a"],["v","b"],["w","g"]].forEach(([k,c])=>{G.arr(0,0,...s[k],c);G.txt(...s[k],k,c,14,-12)});
    const h=`<p>\\(\\vec u=${lbV(...u)}\\), \\(\\;\\vec v=${lbV(...v)}\\), \\(\\;\\vec w=${lbV(...w)}\\)</p>`;
    if(D)return h+`<p class="big">\\(\\vec w=${lbSum([[lbQ(A,D),A/D,"\\,\\vec u"],[lbQ(B,D),B/D,"\\,\\vec v"]]).replace(/^0$/,"\\vec 0")}\\)</p><p>\\((\\vec u,\\vec v)\\) est une base de \\(\\mathbb R^2\\) : tout vecteur s'écrit ainsi, d'une seule façon.</p>`;
    const z=!u[0]&&!u[1]&&!v[0]&&!v[1];return h+`<p class="big">\\(\\vec u\\) et \\(\\vec v\\) sont colinéaires : la famille est liée.</p><p>${z?"Les deux vecteurs sont nuls : on n'atteint que \\(\\vec 0\\).":"On n'atteint que la droite en pointillés. "+(A||B?"Ici, \\(\\vec w\\) est hors de portée.":"Ici, \\(\\vec w\\) est sur cette droite, mais il s'écrit d'une infinité de façons.")}</p>`},
  obs:[["Placez \\(\\vec v\\) sur la même droite que \\(\\vec u\\). Que devient le quadrillage ?","Il s'écrase sur une droite. \\(\\mathrm{Vect}(\\vec u,\\vec v)\\) est de dimension \\(1\\) : on ne peut plus atteindre tout le plan."],["Pourquoi les coordonnées de \\(\\vec w\\) changent-elles quand on bouge \\(\\vec u\\) ?","Le vecteur \\(\\vec w\\) ne bouge pas. Ses coordonnées dépendent de la base choisie, comme une longueur dépend de l'unité."]]};

LABO.scal={th:"c03t2",ti:"Lire l'angle sur le produit scalaire",but:"Le segment pointillé projette \\(\\vec v\\) sur la droite portée par \\(\\vec u\\).",
  vue:{x:[-6,6],y:[-5,5]},pts:[{k:"u",n:"u",c:"a",v:[4,1],lim:[[-5,5],[-4,4]]},{k:"v",n:"v",c:"b",v:[1,3],lim:[[-5,5],[-4,4]]}],
  d(s,G){const{u,v}=s,p=u[0]*v[0]+u[1]*v[1],n=u[0]**2+u[1]**2,m=v[0]**2+v[1]**2,D=u[0]*v[1]-u[1]*v[0];G.axes();G.poly([[0,0],u,[u[0]+v[0],u[1]+v[1]],v],"dim",null,1,.18);
    if(n){const k=p/n;G.seg(-9*u[0],-9*u[1],9*u[0],9*u[1],"rgba(255,179,71,.3)",1.5);G.seg(...v,k*u[0],k*u[1],"g",2,1);G.dot(k*u[0],k*u[1],"g",5)}
    G.arr(0,0,...u,"a");G.arr(0,0,...v,"b");G.txt(...u,"u","a",14,-12);G.txt(...v,"v","b",14,-12);
    const[a,b]=lbSq(n*m||1),g=lbGcd(p,a)||1,cs=!(n&&m)?"":p===0?"0":(p<0?"-":"")+(b===1&&a/g===1?String(Math.abs(p/g)):`\\dfrac{${Math.abs(p/g)}}{${b===1?a/g:(a/g>1?a/g:"")+"\\sqrt{"+b+"}"}}`);
    return`<p class="big">\\(\\vec u\\cdot\\vec v=${p}\\)</p>`+(n&&m?`<p>\\(\\cos(\\vec u,\\vec v)=${cs}\\) : ${p>0?"angle aigu":p<0?"angle obtus":"les vecteurs sont <b>orthogonaux</b>"}${D?"":", et même colinéaires"}.</p>`:"<p>Un des vecteurs est nul : il n'y a pas d'angle.</p>")+`<p>Dans l'espace, avec une 3<sup>e</sup> coordonnée nulle : \\(\\vec u\\wedge\\vec v=${lbV(0,0,D)}\\), et l'aire grisée vaut \\(${Math.abs(D)}\\).</p>`},
  obs:[["Le produit scalaire est négatif. Où tombe la projection de \\(\\vec v\\) ?","De l'autre côté de l'origine, à l'opposé de \\(\\vec u\\) : l'angle dépasse \\(\\frac{\\pi}{2}\\)."],["Quand le produit vectoriel est-il nul ?","Quand l'aire est nulle, donc quand \\(\\vec u\\) et \\(\\vec v\\) sont colinéaires."]]};

LABO.matrice={th:"c04t2",ti:"Ce qu'une matrice fait au plan",but:"Placez les images de \\(\\vec e_1\\) (orange) et de \\(\\vec e_2\\) (bleu). Le « F » gris est transformé en « F » vert.",
  vue:{x:[-6,6],y:[-5,5]},pts:[{k:"a",n:"image de e1",c:"a",v:[2,0],lim:[[-3,3],[-3,3]]},{k:"b",n:"image de e2",c:"b",v:[1,1],lim:[[-3,3],[-3,3]]}],
  d(s,G){const{a,b}=s,D=a[0]*b[1]-a[1]*b[0],F=[[0,0],[0,1.5],[1,1.5],[1,1.2],[.3,1.2],[.3,.9],[.75,.9],[.75,.6],[.3,.6],[.3,0]],m=([x,y])=>[x*a[0]+y*b[0],x*a[1]+y*b[1]],z=!a[0]&&!a[1]&&!b[0]&&!b[1],k=(p,q)=>{const g=lbGcd(p,q);return[p/g,q/g]};
    G.axes();if(D)for(let i=-8;i<=8;i++){G.seg(...m([i,-9]),...m([i,9]),"rgba(125,223,168,.2)",1.2);G.seg(...m([-9,i]),...m([9,i]),"rgba(125,223,168,.2)",1.2)}
    G.poly(F,"dim","dim",1.5);G.poly(F.map(m),"g","g",2.5,.35);G.arr(0,0,...a,"a");G.arr(0,0,...b,"b");
    let t="";if(D)t=`Rang \\(2\\) : le plan entier est atteint, \\(\\ker f=\\{\\vec0\\}\\), la matrice est inversible.${D<0?" Le « F » est retourné, comme dans un miroir.":""}`;
    else if(z)t="Rang \\(0\\) : tout est envoyé sur \\(\\vec0\\).";
    else{const c=a[0]||b[0]?[-b[0],a[0]]:[-b[1],a[1]];let q=k(...c);if(q[0]<0||(q[0]===0&&q[1]<0))q=q.map(x=>-x);t=`Rang \\(1\\) : le plan est écrasé sur une droite. \\(\\ker f=\\mathrm{Vect}${lbV(...q.map(x=>x||0))}\\).`}
    return`<p class="big">\\(M=\\begin{pmatrix}${a[0]}&${b[0]}\\\\${a[1]}&${b[1]}\\end{pmatrix}\\)</p><p>1<sup>re</sup> colonne : image de \\(\\vec e_1\\). 2<sup>e</sup> colonne : image de \\(\\vec e_2\\).</p><p>${t}</p>`},
  obs:[["Comment obtenir la rotation d'un quart de tour ?","On envoie \\(\\vec e_1\\) sur \\(\\begin{pmatrix}0\\\\1\\end{pmatrix}\\) et \\(\\vec e_2\\) sur \\(\\begin{pmatrix}-1\\\\0\\end{pmatrix}\\) : \\(M=\\begin{pmatrix}0&-1\\\\1&0\\end{pmatrix}\\)."],["Dans quel cas le « F » est-il écrasé ?","Quand les deux images sont colinéaires. Des points différents arrivent alors au même endroit : on ne peut plus revenir en arrière."]]};

LABO.det={th:"c05t1",ti:"Le déterminant est une aire",but:"On remplace \\(\\vec v\\) par \\(\\vec v+t\\,\\vec u\\) : le parallélogramme glisse.",
  vue:{x:[-6,6],y:[-5,5]},pts:[{k:"u",n:"u",c:"a",v:[3,0],lim:[[-3,3],[-3,3]]},{k:"v",n:"v",c:"b",v:[1,2],lim:[[-3,3],[-3,3]]}],ctl:[{k:"t",l:"Glissement",a:"Glissement t",min:-2,max:2,step:.5,v:0,f:v=>"t="+lbN(v)}],
  d(s,G){const{u,v,t}=s,w=[v[0]+t*u[0],v[1]+t*u[1]],D=u[0]*v[1]-u[1]*v[0];G.axes();G.poly([[0,0],u,[u[0]+v[0],u[1]+v[1]],v],null,"dim",1.5);G.poly([[0,0],u,[u[0]+w[0],u[1]+w[1]],w],D<0?"r":"g",D<0?"r":"g",2.5,.3);G.seg(v[0]-9*u[0],v[1]-9*u[1],v[0]+9*u[0],v[1]+9*u[1],"dim",1.2,1);G.arr(0,0,...u,"a");G.arr(0,0,...w,"b");
    return`<p class="big">\\(\\det(\\vec u,\\vec v)=\\begin{vmatrix}${u[0]}&${v[0]}\\\\${u[1]}&${v[1]}\\end{vmatrix}=${D}\\)</p>${t?`<p>\\(\\det(\\vec u,\\vec v+t\\,\\vec u)=\\begin{vmatrix}${u[0]}&${lbN(w[0])}\\\\${u[1]}&${lbN(w[1])}\\end{vmatrix}=${D}\\)</p>`:""}<p>Aire du parallélogramme : \\(${Math.abs(D)}\\). ${D>0?"On tourne dans le sens direct de \\(\\vec u\\) vers \\(\\vec v\\).":D<0?"Signe négatif : on tourne dans le sens indirect de \\(\\vec u\\) vers \\(\\vec v\\).":"Les vecteurs sont colinéaires, le parallélogramme est plat."}</p>`},
  obs:[["Pourquoi l'aire ne change-t-elle pas quand on fait varier \\(t\\) ?","La base est toujours \\(\\vec u\\) et la hauteur reste la même. C'est la règle \\(C_2\\leftarrow C_2+t\\,C_1\\), qui permet de faire apparaître des zéros."],["Que se passe-t-il si on échange \\(\\vec u\\) et \\(\\vec v\\) ?","L'aire est la même, mais le déterminant change de signe : c'est la règle de l'échange de deux colonnes."]]};

LABO.droites={th:"c05t3",ti:"Un système, deux droites",but:"Droite orange : \\(x+y=2\\). Droite bleue : \\(x+my=p\\).",
  vue:{x:[-6,6],y:[-5,5]},ctl:[{k:"m",l:"Coefficient",a:"Coefficient m",min:-2,max:3,step:.5,v:-1,f:v=>"m="+lbN(v)},{k:"p",l:"Second membre",a:"Second membre p",min:-3,max:5,v:1,f:v=>"p="+v}],
  d(s,G){const{m,p}=s,D=m-1;G.axes();G.seg(-9,11,11,-9,"a",3.5);if(m)G.seg(-9,(p+9)/m,9,(p-9)/m,"b",3.5,!D&&p===2);else G.seg(p,-9,p,9,"b",3.5);
    const S=`<p>\\(\\begin{cases}x+y=2\\\\${lbSum([["1",1,"x"],lbT(m,"y")])}=${p}\\end{cases}\\) \\(\\;\\det=\\begin{vmatrix}1&1\\\\1&${lbN(m)}\\end{vmatrix}=${lbN(D)}\\)</p>`;
    if(D){const y=(p-2)/D,q=[2*D-(p-2),D],r=[p-2,D];G.dot(2-y,y,"g",8);const f=([a,b])=>lbQ(Math.round(a*2),Math.round(b*2));return S+`<p class="big">Une seule solution : \\(${lbV("x","y")}=${lbV(f(q),f(r))}\\)</p><p>Les droites se coupent en un point${Math.abs(2-y)>6||Math.abs(y)>5?", ici en dehors du cadre":""}.</p>`}
    return S+(p===2?`<p class="big">Une infinité de solutions</p><p>Les deux équations décrivent la même droite.</p>`:`<p class="big">Aucune solution</p><p>Les droites sont parallèles.</p>`)},
  obs:[["Réglez \\(m=1\\), puis changez \\(p\\). Combien de solutions peut-on avoir ?","Aucune, sauf pour \\(p=2\\) où il y en a une infinité. Quand le déterminant est nul, il n'y a jamais exactement une solution."]]};

LABO.propre={th:"c06t2",ti:"Chercher les directions propres",but:"Tournez \\(\\vec u\\) (orange) jusqu'à ce que \\(A\\vec u\\) (bleu) soit sur la même droite.",
  vue:{x:[-4,4],y:[-3.4,3.4]},ctl:[{k:"A",l:"Matrice \\(A\\)",v:0,o:["\\(\\begin{pmatrix}2&1\\\\1&2\\end{pmatrix}\\)","\\(\\begin{pmatrix}1&2\\\\2&1\\end{pmatrix}\\)","\\(\\begin{pmatrix}1&1\\\\0&1\\end{pmatrix}\\)","\\(\\begin{pmatrix}0&-1\\\\1&0\\end{pmatrix}\\)"]},{k:"t",l:"Angle de \\(\\vec u\\)",a:"Angle de u",min:0,max:23,v:1,f:v=>lbPi(v)}],
  d(s,G){const M=[[2,1,1,2],[1,2,2,1],[1,1,0,1],[0,-1,1,0]][s.A],f=([x,y])=>[M[0]*x+M[1]*y,M[2]*x+M[3]*y],a=s.t*Math.PI/12,u=[Math.cos(a),Math.sin(a)],w=f(u),d=u[0]*w[1]-u[1]*w[0],ok=Math.abs(d)<1e-9,l=Math.round(u[0]*w[0]+u[1]*w[1]);
    G.axes(1,1,false);G.ring(0,0,1);G.par(t=>f([Math.cos(t),Math.sin(t)])[0],t=>f([Math.cos(t),Math.sin(t)])[1],0,2*Math.PI,"rgba(143,181,255,.45)",1.5);
    if(ok)G.seg(-6*u[0],-6*u[1],6*u[0],6*u[1],"g",2,1);G.arr(0,0,...w,ok?"g":"b",4);G.arr(0,0,...u,"a",4);G.txt(...u,"u","a",12,-10);G.txt(...w,"Au",ok?"g":"b",12,-12);
    return ok?`<p class="big">\\(A\\vec u=${l===1?"":l===-1?"-":l}\\vec u\\) : \\(\\vec u\\) est un vecteur propre, de valeur propre \\(${l}\\).</p><p>${l<0?"Le vecteur est retourné, mais il reste sur la même droite.":l===1?"Le vecteur ne change pas.":"Le vecteur est seulement allongé."}</p>`:`<p class="big">\\(\\vec u\\) et \\(A\\vec u\\) ne sont pas colinéaires.</p><p>Cette direction n'est pas une direction propre : continuez à tourner.</p>`},
  obs:[["Combien de directions propres trouve-t-on pour chaque matrice ?","Deux pour les deux premières, qui sont symétriques, et elles sont perpendiculaires. Une seule pour la troisième, qui n'est pas diagonalisable. Aucune pour la quatrième, qui est une rotation."],["Pourquoi trouve-t-on chaque direction deux fois en faisant un tour ?","Si \\(\\vec u\\) est vecteur propre, \\(-\\vec u\\) l'est aussi, avec la même valeur propre."]]};

LABO.secante={th:"c07t1",ti:"De la sécante à la tangente",but:"La droite bleue passe par les points d'abscisses \\(a\\) et \\(a+h\\). Faites tendre \\(h\\) vers \\(0\\).",
  vue:{x:[-4,5],y:[-2,7],h:460},ctl:[{k:"f",l:"Fonction",v:0,o:["\\(x^2\\)","\\(|x|\\)"]},{k:"a",l:"Point",a:"Point a",min:-2,max:2,step:.5,v:1,f:v=>"a="+lbN(v)},{k:"h",l:"Écart",a:"Écart h",min:0,max:13,v:0,f:v=>"h="+lbN(LBH[v])}],
  d(s,G){const f=s.f?Math.abs:x=>x*x,a=s.a,h=LBH[s.h],m=(f(a+h)-f(a))/h,L=(k,c,w,q)=>G.seg(-9,f(a)+k*(-9-a),9,f(a)+k*(9-a),c,w,q),nd=s.f&&!a,t=s.f?Math.sign(a):2*a;G.axes();G.fn(f,"a",3.5);if(!nd)L(t,"g",2,1);L(m,"b",3);G.dot(a,f(a),"g",7);G.dot(a+h,f(a+h),"b",7);
    return`<p class="big">Pente de la sécante : \\(\\dfrac{f(a+h)-f(a)}{h}=${lbN(m)}\\)</p>`+(nd?`<p>À droite de \\(0\\) la pente vaut \\(1\\), à gauche elle vaut \\(-1\\) : il n'y a pas de limite, \\(|x|\\) n'est pas dérivable en \\(0\\).</p>`:`<p>Pente de la tangente (en vert) : \\(f'${a%1?`\\left(${lbN(a)}\\right)`:`(${a})`}=${lbN(t)}\\). ${s.f?"":`Ici, la pente de la sécante est \\(2a+h\\).`}</p>`)},
  obs:[["Avec \\(x^2\\), pourquoi ne prend-on pas directement \\(h=0\\) ?","Le quotient deviendrait \\(\\frac00\\). On simplifie d'abord par \\(h\\neq0\\) pour obtenir \\(2a+h\\), puis on fait tendre \\(h\\) vers \\(0\\)."],["Choisissez \\(|x|\\) et \\(a=0\\), puis prenez \\(h\\) négatif. Que voit-on ?","La sécante passe brusquement de la pente \\(1\\) à la pente \\(-1\\) : la courbe a un point anguleux."]]};
const LBH=[3,2,1,.5,.25,.125,.0625,-.0625,-.125,-.25,-.5,-1,-2,-3];

LABO.arcs={th:"c08t1",ti:"Quel angle la fonction réciproque choisit-elle ?",but:"L'angle \\(x\\) est en orange. L'angle vert est celui que renvoie la fonction réciproque.",
  vue:{x:[-1.75,1.75],y:[-1.35,1.35]},ctl:[{k:"f",l:"Fonction",v:0,o:["\\(\\arcsin(\\sin x)\\)","\\(\\arccos(\\cos x)\\)"]},{k:"k",l:"Angle",a:"Angle x",min:-24,max:24,v:8,f:v=>"x="+lbPi(v)}],
  d(s,G){const m=((s.k%24)+24)%24,c=s.f,r=c?(m<=12?m:24-m):(m<=6?m:m<=18?12-m:m-24),A=s.k*Math.PI/12,B=r*Math.PI/12;G.axes(1,1,false);G.ring(0,0,1);
    G.par(Math.cos,Math.sin,c?0:-Math.PI/2,c?Math.PI:Math.PI/2,"g",5);if(c)G.seg(Math.cos(A),-1.3,Math.cos(A),1.3,"dim",1.6,1);else G.seg(-1.7,Math.sin(A),1.7,Math.sin(A),"dim",1.6,1);
    G.par(t=>(.28+.02*Math.abs(t)/Math.PI)*Math.cos(t),t=>(.28+.02*Math.abs(t)/Math.PI)*Math.sin(t),0,A,"a",2.5);G.arr(0,0,Math.cos(A),Math.sin(A),"a");G.arr(0,0,Math.cos(B),Math.sin(B),"g",m===((r%24)+24)%24?1.5:3.5);
    const I=c?"[0,\\pi]":"\\left[-\\dfrac{\\pi}{2},\\dfrac{\\pi}{2}\\right]",f=c?"cos":"sin";
    return`<p>\\(\\${f} x=${c?lbCos(s.k):lbSin(s.k)}\\)</p><p class="big">\\(\\arc${f}(\\${f} x)=${lbPi(r)}\\)</p><p>${r===s.k?`On retrouve \\(x\\), car \\(x\\in${I}\\).`:`Ce n'est pas \\(x\\), car \\(x\\notin${I}\\). La fonction renvoie l'angle de \\(${I}\\) qui a le même ${c?"cosinus":"sinus"}.`}</p>`},
  obs:[["Pourquoi l'arc vert suffit-il ?","Quand on parcourt cet arc, le sinus (ou le cosinus) prend chaque valeur de \\([-1,1]\\) une fois et une seule. C'est ce qu'il faut pour définir la réciproque."],["Pour quels angles a-t-on \\(\\arcsin(\\sin x)=\\pi-x\\) ?","Pour \\(x\\in\\left[\\frac{\\pi}{2},\\frac{3\\pi}{2}\\right]\\) : \\(\\pi-x\\) a le même sinus que \\(x\\) et tombe dans le bon intervalle."]]};

const lbFact=n=>n<2?1:n*lbFact(n-1);
LABO.dl={th:"c09t2",ti:"Le polynôme qui colle à la courbe",but:"Courbe de \\(f\\) en orange, partie régulière du DL en \\(0\\) en bleu.",
  vue:{x:[-4,4],y:[-3,3]},ctl:[{k:"f",l:"Fonction",v:0,o:["\\(\\sin x\\)","\\(\\cos x\\)","\\(e^x\\)","\\(\\ln(1+x)\\)","\\(\\dfrac{1}{1-x}\\)","\\(\\sqrt{1+x}\\)"]},{k:"n",l:"Ordre",a:"Ordre n",min:0,max:8,v:3,f:v=>"n="+v}],
  d(s,G){const F=[["\\sin x",Math.sin,k=>k%2?[k%4===1?1:-1,lbFact(k)]:[0,1]],["\\cos x",Math.cos,k=>k%2?[0,1]:[k%4?-1:1,lbFact(k)]],["e^x",Math.exp,k=>[1,lbFact(k)]],["\\ln(1+x)",x=>x>-1?Math.log(1+x):NaN,k=>k?[k%2?1:-1,k]:[0,1]],["\\dfrac{1}{1-x}",x=>Math.abs(1-x)<.01?NaN:1/(1-x),()=>[1,1]],["\\sqrt{1+x}",x=>x>=-1?Math.sqrt(1+x):NaN,k=>[[1,1],[1,2],[-1,8],[1,16],[-5,128],[7,256],[-21,1024],[33,2048],[-429,32768]][k]]][s.f];
    const C=[...Array(s.n+1)].map((_,k)=>F[2](k)),P=x=>C.reduceRight((a,[p,q])=>a*x+p/q,0);G.axes();
    if(s.f===4){G.fn(F[1],"a",4,0,-4,.99);G.fn(F[1],"a",4,0,1.01,4)}else G.fn(F[1],"a",4,0,s.f===3?-.999:s.f===5?-1:-4,4);G.fn(P,"b",2.5);G.dot(0,F[1](0),"g",6);
    const t=C.map(([p,q],k)=>{if(!p)return"";const x=k?k>1?"x^"+k:"x":"",a=Math.abs(p);return(p<0?"-":"+")+(q===1?(a===1&&k?"":a):k?`\\dfrac{${a===1?x:a+x}}{${q}}`:"")+(q===1?x:"")}).join("").replace(/^\+/,"")||"0";
    return`<p class="big scr">\\(${F[0]}=${t==="0"?"":t+"+"}o(${s.n?s.n>1?"x^"+s.n:"x":"1"})\\)</p><p>${s.f===3||s.f===4?"Même en montant l'ordre, l'approximation reste limitée : au-delà de \\(|x|=1\\), les deux courbes se séparent.":s.f===5?"Autour de \\(0\\), les courbes se confondent. Loin de \\(0\\), le polynôme s'échappe.":"En montant l'ordre, la zone où les courbes se confondent s'élargit."}</p>`},
  obs:[["Avec \\(\\sin x\\), pourquoi rien ne change entre l'ordre \\(3\\) et l'ordre \\(4\\) ?","La fonction est impaire : il n'y a que des puissances impaires. Le terme en \\(x^4\\) est nul, mais le reste \\(o(x^4)\\) est plus précis."],["Le DL en \\(0\\) dit-il quelque chose pour \\(x=3\\) ?","Non. Un DL est une information locale : il décrit \\(f\\) quand \\(x\\) tend vers \\(0\\)."]]};

LABO.fraction={th:"c10t2",ti:"Chaque pôle a son morceau",but:"\\(F(x)=\\dfrac{a}{x-1}+\\dfrac{b}{x+2}\\) en orange, ses deux morceaux en pointillés.",
  vue:{x:[-6,5],y:[-6,6],h:440},ctl:[{k:"a",l:"Au pôle \\(1\\)",a:"Coefficient a au pôle 1",min:-3,max:3,v:2,f:v=>"a="+v},{k:"b",l:"Au pôle \\(-2\\)",a:"Coefficient b au pôle moins 2",min:-3,max:3,v:-1,f:v=>"b="+v}],
  d(s,G){const{a,b}=s,A=x=>a/(x-1),B=x=>b/(x+2),e=.004;G.axes();G.seg(1,-7,1,7,"dim",1.4,1);G.seg(-2,-7,-2,7,"dim",1.4,1);
    [[-6,1-e],[1+e,5]].forEach(r=>a&&G.fn(A,"b",2,1,...r));[[-6,-2-e],[-2+e,5]].forEach(r=>b&&G.fn(B,"g",2,1,...r));[[-6,-2-e],[-2+e,1-e],[1+e,5]].forEach(r=>G.fn(x=>A(x)+B(x),"a",3.5,0,...r));
    const n=lbSum([[String(a+b),a+b,"x"],[String(2*a-b),2*a-b,""]]);
    return`<p class="big">\\(F(x)=${!a&&!b?"0":!a?(b<0?"-":"")+`\\dfrac{${Math.abs(b)}}{x+2}`:!b?(a<0?"-":"")+`\\dfrac{${Math.abs(a)}}{x-1}`:`\\dfrac{${n}}{(x-1)(x+2)}`}\\)</p><p>${a?`Près de \\(1\\), \\(F\\) se comporte comme \\(${a<0?"-":""}\\dfrac{${Math.abs(a)}}{x-1}\\) (bleu).`:"\\(a=0\\) : \\(1\\) n'est plus un pôle."} ${b?`Près de \\(-2\\), comme \\(${b<0?"-":""}\\dfrac{${Math.abs(b)}}{x+2}\\) (vert).`:"\\(b=0\\) : \\(-2\\) n'est plus un pôle."}</p>`},
  obs:[["Pourquoi l'autre morceau ne compte-t-il plus tout près d'un pôle ?","Près de \\(1\\), \\(\\frac{a}{x-1}\\) devient aussi grand que l'on veut, alors que \\(\\frac{b}{x+2}\\) reste proche de \\(\\frac b3\\). C'est ce que la méthode du cache exploite."]]};

LABO.riemann={th:"c11t1",ti:"Une intégrale est une somme",but:"Aire sous \\(y=x^2\\) entre \\(0\\) et \\(1\\), approchée par des rectangles.",
  vue:{x:[-.12,1.12],y:[-.12,1.12],h:460},ctl:[{k:"n",l:"Rectangles",a:"Nombre de rectangles",min:1,max:30,v:5,f:v=>"n="+v},{k:"c",l:"Hauteur prise",v:0,o:["à droite","à gauche"]}],
  d(s,G){const n=s.n;for(let i=0;i<n;i++){const h=((s.c?i:i+1)/n)**2;G.poly([[i/n,0],[(i+1)/n,0],[(i+1)/n,h],[i/n,h]],"b","b",1.2,.35)}G.axes(1,1,false);G.fn(x=>x*x,"a",4,0,0,1.06);G.txt(1,0,"1","dim",0,18,"middle");G.txt(0,1,"1","dim",-10,5,"end");G.seg(0,1,1,1,"dim",1,1);
    const S=s.c?(n-1)*(2*n-1):(n+1)*(2*n+1),E=s.c?3*n-1:3*n+1;
    return`<p class="big">Somme des aires : \\(${lbQ(S,6*n*n)}\\)</p><p>Aire exacte : \\(\\displaystyle\\int_0^1x^2\\,dx=\\dfrac13\\)</p><p>Écart : \\(${lbQ(E,6*n*n)}\\), les rectangles sont ${s.c?"en dessous":"au-dessus"} de la courbe.</p>`},
  obs:[["Que représente \\(dx\\) dans l'intégrale ?","La largeur d'un rectangle, quand elle devient infiniment petite. \\(f(x)\\,dx\\) est l'aire d'un rectangle et \\(\\int\\) est un « S » allongé, pour « somme »."],["On double le nombre de rectangles. Que devient l'écart ?","Il est à peu près divisé par \\(2\\) : à droite, il vaut exactement \\(\\frac{1}{2n}+\\frac{1}{6n^2}\\)."]]};

LABO.famille={th:"c12t1",ti:"Une équation, une infinité de courbes",but:"Solutions de \\(y'+ay=b\\). Déplacez le point de départ \\((0,y_0)\\) : une seule courbe y passe.",
  vue:{x:[-1,5],y:[-4,4],h:420},pts:[{k:"m",n:"de départ",c:"g",v:[0,3],lim:[[0,0],[-3,3]]}],ctl:[{k:"a",l:"Coefficient",a:"Coefficient a",min:.5,max:2,step:.5,v:1,f:v=>"a="+lbN(v)},{k:"b",l:"Second membre",a:"Second membre b",min:-2,max:2,v:1,f:v=>"b="+v}],
  d(s,G){const{a,b}=s,c=b/a,l=s.m[1]-c;G.axes();for(let k=-6;k<=6;k++)if(k)G.fn(x=>c+k*Math.exp(-a*x),"rgba(159,176,207,.4)",1.3);G.seg(-1,c,5,c,"b",2.5,1);G.fn(x=>c+l*Math.exp(-a*x),"a",4);
    const C=lbQ(b*2,a*2),L=lbQ(Math.round(2*a*s.m[1]-2*b),2*a),E=`e^{${a===1?"-x":"-"+lbN(a).replace("dfrac","frac")+"x"}}`;
    return`<p class="big">\\(y(x)=${l?lbSum([[C,c,""],[L,l,E]]):C}\\)</p><p>${l?`Départ \\(y(0)=${s.m[1]}\\), donc \\(\\lambda=${L}\\).`:"Ici \\(\\lambda=0\\) : on part déjà de la solution constante."} Toutes les solutions tendent vers \\(\\dfrac ba=${C}\\) (pointillés bleus).</p>`},
  obs:[["Deux courbes de la famille peuvent-elles se couper ?","Non. Par un point donné, il passe une seule solution : c'est ce que dit la condition initiale."],["Que change le coefficient \\(a\\) ?","La vitesse à laquelle on rejoint la limite : plus \\(a\\) est grand, plus le terme \\(\\lambda e^{-ax}\\) disparaît vite."]]};

LABO.ressort={th:"c12t3",ti:"Masse, ressort et amortisseur",but:"Solution de \\(y''+by'+4y=0\\) avec \\(y(0)=1\\) et \\(y'(0)=0\\). On règle le frottement \\(b\\).",
  vue:{x:[-.4,8],y:[-1.15,1.25],h:380},ctl:[{k:"b",l:"Frottement",a:"Frottement b",min:0,max:7,v:1,f:v=>"b="+v}],
  d(s,G){const b=s.b,D=b*b-16,q=Math.sqrt(Math.abs(D))/2,r=-b/2;const f=D<0?x=>Math.exp(r*x)*(Math.cos(q*x)-r/q*Math.sin(q*x)):D===0?x=>(1+2*x)*Math.exp(-2*x):x=>((r-q)*Math.exp((r+q)*x)-(r+q)*Math.exp((r-q)*x))/(-2*q);
    G.axes(1,1);if(D<0&&b){const m=Math.sqrt(1+r*r/q/q);G.fn(x=>m*Math.exp(r*x),"dim",1.5,1,0,8);G.fn(x=>-m*Math.exp(r*x),"dim",1.5,1,0,8)}G.fn(f,D<0?"a":D?"b":"g",4,0,0,8);G.dot(0,1,"g",6);
    const[u,v]=lbSq(Math.abs(D)),R=v===1?String(u):lbR(Math.abs(D)),half=u%2===0,w=v===1?lbQ(u,2):half?lbR(Math.abs(D)/4):`\\dfrac{${R}}{2}`,rr=b?lbQ(-b,2):"",x=t=>t==="1"?"x":t+"\\,x";
    const ce=`\\(r^2${b?"+"+(b>1?b:"")+"r":""}+4=0\\), \\(\\;\\Delta=${D}\\)`,ex=b===2?"e^{-x}":b?`e^{${lbQ(-b,2).replace("dfrac","frac")}x}`:"";
    if(D<0)return`<p>${ce}, \\(\\;r=${rr}\\pm${w==="1"?"":w}i\\)</p><p class="big">\\(y=${b?ex+"\\left(":""}\\lambda\\cos\\left(${x(w)}\\right)+\\mu\\sin\\left(${x(w)}\\right)${b?"\\right)":""}\\)</p><p>${b?"Le système <b>oscille</b> et l'amplitude diminue entre les deux pointillés.":"Sans frottement, il oscille indéfiniment."}</p>`;
    if(!D)return`<p>${ce}, \\(\\;r=-2\\) racine double</p><p class="big">\\(y=(\\lambda x+\\mu)e^{-2x}\\)</p><p><b>Régime critique</b> : c'est la limite, le système revient sans osciller.</p>`;
    const g=[(-b+Math.sqrt(D))/2,(-b-Math.sqrt(D))/2],e=v===1?g.map(t=>lbQ(Math.round(t*2),2)):[`\\dfrac{-${b}+${R}}{2}`,`\\dfrac{-${b}-${R}}{2}`],E=v===1?e:half?[`-${b/2}+${w}`,`-${b/2}-${w}`]:e;
    return`<p>${ce}, \\(\\;r_1=${E[0]}\\), \\(\\;r_2=${E[1]}\\)</p><p class="big">\\(y=\\lambda e^{r_1x}+\\mu e^{r_2x}\\)</p><p>Frottement fort : le système revient <b>lentement</b>, sans osciller.</p>`},
  obs:[["Pour quel frottement revient-on au repos sans osciller, le plus vite ?","Pour \\(b=4\\), quand \\(\\Delta=0\\). Au-delà, une des deux racines se rapproche de \\(0\\) et le retour ralentit."],["Où lit-on l'oscillation dans les racines ?","Dans la partie imaginaire : elle donne la pulsation. La partie réelle donne la vitesse à laquelle l'amplitude diminue."]]};

LABO.tangent={th:"c13t1",ti:"Dérivées partielles et plan tangent",but:"Coupe à \\(y\\) fixé en orange, coupe à \\(x\\) fixé en vert. Le carré clair est le plan tangent.",
  vue:{x:[-3.1,3.1],y:[-2.3,2.7],h:470},ctl:[{k:"f",l:"Surface \\(z=f(x,y)\\)",v:0,o:["\\(x^2+y^2\\)","\\(xy\\)","\\(x^2-y^2\\)"]},{k:"x",l:"Abscisse",a:"Abscisse x0",min:-1.5,max:1.5,step:.5,v:1,f:v=>"x_0="+lbN(v)},{k:"y",l:"Ordonnée",a:"Ordonnée y0",min:-1.5,max:1.5,step:.5,v:-.5,f:v=>"y_0="+lbN(v)},{...lbTurn,v:5}],
  d(s,G){const F=[[(x,y)=>x*x+y*y,(x,y)=>2*x,(x,y)=>2*y,.24,-1],[(x,y)=>x*y,(x,y)=>y,(x,y)=>x,.36,0],[(x,y)=>x*x-y*y,(x,y)=>2*x,(x,y)=>-2*y,.32,0]][s.f],{x,y}=s,f=F[0],p=F[1](x,y),q=F[2](x,y),z=f(x,y),of=F[4],P0=G.surf((a,b)=>f(a,b)+of*3,s.az*Math.PI/18,F[3]),P=(a,b,c)=>P0(a,b,c+of*3),R=[...Array(41)].map((_,i)=>-2+i/10),T=(a,b)=>z+p*(a-x)+q*(b-y);
    G.path3(P,R.map(t=>[t,y,f(t,y)]),"a",3.5);G.path3(P,R.map(t=>[x,t,f(x,t)]),"g",3.5);const c=.85;G.poly([[x-c,y-c],[x+c,y-c],[x+c,y+c],[x-c,y+c]].map(([a,b])=>P(a,b,T(a,b))),"x","x",1.2,.3);
    G.path3(P,[[x-c,y,T(x-c,y)],[x+c,y,T(x+c,y)]],"a",2,1);G.path3(P,[[x,y-c,T(x,y-c)],[x,y+c,T(x,y+c)]],"g",2,1);G.dot(...P(x,y,z),"x",6);
    const sh=(n,v)=>v?`${v%1?"\\left(":"("}${n}${v<0?"+":"-"}${lbN(Math.abs(v))}${v%1?"\\right)":")"}`:n;
    return`<p>\\(\\dfrac{\\partial f}{\\partial x}=${lbN(p)}\\) : pente le long de la coupe orange. \\(\\;\\dfrac{\\partial f}{\\partial y}=${lbN(q)}\\) : pente le long de la coupe verte.</p><p class="big scr">Plan tangent : \\(z=${lbSum([lbT(z,""),lbT(p,sh("x",x)),lbT(q,sh("y",y))])}\\)</p>${p||q?"":"<p>Les deux pentes sont nulles : le plan tangent est horizontal, c'est un point critique.</p>"}`},
  obs:[["Pourquoi faut-il deux dérivées partielles pour le plan tangent ?","Un plan est dirigé par deux vecteurs. La coupe orange donne une direction, la coupe verte donne l'autre."],["Sur \\(xy\\), les coupes sont droites. La surface est-elle plate pour autant ?","Non : la pente \\(\\frac{\\partial f}{\\partial x}=y\\) change quand on déplace la coupe. La surface est vrillée."]]};

LABO.col={th:"c13t4",ti:"Creux, col ou vallée",but:"Surface \\(z=x^2+2b\\,xy+c\\,y^2\\) autour du point critique \\((0,0)\\).",
  vue:{x:[-3.1,3.1],y:[-2.3,2.6],h:460},ctl:[{k:"b",l:"Terme \\(xy\\)",a:"Coefficient b",min:-1.5,max:1.5,step:.5,v:0,f:v=>"b="+lbN(v)},{k:"c",l:"Terme \\(y^2\\)",a:"Coefficient c",min:-2,max:2,step:.25,v:-1,f:v=>"c="+lbN(v)},{...lbTurn,v:4}],
  d(s,G){const{b,c}=s,f=(x,y)=>x*x+2*b*x*y+c*y*y,D=c-b*b;let M=0;for(const x of[-2,0,2])for(const y of[-2,0,2])M=Math.max(M,Math.abs(f(x,y)));const P=G.surf(f,s.az*Math.PI/18,1.35/M,D>0?152:D<0?8:216);G.dot(...P(0,0,0),"a",7);
    return`<p>\\(r=2\\), \\(\\;s=${lbN(2*b)}\\), \\(\\;t=${lbN(2*c)}\\)</p><p class="big">\\(\\Delta=rt-s^2=${lbN(4*D)}\\)</p><p>${D>0?"\\(\\Delta&gt;0\\) et \\(r&gt;0\\) : <b>minimum</b>. On monte dans toutes les directions.":D<0?"\\(\\Delta\\lt0\\) : <b>col</b>. On monte dans certaines directions et on descend dans d'autres.":"\\(\\Delta=0\\) : on ne peut pas conclure avec ce critère. Ici, la surface est une vallée dont le fond est une droite."}</p>`},
  obs:[["Prenez \\(c=1\\), puis augmentez \\(b\\). Que se passe-t-il ?","Pour \\(b=0\\) c'est un creux. Pour \\(b=1\\) le creux devient une vallée, puis au-delà un col : le terme en \\(xy\\) finit par l'emporter."],["Pourquoi \\(r&gt;0\\) et \\(t&gt;0\\) ne suffisent-ils pas pour avoir un minimum ?","Ils disent seulement que l'on monte le long des axes. En diagonale, on peut descendre : c'est \\(s\\) qui le mesure."]]};

LABO.domaine={th:"c14t1",ti:"Balayer un domaine dans les deux sens",but:"La tranche orange parcourt le domaine. Lisez ses extrémités : ce sont les bornes intérieures.",
  vue:{x:[-.35,2.35],y:[-.3,2.3]},ctl:[{k:"D",l:"Domaine",v:0,o:["entre \\(y=x^2\\) et \\(y=x\\)","triangle"]},{k:"v",l:"Tranches",v:0,o:["verticales","horizontales"]},{k:"k",l:"Position",a:"Position de la tranche",min:1,max:7,v:4,f:(v,s)=>(s.v?"y=":"x=")+lbQ(v,s.D?4:8)}],
  d(s,G){const q=s.D?4:8,c=s.k/q,e=.035,z=s.D?1:2,B=(x,y)=>[x*z,y*z];
    const P=s.D?[[0,0],[2,0],[2,2]]:[...[...Array(31)].map((_,i)=>[i/30,(i/30)**2])];G.poly(P.map(p=>B(...p)),"b","b",2.5,.3);
    const lo=s.v?c:s.D?0:c*c,hi=s.v?(s.D?2:Math.sqrt(c)):c;G.seg(...B(-.3,0),...B(2.4,0),"dim",1.6);G.seg(...B(0,-.3),...B(0,2.4),"dim",1.6);
    G.txt(...B(s.D?2:1,0),s.D?"2":"1","dim",0,20,"middle");G.txt(...B(0,s.D?2:1),s.D?"2":"1","dim",-10,5,"end");
    if(!s.D){G.txt(...B(.55,.55),"y = x","b",-12,-12,"end");G.txt(...B(.72,.52),"y = x²","b",10,14)}else G.txt(1,1,"y = x","b",-12,-12,"end");
    G.poly(s.v?[B(lo,c-e/z),B(hi,c-e/z),B(hi,c+e/z),B(lo,c+e/z)]:[B(c-e/z,lo),B(c-e/z,hi),B(c+e/z,hi),B(c+e/z,lo)],"a","a",2,.7);G.dot(...(s.v?B(lo,c):B(c,lo)),"g",6);G.dot(...(s.v?B(hi,c):B(c,hi)),"r",6);
    const C=lbQ(s.k,q),r=Math.sqrt(s.k/q),R=Number.isInteger(r*4)?lbN(r):`\\sqrt{${C}}`,I=s.D?"2":"1";
    const T=s.v?(s.D?["y","2"]:["y","\\sqrt y"]):(s.D?["0","x"]:["x^2","x"]),V=s.v?(s.D?[C,"2"]:[C,R]):(s.D?["0",C]:[lbQ(s.k*s.k,q*q),C]);
    return`<p>Sur cette tranche, \\(${s.v?"x":"y"}\\) va de \\(${V[0]}\\) (vert) à \\(${V[1]}\\) (rouge).</p><p class="big">\\(\\displaystyle\\iint_Df=\\int_0^{${I}}\\left(\\int_{${T[0]}}^{${T[1]}}f(x,y)\\,d${s.v?"x":"y"}\\right)d${s.v?"y":"x"}\\)</p>`},
  obs:[["Pourquoi les bornes intérieures changent-elles quand on passe de vertical à horizontal ?","On décrit le même domaine, mais on lit les bords autrement : \\(y=x^2\\) devient \\(x=\\sqrt y\\)."],["Où place-t-on les bornes qui sont des nombres ?","À l'extérieur : ce sont les positions extrêmes de la tranche. Le résultat final ne doit plus contenir ni \\(x\\) ni \\(y\\)."]]};

LABO.pave={th:"c14t2",ti:"D'où vient le \\(\\rho\\) de \\(\\rho\\,d\\rho\\,d\\theta\\) ?",but:"Un petit pavé en polaires : un morceau d'anneau, de largeur \\(d\\rho\\) et d'angle \\(d\\theta=\\dfrac{\\pi}{12}\\).",
  vue:{x:[-.4,6],y:[-.4,4.6]},ctl:[{k:"r",l:"Rayon",a:"Rayon rho",min:1,max:4,v:2,f:v=>"\\rho="+v},{k:"n",l:"Largeur",a:"Largeur d rho",min:1,max:10,v:1,f:v=>"d\\rho="+lbQ(1,v)}],
  d(s,G){const a=Math.PI/12,t0=4*a/2;G.axes(9,9,false);for(let r=1;r<=6;r++)G.par(t=>r*Math.cos(t),t=>r*Math.sin(t),0,Math.PI/2,"rgba(159,176,207,.4)",1.2);for(let k=0;k<=6;k++)G.seg(0,0,7*Math.cos(k*a),7*Math.sin(k*a),"rgba(159,176,207,.4)",1.2);
    const h=1/s.n,L=(r,c,t)=>{const P=[];for(let i=0;i<=12;i++)P.push([r*Math.cos(t0+a*i/12),r*Math.sin(t0+a*i/12)]);for(let i=12;i>=0;i--)P.push([(r+h)*Math.cos(t0+a*i/12),(r+h)*Math.sin(t0+a*i/12)]);G.poly(P,c,c,2,t)};L(s.r,"a",.6);
    G.txt((s.r+h/2)*Math.cos(t0),(s.r+h/2)*Math.sin(t0),"dρ","a",4,22,"middle");G.txt((s.r-.1)*Math.cos(t0+a/2),(s.r-.1)*Math.sin(t0+a/2),"ρ dθ","b",-6,6,"end");
    return`<p>Aire exacte du pavé : \\(${lbPi(2*s.r*s.n+1,24*s.n*s.n)}\\)</p><p>\\(\\rho\\,d\\rho\\,d\\theta=${lbPi(s.r,12*s.n)}\\)</p><p class="big">Quotient des deux : \\(${lbQ(2*s.r*s.n+1,2*s.r*s.n)}\\)</p><p>Quand \\(d\\rho\\) diminue, le quotient tend vers \\(1\\). Un pavé très petit ressemble à un rectangle de côtés \\(d\\rho\\) et \\(\\rho\\,d\\theta\\).</p>`},
  obs:[["Pourquoi \\(d\\rho\\,d\\theta\\) seul serait-il faux ?","À angle égal, un pavé loin du centre est plus grand qu'un pavé proche : son arc mesure \\(\\rho\\,d\\theta\\). Le facteur \\(\\rho\\) en tient compte."]]};

LABO.param={th:"c15t1",ti:"Le point, sa trajectoire et sa vitesse",but:"Faites avancer \\(t\\). La flèche bleue est le vecteur dérivé \\(\\vec M'(t)\\), réduit pour rester lisible.",
  vue:{x:[-1.6,1.6],y:[-1.3,1.3]},ctl:[{k:"c",l:"Courbe",v:0,o:["astroïde","cycloïde","boucle en 8"]},{k:"t",l:"Paramètre",a:"Paramètre t",min:0,max:48,v:5,f:v=>"t="+lbPi(v,24)}],
  d(s,G){const S=Math.sin,C=Math.cos,z=(x,y)=>[(x-Math.PI)/2.15,(y-1)/2.15],D=[
      {x:t=>C(t)**3,y:t=>S(t)**3,u:t=>-3*C(t)**2*S(t),v:t=>3*S(t)**2*C(t),m:(x,y)=>[x*1.15,y*1.15],e:"\\begin{cases}x=\\cos^3t\\\\y=\\sin^3t\\end{cases}",d:"-3\\cos^2t\\,\\sin t","f":"3\\sin^2t\\,\\cos t"},
      {x:t=>t-S(t),y:t=>1-C(t),u:t=>1-C(t),v:S,m:z,e:"\\begin{cases}x=t-\\sin t\\\\y=1-\\cos t\\end{cases}",d:"1-\\cos t",f:"\\sin t"},
      {x:S,y:t=>S(2*t),u:C,v:t=>2*C(2*t),m:(x,y)=>[x*1.1,y*1.1],e:"\\begin{cases}x=\\sin t\\\\y=\\sin 2t\\end{cases}",d:"\\cos t",f:"2\\cos 2t"}][s.c],t=s.t*Math.PI/24,m=D.m;
    if(s.c===1)G.seg(-9,z(0,0)[1],9,z(0,0)[1],"dim",1.6);else G.axes(9,9,false);
    G.par(a=>m(D.x(a),D.y(a))[0],a=>m(D.x(a),D.y(a))[1],0,2*Math.PI,"rgba(255,179,71,.35)",2);if(t)G.par(a=>m(D.x(a),D.y(a))[0],a=>m(D.x(a),D.y(a))[1],0,t,"a",4);
    if(s.c===1){const q=z(t,1);G.ring(...q,1/2.15,"dim",1.5);G.seg(...q,...m(D.x(t),D.y(t)),"dim",1.5)}
    const M=m(D.x(t),D.y(t)),u=D.u(t),v=D.v(t),n=Math.abs(u)<1e-9,o=Math.abs(v)<1e-9;G.arr(...M,M[0]+u*.32,M[1]+v*.32,"b");G.dot(...M,"g",7);
    let r;if(n&&o)r=s.c?`\\(\\vec M'(t)=\\vec0\\) : <b>point stationnaire</b>. La première dérivée non nulle est \\(\\vec M''(t)=${lbV(0,1)}\\) : la tangente est verticale, c'est un point de rebroussement.`:`\\(\\vec M'(t)=\\vec0\\) : <b>point stationnaire</b>. La tangente, donnée par \\(\\vec M''(t)\\), est ${s.t%24?"verticale":"horizontale"} : c'est un point de rebroussement.`;
    else r=(n?"\\(x'(t)=0\\) : tangente <b>verticale</b>, ":`\\(x\\) ${u>0?"augmente":"diminue"}, `)+(o?"\\(y'(t)=0\\) : tangente <b>horizontale</b>.":`\\(y\\) ${v>0?"augmente":"diminue"}.`);
    return`<p>\\(${D.e}\\) \\(\\;\\vec M'(t)=${lbV(D.d,D.f)}\\)</p><p class="big">${r}</p>`},
  obs:[["Sur l'astroïde, que fait la flèche bleue à l'approche d'une pointe ?","Elle raccourcit jusqu'à devenir nulle, puis repart en sens inverse. Le point ralentit, s'arrête et fait demi-tour."],["La boucle en 8 passe deux fois par l'origine. Combien y a-t-il de tangentes ?","Deux : une pour \\(t=0\\) et une pour \\(t=\\pi\\). La tangente dépend du paramètre, pas seulement du point."]]};

LABO.polaire={th:"c16t1",ti:"Tracer une courbe polaire point par point",but:"La demi-droite grise tourne de l'angle \\(\\theta\\). Le point est placé dessus, à la distance \\(\\rho(\\theta)\\).",
  vue:{x:[-2.4,2.4],y:[-1.9,1.9]},ctl:[{k:"c",l:"Courbe",v:0,o:["\\(\\rho=1+\\cos\\theta\\)","\\(\\rho=\\cos2\\theta\\)","\\(\\rho=\\theta\\)"]},{k:"k",l:"Angle",a:"Angle thêta",min:0,max:24,v:4,f:v=>"\\theta="+lbPi(v)}],
  d(s,G){const D=[[t=>1+Math.cos(t),t=>-Math.sin(t),1],[t=>Math.cos(2*t),t=>-2*Math.sin(2*t),1.65],[t=>t,()=>1,.26]][s.c],k=s.k,t=k*Math.PI/12,z=D[2],r=D[0](t),X=a=>z*D[0](a)*Math.cos(a),Y=a=>z*D[0](a)*Math.sin(a),n=r<-1e-9,o=Math.abs(r)<1e-9;
    G.axes(9,9,false);G.par(X,Y,0,2*Math.PI,"rgba(255,179,71,.35)",2);if(k)G.par(X,Y,0,t,"a",4);G.seg(0,0,4*Math.cos(t),4*Math.sin(t),"dim",2);if(n)G.seg(0,0,X(t),Y(t),"r",3.5);else G.seg(0,0,X(t),Y(t),"g",3.5);
    const c=Math.cos(t),q=Math.sin(t),d=D[1](t),u=d*c-r*q,v=d*q+r*c;G.arr(X(t),Y(t),X(t)+.4*u,Y(t)+.4*v,"b",3);G.dot(X(t),Y(t),n?"r":"g",7);
    const c1=lbCos(k),R=[c1==="1"?"2":c1==="-1"||c1==="-"+lbCosT[0]?"0":c1==="0"?"1":c1==="\\dfrac12"?"\\dfrac32":c1==="-\\dfrac12"?"\\dfrac12":"1"+(c1[0]==="-"?c1:"+"+c1),lbCos(2*k),lbPi(k)][s.c],p=s.c===0?lbSin(-k):s.c===1?lbSin(-2*k)==="0"?"0":(l=>({"\\dfrac12":"1","-\\dfrac12":"-1","1":"2","-1":"-2","\\dfrac{\\sqrt3}{2}":"\\sqrt3","-\\dfrac{\\sqrt3}{2}":"-\\sqrt3"})[l])(lbSin(-2*k)):"1";
    return`<p class="big">\\(\\rho=${R.replace("-0","0")}\\), \\(\\;\\rho'=${p.replace(/^-0$/,"0")}\\)</p><p>${o?(Math.abs(d)>1e-9?"\\(\\rho=0\\) : la courbe passe par l'origine, et sa tangente est la droite d'angle \\(\\theta\\).":"\\(\\rho=0\\) : la courbe passe par l'origine, et sa tangente est la droite d'angle \\(\\theta\\). Comme \\(\\rho'=0\\) aussi et que \\(\\rho\\) ne change pas de signe, on a une pointe."):n?"\\(\\rho\\lt0\\) : on place le point <b>de l'autre côté</b> de l'origine.":"\\(\\rho&gt;0\\) : le point est sur la demi-droite."} La flèche bleue dirige la tangente.</p>`},
  obs:[["Sur \\(\\rho=\\cos2\\theta\\), où est dessiné le pétale quand \\(\\theta\\) va de \\(\\frac{\\pi}{4}\\) à \\(\\frac{3\\pi}{4}\\) ?","En bas, alors que la demi-droite pointe vers le haut : \\(\\rho\\) y est négatif."],["Pourquoi un seul tour suffit-il pour les deux premières courbes, mais pas pour la spirale ?","\\(\\rho\\) est périodique dans les deux premiers cas : après \\(2\\pi\\), on repasse au même endroit. Dans la spirale, \\(\\rho\\) grandit à chaque tour."]]};

LABO.retard={th:"c17t2",ti:"Retarder ou couper un signal",but:"Le signal de départ est en pointillés. Comparez les deux écritures.",
  vue:{x:[-.6,7],y:[-.35,1.35],h:340},ctl:[{k:"f",l:"Signal \\(f(t)\\)",v:0,o:["\\(e^{-t}\\)","\\(t\\)"]},{k:"m",l:"Opération",v:0,o:["\\(f(t-a)\\,U(t-a)\\)","\\(f(t)\\,U(t-a)\\)"]},{k:"a",l:"Instant",a:"Instant a",min:0,max:4,step:.5,v:2,f:v=>"a="+lbN(v)}],
  d(s,G){const f=s.f?t=>t/5:t=>Math.exp(-t),a=s.a,g=s.m?f:t=>f(t-a),n=lbN(a),z=a?`e^{-${a===1?"":n.replace("dfrac","frac")}p}`:"";G.axes(1,9);G.fn(f,"dim",2,1,0,7);if(a)G.seg(0,0,a,0,"a",4);G.fn(g,"a",4,0,a,7);if(g(a)>.01)G.seg(a,0,a,g(a),"a",1.8,1);G.dot(a,g(a),"g",6);
    const F=s.f?"\\dfrac{1}{p^2}":"\\dfrac{1}{p+1}",m=z?z+"\\times ":"";
    const L=!a?F:s.m?(s.f?`${m}\\left(\\dfrac{1}{p^2}+${a===1?"\\dfrac1p":a%1?`\\dfrac{${a*2}}{2p}`:`\\dfrac{${a}}{p}`}\\right)`:`e^{-${n.replace("dfrac","frac")}}\\times ${m}${F}`):m+F;
    return`<p class="big">Transformée : \\(${L}\\)</p><p>${!a?"Avec \\(a=0\\), les deux écritures donnent le même signal.":s.m?`Le signal est <b>coupé</b> avant \\(t=${n}\\), mais il n'est pas déplacé. On réécrit \\(f(t)\\) en fonction de \\(t-${n}\\) avant d'appliquer la règle du retard.`:`Le signal est <b>décalé</b> de \\(${n}\\). La règle du retard s'applique directement : on multiplie par \\(${z}\\).`}</p>`},
  obs:[["À quoi reconnaît-on un vrai retard dans l'écriture ?","Au même décalage partout : \\(t-a\\) apparaît à la fois dans \\(f\\) et dans \\(U\\)."]]};

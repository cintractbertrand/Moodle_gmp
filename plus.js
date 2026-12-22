/* plus.js : recherche, quiz de révision, « À retravailler », formulaire, réponses exactes, progression.
   Chargé avant le script principal de index.html ; utilise ses variables globales (CHAPTERS, LESSONS, PROG, go, card…). */
"use strict";

/* ---------- réponses exactes : √13, 3π/4, 2e^3, ln(5/2)… ---------- */
const EX_FN={sqrt:Math.sqrt,ln:Math.log,exp:Math.exp,sin:Math.sin,cos:Math.cos,tan:Math.tan,arctan:Math.atan,arcsin:Math.asin,arccos:Math.acos};
function exParse(src,allow){
  const s=String(src).toLowerCase().replace(/[−–]/g,"-").replace(/[×·]/g,"*").replace(/÷/g,"/").replace(/,/g,".").replace(/π/g,"pi").replace(/√/g,"sqrt").replace(/²/g,"^2").replace(/³/g,"^3").replace(/racine/g,"sqrt").replace(/atan/g,"arctan").replace(/log/g,"ln");
  const T=[];const re=/\s*(\d+(?:\.\d+)?|\.\d+|arctan|arcsin|arccos|sqrt|exp|ln|sin|cos|tan|pi|e|[-+*\/^()|])/y;let m,p=0;
  while(p<s.length){if(/^\s*$/.test(s.slice(p)))break;re.lastIndex=p;m=re.exec(s);if(!m)return null;T.push(m[1]);p=re.lastIndex}
  if(!T.length)return null;
  let i=0;const bad=()=>{throw 0},ok=new Set(String(allow||"").split(" "));
  const N=(v,t,k)=>({v,t,k});/* k : 0 somme, 1 produit, 2 puissance, 3 atome */
  const par=a=>a.k<2?"\\left("+a.t+"\\right)":a.t;
  const expr=()=>{let a=term();while(T[i]==="+"||T[i]==="-"){const o=T[i++],b=term();a=N(o==="+"?a.v+b.v:a.v-b.v,a.t+o+(b.k===0?"\\left("+b.t+"\\right)":b.t),0)}return a};
  const starts=t=>t!==undefined&&!/^[-+*\/^)|]$/.test(t);
  const term=()=>{let a=un();for(;;){
    if(T[i]==="*"||T[i]==="/"){const o=T[i++],b=un();a=o==="*"?N(a.v*b.v,(a.k<1?par(a):a.t)+"\\times "+(b.k<1||b.t[0]==="-"?"\\left("+b.t+"\\right)":b.t),1):N(a.v/b.v,"\\dfrac{"+a.t+"}{"+b.t+"}",1)}
    else if(starts(T[i])){const num=/^[\d.]/.test(T[i]),b=pw();a=N(a.v*b.v,(a.k<1?par(a):a.t)+(num?"\\times ":"\\,")+(b.k<1?par(b):b.t),1)}
    else return a}};
  const un=()=>{if(T[i]==="-"){i++;const a=un();return N(-a.v,"-"+(a.k<1?par(a):a.t),a.k<1?1:Math.min(a.k,1))}if(T[i]==="+"){i++;return un()}return pw()};
  const pw=()=>{const a=at();if(T[i]==="^"){i++;const b=T[i]==="-"?un():pw();return N(Math.pow(a.v,b.v),(a.k<3?"\\left("+a.t+"\\right)":a.t)+"^{"+b.t.replace(/\\dfrac/g,"\\frac")+"}",2)}return a};
  const at=()=>{const t=T[i++];if(t===undefined)bad();
    if(/^[\d.]/.test(t))return N(+t,t.replace(".","{,}"),3);
    if(t==="pi")return N(Math.PI,"\\pi",3);if(t==="e")return N(Math.E,"e",3);
    if(t==="("){const a=expr();if(T[i++]!==")")bad();return N(a.v,a.k>=2?a.t:a.t,a.k)}
    if(EX_FN[t]){if(t!=="sqrt"&&t!=="exp"&&!ok.has(t))bad();
      const a=at();const f=EX_FN[t](a.v);
      return N(f,t==="sqrt"?"\\sqrt{"+a.t+"}":t==="exp"?"e^{"+a.t+"}":"\\"+t+(a.k===3&&!/^\\s/.test(a.t)?" "+a.t:"\\left("+a.t+"\\right)"),t==="sqrt"?3:2)}
    bad()};
  try{const a=expr();return i===T.length&&isFinite(a.v)?a:null}catch(e){return null}
}
/* valeurs exactes en LaTeX pour les corrigés */
function exFrac(x){if(Math.abs(x-Math.round(x))<1e-9*Math.max(1,Math.abs(x)))return[Math.round(x),1];
  let h=1,h0=0,k=0,k1=1,b=Math.abs(x);for(let n=0;n<20;n++){const a=Math.floor(b);[h,h0]=[a*h+h0,h];[k,k1]=[a*k+k1,k];if(Math.abs(Math.abs(x)-h/k)<1e-10*Math.max(1,Math.abs(x)))break;b=1/(b-a)}return[x<0?-h:h,k]}
const exTex=(sg,up,dn)=>(sg?"-":"")+(dn===1?up:"\\dfrac{"+up+"}{"+dn+"}");
const EXTEX={
  frac:x=>{const[p,q]=exFrac(x);return exTex(p<0,String(Math.abs(p)),q)},
  /* coefficient devant une lettre : rien pour 1 */
  cf:x=>{const[p,q]=exFrac(x);return q===1&&Math.abs(p)===1?(p<0?"-":""):exTex(p<0,String(Math.abs(p)),q)+"\\,"},
  /* r·π */
  pif:x=>{const[p,q]=exFrac(x/Math.PI);if(!p)return"0";const a=Math.abs(p);return exTex(p<0,(a===1?"":a)+"\\pi",q)},
  /* nombre dont le carré est rationnel : k√m/q */
  rac:x=>{if(Math.abs(x)<1e-9)return"0";const[p,q]=exFrac(x*x);let n=p*q,k=1;for(let d=2;d*d<=n;d++)while(n%(d*d)===0){n/=d*d;k*=d}
    let a=k,b=q;for(let d=2;d<=b;d++)while(a%d===0&&b%d===0){a/=d;b/=d}
    return exTex(x<0,n===1?String(a):(a===1?"":a)+"\\sqrt{"+n+"}",b)},
  atn:x=>{if(Math.abs(x-1)<1e-12)return"\\dfrac{\\pi}{4}";return"\\arctan"+(Number.isInteger(x)?" "+x:"\\left("+EXTEX.frac(x)+"\\right)")},
  /* entier/fraction, sinon multiple de π */
  auto:x=>{const[p,q]=exFrac(x);return q<1000?EXTEX.frac(x):EXTEX.pif(x)}
};
/* clavier de symboles et relecture de la saisie */
function exKeys(get,allow){
  const p=el("div","expad"),keys=[["√","√("],["π","π"],["e","e"],["^","^"],["(","("],[")",")"],["/","/"]].concat(String(allow||"").split(" ").filter(Boolean).map(f=>[f,f+"("]));
  keys.forEach(([l,t])=>{const b=el("button",null,l);b.type="button";b.setAttribute("aria-label","Insérer "+l);b.onclick=()=>{const inp=get(),a=inp.selectionStart==null?inp.value.length:inp.selectionStart,z=inp.selectionEnd==null?a:inp.selectionEnd;inp.value=inp.value.slice(0,a)+t+inp.value.slice(z);inp.focus();inp.setSelectionRange(a+t.length,a+t.length);inp.dispatchEvent(new Event("input"))};p.appendChild(b)});
  return p}
function exView(inp,pv,allow){let to;inp.addEventListener("input",()=>{clearTimeout(to);to=setTimeout(()=>{const a=inp.value.trim()?exParse(inp.value,allow):null;pv.innerHTML=a?"Lu : \\("+a.t+"\\)":"";if(a)typeset(pv)},250)})}
const exPv=()=>{const v=el("div","expv");v.setAttribute("aria-live","polite");return v};
function exPad(r,inp,allow){inp.classList.add("exin");inp.placeholder="valeur exacte";const pv=exPv();exView(inp,pv,allow);r.after(exKeys(()=>inp,allow),pv)}
/* exercices guidés : un seul clavier pour toutes les cases à valeur exacte */
function exPadMulti(c,xp){
  let cur=xp[0].w;const pv=exPv(),fn=[...new Set(xp.map(p=>p.xf).filter(Boolean).join(" ").split(" ").filter(Boolean))].join(" ");
  xp.forEach(p=>{p.w.placeholder="exacte";p.w.addEventListener("focus",()=>{cur=p.w});exView(p.w,pv,p.xf)});
  c.append(el("p","exn","Les cases « exacte » attendent une valeur exacte, par exemple √3/2 ou 3π/4."),exKeys(()=>cur,fn),pv)}
/* nombre simple, ou expression exacte si la case l'accepte */
const exIn=(v,xf)=>{const n=num(v);if(!isNaN(n)||xf==null)return n;const a=exParse(v,xf);return a?a.v:NaN};

/* formules coupées pour le téléphone : remises sur une seule ligne quand l'écran est assez large (une seule égalité, pas un calcul en étapes) */
function plJoin(h,force){
  if(!force&&innerWidth<760)return h;
  return h.replace(/\\\[\\begin\{aligned\}((?:(?!\\(?:begin|end)\{)[\s\S])*)\\end\{aligned\}\\\]/g,(all,b)=>{
    const L=b.replace(/&amp;/g,"&").split(/\\\\/);if(L.length<2||!L.slice(1).every(x=>/^\s*&\s*\\quad/.test(x)))return all;
    const j=L.map(x=>x.replace(/^\s*&\s*(\\quad\s*)*/,"").replace(/&/g,"").trim()).join(" ");
    return(j.match(/=|\\iff/g)||[]).length<=1&&vlen(j)<=62?"\\["+j.replace(/</g,"&lt;")+"\\]":all})}

/* ---------- mémoire locale ---------- */
const plGet=(k,d)=>{try{const v=JSON.parse(localStorage.getItem(k));return v==null?d:v}catch(e){return d}};
const plSet=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}};
let ERRS=plGet("gmp_err",{});
/* appelés par win() et hintBox() */
function plWrong(q){if(!q._p)return;const k=pkey(q);ERRS[k]=(ERRS[k]||0)+1;plSet("gmp_err",ERRS)}
function plRight(c,q){const k=q._p&&pkey(q);if(k&&ERRS[k]&&!c._a){delete ERRS[k];plSet("gmp_err",ERRS)}}
/* toutes les questions, repérées par (chapitre, thème, niveau) */
let PLQ=null;
function plAll(){
  if(PLQ)return PLQ;PLQ=[];
  CHAPTERS.forEach((c,ci)=>c.themes.forEach((t,j)=>["n1","n2","n3"].forEach(lv=>(t.q[lv]||[]).forEach((q,i)=>{if(q.type!=="description")PLQ.push({q,ci,j,lv,i,k:q._p+"."+q.name})}))));
  return PLQ}
function plTheme(c,j){const a=plAll().filter(x=>x.ci===c&&x.j===j);return[a.filter(x=>PROG[x.k]).length,a.length]}

/* mise en page commune des pages hors chapitre */
function plPage(hash,crumb,title,html){
  stopAll();cc=-1;ct=0;document.body.classList.remove("ishome","menu");hist(hash);buildNav();$("#toc").innerHTML="";
  $("#main").innerHTML=`<p class="crumb">${crumb}</p><h2 class="title">${title}</h2>${html}`;scrollTo(0,0)}
const plLink=x=>`#c${CHAPTERS[x.ci].n}t${x.j+1}`;
const plShuf=a=>{a=[...a];for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
const plClean=n=>n.replace(/^[A-Z]+\d+ /,"");

/* ---------- recherche ---------- */
const plNorm=s=>s.normalize("NFD").replace(/[\u0300-\u036f]/g,"").toLowerCase().replace(/[’']/g," ");
const plText=h=>h.replace(/\\\[[\s\S]*?\\\]/g," ").replace(/\\\((.*?)\\\)/g,(_,t)=>t.length<18&&!/\\/.test(t)?t:" … ").replace(/<[^>]+>/g," ").replace(/&nbsp;/g," ").replace(/&lt;/g,"<").replace(/&gt;/g,">").replace(/&amp;/g,"&").replace(/\s+/g," ").replace(/(… ?)+/g,"… ");
const PLSYN={dl:"developpement limite",dls:"developpement limite",ipp:"integration par parties",ev:"espace vectoriel",sev:"sous-espace",decomposition:"decomposition",edp:"changement variables",edo:"equations differentielles",equadiff:"equations differentielles",vp:"valeurs propres",det:"determinant",asymptotes:"asymptote",pivot:"systeme",gauss:"systeme",derivee:"deriv",derivees:"deriv",derivation:"deriv",primitives:"primitive",integrales:"integrale",matrices:"matrice",vecteurs:"vecteur",complexes:"complexe",racines:"racine"};
let PLIX=null;
function plIndex(){
  if(PLIX)return PLIX;PLIX=[];
  CHAPTERS.forEach((c,ci)=>c.themes.forEach((t,j)=>{
    const add=(ty,ti,tx,w,to)=>PLIX.push({ty,ti,tx,w,to,ci,j,nt:plNorm(plText(ti)),nx:plNorm(tx)});
    const ctx=c.t+" "+t.title;
    add("Fiche",t.title,plText(t.html),6,{k:"f"});
    [...t.html.matchAll(/<h4>([\s\S]*?)<\/h4>([\s\S]*?)(?=<h4>|$)/g)].forEach((m,i)=>{if(!/^(Pièges?|À retenir)$/i.test(plText(m[1]).trim()))add("Méthode",m[1],plText(m[2]).slice(0,600),4,{k:"f",s:"s"+i})});
    [...t.html.matchAll(/data-lesson="([^"]+)"/g)].forEach(m=>{const L=LESSONS[m[1]];if(L)add("Animation",L.title,L.steps.map(s=>s.lab||"").join(" · "),3,{k:"f",l:m[1]})});
    ["n1","n2","n3"].forEach(lv=>{(t.q[lv]||[]).forEach((q,i)=>{if(q.type!=="description")add("Exercice "+lv.toUpperCase(),plClean(q.name),plText(q.text).slice(0,300),1,{k:lv,s:"q"+i})})});
    const k="c"+c.n+"t"+(j+1);
    Object.keys(LABO).forEach(i=>{if(LABO[i].th===k)add("Figure",LABO[i].ti,plText(LABO[i].but),5,{k:"f",s:"lb-"+i})});
    (PQ[k]||[]).forEach((q,i)=>add("Question",q[0],plText(q[1]),2,{k:"f",s:"pq"+i}));
    if(GMPA[k])add("En GMP",GMPA[k][0],plText(GMPA[k][1]),4,{k:"f",s:"gmpa"});
    LEX.forEach(l=>{if(l[2]===k)add("Lexique",l[0],plText(l[1]),5,{lex:l[0]})})}));
  return PLIX}
function plFind(s){
  let q=plNorm(s).trim();if(!q)return[];
  const ws=q.split(/[^a-z0-9]+/).filter(w=>w.length>1||/\d/.test(w)).flatMap(w=>PLSYN[w]?PLSYN[w].split(" "):[w]).filter(w=>!/^(de|du|des|la|le|les|un|une|et|en|par|d|l)$/.test(w)).map(w=>w.length>4?w.replace(/(e?s|x)$/,""):w);if(!ws.length)return[];
  return plIndex().map(x=>{let sc=0;for(const w of ws){const a=x.nt.indexOf(w);
      if(a>=0)sc+=10+(a===0||/[^a-z0-9]/.test(x.nt[a-1])?5:0);else if(plNorm(CHAPTERS[x.ci].t).includes(w))sc+=4;else if(x.nx.includes(w))sc+=2;else return null}
    return{x,sc:sc+x.w}}).filter(Boolean).sort((a,b)=>b.sc-a.sc||a.x.ci-b.x.ci).map(r=>r.x)}
function plGo(x){
  plClose();if(x.to.lex){cpLex(x.to.lex);return}go(x.ci,x.j,x.to.k);
  const t=x.to.l?document.querySelector(`#pane [data-lesson="${x.to.l}"]`):x.to.s?document.getElementById(x.to.s):null;
  if(!t){scrollTo(0,0);return}if(t.tagName==="DETAILS")t.open=true;
  const f=()=>{if(t.isConnected)scrollTo({top:Math.max(0,t.getBoundingClientRect().top+scrollY-84)})};f();
  mjReady().then(()=>setTimeout(f,250)).then(()=>setTimeout(()=>{f();t.classList.add("flash");setTimeout(()=>t.classList.remove("flash"),1800)},900))}
let plBox=null,plBack=null;
function plClose(){if(plBox){plBox.remove();plBox=null;document.body.classList.remove("noscroll");if(plBack&&plBack.isConnected)plBack.focus();plBack=null}}
function plSearch(v){
  if(plBox)return;plBack=document.activeElement;document.body.classList.remove("menu");document.body.classList.add("noscroll");
  plBox=el("div","srch",`<div class="srchb" role="dialog" aria-modal="true" aria-label="Rechercher dans le site"><div class="srchh"><input type="search" id="srchi" placeholder="Rechercher : noyau, IPP, tangente…" autocomplete="off" spellcheck="false" aria-label="Rechercher"><button class="ibtn" type="button">Fermer</button></div><div class="srchr" id="srchr"></div></div>`);
  document.body.appendChild(plBox);const i=$("#srchi"),r=$("#srchr");let L=[],on=0,to;
  const mark=()=>r.querySelectorAll(".sres").forEach((b,k)=>{b.classList.toggle("on",k===on);if(k===on)b.scrollIntoView({block:"nearest"})});
  const run=()=>{const all=plFind(i.value);L=all.slice(0,40);on=0;
    if(!i.value.trim()){r.innerHTML=`<p class="srchn">Essayez : ${["module","base","déterminant","DL","IPP","arctan","équation différentielle","Laplace"].map(w=>`<button type="button" class="chip">${w}</button>`).join(" ")}</p>`;r.querySelectorAll(".chip").forEach(b=>b.onclick=()=>{i.value=b.textContent;run();i.focus()});return}
    r.innerHTML=L.length?`<p class="srchn">${all.length} résultat${all.length>1?"s":""}${all.length>40?", les 40 premiers sont affichés":""}</p>`+L.map((x,k)=>`<button type="button" class="sres" data-k="${k}"><span class="sty">${x.ty}</span><span class="sti">${x.ti}</span><small>${CHAPTERS[x.ci].n} ${CHAPTERS[x.ci].t} › ${CHAPTERS[x.ci].themes[x.j].title}</small></button>`).join(""):`<p class="srchn">Aucun résultat. Essayez un mot plus court ou un synonyme.</p>`;
    r.querySelectorAll(".sres").forEach(b=>b.onclick=()=>plGo(L[+b.dataset.k]));mark();typeset(r)};
  i.oninput=()=>{clearTimeout(to);to=setTimeout(run,120)};
  i.onkeydown=e=>{if(e.key==="ArrowDown"||e.key==="ArrowUp"){on=Math.max(0,Math.min(L.length-1,on+(e.key==="ArrowDown"?1:-1)));mark();e.preventDefault()}if(e.key==="Enter"){e.preventDefault();clearTimeout(to);if(!L.length||!r.querySelector(".sres"))run();if(L[on])plGo(L[on])}};
  plBox.onclick=e=>{if(e.target===plBox)plClose()};plBox.querySelector(".ibtn").onclick=plClose;
  /* le focus reste dans la fenêtre */
  plBox.addEventListener("keydown",e=>{if(e.key!=="Tab")return;const f=[...plBox.querySelectorAll("button,input")],a=f[0],z=f[f.length-1];if(e.shiftKey&&document.activeElement===a){z.focus();e.preventDefault()}else if(!e.shiftKey&&document.activeElement===z){a.focus();e.preventDefault()}});
  if(v)i.value=v;run();i.focus()}

/* ---------- quiz de révision ---------- */
const PLSEM=[["S1",1,6],["S2",7,11],["S3",12,14],["S4",15,16],["S6",17,17]];
const PLMIN={n1:1,n2:3,n3:6};
let plTimer=null,plRun=null;
/* quitter un quiz en cours : on arrête le chronomètre (appelé par stopAll) */
function plStop(){if(plTimer){clearInterval(plTimer);plTimer=null}plRun=null;document.body.classList.remove("inds")}
function plDS(){
  plPage("#quiz","S'entraîner","Quiz de révision",`
  <p class="lede">Des questions du site tirées au hasard dans les chapitres de votre choix, pour savoir où vous en êtes. Les corrections apparaissent à la fin, avec la liste des fiches à revoir.</p>
  <section class="q"><h3>1. Les chapitres</h3>
   <div class="chips">${PLSEM.map(s=>`<button type="button" class="chip" data-s="${s[0]}">${s[0]}</button>`).join("")}<button type="button" class="chip" data-s="M">Mise à niveau</button><button type="button" class="chip" data-s="">Aucun</button></div>
   <div class="chk">${CHAPTERS.map((c,i)=>[/^M/.test(c.n),`<label><input type="checkbox" value="${i}"> <span>${c.n} ${c.t}</span></label>`]).sort((a,b)=>a[0]-b[0]).map(x=>x[1]).join("")}</div></section>
  <section class="q"><h3>2. La longueur</h3><div class="chips" id="dsd">${[[20,"Court"],[45,"Moyen"],[90,"Long"]].map(([m,l],i)=>`<button type="button" class="chip${i===0?" on":""}" data-m="${m}" aria-pressed="${i===0}">${l}</button>`).join("")}</div>
   <label class="lbl"><input type="checkbox" id="dst"> Afficher le chronomètre</label></section>
  <p id="dsn" class="intro" aria-live="polite"></p>
  <div class="cta"><button id="dsgo" type="button">Commencer le quiz →</button></div><div id="dsh"></div>`);
  const M=$("#main"),bx=[...M.querySelectorAll(".chk input")],sv=plGet("gmp_dsc",null);let mn=20;
  const sel=()=>bx.filter(b=>b.checked).map(b=>+b.value);
  const upd=()=>{const s=sel();$("#dsgo").disabled=!s.length;const L=s.length?plCompose(s,mn):[];$("#dsn").textContent=s.length?`${s.length} chapitre${s.length>1?"s":""} : environ ${L.length} questions (cours, calculs et exercices guidés).`:"Choisissez au moins un chapitre."};
  const sem=s=>bx.forEach(b=>{const n=CHAPTERS[+b.value].n,S=PLSEM.find(x=>x[0]===s);b.checked=s==="M"?/^M/.test(n):!!S&&+n>=S[1]&&+n<=S[2]});
  M.querySelectorAll("[data-s]").forEach(b=>b.onclick=()=>{sem(b.dataset.s);upd()});
  M.querySelectorAll("[data-m]").forEach(b=>b.onclick=()=>{mn=+b.dataset.m;M.querySelectorAll("[data-m]").forEach(x=>{x.classList.toggle("on",x===b);x.setAttribute("aria-pressed",x===b)});upd()});
  bx.forEach(b=>b.onchange=upd);if(sv)bx.forEach(b=>b.checked=sv.includes(CHAPTERS[+b.value].n));if(!sel().length)sem("S1");upd();
  const H=plGet("gmp_ds",[]);if(H.length)$("#dsh").innerHTML=`<h3 class="h3">Mes derniers quiz</h3><table class="tb"><tr><th>Date</th><th>Chapitres</th><th>Réussite</th></tr>${H.slice(0,8).map(h=>`<tr><td>${new Date(h.d).toLocaleDateString("fr-FR")}</td><td>${h.c.join(", ")}</td><td><b>${Math.round(h.n*5)} %</b></td></tr>`).join("")}</table>`;
  $("#dsgo").onclick=()=>{const s=sel();plSet("gmp_dsc",s.map(i=>CHAPTERS[i].n));plExam(plCompose(s,mn),mn,$("#dst").checked,s)}}
/* sujet : environ 20 % du temps en N1, 30 % en N2, 50 % en N3, en tournant sur les thèmes choisis */
function plCompose(chs,mn){
  const out=[];[["n1",.2],["n2",.3],["n3",.5]].forEach(([lv,w])=>{
    let n=Math.max(1,Math.round(mn*w/PLMIN[lv]));const by={};plShuf(plAll().filter(x=>x.lv===lv&&chs.includes(x.ci))).forEach(x=>(by[x.ci+"."+x.j]=by[x.ci+"."+x.j]||[]).push(x));
    /* un thème de chaque chapitre d'abord, puis les autres */
    const byc={};plShuf(Object.keys(by)).forEach(k=>(byc[k.split(".")[0]]=byc[k.split(".")[0]]||[]).push(k));
    const ord=[];const cs=plShuf(Object.keys(byc));for(let r=0;cs.some(c=>byc[c][r]);r++)cs.forEach(c=>{if(byc[c][r])ord.push(byc[c][r])});
    while(n>0&&ord.some(k=>by[k].length))for(const k of ord){if(n<=0)break;if(by[k].length){out.push(by[k].pop());n--}}});
  return out}
function plExam(L,mn,chrono,chs){
  plPage("#quiz","S'entraîner",chs.length>3?"Quiz de révision":"Quiz : "+chs.map(i=>CHAPTERS[i].t).join(", "),`<p class="intro">Répondez à toutes les questions dans l'ordre de votre choix, puis cliquez sur « Terminer ». Vous pouvez changer une réponse tant que le quiz n'est pas terminé.</p><div id="dsq" class="exam"></div><div class="dsbar"><span id="dsc"></span><span id="dstm" role="timer"></span><button class="act" id="dsend" type="button">Terminer</button></div>`);
  const box=$("#dsq"),run={};plRun=run;document.body.classList.add("inds");
  const cards=L.map((x,i)=>{const q=x.q;q._n=i+1;q._lv=x.lv;const c=card(q,i,true);c.classList.remove("done");c._x=x;box.appendChild(c);return c});typeset(box);
  const cnt=()=>{$("#dsc").textContent=cards.filter(c=>c._ok!==undefined).length+" / "+cards.length+" répondues"};
  box.addEventListener("click",()=>setTimeout(()=>{if(plRun===run)cnt()},0));cnt();
  const t0=Date.now(),T=$("#dstm");
  if(chrono){const f=()=>{if(plRun!==run)return;const s=mn*60-Math.floor((Date.now()-t0)/1000),a=Math.abs(s);T.textContent=(s<0?"+ ":"")+Math.floor(a/60)+":"+String(a%60).padStart(2,"0");T.classList.toggle("late",s<0)};f();plTimer=setInterval(f,1000)}
  let sure=false;
  $("#dsend").onclick=()=>{
    /* valide ce qui est rempli sans avoir été enregistré */
    cards.forEach(c=>{if(plFilled(c)){const b=c.querySelector(".act.chk1");if(b)b.click()}});cnt();
    const left=cards.filter(c=>c._ok===undefined).length;
    if(left&&!sure){sure=true;$("#dsend").textContent="Terminer quand même ("+left+" sans réponse)";return}
    const min=Math.max(1,Math.round((Date.now()-t0)/60000));plStop();plEnd(cards,box,min,chs)}}
const plFilled=c=>[...c.querySelectorAll("input[type=text],select")].some(i=>i.value.trim()!=="")||!!c.querySelector(".opt.sel");
function plEnd(cards,box,min,chs){
  const w={n1:1,n2:2,n3:4};let s=0,tot=0;const by={};
  cards.forEach(c=>{const x=c._x,p=w[x.lv],g=(c._ok||0)*p,k=x.ci+"."+x.j;s+=g;tot+=p;(by[k]=by[k]||{x,s:0,t:0});by[k].s+=g;by[k].t+=p;
    if(c._ok===1){PROG[x.k]=1;c.classList.add("done");if(ERRS[x.k])delete ERRS[x.k]}else ERRS[x.k]=(ERRS[x.k]||0)+1;
    c.classList.add(c._ok===1?"rok":"rko");c._exam=false;c._a=c._ok===1?0:1;
    c.querySelector("h3").insertAdjacentHTML("beforeend",c._ok===1?"":`<span class="tag">${c._ok===undefined?"sans réponse":c._ok>0?"en partie juste":"à revoir"}</span>`);
    c.querySelectorAll(".act.chk1").forEach(b=>b.textContent="Vérifier");showCor(c,c._q||x.q)});
  box.classList.remove("exam");plSet("gmp_prog",PROG);plSet("gmp_err",ERRS);
  const n=Math.round(40*s/tot)/2,H=plGet("gmp_ds",[]);H.unshift({d:Date.now(),n,c:chs.map(i=>CHAPTERS[i].n)});plSet("gmp_ds",H.slice(0,20));
  const B=Object.values(by).sort((a,b)=>a.s/a.t-b.s/b.t),bad=B.filter(b=>b.s/b.t<.6);
  document.querySelector(".dsbar").remove();document.querySelector("#main .intro").remove();
  const r=el("div","res",`<div class="note"><b>${Math.round(n*5)} %</b><span>de réussite</span></div><div><p><b>${cards.filter(c=>c._ok===1).length} questions justes sur ${cards.length}</b>, en ${min} min.</p>${bad.length?`<p>À revoir en priorité :</p><ul>${bad.slice(0,5).map(b=>`<li><a href="${plLink(b.x)}">${CHAPTERS[b.x.ci].n} › ${CHAPTERS[b.x.ci].themes[b.x.j].title}</a></li>`).join("")}</ul>`:"<p>Tous les thèmes tirés sont acquis.</p>"}<p class="row"><button class="act" type="button" id="dsre">Nouveau quiz</button> ${bad.length?'<button class="act ghost" type="button" id="dsrv">À retravailler</button>':""}</p><p class="foot">Un exercice guidé compte plus qu'une question de cours, et ses étapes justes comptent aussi. Le corrigé de chaque question est ci-dessous.</p></div>`);
  box.before(r);typeset(r);$("#dsre").onclick=plDS;const v=$("#dsrv");if(v)v.onclick=plRevoir;scrollTo(0,0)}

/* ---------- À retravailler ---------- */
function plRevoir(){
  const L=plAll().filter(x=>ERRS[x.k]).sort((a,b)=>ERRS[b.k]-ERRS[a.k]);
  plPage("#revoir","S'entraîner","À retravailler",L.length?`<p class="lede">Les questions que vous avez manquées. Une question sort de la liste quand vous la réussissez du premier coup.</p><p class="intro"><b>${L.length}</b> question${L.length>1?"s":""} à reprendre${L.length>10?" : en voici 10, les plus souvent manquées d'abord":""}.</p><div id="rvq"></div>${L.length>10?'<div class="cta"><button type="button" id="rvn">Continuer avec les suivantes →</button></div>':""}`:`<p class="lede">Rien à retravailler pour l'instant. Les questions que vous manquez dans les exercices ou dans un quiz viendront ici automatiquement.</p><div class="cta"><button type="button" id="rvd">Faire un quiz →</button></div>`);
  const d=$("#rvd");if(d)d.onclick=plDS;const nx=$("#rvn");if(nx)nx.onclick=plRevoir;const b=$("#rvq");if(!b)return;
  L.slice(0,10).forEach((x,i)=>{x.q._n=i+1;x.q._lv=x.lv;const c=card(x.q,i);c.classList.remove("done");c.querySelector("h3").insertAdjacentHTML("afterend",`<p class="from"><a href="${plLink(x)}">${CHAPTERS[x.ci].n} › ${CHAPTERS[x.ci].themes[x.j].title}</a></p>`);b.appendChild(c)});typeset(b)}

/* ---------- formulaire ---------- */
function plForm(){
  const cur=plGet("gmp_form","S1");
  plPage("#formulaire","Réviser","Formulaire",`<p class="lede noprint">L'essentiel de chaque fiche, réuni par semestre : à relire ou à imprimer.</p><div class="chips noprint" id="fms">${PLSEM.map(s=>`<button type="button" class="chip" data-s="${s[0]}">${s[0]}</button>`).join("")}<button type="button" class="chip" data-s="M">Mise à niveau</button></div><p class="row noprint"><label class="lbl"><input type="checkbox" id="fmp"> Ajouter les pièges à éviter</label><button type="button" class="act ghost" id="fmi">Imprimer ou enregistrer en PDF</button></p><div id="fmc" class="fiche form"></div>`);
  let s=cur;const draw=()=>{const S=PLSEM.find(x=>x[0]===s),tr=$("#fmp").checked;plSet("gmp_form",s);$("#fms").querySelectorAll(".chip").forEach(b=>{const o=b.dataset.s===s;b.classList.toggle("on",o);b.setAttribute("aria-pressed",o)});
    const d=el("div");let h="";CHAPTERS.forEach(c=>{if(S?!(+c.n>=S[1]&&+c.n<=S[2]):!/^M/.test(c.n))return;
      h+=`<h3 class="h3">${c.n} ${c.t}</h3>`;c.themes.forEach((t,j)=>{d.innerHTML=plJoin(t.html);const k=[...d.querySelectorAll(".key")].concat(tr?[...d.querySelectorAll(".trap")]:[]);if(k.length)h+=`<section class="fmt"><h4><a href="#c${c.n}t${j+1}">${t.title}</a></h4>${k.map(x=>x.outerHTML).join("")}</section>`})});
    $("#fmc").innerHTML=h;typeset($("#fmc"))};
  $("#fms").querySelectorAll(".chip").forEach(b=>b.onclick=()=>{s=b.dataset.s;draw()});$("#fmp").onchange=draw;
  $("#fmi").onclick=()=>{mjq.then(()=>window.print())};draw()}

/* ---------- accueil : outils et sauvegarde ---------- */
const PLTOOLS=[["labo","Figures à manipuler","Voir ce que disent les définitions",()=>cpLabo()],["gmp","À quoi ça sert en GMP","Une application par chapitre",()=>cpGmp()],["lexique","Lexique","Les mots du cours en une phrase",()=>cpLex()],["quiz","Quiz de révision","Des questions au hasard",plDS],["revoir","À retravailler","Les questions manquées",plRevoir],["formulaire","Formulaire","L'essentiel, à imprimer",plForm]];
function plHome(){
  const A=plAll(),n=A.filter(x=>PROG[x.k]).length,e=A.filter(x=>ERRS[x.k]).length;
  return `<div class="tools"><button type="button" class="tool wide" data-pl="search"><b>Rechercher dans le site</b><small>une méthode, une formule, un exercice</small></button>${PLTOOLS.map(t=>`<button type="button" class="tool" data-pl="${t[0]}"><b>${t[1]}</b><small>${t[0]==="revoir"&&e?e+" question"+(e>1?"s":"")+" à reprendre":t[2]}</small></button>`).join("")}</div>${n?`<div class="glob"><span><b>${n}</b> question${n>1?"s":""} réussie${n>1?"s":""} sur ${A.length}</span><span class="bar" aria-hidden="true"><span style="width:${100*n/A.length}%"></span></span></div>`:""}`}
function plBind(root){root.querySelectorAll("[data-pl]").forEach(b=>b.onclick=()=>{const t=PLTOOLS.find(x=>x[0]===b.dataset.pl);if(t)t[3]();else plSearch()})}
const PLKEYS=["gmp_prog","gmp_err","gmp_ds","gmp_test","gmp_mini","gmp_last"];
function plSaveUI(host){
  host.insertAdjacentHTML("beforeend",`<details class="howd"><summary>Changer d'appareil ou effacer ma progression</summary><p>Enregistrez votre progression dans un fichier, puis ouvrez-le sur l'autre appareil.</p><p class="row"><button type="button" class="act ghost" id="svx">Enregistrer dans un fichier</button><button type="button" class="act ghost" id="svi">Ouvrir un fichier</button><button type="button" class="act ghost" id="svz">Tout effacer</button><input type="file" id="svf" accept=".json,application/json" hidden></p><p id="svm" role="status"></p></details>`);
  const msg=t=>{$("#svm").textContent=t};
  $("#svx").onclick=()=>{const o={site:"gmp"};PLKEYS.forEach(k=>{const v=plGet(k,null);if(v!=null)o[k]=v});const a=document.createElement("a");a.href=URL.createObjectURL(new Blob([JSON.stringify(o)],{type:"application/json"}));a.download="progression_maths_gmp.json";a.click();setTimeout(()=>URL.revokeObjectURL(a.href),5000);msg("Fichier enregistré.")};
  $("#svi").onclick=()=>$("#svf").click();
  $("#svf").onchange=async e=>{const f=e.target.files[0];if(!f)return;try{const o=JSON.parse(await f.text());if(o.site!=="gmp")throw 0;
      const ob=x=>x&&typeof x==="object"&&!Array.isArray(x)?x:{};
      PROG=Object.assign({},PROG,ob(o.gmp_prog));plSet("gmp_prog",PROG);const E=ob(o.gmp_err);ERRS={};Object.keys(E).forEach(k=>{if(+E[k]>0)ERRS[k]=+E[k]});plSet("gmp_err",ERRS);
      if(Array.isArray(o.gmp_ds))plSet("gmp_ds",o.gmp_ds.filter(h=>h&&isFinite(h.d)&&isFinite(h.n)&&Array.isArray(h.c)).map(h=>({d:+h.d,n:+h.n,c:h.c.map(x=>String(x).replace(/[^0-9M]/g,""))})));
      if(o.gmp_test&&Array.isArray(o.gmp_test.rep))plSet("gmp_test",{s:+o.gmp_test.s||0,rep:o.gmp_test.rep.map(Boolean)});
      home();scrollTo(0,0)}catch(x){msg("Ce fichier n'est pas une progression du site.")}e.target.value=""};
  let z=false;$("#svz").onclick=e=>{if(!z){z=true;e.target.textContent="Confirmer l'effacement";msg("Toutes vos réussites sur cet appareil seront effacées.");return}
    PLKEYS.forEach(k=>{try{localStorage.removeItem(k)}catch(x){}});PROG={};ERRS={};home();scrollTo(0,0)}}

addEventListener("beforeunload",e=>{if(plRun)e.preventDefault()});

/* ---------- pages, clavier, haut de page ---------- */
function plRoute(){const h=location.hash==="#ds"?"#quiz":location.hash,t=PLTOOLS.find(x=>"#"+x[0]===h);if(t){t[3]();return true}return false}
addEventListener("keydown",e=>{
  if(e.key==="Escape"&&plBox){plClose();e.stopPropagation();return}
  const ty=/^(INPUT|SELECT|TEXTAREA)$/.test((e.target.tagName||""));
  if((e.key==="/"&&!ty&&!e.ctrlKey&&!e.metaKey)||(e.key.toLowerCase()==="k"&&(e.ctrlKey||e.metaKey))){if(document.querySelector(".cst")||plRun)return;e.preventDefault();plSearch()}});
addEventListener("DOMContentLoaded",()=>{
  const b=el("button","up","↑");b.type="button";b.setAttribute("aria-label","Revenir en haut de la page");b.onclick=()=>scrollTo({top:0,behavior:"smooth"});document.body.appendChild(b);
  let tk=false;addEventListener("scroll",()=>{if(!tk){tk=true;requestAnimationFrame(()=>{tk=false;b.classList.toggle("vis",scrollY>900)})}},{passive:true});
  const s=document.getElementById("srchbtn");if(s)s.onclick=()=>plSearch()});

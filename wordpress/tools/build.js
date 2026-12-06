// Builds the Astra child theme + page contents from v2/index.html
const fs=require('fs'),path=require('path');
const SRC=process.argv[2], OUT=process.argv[3];
const html=fs.readFileSync(SRC,'utf8'); const L=html.split('\n');
const lines=(a,b)=>L.slice(a-1,b).join('\n'); // 1-based inclusive
const find=(re,from=0)=>{for(let i=from;i<L.length;i++)if(re.test(L[i]))return i+1;throw new Error('nf '+re)};
const styleS=find(/^<style>$/), styleE=find(/^<\/style>$/);
const css=lines(styleS+1,styleE-1);
const scrS=find(/^<script>$/,styleE), scrE=find(/^<\/script>$/,scrS);
let js=lines(scrS+1,scrE-1);
const ld=lines(find(/application\/ld\+json/)+1,find(/^<\/script>$/)-1);
const bodyS=find(/^<body>$/), headS=find(/^<header class="site-head">/), headE=find(/^<\/header>$/,headS);
const preHeader=lines(bodyS+1,headS-1), header=lines(headS,headE);
// mains
const mains={}; let i=headE;
while(true){let s;try{s=find(/^<main data-view="/,i)}catch(e){break}
 const e=find(/^<\/main>$/,s); const m=L[s-1].match(/data-view="([^"]+)"/)[1]; mains[m]={open:L[s-1],body:lines(s+1,e-1)}; i=e;}
const closeS=find(/^<section class="band dark closing/,i), endBody=find(/^<\/body>$/,closeS);
const afterMains=lines(closeS,scrS-1); // closing band, footer, callbar etc.
// GUIDES / LEGAL objects
const jl=js.split('\n'); const gS=jl.findIndex(x=>/^var GUIDES=\{/.test(x)); const lE=jl.findIndex((x,k)=>k>gS&&/^var LEGAL=\{/.test(x));
let end=lE; while(!/^\};$/.test(jl[end]))end++;
const ctx={}; new Function('ctx',jl.slice(gS,end+1).join('\n')+';ctx.G=GUIDES;ctx.L=LEGAL;')(ctx);
const G=ctx.G, LG=ctx.L;
function renderGuide(key){const g=G[key];let h="<p class=\"lede\">"+g.lede+"</p>";
 g.sec.forEach(x=>{h+="<section"+(x.id?" id=\""+x.id+"\"":"")+"><h2>"+x.h+"</h2>";if(x.html)h+=x.html;
  if(x.cards){const word=x.cards.some(c=>c[0].length>6)?" word":"";h+="<div class=\""+(x.cards.length===2?"cards2":"cards3")+"\">"+x.cards.map(c=>"<div class=\"cost\"><span class=\"part"+word+"\">"+c[0]+"</span>"+(c[1]?"<b>"+c[1]+"</b>":"")+"<p>"+c[2]+"</p></div>").join("")+"</div>"}
  if(x.list)h+="<ul class=\"bullets\">"+x.list.map(l=>"<li>"+l+"</li>").join("")+"</ul>";
  if(x.ways)h+="<ul class=\"ways\">"+x.ways.map(w=>"<li><b>"+w[0]+"</b><span>"+w[1]+"</span></li>").join("")+"</ul>";
  (x.p||[]).forEach(p=>{h+="<p>"+p+"</p>"}); if(x.after)h+=x.after; h+="</section>"});
 h+="<section><h2>Your checklist</h2><ul class=\"check\">"+g.check.map((c,i)=>"<li><label><input type=\"checkbox\" id=\"gk-"+key+"-"+i+"\"><span>"+c+"</span></label></li>").join("")+"</ul></section>";
 return h;}
// routes: view key -> slug
const SLUG={home:'',"plan-review":'medicare-plan-review',privacy:'privacy-policy',terms:'terms-and-conditions'};
const views=[...Object.keys(mains).filter(v=>v!=='guide'&&v!=='legal'),...Object.keys(G),...Object.keys(LG)];
const url=v=>'/'+(SLUG[v]!==undefined?SLUG[v]:v)+(v==='home'?'':'/');
function fixLinks(s){return s.replace(/href=(\\?)"#([a-z0-9-]+)(?:\/([A-Za-z0-9-]+))?\1"/g,(m,bs,v,a)=>{ if(!views.includes(v))return m; return 'href='+bs+'"'+url(v)+(a?'#'+a:'')+bs+'"';})}
// page contents
const pages=[];
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
for(const v of views){let open,body,title;
 if(mains[v]){open=mains[v].open.replace(' hidden>','>');body=mains[v].body;title=open.match(/data-title="([^"]+)"/)[1]}
 else if(G[v]){const g=G[v];open='<main data-view="guide" data-guide="'+v+'" data-title="'+g.t+'">';
  body=mains.guide.body.replace('<span id="g-crumb"></span>','<span id="g-crumb">'+g.t+'</span>').replace('<h1 id="g-h1"></h1>','<h1 id="g-h1">'+g.h+'</h1>').replace('<div class="article-main" id="g-main"></div>','<div class="article-main" id="g-main">'+renderGuide(v)+'</div>');title=g.t}
 else {const g=LG[v];open='<main data-view="legal" data-legal="'+v+'" data-title="'+g.t+'">';
  body=mains.legal.body.replace('<span id="l-crumb"></span>','<span id="l-crumb">'+g.t+'</span>').replace('<h1 id="l-h1"></h1>','<h1 id="l-h1">'+g.h+'</h1>').replace('<p class="byline" id="l-by"></p>','<p class="byline" id="l-by">'+g.by+'</p>').replace('<div class="prose" id="l-main"></div>','<div class="prose" id="l-main"><div class="termly-doc">'+g.html+'</div></div>');title=g.t}
 const content=fixLinks(open+'\n'+body+'\n</main>');
 pages.push({view:v,slug:SLUG[v]!==undefined?(SLUG[v]||'home'):v,title,content:'<!-- wp:html -->\n'+content+'\n<!-- /wp:html -->'});
}
// JS patches
const ROUTES={};views.forEach(v=>ROUTES[v]=url(v));
function rep(a,b){if(!js.includes(a))throw new Error('patch miss: '+a.slice(0,60));js=js.replace(a,()=>b)}
rep('var head=$(".site-head")','/* WP multipage routing */\nvar ROUTES='+JSON.stringify(ROUTES)+';\nfunction fixLinks(root){$$("a[href^=\'#\']",root).forEach(function(a){var m=a.getAttribute("href").slice(1).split("/");if(ROUTES[m[0]]!==undefined){a.setAttribute("href",ROUTES[m[0]]+(m[1]?"#"+m[1]:""))}})}\nfixLinks(document);\nvar head=$(".site-head")');
rep('var raw=(location.hash||"").replace(/^#/,""), parts=raw.split("/"), name=parts[0]||"home", anchor=parts[1]||"", viewName=name;',
 'var mv=views[0], name=mv.getAttribute("data-guide")||mv.getAttribute("data-legal")||document.body.getAttribute("data-apana-view")||mv.getAttribute("data-view"), anchor=first?(location.hash||"").replace(/^#/,""):"", viewName=name;');
rep('if(GUIDES[name]){viewName="guide";renderGuide(name)}','if(GUIDES[name]){viewName="guide";renderGuide(name,true)}');
rep('if(LEGAL[name]){viewName="legal";renderLegal(name)}','if(LEGAL[name]){viewName="legal"}');
rep('$("#g-main").innerHTML=h;checkTools($("#g-main"));','if(!pre)$("#g-main").innerHTML=h;checkTools($("#g-main"));');
rep('function renderGuide(key){','function renderGuide(key,pre){');
rep('if(a.getAttribute("href")==="#"+name)','if(a.getAttribute("href")===ROUTES[name])');
rep('window.addEventListener("hashchange",function(){route(false)});','window.addEventListener("hashchange",function(){var a=document.getElementById((location.hash||"").slice(1));if(a){a.scrollIntoView({block:"start"});var hh=$("h2",a);if(hh){hh.setAttribute("tabindex","-1");hh.focus({preventScroll:true})}}});\ndocument.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("a[href^=\'#\']");if(!a)return;var m=a.getAttribute("href").slice(1).split("/");if(ROUTES[m[0]]!==undefined){e.preventDefault();location.href=ROUTES[m[0]]+(m[1]?"#"+m[1]:"")}},true);');
rep('location.hash="contact/callback"','location.href=ROUTES["contact"]+"#callback"');
rep('/* ---- Medicare year ---- */\n(function(){','/* ---- Medicare year ---- */\n(function(){if(!$("#months"))return;');
js=js.replace(/\(function\(\)\{\n  var (\w+)=\$\("(#[\w-]+)"\)([^;\n]*);/g,function(m,v){return m+"if(!"+v+")return;"});
rep('stopped=false,grid=$(".hero-grid");','stopped=false,grid=$(".hero-grid");if(!grid)return;');
require("./patch_forms.js")(rep);
// typeset + fixLinks after forms render: add fixLinks call in show
rep('closeMenus();\n  typeset(document.body);','closeMenus();fixLinks(document);\n  typeset(document.body);');
// theme files
const T=OUT; fs.mkdirSync(T+'/assets',{recursive:true});
fs.writeFileSync(T+'/assets/apana.css',css+'\n/* WP: hide Astra/admin-bar clashes */\nbody.admin-bar .site-head{top:var(--wp-admin--admin-bar--height,32px)}\n');
fs.writeFileSync(T+'/assets/apana.js',js);
fs.mkdirSync(T+'/parts',{recursive:true});
fs.writeFileSync(T+'/parts/shell-top.html',fixLinks(preHeader+'\n'+header).replace('<a class="sr" href="#home">','<a class="sr" href="/">'));
fs.writeFileSync(T+'/parts/shell-bottom.html',fixLinks(afterMains));
fs.writeFileSync(T+'/parts/schema.json',ld);
fs.writeFileSync(OUT+'/../pages.json',JSON.stringify(pages));
console.log('views',views.length,views.join(' '));
// leftover hash links check
const left=(fixLinks(preHeader+header+afterMains)+pages.map(p=>p.content).join('')).match(/href="#[a-z][^"]*"/g)||[];
console.log('leftover',[...new Set(left)].slice(0,30));

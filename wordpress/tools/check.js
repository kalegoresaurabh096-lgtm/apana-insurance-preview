const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1280,height:800}});
const errs={};pg.on('pageerror',e=>{(errs[pg.url()]=errs[pg.url()]||[]).push((e.stack||'').split('\n').slice(0,2).join(' '))});
const slugs=process.argv.slice(2);
for(const s of slugs){await pg.goto('http://localhost:8765/'+s,{waitUntil:'load'});await pg.waitForTimeout(400);
 const info=await pg.evaluate(()=>({h1:(document.querySelector('main h1')||{}).textContent,hidden:document.querySelector('main').hidden,forms:document.querySelectorAll('main form').length,title:document.title}));
 console.log(s||'home',JSON.stringify(info),(errs[pg.url()]||[]).join(' | '));}
await b.close()})();

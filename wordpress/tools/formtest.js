const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1280,height:800}});pg.on('pageerror',e=>console.log('ERR',e.message));
await pg.goto('http://localhost:8766/?utm_source=test');await pg.waitForTimeout(500);
await pg.fill('#f-hero-name','Jane Q Tester');await pg.fill('#f-hero-phone','5615550100');await pg.fill('#f-hero-zip','33498');
await pg.check('#f-hero-consent').catch(()=>{});await pg.click('#f-hero-btn');await pg.waitForTimeout(800);
console.log('thanks:',await pg.$eval('#f-hero [role=status]',e=>e.innerText.slice(0,200)));
const btn=await pg.$('#f-hero .book button');if(btn){await btn.click();await pg.waitForTimeout(500);console.log('booked:',await pg.$eval('#f-hero [role=status]',e=>e.innerText.slice(0,160)))}
await pg.goto('http://localhost:8766/seminars/');await pg.waitForTimeout(400);
await pg.click('#f-seminar button[type=submit]');await pg.waitForTimeout(300);console.log('empty submit:',await pg.$eval('#f-seminar [role=status]',e=>e.innerText));
await b.close()})();

// 확정 하이라이트(베이지·아이콘만) 렌더: node shot_hl_final.js
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1110,height:400},deviceScaleFactor:2});
await p.goto('file://'+__dirname+'/hl.html?final');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
await p.locator('.page').screenshot({path:__dirname+'/hl_final.png'});
const q=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
for(let i=0;i<5;i++){await q.goto('file://'+__dirname+`/hl.html?full=final-${i}`);await q.waitForTimeout(150);await q.screenshot({path:__dirname+`/../highlight/final_${i+1}.png`});}
await b.close();})();

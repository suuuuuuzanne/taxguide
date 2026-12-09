// 손그림 하이라이트 렌더: node shot_hl3.js
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1110,height:700},deviceScaleFactor:2});
await p.goto('file://'+__dirname+'/hl3.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
await p.locator('.page').screenshot({path:__dirname+'/hl3_preview.png'});
const q=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
for(let i=0;i<5;i++){await q.goto('file://'+__dirname+`/hl3.html?full=${i}`);await q.waitForTimeout(200);await q.screenshot({path:__dirname+`/../highlight/draw_${i+1}.png`});}
await b.close();})();

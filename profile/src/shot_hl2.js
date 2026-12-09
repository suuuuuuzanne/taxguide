// 하이라이트 추가 시안 렌더: node shot_hl2.js
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1110,height:900},deviceScaleFactor:2});
await p.goto('file://'+__dirname+'/hl2.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
await p.locator('.page').screenshot({path:__dirname+'/hl2_preview.png'});
const q=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
for(const v of ['h1','h2','h3'])for(let i=0;i<5;i++){await q.goto('file://'+__dirname+`/hl2.html?full=${v}-${i}`);await q.waitForTimeout(100);await q.screenshot({path:__dirname+`/../highlight/${v}_${i+1}.png`});}
await b.close();})();

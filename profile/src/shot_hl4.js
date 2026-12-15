// 단색 원 하이라이트 렌더: node shot_hl4.js
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1110,height:900},deviceScaleFactor:2});
await p.goto('file://'+__dirname+'/hl4.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.locator('.page').screenshot({path:__dirname+'/hl4_preview.png'});
const q=await b.newPage({viewport:{width:1080,height:1920}});
for(const v of ['c1','c2','c3'])for(let i=0;i<5;i++){await q.goto('file://'+__dirname+`/hl4.html?full=${v}-${i}`);await q.screenshot({path:__dirname+`/../highlight/color_${v}_${i+1}.png`});}
await b.close();})();

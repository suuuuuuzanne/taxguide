// 단색 원 C1 4개: node shot_hl4_final.js
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1110,height:500},deviceScaleFactor:2});
await p.goto('file://'+__dirname+'/hl4.html?final');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.locator('.page').screenshot({path:__dirname+'/hl4_final.png'});
const q=await b.newPage({viewport:{width:1080,height:1920}});
for(let i=0;i<4;i++){await q.goto('file://'+__dirname+`/hl4.html?full=c1b-${i}`);await q.screenshot({path:__dirname+`/../highlight/color4_${i+1}.png`});}
await b.close();})();

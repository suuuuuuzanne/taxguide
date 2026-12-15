// 단색 원 믹스 렌더: node shot_hl5.js
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1110,height:900},deviceScaleFactor:2});
await p.goto('file://'+__dirname+'/hl5.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.locator('.page').screenshot({path:__dirname+'/hl5_preview.png'});
const q=await b.newPage({viewport:{width:1080,height:1920}});
for(const v of ['m1','m2','m3','m4'])for(let i=0;i<4;i++){await q.goto('file://'+__dirname+`/hl5.html?full=${v}-${i}`);await q.screenshot({path:__dirname+`/../highlight/mix_${v}_${i+1}.png`});}
await b.close();})();

// 손그림 하이라이트 렌더: node shot_hl3.js  (색연필 pc / 수채화 wc / 크레파스 cr)
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1110,height:700},deviceScaleFactor:2});
const q=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
for(const s of ['pc','wc','cr']){
 await p.goto('file://'+__dirname+'/hl3.html?s='+s);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
 await p.locator('.page').screenshot({path:__dirname+`/hl3_${s}.png`});
 for(let i=0;i<5;i++){await q.goto('file://'+__dirname+`/hl3.html?s=${s}&full=${i}`);await q.waitForTimeout(250);
  await q.screenshot({path:__dirname+`/../highlight/draw${s==='pc'?'':'_'+s}_${i+1}.png`});}}
await b.close();})();

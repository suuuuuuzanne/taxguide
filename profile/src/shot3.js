const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1110,height:900},deviceScaleFactor:2});
await p.goto('file://'+__dirname+'/hl.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
await p.locator('.page').screenshot({path:'hl_preview.png'});
const q=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
for(const v of ['v1','v2','v3'])for(let i=0;i<5;i++){await q.goto('file://'+__dirname+`/hl.html?full=${v}-${i}`);await q.evaluate(()=>document.fonts.ready);await q.waitForTimeout(150);await q.screenshot({path:`hl/${v}_${i+1}.png`});}
await b.close();})();

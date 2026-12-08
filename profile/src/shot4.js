const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1110,height:800},deviceScaleFactor:2});
for(const c of ['e','f','g']){await p.goto('file://'+__dirname+'/covers3.html?c='+c);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
await p.locator('.page').screenshot({path:`v3_${c}.png`});}
const f=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
for(const c of ['e','f','g']){await f.goto('file://'+__dirname+'/covers3.html?c='+c+'&full=0');await f.evaluate(()=>document.fonts.ready);await f.waitForTimeout(400);
await f.screenshot({path:`v3_${c}_full.png`});}
await b.close();})();

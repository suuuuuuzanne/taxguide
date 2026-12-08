const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1110,height:800},deviceScaleFactor:2});
for(const c of [1,2,3,4]){await p.goto('file://'+__dirname+'/covers.html?c='+c);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
await p.locator('.page').screenshot({path:`cover_${c}.png`});}
await b.close();})();

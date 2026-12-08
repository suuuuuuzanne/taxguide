const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1110,height:800},deviceScaleFactor:2});
for(const c of ['a','b','c','d']){await p.goto('file://'+__dirname+'/covers2.html?c='+c);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
await p.locator('.page').screenshot({path:`v2_${c}.png`});}
await b.close();})();

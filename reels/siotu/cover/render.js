// node reels/siotu/cover/render.js  → cover/out/*.png (1080×1920) + 그리드 미리보기
const {chromium}=require('playwright'),path=require('path'),url=require('url'),fs=require('fs');
const D=__dirname,out=path.join(D,'out');fs.mkdirSync(out,{recursive:true});
const L=[
 {n:'A_home',style:'home',photo:'p0745.jpg',title:'셀프 인테리어\n필수코스 쇼룸',y:400},
 {n:'B_label',style:'label',photo:'p0745.jpg',label:'욕실 리모델링 전에',title:'셀프 인테리어\n필수코스'},
 {n:'C_label',style:'label',photo:'p0751.jpg',label:'욕실 리모델링 전에',title:'셀프 인테리어\n필수코스',pos:'50% 40%'},
];
(async()=>{const b=await chromium.launch();
for(const x of L){for(const g of [0,1]){const p=await b.newPage({viewport:{width:1080,height:1920}});
 const d={...x,guide:!!g,photo:url.pathToFileURL(path.join(D,x.photo)).href};
 await p.addInitScript(v=>{window.C=v},d);await p.goto(url.pathToFileURL(path.join(D,'cover.html')).href);
 await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);
 const o=path.join(out,x.n+(g?'_guide':'')+'.png');await p.locator('#c').screenshot({path:o});console.log(o);await p.close();}}
await b.close();})();

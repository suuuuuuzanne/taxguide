// 캐러셀 렌더: node carousels/template/render.js carousels/<주제>/slides.json
// 결과: slides.json 옆 out/01.png, 02.png ... (1080×1350)
// 한 장만: node render.js slides.json 3
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),url=require('url');
const src=path.resolve(process.argv[2]||path.join(__dirname,'sample.json')),only=process.argv[3];
const deck=JSON.parse(fs.readFileSync(src,'utf8')),dir=path.dirname(src),out=path.join(dir,'out');
fs.mkdirSync(out,{recursive:true});
const slides=deck.slides,n=slides.length;
(async()=>{const b=await chromium.launch();
for(let i=0;i<n;i++){ if(only&&+only!==i+1)continue;
  const d={...slides[i]}; if(d.page===undefined)d.page=`${i+1} / ${n}`;
  if(d.photo&&!/^(https?|file|data):/.test(d.photo))d.photo=url.pathToFileURL(path.resolve(dir,d.photo)).href;
  const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});
  await p.addInitScript(x=>{window.SLIDE=x},d);
  await p.goto(url.pathToFileURL(path.join(__dirname,'slide.html')).href);
  await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(150);
  const o=path.join(out,String(i+1).padStart(2,'0')+'.png');
  await p.locator('#s').screenshot({path:o});console.log(o);
  // 넘침 검사: 글이 바닥 문구와 겹치면 경고
  const over=await p.evaluate(()=>{const t=document.querySelector('.tx'),f=document.querySelector('.note,.disc,.ft');return t&&f?t.getBoundingClientRect().bottom-f.getBoundingClientRect().top:0});
  if(over>-20)console.warn(`  ⚠ ${i+1}장: 글이 아래 요소와 겹쳐요(${Math.round(over)}px) → 문구 줄이거나 fs 낮추기`);
  await p.close();
}
await b.close();})();

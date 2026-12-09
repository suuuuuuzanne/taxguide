// 릴스 커버 만들기: node src/cover.js l=1 photo=사진.jpg t="첫줄/둘째줄/셋째줄" out=cover.png
//                 node src/cover.js l=2 photo=사진.jpg ep=01 s="부제1/부제2" out=cover.png
// 옵션: pos="50% 30%" (사진 위치), y=430 (제목 세로 위치), guide=1 (잘림선)
const {chromium}=require('playwright'),path=require('path'),url=require('url');
const a=Object.fromEntries(process.argv.slice(2).map(s=>{const i=s.indexOf('=');return [s.slice(0,i),s.slice(i+1)]}));
if(a.photo&&!/^https?:/.test(a.photo))a.photo=url.pathToFileURL(path.resolve(a.photo)).href;
const out=a.out||'cover.png';delete a.out;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto(url.pathToFileURL(path.join(__dirname,'cover_tpl.html')).href+'?'+new URLSearchParams(a));
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.locator('#cv').screenshot({path:out});await b.close();console.log(out);})();

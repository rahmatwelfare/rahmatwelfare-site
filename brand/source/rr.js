const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({deviceScaleFactor:1});
for(const n of ['green','white']){const svg=fs.readFileSync(`/mnt/user-data/outputs/rahmat-leaf-${n}.svg`,'utf8');
await p.setViewportSize({width:1024,height:1024});await p.setContent(`<style>html,body{margin:0;background:transparent}svg{display:block}</style>${svg}`);
await p.locator('svg').screenshot({path:`/mnt/user-data/outputs/rahmat-stripe-icon-${n}.png`,omitBackground:true});}
const leaf=fs.readFileSync('leaf-tight.svg','utf8');
for(const [n,c] of [['wide','#1B4F16'],['white','#FFFFFF']]){
const p2=await b.newPage({deviceScaleFactor:4});
const html=fs.readFileSync('logo.html','utf8').replace(/<img[^>]*>/, `<span style="width:96px;display:block;color:${c}">${leaf.replace('<svg ','<svg style="width:100%;height:auto;display:block" ')}</span>`).replace(/color:#[0-9A-Fa-f]{6}/g,'color:'+c);
fs.writeFileSync('tmp.html',html);await p2.goto('file://'+process.cwd()+'/tmp.html');await p2.evaluate(()=>document.fonts.ready);await p2.waitForTimeout(300);
await p2.locator('#b').screenshot({path:`/mnt/user-data/outputs/rahmat-stripe-logo-${n}.png`,omitBackground:true});}
await b.close()})();

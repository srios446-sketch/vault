const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
const ch=JSON.parse(fs.readFileSync('chunks.json'));
for(const [n] of ch){await p.goto('file://'+process.cwd()+'/html/'+n+'.html',{waitUntil:'networkidle'});
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.pdf({path:'pdf/'+n+'.pdf',preferCSSPageSize:true,printBackground:true});}
await b.close()})();

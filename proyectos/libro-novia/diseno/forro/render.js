const {chromium}=require('playwright');const fs=require('fs');const d=JSON.parse(fs.readFileSync('dims.json'));
(async()=>{const b=await chromium.launch();const mm=3.7795;
for(const [n,scale] of [['forro',1],['forro_guias',1]]){const p=await b.newPage({viewport:{width:Math.ceil(d.W*mm),height:Math.ceil(d.H*mm)},deviceScaleFactor:2});
await p.goto('file://'+process.cwd()+'/'+n+'.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.screenshot({path:n+'.png'});if(n=='forro')await p.pdf({path:'forro.pdf',preferCSSPageSize:true,printBackground:true});await p.close();}
await b.close()})();

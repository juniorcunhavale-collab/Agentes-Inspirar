const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();
for(const f of fs.readdirSync('saida').filter(x=>x.endsWith('.html'))){
 const story=f.includes('-story');const p=await b.newPage({viewport:{width:1080,height:story?1920:1350}});
 await p.goto('file://'+process.cwd()+'/saida/'+f.replace(/^/,''));await p.waitForTimeout(400);
 await p.screenshot({path:'saida/'+f.replace('.html','.png')});await p.close();}
await b.close();})();

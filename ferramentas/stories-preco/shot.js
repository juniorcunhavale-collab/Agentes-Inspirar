const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const id of ['administracao','ciencias-contabeis','pedagogia']){await p.goto('file://'+process.cwd()+'/'+id+'.html');await p.waitForTimeout(400);await p.screenshot({path:id+'.png'});}
await b.close();})();

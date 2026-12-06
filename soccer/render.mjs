import {chromium} from 'playwright-core';
const jobs=JSON.parse(process.argv[2]); // [{html, out, w}]
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--force-color-profile=srgb']});
for(const j of jobs){ const p=await b.newPage({viewport:{width:j.w,height:Math.round(j.w*1.2)}}); await p.goto('file://'+j.html); await p.waitForSelector('body[data-ready="1"]'); await p.waitForTimeout(150); await p.screenshot({path:j.out,omitBackground:true}); await p.close(); }
await b.close();

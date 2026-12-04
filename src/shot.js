// pomocník: screenshot souboru (html/svg) -> png
const {chromium}=require('playwright');
(async()=>{const [,,inp,out,w,h,scale]=process.argv;const b=await chromium.launch();
const p=await b.newPage({viewport:{width:+w||1000,height:+h||760},deviceScaleFactor:+scale||1});
await p.goto('file://'+require('path').resolve(inp));await p.waitForTimeout(400);
await p.screenshot({path:out,fullPage:!inp.endsWith('.svg')});await b.close();})();

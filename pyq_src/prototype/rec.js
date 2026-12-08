const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const dir=process.argv[2], fps=+process.argv[3]||30, dur=+process.argv[4]||10, only=process.argv[5];
const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files']});
const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
p.on('console',m=>{if(m.type()==='error')console.log('ERR',m.text())});p.on('pageerror',e=>console.log('PE',e.message));
await p.goto('http://127.0.0.1:8777/index.html');await p.waitForFunction('window.ready===true',{timeout:60000});await p.waitForTimeout(500);
const frames= only? only.split(',').map(Number) : [...Array(Math.round(fps*dur)).keys()].map(i=>i/fps);
const t0=Date.now();let n=0;
for(const t of frames){await p.evaluate(t=>window.renderAt(t),t);await p.screenshot({path:`${dir}/f${String(n).padStart(4,'0')}.jpg`,type:'jpeg',quality:92});n++;}
console.log('frames',n,'sec/frame',((Date.now()-t0)/1000/n).toFixed(2));await b.close();})();

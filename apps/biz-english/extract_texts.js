// Writes texts.json: every fixed sentence the app reads aloud (for make_audio.py).
// Run: NODE_PATH=$(npm root -g) node extract_texts.js   (from this folder)
const fs=require('fs'),path=require('path'),{chromium}=require('playwright');
(async()=>{const src=fs.readFileSync(path.join(__dirname,'index.html'),'utf8');
 const tmp=path.join(require('os').tmpdir(),'hbi-copy.html');
 fs.writeFileSync(tmp,src.replace("const clean=s=>s.replace(/~/g,'something');","const clean=s=>s.replace(/~/g,'something');window.__X={L,MP,V,clean};"));
 const b=await chromium.launch(),p=await b.newPage();await p.goto('file://'+tmp);await p.waitForTimeout(500);
 const out=await p.evaluate(()=>{const {L,MP,V,clean}=window.__X,items=[],add=(text,role)=>items.push({text,role});
  for(const l of L){for(const x of l.lines)add(x.en,x.s==='A'?'me':x.s);for(const [e] of l.keys)add(clean(e),'key')}
  for(const [c,w] of MP)for(const s of w.split('\n'))add(s.split('|')[0],'key');
  for(const c of V)for(const [e] of c.w)add(e.replace(/\//g,','),'key');
  add('Hello Jay. Sound check. Welcome to Dhaka.','key');return items});
 fs.writeFileSync(path.join(__dirname,'texts.json'),JSON.stringify(out));console.log(out.length,'sentences');await b.close()})();

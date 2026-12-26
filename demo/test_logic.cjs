// Minimal DOM adapter: exercises interaction logic without a browser binary.
// Run: node demo/test_logic.cjs
const assert = require("node:assert/strict");
const vm = require("node:vm");
const fs = require("node:fs");
const path = require("node:path");
class El {
  constructor(tag) { this.tag=tag;this.children=[];this.style={};this.handlers={};this.value="";this.textContent="";this.hidden=false;this.attrs={}; }
  append(...els){for(const e of els){e.parent=this;this.children.push(e)}}
  replaceChildren(...els){this.children=[];this.append(...els)}
  addEventListener(name,fn){this.handlers[name]=fn}
  setAttribute(k,v){this.attrs[k]=v}
  querySelector(){return this.children.find(c=>c.value==="imported")??null}
  remove(){if(this.parent)this.parent.children=this.parent.children.filter(c=>c!==this)}
  createTHead(){let e=new El("thead");this.append(e);return e}
  createTBody(){let e=new El("tbody");this.append(e);return e}
  insertRow(){let e=new El("tr");this.append(e);return e}
  insertCell(){let e=new El("td");this.append(e);return e}
  click(){return this.trigger("click")}
  trigger(name,event={target:this}){return this.handlers[name]?.(event)}
}
const elements={};
const html=fs.readFileSync(path.join(__dirname,"index.html"),"utf8");
for(const m of html.matchAll(/id="([^"]+)"/g))elements[m[1]]=new El(m[1]);
const doc={getElementById:(id)=>elements[id]??elements.track.children.find(x=>x.id===id),createElement:t=>new El(t),createElementNS:(_,t)=>new El(t)};
const script=fs.readFileSync(path.join(__dirname,"app.js"),"utf8");
const base={document:doc,performance:{now:()=>0},requestAnimationFrame:()=>1,cancelAnimationFrame:()=>{},URL,console,location:{protocol:"http:"}};
vm.runInNewContext(script,base);
const el=id=>elements[id], seek=t=>{el("seek").value=t;el("seek").trigger("input")};
async function upload(id,body){const f={size:100,text:async()=>JSON.stringify(body)};await el(id).trigger("change",{target:{files:[f]}})}
(async()=>{
  assert.match(el("mode").textContent,/Illustrative/);
  seek(2);
  assert.equal(el("fixed-status").textContent,"Interrupted");
  assert.equal(el("adaptive-status").textContent,"Still listening");
  assert.match(el("announcement").textContent,/Smart Turn: Still listening/);
  seek(4.5);
  assert.equal(el("adaptive-status").textContent,"Turn complete");
  assert.ok(!el("fixed-transcript").textContent.includes("ten minutes."));
  assert.ok(el("adaptive-transcript").textContent.includes("ten minutes."));
  el("restart").trigger("click");
  assert.equal(el("fixed-status").textContent,"Ready");
  await el("play").trigger("click");
  assert.match(el("play").textContent,/Pause/);
  await el("play").trigger("click");
  assert.match(el("play").textContent,/Play/);
  el("scenario").value="ending";el("scenario").trigger("change");
  seek(2.6);assert.equal(el("adaptive-status").textContent,"Turn complete");
  assert.equal(el("fixed-status").textContent,"Still listening");
  const example={title:"Fixture",duration:5,speech:[{start:0,end:1,text:"Test"}],fixedDecision:1.7,adaptiveDecision:2,fixedOutcome:"done",adaptiveOutcome:"done",reply:"Reply",provenance:"Synthetic test fixture",scores:[{time:2,probability:.9}]};
  await upload("clip-file",example);assert.match(el("mode").textContent,/Imported/);
  seek(2.2);assert.match(el("score").textContent,/90%/);
  assert.equal(el("adaptive-response").textContent,"Endpoint fired after the turn ended.");
  await upload("clip-file",{...example,duration:-1});assert.match(el("error").textContent,/Could not load clip/);
  const results={split:"held-out",ratingSource:"human-rated",source:"Synthetic test fixture",series:[{name:"Timer",points:[{delay:.7,rate:.5,low:.4,high:.6}]},{name:"Adaptive",points:[{delay:.7,rate:.3,low:.2,high:.4}]}],headline:{system:"Adaptive",delay:.7,rate:.3,detail:"Synthetic test fixture"}};
  await upload("results-file",results);assert.equal(el("headline").textContent,"30.0%");
  assert.match(el("headline-detail").textContent,/Human-rated.*Adaptive at 0.70 s mean delay/);
  assert.match(el("headline-label").textContent,/HUMAN-RATED/);
  assert.ok(el("curve").children[0].children.some(c=>c.textContent==="Mean delay after a real ending (seconds)"));
  assert.match(html,/0.2 s into silence/);
  assert.match(html,/74 of 123 blocks ended/);
  assert.match(html,/At equal wait, no clear advantage/);
  assert.equal(el("bundled-summary").hidden,true);
  await upload("results-file",{...results,split:"train"});assert.match(el("results-error").textContent,/Could not load results/);
  // Reinitialize in a separate mock context to exercise startup fetch.
  const settle=()=>new Promise(resolve=>setImmediate(resolve));
  const bundled=JSON.parse(fs.readFileSync(path.join(__dirname,"demo-results.json"),"utf8"));
  vm.runInNewContext(script,{...base,fetch:async()=>({ok:true,text:async()=>JSON.stringify(bundled)})});
  await settle();assert.match(el("results-state").textContent,/Bundled.*AI-rated/);
  assert.match(el("headline-label").textContent,/AI-RATED/);
  assert.match(el("headline-detail").textContent,/AI-rated/);
  assert.equal(el("headline").textContent,"9.8%");
  assert.equal(el("bundled-summary").hidden,false);
  assert.equal(el("imported-summary").hidden,true);
  assert.equal(el("chart-legend").children.length,2);
  const before=el("headline").textContent;
  vm.runInNewContext(script,{...base,fetch:async()=>({ok:true,text:async()=>JSON.stringify({status:"pending"})})});
  await settle();assert.equal(el("headline").textContent,before);
  vm.runInNewContext(script,{...base,fetch:async()=>({ok:true,text:async()=>JSON.stringify({...bundled,ratingSource:undefined})})});
  await settle();assert.match(el("results-error").textContent,/Bundled results unavailable/);
  let resolveFetch;
  vm.runInNewContext(script,{...base,fetch:()=>new Promise(resolve=>{resolveFetch=resolve})});
  await upload("results-file",results);
  resolveFetch({ok:true,text:async()=>JSON.stringify(bundled)});await settle();
  assert.match(el("results-state").textContent,/Imported.*Human-rated/);
  assert.equal(el("bundled-summary").hidden,true);
  assert.equal(el("imported-summary").hidden,false);
  console.log("Demo logic and bundled-results checks passed.");
})().catch(err=>{console.error(err);process.exitCode=1});

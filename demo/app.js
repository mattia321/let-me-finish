"use strict";
(() => {
  const $ = id => document.getElementById(id);
  const fixture = {
    block: {title:"A pause mid-sentence", duration:5.0, speech:[{start:0,end:1.1,text:"Set a timer for t—"},{start:2.6,end:3.7,text:"ten minutes."}], fixedDecision:1.8, adaptiveDecision:3.9, fixedOutcome:"cut",adaptiveOutcome:"done", reply:"Timer set for ten minutes.", provenance:"Scripted, silent preview. It demonstrates the interaction, not model accuracy."},
    ending:{title:"A completed sentence",duration:3.5,speech:[{start:0,end:2,text:"Set a timer for ten minutes."}],fixedDecision:2.7,adaptiveDecision:2.2,fixedOutcome:"done",adaptiveOutcome:"done",reply:"Timer set for ten minutes.",provenance:"Scripted, silent preview. It demonstrates the interaction, not model accuracy."}
  };
  let clip=fixture.block, preview=true, position=0, running=false, origin=0, raf=0, audio=null, audioURL=null, lastAnnouncement="";
  const timeline=$("track"), seek=$("seek");
  const clamp=(x,min,max)=>Math.min(max,Math.max(min,x));
  const isNum=x=>typeof x==="number"&&Number.isFinite(x);
  const validTime=(x,d)=>isNum(x)&&x>=0&&x<=d;
  const shortText=(x,max=500)=>typeof x==="string"&&x.trim()&&x.length<=max;
  const outcomes=new Set(["cut","done","no decision"]);
  function validateClip(c){
    if(!c||!shortText(c.title,90)||!isNum(c.duration)||c.duration<0.5||c.duration>60||!Array.isArray(c.speech)||!c.speech.length||c.speech.length>150||!shortText(c.provenance,500)||!shortText(c.reply,200)) throw Error("Invalid clip metadata.");
    let end=0;
    for(const s of c.speech){if(!validTime(s.start,c.duration)||!validTime(s.end,c.duration)||s.start<end||s.end<=s.start||!shortText(s.text,250))throw Error("Speech intervals must be sorted, non-overlapping, and within the clip.");end=s.end}
    for(const [decision,outcome] of [[c.fixedDecision,c.fixedOutcome],[c.adaptiveDecision,c.adaptiveOutcome]]){
      if(!outcomes.has(outcome)||(outcome==="no decision"?decision!==null:!validTime(decision,c.duration)))throw Error("Invalid endpoint decision.");
    }
    if(c.scores!==undefined){if(!Array.isArray(c.scores)||c.scores.length>1000)throw Error("Invalid score series.");let last=-1;for(const s of c.scores){if(!validTime(s.time,c.duration)||s.time<=last||!isNum(s.probability)||s.probability<0||s.probability>1)throw Error("Scores must be time-ordered probabilities.");last=s.time}}
    return c;
  }
  function stop(){running=false;cancelAnimationFrame(raf);if(audio)audio.pause();$("play").textContent=position>=clip.duration?"▶ Replay comparison":"▶ Play comparison"}
  function clearAudio(){if(audio){audio.pause();audio=null}if(audioURL){URL.revokeObjectURL(audioURL);audioURL=null}}
  function setClip(c,isPreview){
    stop();clearAudio();position=0;clip=c;preview=isPreview;lastAnnouncement="";
    $("mode").textContent=preview?"Illustrative preview · not measured":"Imported clip · user-supplied evaluation";
    $("provenance").textContent=c.provenance;
    $("audio-btn").hidden=preview;
    seek.max=c.duration;seek.value=0;drawTrack();render();
  }
  function drawTrack(){
    timeline.replaceChildren();
    function region(start,end,kind){if(end<=start)return;const el=document.createElement("div");el.className="region "+kind;el.style.left=(start/clip.duration*100)+"%";el.style.width=((end-start)/clip.duration*100)+"%";timeline.append(el);if(end-start>.7){const l=document.createElement("span");l.className="label";l.textContent=kind==="speech"?"Speech":"Silence";l.style.left="5px";el.append(l)}}
    let previous=0;for(const s of clip.speech){region(previous,s.start,"pause");region(s.start,s.end,"speech");previous=s.end}region(previous,clip.duration,"pause");
    for(const [d,k] of [[clip.fixedDecision,"fixed"],[clip.adaptiveDecision,"ours-marker"]])if(d!==null){const e=document.createElement("div");e.className="marker "+k;e.style.left=(d/clip.duration*100)+"%";timeline.append(e)}
    const p=document.createElement("div");p.className="playhead";p.id="playhead";timeline.append(p)
  }
  function card(prefix,decision,outcome){
    const stopped=decision!==null&&position>=decision;
    const heardUntil=stopped?decision:position;
    const words=clip.speech.filter(s=>s.start<heardUntil).map(s=>s.text).join(" ");
    $(prefix+"-transcript").textContent=words?"“"+words+"”":"“…”";
    let state="Listening", type="wait", response="Listening to the same input.";
    if(position===0&&!running){state="Ready";type="neutral";response="Press play to compare."}
    else if(stopped){state=outcome==="cut"?"Interrupted":"Turn complete";type=outcome==="cut"?"cut":"done"; response=outcome==="cut"?(preview?"Sorry, I didn't catch that.":"Endpoint fired during an ongoing turn."):(preview?clip.reply:"Endpoint fired after the turn ended.")}
    else if(position>=clip.duration){state="No endpoint";type="neutral";response="No turn-end decision in this clip."}
    else if(!clip.speech.some(s=>position>=s.start&&position<s.end)){state="Still listening";response="Waiting during the pause."}
    const badge=$(prefix+"-status");badge.textContent=state;badge.className="badge "+type;
    const res=$(prefix+"-response");res.textContent=response;res.className="response "+type;
    return state;
  }
  function render(){
    seek.value=position; $("time").textContent=position.toFixed(1)+" / "+clip.duration.toFixed(1)+" s";
    $("playhead").style.left=(position/clip.duration*100)+"%";
    const latest=clip.scores?.filter(s=>s.time<=position).at(-1);
    $("score").textContent=latest?"P(finished): "+Math.round(latest.probability*100)+"% · imported":preview?"Illustrative visual only":"No score provided";
    const a=card("fixed",clip.fixedDecision,clip.fixedOutcome),b=card("adaptive",clip.adaptiveDecision,clip.adaptiveOutcome);
    const announcement="Fixed timeout: "+a+". Smart Turn: "+b+".";
    if(announcement!==lastAnnouncement){$("announcement").textContent=announcement;lastAnnouncement=announcement}
  }
  function syncAudio(){if(audio){audio.currentTime=clamp(position,0,audio.duration||clip.duration)}}
  function tick(now){
    if(!running)return;
    position=clamp(audio&&!audio.paused?audio.currentTime:(now-origin)/1000,0,clip.duration);
    render();if(position>=clip.duration){stop();return}raf=requestAnimationFrame(tick);
  }
  async function play(){
    if(running){stop();render();return}
    if(position>=clip.duration)position=0;
    running=true;origin=performance.now()-position*1000;
    if(audio){syncAudio();try{await audio.play()}catch{running=false;showError("Audio could not play. Choose another local file.");render();return}}
    $("play").textContent="Ⅱ Pause comparison";render();raf=requestAnimationFrame(tick);
  }
  function showError(message){$("error").hidden=!message;$("error").textContent=message||""}
  $("play").addEventListener("click",play);
  $("restart").addEventListener("click",()=>{stop();position=0;syncAudio();$("play").textContent="▶ Play comparison";render()});
  seek.addEventListener("input",()=>{position=Number(seek.value);origin=performance.now()-position*1000;syncAudio();render()});
  $("scenario").addEventListener("change",()=>{if(fixture[$("scenario").value]){setClip(fixture[$("scenario").value],true);$("scenario").querySelector('option[value="imported"]')?.remove();showError("")}});
  $("load-btn").addEventListener("click",()=>$("clip-file").click());
  $("clip-file").addEventListener("change",async e=>{
    const file=e.target.files[0];if(!file)return;
    try{if(file.size>2e6)throw Error("Clip JSON is too large.");const c=validateClip(JSON.parse(await file.text()));const sel=$("scenario");sel.querySelector('option[value="imported"]')?.remove();const opt=document.createElement("option");opt.value="imported";opt.textContent=c.title;sel.append(opt);sel.value="imported";setClip(c,false);showError("")}catch(err){showError("Could not load clip: "+err.message)}finally{e.target.value=""}
  });
  $("audio-btn").addEventListener("click",()=>$("audio-file").click());
  $("audio-file").addEventListener("change",async e=>{
    const file=e.target.files[0];if(!file||preview)return;
    stop();clearAudio();try{audioURL=URL.createObjectURL(file);audio=new Audio(audioURL);await new Promise((res,rej)=>{audio.addEventListener("loadedmetadata",res,{once:true});audio.addEventListener("error",rej,{once:true})});
      if(!Number.isFinite(audio.duration)||Math.abs(audio.duration-clip.duration)>.2)throw Error("Audio duration differs from clip metadata by more than 0.2 s.");syncAudio();showError("");$("provenance").textContent=clip.provenance+" · Local audio attached (not uploaded).";
    }catch(err){clearAudio();showError("Could not attach audio: "+(err.message||"unsupported format"))}finally{e.target.value="";render()}
  });
  const colors=["#a5442d","#708179","#27674c","#394e95"];
  const ratingLabels={"human-rated":"Human-rated","ai-rated":"AI-rated"};
  let manualResultsRequested=false;
  function validateResults(r){
    if(!r||r.split!=="held-out"||!shortText(r.source,500)||!Array.isArray(r.series)||r.series.length<2||r.series.length>4)throw Error("Expected held-out results with source and 2–4 systems.");
    if(r.ratingSource!==undefined&&!Object.hasOwn(ratingLabels,r.ratingSource))throw Error("Invalid rating source.");
    const keys=new Set();for(const s of r.series){if(!shortText(s.name,60)||keys.has(s.name)||!Array.isArray(s.points)||s.points.length<1||s.points.length>80)throw Error("Invalid curve series.");keys.add(s.name);
      let last=-1;for(const p of s.points){if(!isNum(p.delay)||p.delay<0||p.delay>30||p.delay<=last||!isNum(p.rate)||!isNum(p.low)||!isNum(p.high)||p.low<0||p.high>1||p.low>p.rate||p.rate>p.high)throw Error("Invalid curve point or confidence interval.");last=p.delay}}
    if(r.headline!==undefined){const h=r.headline;if(!shortText(h.system,60)||!keys.has(h.system)||!isNum(h.rate)||h.rate<0||h.rate>1||!isNum(h.delay)||h.delay<0||h.delay>30||!shortText(h.detail,500))throw Error("Invalid headline.");const match=r.series.find(s=>s.name===h.system).points.some(p=>Math.abs(p.delay-h.delay)<1e-8&&Math.abs(p.rate-h.rate)<1e-8);if(!match)throw Error("Headline must match a curve point.")}
    return r;
  }
  function svg(tag,attrs={},value){const el=document.createElementNS("http://www.w3.org/2000/svg",tag);for(const [k,v] of Object.entries(attrs))el.setAttribute(k,String(v));if(value!==undefined)el.textContent=value;return el}
  function drawResults(r,origin="Imported"){
    const rating=ratingLabels[r.ratingSource]||"Rating source unspecified";
    const maxX=Math.max(.7,...r.series.flatMap(s=>s.points.map(p=>p.delay))), x=d=>80+d/maxX*555, y=d=>240-d*205;
    const chart=svg("svg",{viewBox:"0 0 690 295",class:"chart",role:"img","aria-label":"Held-out cut-off versus mean delay after real endings, with 95 percent intervals"});
    for(let i=0;i<=4;i++){let v=i/4;chart.append(svg("line",{x1:80,x2:635,y1:y(v),y2:y(v),stroke:"#dce3da"}),svg("text",{x:70,y:y(v)+4,"text-anchor":"end","font-size":11,fill:"#52615b"},Math.round(v*100)+"%"))}
    for(let i=0;i<=4;i++){let v=maxX*i/4;chart.append(svg("text",{x:x(v),y:258,"text-anchor":"middle","font-size":11,fill:"#52615b"},v.toFixed(1)))}
    chart.append(svg("text",{x:345,y:282,"text-anchor":"middle","font-size":12,fill:"#52615b"},"Mean delay after a real ending (seconds)"));
    const table=document.createElement("table");const caption=document.createElement("caption");caption.textContent=rating+" held-out results · mean delay and block cut-offs";table.append(caption);const header=table.createTHead().insertRow();["System","Mean delay","Cut-offs","95% CI"].forEach(t=>{const th=document.createElement("th");th.textContent=t;header.append(th)});
    const body=table.createTBody(), pct=v=>(100*v).toFixed(1)+"%";
    const legend=[];
    r.series.forEach((s,i)=>{
      const c=colors[i];chart.append(svg("polyline",{points:s.points.map(p=>x(p.delay)+","+y(p.rate)).join(" "),fill:"none",stroke:c,"stroke-width":2.5}));
      for(const p of s.points){chart.append(svg("line",{x1:x(p.delay),x2:x(p.delay),y1:y(p.high),y2:y(p.low),stroke:c,"stroke-width":1.5}),svg("circle",{cx:x(p.delay),cy:y(p.rate),r:3.5,fill:c}));const row=body.insertRow();[s.name,p.delay.toFixed(2)+" s",pct(p.rate),pct(p.low)+"–"+pct(p.high)].forEach(t=>{row.insertCell().textContent=t})}
      const key=document.createElement("span");key.style.color=c;key.textContent="● "+s.name;legend.push(key)
    });
    $("chart-legend").replaceChildren(...legend);$("curve").replaceChildren(chart);$("curve").setAttribute("aria-label",rating+" held-out evaluation with cut-off versus mean delay after real endings");$("curve-table").replaceChildren(table);
    $("curve-source").textContent=rating+" · "+r.source;$("results-state").textContent=origin+" held-out results · "+rating+" · evaluator-supplied";
    // The fixed comparison cards describe only Mattia's verified AI-rated run.
    // Never mix them with manual imports or a future replacement bundle.
    const finalRun=origin==="Bundled"&&r.ratingSource==="ai-rated"&&r.source.includes("52b24c1bd658f33b")&&r.headline?.rate===0.0976&&r.headline?.delay===1.3298&&r.series.some(s=>s.name==="Silence timer"&&s.points.some(p=>p.delay===0.7&&p.rate===0.6016));
    $("bundled-summary").hidden=!finalRun;$("imported-summary").hidden=finalRun;
    $("headline-label").textContent="BENCHMARK · HELD-OUT · "+rating.toUpperCase();
    $("headline").textContent=r.headline?pct(r.headline.rate):"—";$("headline-detail").textContent=rating+" · "+(r.headline?r.headline.system+" at "+r.headline.delay.toFixed(2)+" s mean delay · "+r.headline.detail:"See the curves and confidence intervals.");
  }
  $("results-btn").addEventListener("click",()=>$("results-file").click());
  $("results-file").addEventListener("change",async e=>{const f=e.target.files[0];if(!f)return;manualResultsRequested=true;try{if(f.size>2e6)throw Error("Results JSON is too large.");drawResults(validateResults(JSON.parse(await f.text())));$("results-error").hidden=true;$("results-error").textContent=""}catch(err){$("results-error").hidden=false;$("results-error").textContent="Could not load results: "+err.message}finally{e.target.value=""}});
  async function loadBundledResults(){
    // This file contains the team’s verified aggregate results (or a pending marker).
    // Never replace a manual import that arrived during the network request.
    try{
      const response=await fetch("./demo-results.json",{cache:"no-store"});
      if(!response.ok)return;
      const json=await response.text();
      if(json.length>2e6)throw Error("Results JSON is too large.");
      const r=JSON.parse(json);
      if(r?.status==="pending"||manualResultsRequested)return;
      validateResults(r);
      if(!Object.hasOwn(ratingLabels,r.ratingSource))throw Error("Bundled results must specify human-rated or ai-rated.");
      drawResults(r,"Bundled");
    }catch(err){
      if(!manualResultsRequested && location.protocol!=="file:"){
        $("results-error").hidden=false;
        $("results-error").textContent="Bundled results unavailable. You can still load evaluator results manually.";
      }
    }
  }
  setClip(fixture.block,true);
  if(typeof fetch==="function")void loadBundledResults();
})();

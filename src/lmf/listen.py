"""Make a local page for labelling pauses by ear. Audio stays on this machine (podcast audio must not be published).

Pauses come in random order, without annotator labels or model scores. Answers are kept in the browser and exported
as CSV.

  python -m lmf.listen earcheck      50 block candidates from training/validation speakers
  python -m lmf.listen test          up to 300 pauses from test speakers
  python -m lmf.listen check2        the 40 pauses listed by lmf.check2_control
"""
import json
import sys

import pandas as pd
import soundfile as sf

from .paths import AUDIO, DATA, INTERIM, SR

LEAD, TAIL = 5.0, 2.0
PAGE = """<!doctype html><html lang="en"><meta charset="utf-8"><title>Label pauses</title>
<style>body{font:18px/1.5 system-ui;max-width:720px;margin:32px auto;padding:0 16px}
button{font:inherit;display:block;width:100%;text-align:left;margin:8px 0;padding:10px 14px;cursor:pointer}
button.on{outline:3px solid #06c}#bar{position:relative;height:56px;background:#ddd;margin:16px 0}
#gap{position:absolute;top:0;bottom:0;background:#f5b942}#now{position:absolute;top:0;bottom:0;width:2px;background:#000}
.row{display:flex;gap:8px}.row button{text-align:center}</style>
<h1 id="h"></h1><div id="bar"><div id="gap"></div><div id="now"></div></div><p>The yellow part is the pause to judge.</p>
<audio id="a"></audio><button id="play">Play again (space)</button><div id="opts"></div>
<div class="row"><button id="prev">Back (left arrow)</button><button id="next">Next (right arrow)</button></div>
<button id="save">Export CSV</button>
<script>
const N=__NAME__,I=__ITEMS__,O=["silent block: stuck, no sound","audible block: stuck, with tension, breath or sound",
"natural pause: thinking, breath or phrase break","real ending: the person has finished","unusable: music, wrong place, unclear"];
const K=["silent_block","audible_block","natural_pause","real_ending","unusable"];
const $=i=>document.getElementById(i),A=JSON.parse(localStorage[N]||"{}");let n=Math.max(0,I.findIndex(x=>!A[x.id]));
O.forEach((t,k)=>{const b=document.createElement("button");b.textContent=(k+1)+"  "+t;b.onclick=()=>pick(k);$("opts").append(b)});
function show(){const x=I[n];$("h").textContent=`Pause ${n+1} of ${I.length} (${Object.keys(A).length} done)`;
$("gap").style.left=100*x.a/x.len+"%";$("gap").style.width=100*(x.b-x.a)/x.len+"%";
[...$("opts").children].forEach((b,k)=>b.className=A[x.id]===K[k]?"on":"");$("a").src=x.file;play()}
function play(){$("a").currentTime=0;$("a").play().catch(()=>{})}
function go(d){n=Math.min(I.length-1,Math.max(0,n+d));show()}
function pick(k){A[I[n].id]=K[k];localStorage[N]=JSON.stringify(A);n<I.length-1?go(1):show()}
$("a").ontimeupdate=()=>$("now").style.left=100*$("a").currentTime/I[n].len+"%";
$("play").onclick=play;$("prev").onclick=()=>go(-1);$("next").onclick=()=>go(1);
$("save").onclick=()=>{const l=document.createElement("a");l.href=URL.createObjectURL(new Blob(["id,label\\n"+
I.filter(x=>A[x.id]).map(x=>x.id+","+A[x.id]).join("\\n")+"\\n"],{type:"text/csv"}));l.download=N+"_labels.csv";l.click()};
onkeydown=e=>{if(e.key>="1"&&e.key<="5")pick(+e.key-1);else if(e.key===" "){e.preventDefault();play()}
else if(e.key==="ArrowLeft")go(-1);else if(e.key==="ArrowRight")go(1)};show();
</script></html>"""


def main(which):
    p = pd.read_csv(INTERIM / "pauses.csv")
    p["id"] = p["show"] + "_" + p["ep"].astype(str) + "_" + (p["start"] * 1000).round().astype(int).astype(str)
    if which == "earcheck":
        p = p[(p.split != "test") & (p.block >= 2)]
        # At most 5 per speaker, so one voice does not decide the result.
        p = p.sample(frac=1, random_state=1).groupby("speaker").head(5).head(50)
    elif which == "test":
        # At most 15 per speaker: without it, two of 78 speakers supplied 26 % of the pauses. Set before any label or score.
        p = p[p.split == "test"].sample(frac=1, random_state=1).groupby("speaker").head(15).head(300)
    elif which == "check2":   # block and finished candidates, some of which are not in pauses.csv
        p = pd.read_csv(INTERIM / "check2" / "earcheck40.csv")
    else:
        sys.exit(__doc__)
    out = DATA / "label" / which
    out.mkdir(parents=True, exist_ok=True)
    items = []
    for r in p.sample(frac=1, random_state=2).to_dict("records"):
        t0 = max(0.0, r["start"] - LEAD)
        with sf.SoundFile(str(AUDIO / r["show"] / f"{r['ep']}.wav")) as f:
            f.seek(int(t0 * SR))
            x = f.read(int((r["end"] + TAIL - t0) * SR))
        sf.write(str(out / f"{r['id']}.wav"), x, SR)
        items.append(dict(id=r["id"], file=r["id"] + ".wav", a=r["start"] - t0, b=r["end"] - t0, len=len(x) / SR))
    (out / "index.html").write_text(PAGE.replace("__NAME__", json.dumps(which)).replace("__ITEMS__", json.dumps(items)),
                                    encoding="utf-8")
    print(len(items), "pauses:", out / "index.html")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "")

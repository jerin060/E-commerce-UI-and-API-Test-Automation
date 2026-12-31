"""Build reports/dashboard.html from reports/junit.xml.

Run after a full test run:  python tools/build_dashboard.py
Each run is added to reports/history.json, which feeds the trend chart.
"""
import json
import os
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


def read_run(junit_path):
    root = ET.parse(junit_path).getroot()
    suite = root if root.tag == "testsuite" else root.find("testsuite")
    groups = {g: {"passed": 0, "failed": 0, "skipped": 0} for g in ("ui", "api")}
    failures = []
    for case in suite.iter("testcase"):
        group = "ui" if ".ui." in case.get("classname", "") else "api"
        if case.find("failure") is not None or case.find("error") is not None:
            result = "failed"
            failures.append(f'{case.get("classname")}::{case.get("name")}')
        elif case.find("skipped") is not None:
            result = "skipped"
        else:
            result = "passed"
        groups[group][result] += 1
    return {
        "time": suite.get("timestamp", ""),
        "duration": float(suite.get("time", 0)),
        "groups": groups,
        "failures": sorted(set(failures)),
    }


def build(junit="reports/junit.xml", out_dir="reports"):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    history_file = out / "history.json"
    history = json.loads(history_file.read_text(encoding="utf-8")) if history_file.exists() else []

    run = read_run(junit)
    previous = [r for r in history if r["time"] != run["time"]]
    number = os.getenv("GITHUB_RUN_NUMBER")
    run["number"] = int(number) if number else (previous[-1]["number"] + 1 if previous else 1)
    history = (previous + [run])[-30:]
    history_file.write_text(json.dumps(history, indent=1), encoding="utf-8")

    data = json.dumps(history).replace("<", "\\u003c")
    page = out / "dashboard.html"
    page.write_text(TEMPLATE.replace("__DATA__", data), encoding="utf-8")
    return page


TEMPLATE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Test dashboard</title>
<style>
*{box-sizing:border-box}
body{margin:0;background:#f4f6f8;color:#17211d;font:14px system-ui,Segoe UI,sans-serif;padding:32px}
main{max-width:1100px;margin:auto}
h1{font:500 48px Georgia,serif;margin:4px 0}
h2{font-size:16px;margin:0 0 16px}
.eyebrow{color:#2f7d67;font-weight:700;font-size:12px;letter-spacing:.08em}
.muted{color:#6b7671;font-size:12px}
.top{display:flex;justify-content:space-between;align-items:end;flex-wrap:wrap;gap:12px;margin-bottom:24px}
button{border:1px solid #dde3e0;background:#fff;padding:8px 14px;border-radius:8px;cursor:pointer}
button.on{background:#184e40;color:#fff}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;margin-bottom:12px}
.card{background:#fff;border:1px solid #e4e9e6;border-radius:14px;padding:20px}
.card.hero{background:#184e40;color:#fff}.hero .muted{color:#cfe3dc}
.value{font:500 34px Georgia,serif;margin:6px 0}
.panels{display:grid;grid-template-columns:2fr 1fr;gap:12px}
@media(max-width:800px){.panels{grid-template-columns:1fr}}
svg{width:100%;height:auto}
.key span{margin-right:14px}.dot{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:5px}
.row{display:flex;justify-content:space-between;padding:4px 0}
ul{padding-left:18px;word-break:break-all}
</style></head><body><main>
<div class="top"><div><div class="eyebrow">AUTOMATION INTELLIGENCE</div><h1>Quality at a glance.</h1>
<div class="muted">E-commerce UI and API test results</div></div><div id="range"></div></div>
<div class="cards" id="cards"></div>
<div class="panels">
<div class="card"><div class="eyebrow">RELIABILITY TREND</div><h2>Pass rate over time</h2>
<div class="key muted"><span><i class="dot" style="background:#184e40"></i>Total</span><span><i class="dot" style="background:#4a90d9"></i>UI</span><span><i class="dot" style="background:#e2a23b"></i>API</span></div>
<div id="trend"></div></div>
<div class="card"><div class="eyebrow">LATEST HEALTH</div><h2>Test distribution</h2><div id="donut"></div></div>
</div>
<div class="card" style="margin-top:12px"><h2>Failed tests in the latest run</h2><div id="fails"></div></div>
</main><script>
const runs=__DATA__, last=runs[runs.length-1], prev=runs[runs.length-2];
const sum=(r,k,g)=>(g?[g]:["ui","api"]).reduce((t,n)=>t+r.groups[n][k],0);
const rate=(r,g)=>{const p=sum(r,"passed",g),f=sum(r,"failed",g);return p+f?100*p/(p+f):null};
const fmt=v=>v===null?"-":v.toFixed(1)+"%";
const dur=s=>Math.floor(s/60)+"m "+Math.round(s%60)+"s";
const esc=s=>s.replace(/[&<>]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;"}[c]));
const total=sum(last,"passed")+sum(last,"failed")+sum(last,"skipped");
function card(label,value,note,cls){return `<div class="card ${cls||""}"><div class="muted">${label}</div><div class="value">${value}</div><div class="muted">${note}</div></div>`}
let change="First recorded run";
if(prev&&rate(last)!==null&&rate(prev)!==null){const d=rate(last)-rate(prev);change=(d>=0?"+":"")+d.toFixed(1)+" points vs previous run"}
cards.innerHTML=card("Pass rate",fmt(rate(last)),change,"hero")
+card("Total tests",total,`${sum(last,"passed")} passed, ${sum(last,"skipped")} skipped`)
+card("Test duration",dur(last.duration),prev?`Previous: ${dur(prev.duration)}`:"")
+card("Failed tests",sum(last,"failed"),"Includes errors");
function trend(n){
 const r=runs.slice(-n),W=640,H=240,L=40;
 const x=i=>r.length===1?(W+L)/2:L+i*(W-L-12)/(r.length-1), y=v=>12+(100-v)*2;
 let s=`<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Pass rate by run">`;
 for(const v of [0,50,75,100]) s+=`<line x1="${L}" x2="${W}" y1="${y(v)}" y2="${y(v)}" stroke="#e8ecea"/><text x="0" y="${y(v)+4}" font-size="11" fill="#6b7671">${v}%</text>`;
 for(const [g,c] of [[null,"#184e40"],["ui","#4a90d9"],["api","#e2a23b"]]){
  const pts=r.map((q,i)=>[x(i),rate(q,g)]).filter(p=>p[1]!==null).map(p=>[p[0],y(p[1])]);
  s+=`<polyline fill="none" stroke="${c}" stroke-width="2.5" points="${pts.join(" ")}"/>`+pts.map(p=>`<circle cx="${p[0]}" cy="${p[1]}" r="4" fill="#fff" stroke="${c}" stroke-width="2"/>`).join("");
 }
 const step=Math.ceil(r.length/10);
 r.forEach((q,i)=>{if(i%step===0)s+=`<text x="${x(i)}" y="${H-4}" font-size="11" text-anchor="middle" fill="#6b7671">#${q.number}</text>`});
 document.getElementById("trend").innerHTML=s+"</svg>";
}
for(const n of [7,14,30]){const b=document.createElement("button");b.textContent=n+" runs";b.onclick=()=>{[...range.children].forEach(c=>c.classList.remove("on"));b.classList.add("on");trend(n)};range.appendChild(b)}
range.children[1].click();
const parts=[["Passed","passed","#2f7d67"],["Failed","failed","#cc5a5a"],["Skipped","skipped","#b9c0bd"]];
let off=25,ring="";
for(const [,k,c] of parts){const p=total?100*sum(last,k)/total:0;ring+=`<circle cx="21" cy="21" r="15.915" fill="none" stroke="${c}" stroke-width="5" stroke-dasharray="${p} ${100-p}" stroke-dashoffset="${off}"/>`;off-=p}
donut.innerHTML=`<svg viewBox="0 0 42 42" style="max-width:200px;display:block;margin:auto">${ring}<text x="21" y="23" text-anchor="middle" font-size="7">${total}</text></svg>`
+parts.map(([n,k,c])=>`<div class="row"><span><i class="dot" style="background:${c}"></i>${n}</span><b>${sum(last,k)}</b></div>`).join("");
fails.innerHTML=last.failures.length?"<ul>"+last.failures.map(f=>`<li>${esc(f)}</li>`).join("")+"</ul>":"No failed tests.";
</script></body></html>"""


if __name__ == "__main__":
    source = sys.argv[1] if len(sys.argv) > 1 else "reports/junit.xml"
    if not Path(source).exists():
        sys.exit(f"{source} not found. Run pytest first.")
    print(f"Dashboard saved to {build(source)}")
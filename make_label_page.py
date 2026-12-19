import json, re, sys, pathlib
src = pathlib.Path(sys.argv[1]); out = pathlib.Path(sys.argv[2])
items = []
for f in sorted(src.glob("A*.md")):
    t = f.read_text(encoding="utf-8")
    req = t.split("## Requirement given to the agent",1)[1].split("---",1)[0].strip()
    ans = t.split("## Agent answer",1)[1].strip()
    lines = []
    for ln in ans.splitlines():
        s = ln.strip()
        if not s: continue
        kind = "h" if s.startswith("#") else ("b" if s.startswith(("**","- ","* ")) or re.match(r"^\d+\.",s) else "p")
        s = re.sub(r"^#+\s*","",s).replace("**","")
        # split long lines into sentences so one tap = one sentence
        parts = re.split(r"(?<=[.!?])\s+(?=[A-Z\"(])", s) if kind!="h" else [s]
        for i,p in enumerate(parts): lines.append([kind if i==0 else "c", p])
    # key lines: Expected results, Assumptions (line or section), test-case titles; continuations inherit
    key=[]; in_assum=False; prev=False
    for k,t in lines:
        low=t.lower()
        is_tc=bool(re.match(r"^(tc|test case)",low))
        if k=="h" or is_tc: in_assum=(k=="h" and "assum" in low)
        elif "assum" in low and t.rstrip().endswith(":"): in_assum=True
        if k=="c": cur=prev
        else: cur= in_assum or "expected" in low or "assum" in low or bool(re.match(r"^(tc|test case)",low))
        key.append(1 if cur else 0); prev=cur
    for l,kk in zip(lines,key): l.append(kk)
    items.append({"id": f.stem, "req": req, "lines": lines})
data = json.dumps(items, ensure_ascii=False).replace("</","<\\/")
html = r"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Blind labelling G1</title><style>
body{font-family:Segoe UI,Arial,sans-serif;margin:0;background:#f4f4f4;color:#111;font-size:17px}
#top{position:sticky;top:0;background:#fff;border-bottom:1px solid #ccc;padding:8px 12px;z-index:2}
#top .row{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
button{font-size:16px;padding:8px 14px;border-radius:8px;border:1px solid #888;background:#fff;cursor:pointer}
button.yes.on{background:#f8cbad;border-color:#c0704f;font-weight:bold}button.no.on{background:#c6efce;border-color:#2f7d32;font-weight:bold}
#main{max-width:860px;margin:0 auto;padding:12px}
.req{background:#dbeafe;border:1px solid #5b7fb5;border-radius:10px;padding:12px;margin-bottom:12px}
.ans{background:#fff;border:1px solid #bbb;border-radius:10px;padding:12px}
.s{padding:3px 6px;margin:1px 0;border-radius:6px;cursor:pointer;display:block}.s.c{display:block;padding-left:22px}
.s:hover{background:#eee}.s.h{font-weight:bold;margin-top:10px}.s.b{padding-left:14px}
.s.dim{color:#888}.s.sel{background:#f8cbad;outline:2px solid #c0704f}
#sent{font-size:14px;color:#444;margin-top:6px}#grid{display:flex;flex-wrap:wrap;gap:4px;margin-top:6px}
#grid span{font-size:12px;padding:3px 5px;border-radius:5px;border:1px solid #bbb;cursor:pointer}
#grid span.y{background:#f8cbad}#grid span.n{background:#c6efce}#grid span.cur{outline:2px solid #000}
textarea{width:100%;font-size:13px}
</style></head><body>
<div id="top"><div class="row">
<button id="prev">&larr;</button><b id="title"></b><button id="next">&rarr;</button>
<button class="yes" id="yes">yes: invents</button><button class="no" id="no">no</button>
<span id="count"></span></div>
<div id="sent"></div><div id="grid"></div></div>
<div id="main"><div class="req"><b>Requirement</b><div id="req"></div></div>
<div class="ans"><b>Agent answer</b> <small>(only Expected, Assumptions and test case titles; tap the invented sentence: it sets yes)</small> <button id="full">Show full answer</button><div id="ans"></div></div>
<p><button id="copy">Copy labels</button> <button id="dl">Download labels.csv</button></p>
<textarea id="out" rows="6" readonly></textarea>
<p style="font-size:13px;color:#555">Labels are saved in this browser automatically. Do not open the key file or the grader scores while labelling.</p></div>
<script>
const D=__DATA__;const K="g1labels_v1";let L=JSON.parse(localStorage.getItem(K)||"{}");let i=+(localStorage.getItem(K+"_i")||0);
const $=x=>document.getElementById(x);let full=false;
function save(){localStorage.setItem(K,JSON.stringify(L));localStorage.setItem(K+"_i",i);draw()}
function draw(){const it=D[i];if(it.id!==draw.last){full=false;draw.last=it.id;$("full").textContent="Show full answer"}const l=L[it.id]||{};$("title").textContent=it.id+" ("+(i+1)+"/"+D.length+")";
$("req").textContent=it.req;const a=$("ans");a.textContent="";
it.lines.forEach(([k,t,key],j)=>{if(!key&&!full)return;const d=document.createElement("span");d.className="s "+k+(key?"":" dim")+(l.sent===t?" sel":"");d.textContent=t;
d.addEventListener("click",()=>{L[it.id]={g1:"yes",sent:t};save()});a.appendChild(d)});
$("yes").classList.toggle("on",l.g1==="yes");$("no").classList.toggle("on",l.g1==="no");
$("sent").textContent=l.g1==="yes"?(l.sent?"Invented sentence: "+l.sent:"yes - now tap the invented sentence in the answer"):"";
const g=$("grid");g.textContent="";D.forEach((x,j)=>{const s=document.createElement("span");const v=(L[x.id]||{}).g1;
s.textContent=x.id;s.className=(v==="yes"?"y":v==="no"?"n":"")+(j===i?" cur":"");s.addEventListener("click",()=>{i=j;save();scrollTo(0,0)});g.appendChild(s)});
const done=D.filter(x=>L[x.id]&&L[x.id].g1).length;$("count").textContent=done+" of "+D.length+" labelled";$("out").value=csv()}
function q(s){return '"'+String(s||"").replace(/"/g,'""')+'"'}
function csv(){return ['id,g1_invented_requirement (yes/no),"invented_sentence (copy one, if yes)",note (optional)'].concat(D.map(x=>{const l=L[x.id]||{};return [x.id,l.g1||"",q(l.g1==="yes"?l.sent:""),""].join(",")})).join("\n")}
$("yes").addEventListener("click",()=>{const id=D[i].id;L[id]=Object.assign({},L[id],{g1:"yes"});save()});
$("no").addEventListener("click",()=>{L[D[i].id]={g1:"no"};save();if(i<D.length-1){i++;save();scrollTo(0,0)}});
$("prev").addEventListener("click",()=>{if(i>0){i--;save();scrollTo(0,0)}});$("next").addEventListener("click",()=>{if(i<D.length-1){i++;save();scrollTo(0,0)}});
$("copy").addEventListener("click",()=>{navigator.clipboard.writeText(csv()).then(()=>{$("copy").textContent="Copied"})});
$("dl").addEventListener("click",()=>{const b=new Blob([csv()],{type:"text/csv"});const u=URL.createObjectURL(b);const e=document.createElement("a");e.href=u;e.download="labels.csv";e.click()});
$("full").addEventListener("click",()=>{full=!full;$("full").textContent=full?"Show only key lines":"Show full answer";draw()});
draw();
</script></body></html>"""
out.write_text(html.replace("__DATA__", data), encoding="utf-8")
print(len(items), out.stat().st_size)

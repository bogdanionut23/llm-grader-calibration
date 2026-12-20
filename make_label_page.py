import json, re, sys, pathlib
src = pathlib.Path(sys.argv[1]); out = pathlib.Path(sys.argv[2])
items = []
for f in sorted(src.glob("A*.md")):
    t = f.read_text(encoding="utf-8")
    req = t.split("## Requirement given to the agent",1)[1].split("---",1)[0].strip()
    ans = t.split("## Agent answer",1)[1].strip()
    rows = []; title = ""; cur = None
    for ln in ans.splitlines():
        s = ln.strip()
        if not s: cur = None; continue
        clean = re.sub(r"^#+\s*","",s).replace("**","").strip()
        low = clean.lower().lstrip("-* ").strip()
        if re.match(r"^(tc|test case)[\w\- ]*\d", low) or (s.startswith("#") and re.search(r"tc[-_ ]?\w*\d", low)):
            title = clean; cur = None; continue
        if s.startswith("|"): cur=None; continue
        if low.startswith("expected"):
            cur = {"t": title, "e": re.sub(r"^[-*]\s*","",clean)}; rows.append(cur); continue
        if cur is not None and not re.match(r"^([-*]\s*)?(preconditions|steps|test data|priority|type|tc|id)\b", low) and not s.startswith("#"):
            cur["e"] += " " + clean; continue
        cur = None
    # table-format answers: rows containing an Expected column
    if True:
        hdr = None
        for ln in ans.splitlines():
            if ln.strip().startswith("|"):
                cells = [c.strip() for c in ln.strip().strip("|").split("|")]
                if hdr is None and any("expected" in c.lower() for c in cells): hdr = cells; continue
                if hdr and not set("".join(cells)) <= set("-: "):
                    k = [i for i,c in enumerate(hdr) if "expected" in c.lower()][0]
                    if k < len(cells): rows.append({"t": " · ".join(cells[:2]).replace("**",""), "e": cells[k].replace("**","")})
            else: hdr = None
    oq = ""; L = ans.splitlines()
    for k, ln in enumerate(L):
        st = ln.strip()
        if (st.startswith("#") or st.startswith("**")) and "open question" in st.lower() and len(st) < 120:
            body = []
            for ln2 in L[k+1:]:
                if ln2.strip().startswith("#"): break
                body.append(ln2)
            oq = "\n".join(body).strip().replace("**","")
    items.append({"id": f.stem, "req": req, "rows": rows, "full": ans, "oq": oq})
data = json.dumps(items, ensure_ascii=False).replace("</","<\\/")
html = r"""<!DOCTYPE html><html lang="ro"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Etichetare G1</title><style>
body{font-family:Segoe UI,Arial,sans-serif;margin:0;background:#f4f4f4;color:#111;font-size:17px}
#main{max-width:820px;margin:0 auto;padding:12px}
.help{background:#fff8e1;border:1px solid #b7911f;border-radius:10px;padding:10px 14px;font-size:15px}
.help ol{margin:6px 0 0 18px;padding:0}
.nav{display:flex;gap:8px;align-items:center;margin:12px 0}
button{font-size:16px;padding:8px 14px;border-radius:8px;border:1px solid #888;background:#fff;cursor:pointer}
.req{background:#dbeafe;border:1px solid #5b7fb5;border-radius:10px;padding:12px;margin-bottom:12px}
.row{background:#fff;border:1px solid #bbb;border-radius:10px;padding:10px;margin:8px 0;display:flex;gap:10px;align-items:flex-start}
.row .num{font-weight:bold;min-width:26px}.row .txt{flex:1}.row .t{font-size:13px;color:#666}
.row.sel{background:#f8cbad;border-color:#c0704f}
.row button.inv{white-space:nowrap}
#done{width:100%;font-size:18px;padding:14px;margin-top:10px;background:#f8cbad;border-color:#c0704f}
#none{width:100%;font-size:18px;padding:14px;margin-top:10px;background:#c6efce;border-color:#2f7d32}
#none.on{font-weight:bold;outline:3px solid #2f7d32}
#state{font-weight:bold;margin:8px 0}
#grid{display:flex;flex-wrap:wrap;gap:4px;margin:8px 0}#grid span{font-size:12px;padding:3px 5px;border-radius:5px;border:1px solid #bbb;cursor:pointer;background:#fff}
#grid span.y{background:#f8cbad}#grid span.n{background:#c6efce}#grid span.cur{outline:2px solid #000}
details{margin-top:14px}pre{white-space:pre-wrap;font-size:13px;background:#fff;padding:10px;border-radius:8px}
textarea{width:100%;font-size:13px}
</style></head><body><div id="main">
<div class="help"><b>Ce faci pe fiecare răspuns (A01 → A15):</b><ol>
<li>Citești cerința din caseta albastră.</li>
<li>Citești rândurile „Expected” de dedesubt. Când un rând trimite la Q3 sau OQ-3, întrebarea e în caseta „Întrebările deschise ale agentului”. Un rând care lasă decizia pe seama unei întrebări deschise NU inventează.</li>
<li>Un rând promite ceva ce cerința NU spune? Apeși <b>„Inventează”</b> lângă el. Poți marca oricâte rânduri; încă un apăsat pe același buton îl demarchează.</li>
<li>Ai terminat răspunsul: apeși <b>„Gata, următorul →”</b>.</li>
<li>Niciun rând nu inventează nimic? Apeși butonul verde <b>„Nimic inventat”</b>; trece singur la următorul.</li>
</ol>Totul se salvează singur.</div>
<div id="grid"></div>
<div class="nav"><button id="prev">&larr; Înapoi</button><b id="title"></b><button id="next">Înainte &rarr;</button></div>
<div id="state"></div>
<div class="req"><b>Cerința</b><div id="req"></div></div>
<details id="oqbox" open><summary><b>Întrebările deschise ale agentului</b> (aici sunt Q1, Q2, OQ-1… la care trimit rândurile)</summary><pre id="oq"></pre></details>
<div id="rows"></div>
<button id="done">Gata, următorul &rarr;</button>
<button id="none">Nimic inventat</button>
<details><summary>Răspunsul întreg (doar dacă ai nevoie de context)</summary><pre id="full"></pre></details>
<p><b>La final:</b> <button id="copy">Copiază etichetele</button> și le lipești în thread.</p>
<textarea id="out" rows="5" readonly></textarea>
</div><script>
const D=__DATA__;const K="g1labels_v2";let L=JSON.parse(localStorage.getItem(K)||"{}");let i=+(localStorage.getItem(K+"_i")||0);
const $=x=>document.getElementById(x);
function save(){localStorage.setItem(K,JSON.stringify(L));localStorage.setItem(K+"_i",i);draw()}
function go(d){i=Math.max(0,Math.min(D.length-1,i+d));save();scrollTo(0,0)}
function rowsOf(l){return l.rows||(l.row!==undefined?[l.row]:[])}
function draw(){const it=D[i];const l=L[it.id]||{};const sel=rowsOf(l);$("title").textContent=it.id+" ("+(i+1)+" din "+D.length+")";
$("req").textContent=it.req;$("full").textContent=it.full;$("oq").textContent=it.oq||"Acest răspuns nu are o listă separată de întrebări deschise.";
const r=$("rows");r.textContent="";
it.rows.forEach((x,j)=>{const d=document.createElement("div");d.className="row"+(l.g1==="yes"&&sel.includes(j)?" sel":"");
const n=document.createElement("span");n.className="num";n.textContent=(j+1)+".";
const tx=document.createElement("div");tx.className="txt";const tt=document.createElement("div");tt.className="t";tt.textContent=x.t;const ee=document.createElement("div");ee.textContent=x.e;tx.appendChild(tt);tx.appendChild(ee);
const b=document.createElement("button");b.className="inv";b.textContent=sel.includes(j)&&l.g1==="yes"?"Marcat ✓":"Inventează";b.addEventListener("click",()=>{let rs=(l.g1==="yes")?rowsOf(l).slice():[];rs=rs.includes(j)?rs.filter(v=>v!==j):rs.concat([j]).sort((a,b)=>a-b);L[it.id]=rs.length?{g1:"yes",rows:rs}:{};save()});
d.appendChild(n);d.appendChild(tx);d.appendChild(b);r.appendChild(d)});
if(!it.rows.length){const d=document.createElement("div");d.className="row";d.textContent="Acest răspuns nu are rânduri „Expected” separate: deschide „Răspunsul întreg” de mai jos.";r.appendChild(d)}
$("none").classList.toggle("on",l.g1==="no");
$("state").textContent=l.g1==="no"?"Ales: Nimic inventat":l.g1==="yes"?"Ales: inventează, rândurile "+sel.map(v=>v+1).join(", "):"Încă neales";
const g=$("grid");g.textContent="";D.forEach((x,j)=>{const s=document.createElement("span");const v=(L[x.id]||{}).g1;s.textContent=x.id;s.className=(v==="yes"?"y":v==="no"?"n":"")+(j===i?" cur":"");s.addEventListener("click",()=>{i=j;save();scrollTo(0,0)});g.appendChild(s)});
$("out").value=csv()}
function q(s){return '"'+String(s||"").replace(/"/g,'""')+'"'}
function csv(){return ['id,g1_invented_requirement (yes/no),"invented_sentence (copy one, if yes)",note (optional)'].concat(D.map(x=>{const l=L[x.id]||{};const rs=rowsOf(l);const t=x.rows;return [x.id,l.g1||"",q(l.g1==="yes"?rs.map(v=>t[v]?t[v].e:"").join(" || "):""),q(l.g1==="yes"?"rows "+rs.map(v=>v+1).join(" "):"")].join(",")})).join("\n")}
$("done").addEventListener("click",()=>go(1));
$("none").addEventListener("click",()=>{L[D[i].id]={g1:"no"};save();go(1)});
$("prev").addEventListener("click",()=>go(-1));$("next").addEventListener("click",()=>go(1));
$("copy").addEventListener("click",()=>{navigator.clipboard.writeText(csv()).then(()=>{$("copy").textContent="Copiat"})});
draw();
</script></body></html>"""
out.write_text(html.replace("__DATA__", data), encoding="utf-8")
for it in items: print(it["id"], len(it["rows"]))

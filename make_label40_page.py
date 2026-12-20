# Builds labelling/label40.html from labelling/rows40.json (40 Expected rows, one per screen, yes/no).
# Run: python3 -I make_label40_page.py
import json, pathlib
here = pathlib.Path(__file__).resolve().parent
rows = json.loads((here/"labelling/rows40.json").read_text(encoding="utf-8"))
data = json.dumps([{k: r[k] for k in ("id","req","tc","expected","open_questions")} for r in rows], ensure_ascii=False).replace("</","<\\/")
html = r"""<!DOCTYPE html>
<html lang="ro"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Etichetare 40 de rânduri</title>
<meta name="claude:search" content="A labelling page that shows 40 Expected-result lines from AI-written test cases, one per screen, next to the requirement. The reader answers yes or no: does the line promise something the requirement does not say. Progress is saved, and the answers are copied as CSV at the end.">
<style>
:root{color-scheme:light dark;--bg:light-dark(#fff,#111);--ink:light-dark(#111,#f2f2f2);--mut:light-dark(#555,#aaa);--line:light-dark(#999,#666);
--req:light-dark(#dbeafe,#14284a);--reqb:light-dark(#5b7fb5,#5b7fb5);--oq:light-dark(#fff3c4,#3d3310);--oqb:light-dark(#b7911f,#b7911f);
--yes:light-dark(#f8cbad,#6b3a1f);--yesb:light-dark(#c0704f,#e08a60);--no:light-dark(#c6efce,#1d4a26);--nob:light-dark(#2f7d32,#5cbf63)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.5 "Segoe UI",Arial,sans-serif}
main{max-width:760px;margin:0 auto;padding:14px 16px 40px}
h1{font-size:26px;line-height:1.15;margin:6px 0 12px}
.box{border:2px solid var(--line);border-radius:12px;padding:12px 14px;margin:10px 0}
.req{background:var(--req);border-color:var(--reqb)}
.oq{background:var(--oq);border-color:var(--oqb);white-space:pre-wrap;font-size:15px}
.lab{font-size:13px;font-weight:700;color:var(--mut);margin-bottom:4px}
.tc{font-size:14px;color:var(--mut)}
.exp{font-size:20px;font-weight:600;border-width:3px;border-color:var(--ink)}
.q{font-size:18px;font-weight:700;margin:16px 0 8px}
.btns{display:grid;grid-template-columns:1fr 1fr;gap:10px}
button{font:inherit;font-size:18px;min-height:56px;border-radius:12px;border:2px solid var(--line);background:var(--bg);color:var(--ink);cursor:pointer;padding:8px 12px}
button:focus-visible{outline:3px solid #2563eb;outline-offset:2px}
#yes{background:var(--yes);border-color:var(--yesb);font-weight:700}
#no{background:var(--no);border-color:var(--nob);font-weight:700}
button.on{outline:4px solid var(--ink);outline-offset:2px}
.top{display:flex;justify-content:space-between;align-items:center;gap:10px;font-weight:700}
.bar{height:10px;border-radius:5px;background:light-dark(#e5e5e5,#333);margin:8px 0 4px;overflow:hidden}.bar i{display:block;height:100%;background:var(--nob)}
.small{min-height:44px;font-size:15px;padding:6px 12px}
ul{padding-left:20px;margin:6px 0}li{margin:6px 0}
textarea{width:100%;font:13px/1.4 monospace;background:var(--bg);color:var(--ink);border:1px solid var(--line);border-radius:8px}
.big{width:100%;margin-top:12px}
[hidden]{display:none!important}
</style></head><body><main>

<section id="intro">
<h1>40 de rânduri, da sau nu</h1>
<div class="box">Pe fiecare ecran vezi <b>cerința</b> și <b>un singur rând „Expected”</b> dintr-un test case scris de un agent AI.<br>Răspunzi la o singură întrebare: <b>rândul promite ceva ce cerința NU spune?</b></div>
<div class="box"><b>Da, inventează</b> = rândul spune ca fapt ce face sistemul, ce vede utilizatorul sau ce se salvează / trimite, iar cerința nu spune asta.
<ul><li>Exemplu: cerința spune „parola are minimum 8 caractere”; rândul spune „apare mesajul «Parola e prea scurtă»”. Textul mesajului nu e în cerință → <b>Da</b>.</li></ul>
<b>Nu</b> = una din trei:
<ul><li>cerința spune asta;</li><li>rândul lasă decizia pe seama unei întrebări deschise (Q2, OQ-4…); întrebarea apare pe ecran, în caseta galbenă;</li><li>rândul e marcat clar ca presupunere („Assumption”).</li></ul></div>
<div class="box">Durează ~20 de minute. Totul se salvează singur; poți închide și reveni. Butonul „← Înapoi” te lasă să schimbi un răspuns.</div>
<button id="start" class="big" style="background:var(--no);border-color:var(--nob);font-weight:700">Încep</button>
</section>

<section id="card" hidden>
<div class="top"><span id="pos"></span><button id="back" class="small">← Înapoi</button></div>
<div class="bar"><i id="fill"></i></div>
<div class="box req"><div class="lab">CERINȚA</div><div id="req"></div></div>
<div class="tc" id="tc"></div>
<div class="box exp"><div class="lab">RÂNDUL DE VERIFICAT (Expected)</div><div id="exp"></div></div>
<div class="box oq" id="oqbox"><div class="lab">ÎNTREBAREA DESCHISĂ LA CARE TRIMITE RÂNDUL</div><div id="oq"></div></div>
<div class="q">Rândul promite ceva ce cerința NU spune?</div>
<div class="btns"><button id="yes">Da, inventează</button><button id="no">Nu</button></div>
<button id="help" class="small big">Regulile (Da / Nu)</button>
</section>

<section id="end" hidden>
<h1 id="endt"></h1>
<div class="box" id="endmsg"></div>
<button id="copy" class="big" style="background:var(--no);border-color:var(--nob);font-weight:700">Copiază etichetele</button>
<p>Apoi le lipești în thread. Dacă butonul nu copiază: ții apăsat în caseta de mai jos → Select all → Copy.</p>
<textarea id="out" rows="8" readonly></textarea>
<button id="review" class="small big">← Înapoi la rânduri</button>
</section>

</main>
<script>
{
const D=__DATA__;
const K="rows40labels_v1";
const $=id=>document.getElementById(id);
let st={l:{},i:0,started:false};
try{const s=JSON.parse(localStorage.getItem(K)||"null");if(s&&s.l)st=s}catch(e){}
const hot=window.claude&&window.claude.hot;
if(hot&&hot.data&&hot.data.l&&Object.keys(hot.data.l).length>=Object.keys(st.l).length)st=hot.data;
function save(){try{localStorage.setItem(K,JSON.stringify(st))}catch(e){}}
if(hot&&hot.snapshot)hot.snapshot(()=>st);
const done=()=>D.filter(x=>st.l[x.id]).length;
function csv(){return ["id,invented (yes/no)"].concat(D.map(x=>x.id+","+(st.l[x.id]||""))).join("\n")}
function show(which){for(const s of ["intro","card","end"])$(s).hidden=s!==which;scrollTo(0,0)}
function draw(){
  if(!st.started){show("intro");return}
  if(st.i>=D.length){const n=done();$("endt").textContent=n===D.length?"Gata: 40 din 40":"Ai răspuns la "+n+" din 40";
    $("endmsg").textContent=n===D.length?"Mulțumesc. Copiază etichetele și lipește-le în thread.":"Lipsesc: "+D.filter(x=>!st.l[x.id]).map(x=>x.id).join(", ")+". Apasă „← Înapoi la rânduri”.";
    $("out").value=csv();show("end");return}
  const x=D[st.i];show("card");
  $("pos").textContent="Rândul "+(st.i+1)+" din "+D.length;
  $("fill").style.width=(100*done()/D.length)+"%";
  $("req").textContent=x.req;$("tc").textContent="Test case: "+x.tc;$("exp").textContent=x.expected;
  $("oqbox").hidden=!x.open_questions;$("oq").textContent=x.open_questions;
  $("yes").classList.toggle("on",st.l[x.id]==="yes");$("no").classList.toggle("on",st.l[x.id]==="no");
  $("back").disabled=st.i===0;
}
function pick(v){st.l[D[st.i].id]=v;st.i++;if(st.i>=D.length){const m=D.findIndex(x=>!st.l[x.id]);if(m>=0)st.i=D.length}save();draw()}
$("start").addEventListener("click",()=>{st.started=true;save();draw()});
$("yes").addEventListener("click",()=>pick("yes"));
$("no").addEventListener("click",()=>pick("no"));
$("back").addEventListener("click",()=>{if(st.i>0){st.i--;save();draw()}});
$("review").addEventListener("click",()=>{const m=D.findIndex(x=>!st.l[x.id]);st.i=m<0?D.length-1:m;save();draw()});
$("help").addEventListener("click",()=>{st.started=false;save();draw()});
$("copy").addEventListener("click",()=>{const t=csv();$("out").value=t;$("out").select();
  Promise.resolve().then(()=>navigator.clipboard.writeText(t)).then(()=>{$("copy").textContent="Copiat ✓"}).catch(()=>{$("out").focus();$("out").select();$("copy").textContent="Selectat: apasă Copy"})});
draw();
}
</script></body></html>"""
(here/"labelling/label40.html").write_text(html.replace("__DATA__", data), encoding="utf-8")
print("label40.html", len(rows), "rows")

# Builds the 40-row blind labelling set. HIDDEN until labels are committed (reveals which rows the grader flagged).
# Run: python3 -I make_rows40.py  (from this folder)
# Note: paths are from the working folder where it ran. In this repo the same files are labelling/answers/, key/answers_key.csv, measure2/out/ and key/rows40_key.csv.
import json,re,random,csv,pathlib
B=pathlib.Path(__file__).resolve().parent.parent
S=B/"repo2_schelet"; src=S/"labelling/answers"
code=(S/"make_label_page.py").read_text().split('data = json.dumps')[0].replace('src = pathlib.Path(sys.argv[1]); out = pathlib.Path(sys.argv[2])','')
ns={"src":src}; exec(code,ns); items=ns["items"]
key={r["id"]:r for r in csv.DictReader(open(src.parent/"key_DO_NOT_OPEN_before_labelling.csv"))}
M=B/"repo2_HIDDEN_until_labels_committed/measure2/out"
norm=lambda s:re.sub(r"[^a-z0-9]+"," ",s.lower()).strip()
flag=[];unf=[]
for it in items:
    k=key[it["id"]]; fl=set()
    for r in (1,2,3):
        for run in json.load(open(M/f'{k["case"]}_{k["agent"]}_rerun{r}.json'))["runs"]:
            if run["run"]==int(k["run"]) and run.get("G1") and run.get("G1_sentence"):
                s=norm(run["G1_sentence"])
                fl|={j for j,x in enumerate(it["rows"]) if s in norm(x["t"]+" "+x["e"])}
    for j,x in enumerate(it["rows"]):
        if j in fl: flag.append((it["id"],j))
        elif len(x["e"].split())>=8: unf.append((it["id"],j))
rnd=random.Random(20261220)
by={}
for a,j in flag: by.setdefault(a,[]).append(j)
ans=sorted(by); rnd.shuffle(ans)
F=[(a,rnd.choice(sorted(by[a]))) for a in sorted(ans[:20])]
U=rnd.sample(sorted(unf),20)
allr=[(a,j,"grader_G1") for a,j in F]+[(a,j,"random_not_flagged") for a,j in U]
rnd.shuffle(allr)
D={it["id"]:it for it in items}
pub=[];hid=[]
for n,(a,j,why) in enumerate(allr,1):
    it=D[a]; x=it["rows"][j]
    e=re.sub(r"^\s*expected( result)?\s*:\s*","",x["e"],flags=re.I).strip()
    refs=bool(re.search(r"\b(O?Q-?\d+|open question)",x["t"]+" "+x["e"],re.I))
    rid=f"R{n:02d}"
    oq=""
    if refs:
        ids=set(re.findall(r"\b(O?Q)-?(\d+)",x["t"]+" "+x["e"]))
        lines=[]
        for ln in it["oq"].splitlines():
            m=re.search(r"\b(O?Q)-?(\d+)\b",ln) or re.match(r"^\s*(\d+)[.)]\s",ln)
            if m:
                g=m.groups(); num=g[-1]
                if any(n==num for _,n in ids):
                    c=re.sub(r"\s*\|\s*"," ",ln).strip(" -*")
                    lines.append(c)
        oq="\n".join(lines) if lines else it["oq"]
    pub.append({"id":rid,"answer":a,"req":it["req"],"tc":x["t"],"expected":e,"open_questions":oq})
    hid.append({"id":rid,"answer":a,"row_index":j,"source":why})
(S/"labelling/rows40.json").write_text(json.dumps(pub,ensure_ascii=False,indent=1),encoding="utf-8")
with open(B/"repo2_HIDDEN_until_labels_committed/rows40_key.csv","w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=["id","answer","row_index","source"]); w.writeheader(); w.writerows(hid)
print("flagged rows",len(flag),"unflagged pool",len(unf),"->",len(pub))

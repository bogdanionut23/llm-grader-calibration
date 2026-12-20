import csv,sys
H={r["id"]:r["invented (yes/no)"] for r in csv.DictReader(open("../labelling/labels40.csv"))}
def load(p):
    return {r["id"]:r["G1"].strip().lower() for r in csv.DictReader(l for l in open(p) if not l.startswith("#"))}
for p in sys.argv[1:]:
    g=load(p); dis=[k for k in sorted(H) if g[k]!=H[k]]
    print(p,"agree",40-len(dis),"/40; disagree:"," ".join(f"{k}(g={g[k][0]},h={H[k][0]})" for k in dis))

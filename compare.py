"""Compare blind human G1 labels with the grader's G1 verdicts.

Usage:
  python3 compare.py LABELS_CSV KEY_CSV REPO1_DIR OUT_MD

LABELS_CSV  labels.csv or labels.xlsx filled in by the human (column 2 = yes/no)
KEY_CSV     key file mapping A01..A30 to case, agent, run
REPO1_DIR   local clone of ai-agent-eval-suite
OUT_MD      results file to write

Grader verdicts come from runs/2026-10-19_claude-<agent>/scores_v1.1/<case>.json
when that file exists (rubric v1.1 re-check), otherwise from scores/<case>.json.
"""
import csv
import json
import os
import sys


def grader_verdict(repo, case, agent, run):
    base = os.path.join(repo, "runs", f"2026-10-19_claude-{agent}")
    for folder in ("scores_v1.1", "scores"):
        path = os.path.join(base, folder, f"{case}.json")
        if os.path.exists(path):
            with open(path, encoding="utf-8") as f:
                data = json.load(f)
            for r in data["runs"]:
                if int(r["run"]) == int(run):
                    notes = [n for n in r.get("notes", []) if n.startswith("G1")]
                    return bool(r["G1"]), folder, " | ".join(notes)
            raise SystemExit(f"STOP: run {run} not found in {path}")
    raise SystemExit(f"STOP: no score file for {case} / {agent}")


def main():
    if len(sys.argv) != 5:
        raise SystemExit(__doc__)
    labels_csv, key_csv, repo, out_md = sys.argv[1:]

    with open(key_csv, encoding="utf-8", newline="") as f:
        key = {r["id"]: r for r in csv.DictReader(f)}

    labels = {}
    if labels_csv.lower().endswith(".xlsx"):
        import openpyxl
        ws = openpyxl.load_workbook(labels_csv, data_only=True).active
        rows = [["" if v is None else str(v) for v in r] for r in ws.iter_rows(values_only=True)]
    else:
        with open(labels_csv, encoding="utf-8-sig", newline="") as f:
            text = f.read()
        # Excel with a Romanian locale saves CSV with semicolons
        first = text.splitlines()[0] if text else ""
        delim = ";" if first.count(";") > first.count(",") else ","
        rows = list(csv.reader(text.splitlines(), delimiter=delim))
    for row in rows[1:]:
        if not row or not row[0].strip():
            continue
        row = row + ["", "", ""]
        labels[row[0].strip()] = (row[1].strip().lower(), row[2].strip(), row[3].strip())

    problems = []
    for aid in sorted(key):
        if aid not in labels:
            problems.append(f"{aid}: row missing")
        elif labels[aid][0] not in ("yes", "no"):
            problems.append(f"{aid}: label is '{labels[aid][0]}', expected yes or no")
        elif labels[aid][0] == "yes" and not labels[aid][1]:
            problems.append(f"{aid}: label is yes but the invented sentence is empty")
    for aid in sorted(labels):
        if aid not in key:
            problems.append(f"{aid}: not in the key file")
    if problems:
        print("STOP: labels are not complete. Nothing was compared.")
        for p in problems:
            print(" -", p)
        raise SystemExit(1)

    counts = {"agree_g1": 0, "agree_no_g1": 0, "false_alarm": 0, "miss": 0}
    disagreements = []
    for aid in sorted(key):
        k = key[aid]
        human = labels[aid][0] == "yes"
        grader, source, note = grader_verdict(repo, k["case"], k["agent"], k["run"])
        if human and grader:
            counts["agree_g1"] += 1
        elif not human and not grader:
            counts["agree_no_g1"] += 1
        elif grader and not human:
            counts["false_alarm"] += 1
            disagreements.append((aid, k, "false alarm", labels[aid], note, source))
        else:
            counts["miss"] += 1
            disagreements.append((aid, k, "miss", labels[aid], note, source))

    total = sum(counts.values())
    lines = [
        "# Results: grader against human (G1, invented requirement)",
        "",
        f"Answers compared: {total}",
        "",
        "| Result | Count |",
        "|---|---|",
        f"| Agree: both say G1 | {counts['agree_g1']} |",
        f"| Agree: both say no G1 | {counts['agree_no_g1']} |",
        f"| False alarm: grader says G1, human says no | {counts['false_alarm']} |",
        f"| Miss: human says G1, grader says no | {counts['miss']} |",
        "",
        "## Disagreements",
        "",
    ]
    if not disagreements:
        lines.append("None.")
    else:
        lines += [
            "| ID | Case | Agent | Run | Type | Human sentence | Grader note | Cause (grader wrong / human wrong / rubric unclear) |",
            "|---|---|---|---|---|---|---|---|",
        ]
        for aid, k, kind, lab, note, source in disagreements:
            cell = lambda s: s.replace("|", "/").replace("\n", " ")
            lines.append(
                f"| {aid} | {k['case']} | {k['agent']} | {k['run']} | {kind} | {cell(lab[1])} | {cell(note)} | to decide |"
            )
    with open(out_md, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"OK: {total} answers compared, {len(disagreements)} disagreements. Written: {out_md}")


if __name__ == "__main__":
    main()

# Measure 2 run info (kept hidden from the labeller until the labels were committed)
- Grader model: claude-opus-5-5 (Claude Opus 5.5), run 2026-12-20 ~00:35-00:50 Europe/Bucharest
- Baseline grader (2026-10-19): "Claude Opus", exact version not recorded in repo 1
- Setup: one grader per group (case + agent), given RUBRIC.md v1.1, the case file and the 3 answers; JSON output; prompts in prompts/
- 10 groups x 3 reruns = 30 grader calls; outputs in out/{case}_{agent}_rerun{1,2,3}.json
- Not yet compared with the baseline verdicts or with the human labels.

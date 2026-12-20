# llm-grader-calibration (working name)

My first repo, [ai-agent-eval-suite](https://github.com/bogdanionut23/ai-agent-eval-suite), tests an AI agent. An AI grader scored the agent's answers. This repo tests the grader.

**Question:** when the grader says "this answer invents a requirement", is it right? Does it say the same thing when it grades the same answer again? And does a grader from another vendor agree with it?

![How this repo works: why, sample, blind human labels, three measures, results](docs/grader-story-en.png)

**Status:** method written. No labels and no results yet. This file was committed before any labelling started. The labelling method changed on 2026-12-20 (40 single lines instead of 30 full answers), still before any label.

## Why this repo exists

The baseline run of the first repo produced 90 answers (15 cases x 3 runs x 2 agents), all scored by a Claude Opus grader. Its own "Limits" section says:

- The grader is a model from the same family as the agents.
- A human checked only 3 of the grader's verdicts, and the reviewer chose which ones.
- The next step should check verdicts picked at random.

This repo is that next step.

## What is measured

Only gate G1 from the rubric of the first repo: **invented requirement**. The answer states as fact a behaviour the requirement does not contain.

Why only G1: in the baseline, G1 failed 33 of 90 runs. Points alone would have passed both agents. G1 is the verdict that decides the result, so it is the verdict worth checking first.

## Method

1. **Sample.** 10 groups picked at random from the 30 groups of the baseline (one group = one case + one agent, 3 answers). 10 groups = 30 answers. The seed and the list are in [sample_groups.md](sample_groups.md).
2. **Blind human labels (method changed on 2026-12-20, before any label was committed).** Reading the 30 full answers (about 300 KB of text) took far too long, so the human labels 40 single lines instead. Each line is one Expected result, shown on its own screen next to the requirement, and next to the agent's open question when the line points to one. One question per line: does it promise something the requirement does not say? Yes or no.
   - 20 lines are the sentences the grader quoted as invented (G1) in Measure 2, one per answer, from 20 different answers.
   - 20 lines are Expected results picked at random (fixed seed) from the same 30 answers, among the lines the grader never quoted (at least 8 words long).
   - The 40 lines are shuffled (R01 to R40). The human does not know which line comes from which group. The page: [labelling/label40.html](labelling/label40.html), built by [make_label40_page.py](make_label40_page.py) from [labelling/rows40.json](labelling/rows40.json). The key (which line came from which group) and the script that picked the lines are committed only after the labels.
   - The human does not open the grader's scores or the baseline table while labelling.
3. **Labels first.** All 40 labels are committed before any comparison. The git history shows the order.
4. **Measure 1, grader against human.** On the 20 grader lines: agree, or false alarm (grader says invented, human says no). On the 20 random lines: a human yes is a line the grader never flagged (a possible miss).
5. **Measure 2, grader against itself.** The grader is run 3 more times on the same 30 answers, with the same rubric (v1.1) and the same setup as the baseline (one grader per group, 3 answers at once). Count how many G1 verdicts change between runs.
6. **Measure 3, second grader from another vendor.** An OpenAI model (via ChatGPT) grades the same 30 answers once, with the same rubric (v1.1) and the same setup (one group, 3 answers at once). It runs only after the human labels are committed, so the human never sees its verdicts while labelling. For each answer: compare it with the human label and with the first grader. This shows whether the two graders make the same mistakes or different ones.
7. **Every disagreement gets one line.** Grader wrong, human wrong, or rubric unclear.

Nothing about the grader is tuned in this repo. It is measured as it was used.

## How results are reported

Whole numbers, not percentages. With 30 answers, a percentage looks more precise than it is: 27 of 30 correct is compatible with a real rate anywhere from about 74% to 97% (95% Wilson interval).

| Result | Count |
|---|---|
| Agree | not measured yet |
| False alarm (of 20 grader lines) | not measured yet |
| Possible miss (of 20 random lines) | not measured yet |
| G1 verdicts that changed across 3 grader runs | not measured yet |
| Second grader (OpenAI) agrees with the human | not measured yet |
| Both graders wrong on the same answer | not measured yet |

## Out of scope

- Points on criteria C1 to C6.
- A different grader prompt.
- Cost and latency.

## Limits (known before the first label)

- 30 answers. Small sample.
- The human labels 40 lines, not 30 answers. False alarms are measured on 20 lines. Misses are measured only roughly: 20 random lines out of about 600 the grader never quoted.
- Each line is read alone. Steps, preconditions and other test cases are not shown. The grader read the full answers.
- The 20 grader lines come from Measure 2 (3 reruns), not from the baseline grading of 2026-10-19.
- One human labeller, who also wrote the rubric. There is no second opinion on the labels.
- The labeller saw the baseline results two months ago. Shuffled IDs reduce this, they do not remove it.
- 3 grader reruns show what happened in those 3 runs. They are not a guarantee of future behaviour.
- Agents and the first grader come from the same vendor. The second grader reduces this, it does not remove it: one run, one model.
- The Opus model available today may be a different version from the one used on 2026-10-19. Model ID and date are recorded with every run, for both graders.

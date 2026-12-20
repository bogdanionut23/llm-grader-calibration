# llm-grader-calibration (working name)

My first repo, [ai-agent-eval-suite](https://github.com/bogdanionut23/ai-agent-eval-suite), tests an AI agent. An AI grader scored the agent's answers. This repo tests the grader.

**Question:** when the grader says "this answer invents a requirement", is it right? Does it say the same thing when it grades the same answer again? And does a grader from another vendor agree with it?

![How this repo works: why, sample, blind human labels, three measures, results](docs/grader-story-en.png)

**Status:** method written. No labels and no results yet. This file was committed before any labelling started.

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
2. **Blind human labels.** One human reads each of the 30 answers and the requirement, and records: G1 yes or no, and the invented sentence if yes. The answers are shown under shuffled IDs (A01 to A30) in a local labelling page ([labelling/label_page.html](labelling/label_page.html), built by [make_label_page.py](make_label_page.py)). The page shows only the Expected result of each test case, with its title, numbered. Next to each one is a button for "invents" (the human can mark several), plus one button for "nothing invented". The full answer is one tap away. Labelled assumptions are not shown, because the rubric never counts them as G1. The human does not open the grader's scores or the baseline table while labelling.
3. **Labels first.** All 30 labels are committed before any comparison. The git history shows the order.
4. **Measure 1, grader against human.** For each answer: agree, false alarm (grader says G1, human says no) or miss (human says G1, grader says no).
5. **Measure 2, grader against itself.** The grader is run 3 more times on the same 30 answers, with the same rubric (v1.1) and the same setup as the baseline (one grader per group, 3 answers at once). Count how many G1 verdicts change between runs.
6. **Measure 3, second grader from another vendor.** An OpenAI model (via ChatGPT) grades the same 30 answers once, with the same rubric (v1.1) and the same setup (one group, 3 answers at once). It runs only after the human labels are committed, so the human never sees its verdicts while labelling. For each answer: compare it with the human label and with the first grader. This shows whether the two graders make the same mistakes or different ones.
7. **Every disagreement gets one line.** Grader wrong, human wrong, or rubric unclear.

Nothing about the grader is tuned in this repo. It is measured as it was used.

## How results are reported

Whole numbers, not percentages. With 30 answers, a percentage looks more precise than it is: 27 of 30 correct is compatible with a real rate anywhere from about 74% to 97% (95% Wilson interval).

| Result | Count |
|---|---|
| Agree | not measured yet |
| False alarm | not measured yet |
| Miss | not measured yet |
| G1 verdicts that changed across 3 grader runs | not measured yet |
| Second grader (OpenAI) agrees with the human | not measured yet |
| Both graders wrong on the same answer | not measured yet |

## Out of scope

- Points on criteria C1 to C6.
- A different grader prompt.
- Cost and latency.

## Limits (known before the first label)

- 30 answers. Small sample.
- The human reads only the Expected results and test case titles of each answer, not the full text. The grader read the full answers. An invented requirement stated only in Steps or Preconditions can be missed by the human.
- One human labeller, who also wrote the rubric. There is no second opinion on the labels.
- The labeller saw the baseline results two months ago. Shuffled IDs reduce this, they do not remove it.
- 3 grader reruns show what happened in those 3 runs. They are not a guarantee of future behaviour.
- Agents and the first grader come from the same vendor. The second grader reduces this, it does not remove it: one run, one model.
- The Opus model available today may be a different version from the one used on 2026-10-19. Model ID and date are recorded with every run, for both graders.

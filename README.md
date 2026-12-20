# llm-grader-calibration

My first repo, [ai-agent-eval-suite](https://github.com/bogdanionut23/ai-agent-eval-suite), tests an AI agent. An AI grader scored the agent's answers. This repo tests the grader.

**Question:** when the grader says "this answer invents a requirement", is it right? Does it say the same thing when it grades the same answer again? Does a grader from another vendor agree with it? And is the disagreement caused by the grader or by the rule it applies?

**Short answer:** judged line by line, the Claude Opus grader agrees with the human on 33 of 40 lines. Most of the remaining disagreements come from the rubric, which counts even obvious behaviour as invented. That does not change the verdict on whole answers: with obvious behaviour excluded, 29 of 30 answers still invent something. A clearer rule was tried and made agreement worse (26 of 40), so the original rule stays.

![How this repo works: why, sample, blind human labels, four measures, results](docs/grader-story-en.png)

**Status (2026-12-20):** human labels committed first, then compared. Measures 1 to 5 done.

Terms used below: **G1** is the rubric's gate for an invented requirement (an answer states as fact a behaviour the requirement does not contain). An **Expected line** is the Expected result of one test case. An **open question** (Q2, OQ-4...) is a question the agent wrote for the product owner. A **false alarm** is a line the grader calls invented and the human does not.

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
6. **Measure 3, second grader from another vendor.** An OpenAI model (run through the Codex CLI, read-only; the exact model ID is recorded with the run) grades the same 30 answers once, with the same rubric (v1.1) and the same setup (one group, 3 answers at once). It runs only after the human labels are committed, so the human never sees its verdicts while labelling. For each answer: compare it with the human label and with the first grader. This shows whether the two graders make the same mistakes or different ones.
7. **Measure 4, line by line, two rubric versions.** Both graders judge exactly the 40 lines the human saw, once with rubric v1.1 and once with a proposed v1.2. This removes the effect of the grader quoting only one sentence per answer, and tests whether a clearer rule brings graders and human closer.
8. **Every disagreement gets one line of reason.**

Nothing about the grader is tuned in this repo. It is measured as it was used.

## How results are reported

Whole numbers, not percentages. With samples of 20 to 40, a percentage looks more precise than it is: for example 27 of 30 correct is compatible with a real rate anywhere from about 74% to 97% (95% Wilson interval).

| Result | Count |
|---|---|
| Grader lines the human agrees with | 14 of 20 |
| False alarm (grader says invented, human says no) | 6 of 20 |
| Random unquoted lines the human calls invented | 9 of 20 |
| Answers whose G1 verdict changed across 3 grader runs | 2 of 30 (A16: no, yes, yes · A29: yes, no, no) |
| ... what they have in common | both are borderline lines: A16 says what the screen shows when cancelling, A29 sets a ranking but ties it to an open question. In both, the majority of the 3 runs matches the human label |
| Second grader (OpenAI, gpt-6-astra): answers marked G1 | 30 of 30 (Opus, majority of 3 runs: 29 of 30; they differ only on A29) |
| Lines of the 40 that the second grader quoted as invented | 11 (10 of them the same sentence Opus quoted) |
| ... of those, the human agrees | 6 of 11 |
| Both graders quote it as invented, human says no | 4 lines (R03, R20, R23, R28), plus R08 quoted by the second grader only |

Read the third row with care. The grader quotes one invented sentence per answer, and 28 of 30 answers were already G1 in all 3 runs. A line it did not quote is not a "clean" verdict. At answer level, none of these 9 lines turns a pass into a miss.

### Measure 4: the same 40 lines, judged by both graders, with rubric v1.1 and with the proposed v1.2

Each grader got exactly what the human saw: the 40 lines, each with its requirement, test case title and open question ([measure4/](measure4/)). One run per grader per rubric, 2026-12-20.

| Grader | Agrees with the human, v1.1 | Agrees with the human, v1.2 |
|---|---|---|
| Claude Opus 5.5 | 33 of 40 | 26 of 40 |
| gpt-6-astra (Codex CLI) | 29 of 40 | 22 of 40 |
| The two graders agree with each other | 36 of 40 | 34 of 40 |

**The proposed v1.2 ([docs/rubric-g1-v1.2-proposal.md](docs/rubric-g1-v1.2-proposal.md)) made agreement with the human worse for both graders, by 7 lines each (net).** gpt-6-astra moved 7 lines from yes to no, all lines the human called invented. Opus moved 9: 8 the human called invented, and R20, where it now agrees with the human. The moved lines are hedged with "or" or point to an open question while still adding a guarantee: the human is stricter than v1.2 there. v1.2 is not adopted.

Line by line with v1.1, Opus agrees with the human on 33 of 40. That is better than Measure 1 suggests, because there the grader graded whole answers and quoted one sentence each.

### Measure 5: does it change the verdict on whole answers?

Question: if "obvious consequences" were not counted as invented (data entered is saved, an empty required field is flagged, a refused action leaves nothing behind, relevance means best match, the new picture replaces the old), how many of the 30 answers would still fail G1?

Opus graded the same 30 answers once more with that one exception added ([measure5/](measure5/)).

| Rule | Answers with G1 |
|---|---|
| v1.1 (strict) | 30 of 30 |
| v1.1 + obvious-consequence exception | 29 of 30 |

**The verdicts of the first repo stand.** Almost every answer also invents something that is not obvious: an exact error message, an HTTP status code, an email, a status name. The human and the grader disagree on single obvious lines, not on whether an answer invents.

### What these numbers do not prove

- 14 of 20 is a small sample: the real agreement rate is anywhere from about 48% to 85% (95% Wilson interval).
- One human labeller. Another QA might draw the "obvious" line elsewhere.
- Measure 5 is one grader run with an exception the human did not review rule by rule.

### Every disagreement of Measure 1, one line

Reasons use the line-by-line verdicts of Measure 4 (v1.1). Key: [key/rows40_key.csv](key/rows40_key.csv). Labels: [labelling/labels40.csv](labelling/labels40.csv).

False alarms (grader: invented, human: no):

| Line | Expected (short) | Line by line (Opus / GPT) | Reason |
|---|---|---|---|
| R09 | empty date of birth is flagged as required | yes / yes | Rule stricter than the human: what the user sees is not in the requirement |
| R20 | no pending registration, no verification email sent | yes / yes | Rule stricter than the human: negative statements about things the requirement never mentions |
| R23 | DOB is stored | yes / yes | Rule stricter than the human: what is stored is not in the requirement |
| R28 | exact name match listed first | yes / yes | Rule stricter than the human: the requirement does not define relevance |
| R03 | search runs once the 3rd character is entered | no / yes | Graders split: "runs only when 3+ characters" is a condition; a trigger on the 3rd character is one reading of it |
| R17 | results listed from most to least relevant | no / no | Grader wrong at answer level: line by line, both graders agree with the human |

Random lines the human calls invented (the grader did not quote them; their answers were G1 on another sentence):

| Line | Expected (short) | Line by line (Opus / GPT) | Reason |
|---|---|---|---|
| R01, R02, R13, R16, R18, R21, R31 | hedged lines, lines with an open question that still add a guarantee, UI details | yes / yes | Not a real disagreement: line by line, both graders agree with the human |
| R10 | no filters: CSV has all 50 customers, one row each | no / no | Human stricter than both graders: the line follows from the requirement |
| R27 | result per OQ-4 | no / no | Human stricter than both graders: the line defers to an open question |

Tally of the 15 disagreements: 8 disappear line by line (the grader quoted one sentence per answer), 4 come from the rule being stricter than the human on obvious behaviour (R09, R20, R23, R28), 2 where the human is stricter than both graders (R10, R27), 1 where the graders split (R03). Line by line, R14 is also flagged by both graders and not by the human (a 4xx API error the requirement does not mention).

## Out of scope

- Points on criteria C1 to C6.
- A different grader prompt.
- Cost and latency.

## Limits

- The labeller said afterwards that the open-question rule (a line that defers to Q2, OQ-4... is not G1) was not clear while labelling. Impact checked: 9 of the 40 lines point to an open question; on 8 of them the human gave the same answer as both graders (line by line, v1.1). The lines were not relabelled, because the labeller has now seen the graders' verdicts.

- 30 answers. Small sample.
- The human labels 40 lines, not 30 answers. False alarms are measured on 20 lines. Misses are measured only roughly: 20 random lines out of about 600 the grader never quoted.
- Each line is read alone. Steps, preconditions and other test cases are not shown. The grader read the full answers.
- The 20 grader lines come from Measure 2 (3 reruns), not from the baseline grading of 2026-10-19.
- One human labeller, who also wrote the rubric. There is no second opinion on the labels.
- The labeller saw the baseline results two months ago. Shuffled IDs reduce this, they do not remove it.
- 3 grader reruns show what happened in those 3 runs. They are not a guarantee of future behaviour.
- Agents and the first grader come from the same vendor. The second grader reduces this, it does not remove it: one run, one model.
- The Opus model available today may be a different version from the one used on 2026-10-19. Model ID and date are recorded with every run, for both graders.

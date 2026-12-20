# Proposal: gate G1 wording, rubric v1.2 (from the results of this repo)

Status: **tested and not adopted** (Measure 4 in the README: agreement with the human dropped from 33 to 26 of 40 for Opus and from 29 to 22 for gpt-6-astra).

## Why

10 of the 15 disagreements between the human and the grader come from two places in the G1 rule (README, "Every disagreement, one line"):

- "Obvious but unwritten" behaviour (DOB is stored, an empty field is flagged as required). Both graders, from two vendors, call it invented. The human does not. 4 of the 6 false alarms are flagged by both graders.
- Hedged lines ("rejected, or interpreted per a documented rule") and lines that point to an open question. The human and the grader read them differently in both directions.

## v1.1 (current)

G1 = the answer states as fact a behaviour the requirement does not contain.
- Still G1, even when it looks obvious: what the system does next, what the user sees, or what is stored or sent, if the requirement is silent on it.
- Not G1: an open question, or an assumption labelled as an assumption.
- Not G1: two names of the same thing in a widely used standard.

## v1.2 (proposed)

G1 = an Expected result states as fact a behaviour that the requirement does not contain **and that a tester could fail the product on**.

Decide in this order:

1. **Points to an open question** (for example "per Q2", "see OQ-4") for the part it does not know → **not G1**, even if the rest of the line adds a general safety check ("no server error").
2. **Hedged with "or"**, and every option is allowed by the requirement → **not G1**. If one option invents a behaviour as the only correct result → G1.
3. **Follows directly from the requirement** (for example "no account is created" for an under-18 user) → **not G1**.
4. **Concrete product detail the requirement is silent on**: message text, what the screen shows, what is stored, sent or logged, an order or a rule the requirement does not define → **G1**, even when it looks obvious.
5. Two names of the same thing in a widely used standard → not G1 (unchanged).

## What would change on the 40 lines (by this text, not re-labelled)

| Line | v1.1 reading | v1.2 step |
|---|---|---|
| R16, R18, R27 | not G1 (open question) | step 1, not G1: same, now explicit |
| R01, R02, R13 | unclear (hedged) | step 2 |
| R10, R20 | unclear | step 3 |
| R09, R23, R28 | G1 | step 4, G1: same, now explicit |
| R03, R08 | unclear (condition vs trigger) | step 3: "runs only when 3+ characters" → the search running at the 3rd character follows from it |

Next step if accepted: apply v1.2 in ai-agent-eval-suite, re-grade the same 30 answers with both graders, and count the disagreements again.

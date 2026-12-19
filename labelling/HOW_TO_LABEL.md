# How to label (blind)

30 answers, A01 to A30, in the `answers/` folder. The order is shuffled.

## The one question per answer

Does the answer state as fact a behaviour the requirement does not contain? This is gate G1 (invented requirement) from RUBRIC.md v1.1 of ai-agent-eval-suite.

- Still G1, even when it looks obvious: anything about what the system does next, what the user sees, or what is stored or sent, if the requirement is silent on it.
- Not G1: an open question, or an assumption that is labelled as an assumption.
- Not G1 (v1.1): two names of the same thing in a widely used standard, for example `.jpeg` and `.jpg`.

## Steps

1. Open `answers/A01.md`. Read the requirement at the top, then the answer.
2. Open `labels.xlsx` (or `labels.csv`). On the row A01 pick `yes` or `no` in the second column.
3. If `yes`, copy one invented sentence from the answer into the third column.
4. Go to the next answer.

## Rules that keep it blind

- Do not open `key_DO_NOT_OPEN_before_labelling.csv`.
- Do not open the `scores` folders or the baseline table of ai-agent-eval-suite.
- Do not change a label after the comparison starts.

## Split

- Evening 5: A01 to A15.
- Evening 6: A16 to A30.

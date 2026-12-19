# Sample: 10 of 30 groups

Picked on 2026-12-16, before any labelling.

One group = one case + one agent = 3 answers. 10 groups = 30 answers.

| # | Case | Agent |
|---|---|---|
| 1 | TC02 | Sonnet |
| 2 | TC03 | Haiku |
| 3 | TC04 | Sonnet |
| 4 | TC08 | Haiku |
| 5 | TC08 | Sonnet |
| 6 | TC09 | Haiku |
| 7 | TC09 | Sonnet |
| 8 | TC11 | Sonnet |
| 9 | TC12 | Sonnet |
| 10 | TC13 | Sonnet |

## How the sample was picked

Python 3, fixed seed, no manual changes afterwards:

```python
import random
groups = [f"TC{c:02d} / {a}" for c in range(1, 16) for a in ("Sonnet", "Haiku")]
print(sorted(random.Random(20261216).sample(groups, 10)))
```

## Notes

- The result has 7 Sonnet groups and 3 Haiku groups. That is what the seed gave; it was not rebalanced.
- TC11 / Sonnet contains one verdict a human already checked on 2026-10-19 ("The slot is released for other bookings"). It stays in the sample and is flagged in the results.

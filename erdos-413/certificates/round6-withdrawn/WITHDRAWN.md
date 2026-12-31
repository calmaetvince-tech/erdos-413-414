# Round 6 as first delivered — WITHDRAWN

These files are kept only as a record. **Do not use the results in this directory.**

Two independent review agents found the same fatal error (reports: `verification/review-round6-chen-FATAL.md`, `verification/review-round6-tables-and-wall.md`), and it was confirmed by direct computation: in the formula for `I_3` and in `cert6.py`/`build6.py` line 37, the class "three prime factors, all above the Chen cut" was subtracted with coefficient 1/3 where 2/3 is required. The head `G` was overstated by about 0.153 at `D = 0.48`; with the correct coefficient it is negative for every schedule that used the cut `b = 1/4`. The rows (15,22), (16,20), (17,19), (23,18), (25,18) and "minimum total 200" are therefore not proved.

The scripts reproduce their shipped logs exactly; the error is in the mathematics they encode, not in the arithmetic.

The corrected replacement is in `../round6b/`.

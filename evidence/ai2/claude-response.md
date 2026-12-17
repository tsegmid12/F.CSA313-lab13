# Claude response excerpt — AI2 test generation

## Evidence provenance and limitation

This file preserves the response text pasted by the user into the ChatGPT conversation on 2026-12-17. It is a user-provided copy of a Claude response, not a direct export retrieved from Claude.ai. The Claude chat URL was supplied, but its private conversation content could not be independently opened from this environment.

The excerpt itself does not display the provider, model name, conversation timestamp, or original prompt. The provider/model/time recorded in `prompts/ai2.md` are based on the user's earlier confirmation, not independently established by this excerpt. Do not describe this file as a complete transcript or as independently authenticated provenance.

## Preserved response text

I'll write the test file and run it against `calc.py` so the results I report are real.

## 1. Complete test file

The full suite is in `test_calc.py`. It imports `calc` and does not modify it.

## 2. Test design

The oracle is the module docstring. I also wrote two small independent reference functions in the test file (`spec_letter`, `spec_scholarship`) that follow the specification, not the code.

| Requirement                | Test classes                                                                                                                                                                                                                                                                                                                                                                 |
| -------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Functional                 | `TestLetterGradeFunctional`, `TestGpaFunctional`, `TestScholarshipFunctional`, `TestTotalScoreFunctional` |
| Boundary values            | `*Boundaries` classes: 89.99/90, 79.99/80, 69.99/70, 59.99/60, 0, 100, gpa 3.0/3.4/3.8, credits 12/15, and every `total_score` component at its min, max and just outside |
| Negative and invalid input | `*Invalid` classes: out-of-range scores, empty GPA list, invalid member inside a list, gpa/credits out of range, each `total_score` component out of range |
| Decision table             | `TestScholarshipDecisionTable` has 12 rules covering violation, gpa tier and credit tier. It also runs an exhaustive grid against the independent oracle. |
| Exception contract         | `TestExceptionContract` checks that only `ValueError` is raised (not `ZeroDivisionError` or `KeyError`), that valid edge inputs never raise, and that the input list isn't mutated. |
| Properties and invariants  | GPA stays in [0, 4] and lies between the min and max grade point. GPA is order-independent and unchanged when the list is duplicated. Scholarship is in {0, 50, 70, 100}, monotonic in gpa and credits, and a violation never increases it. `total_score` is the exact sum and in [0, 100] for spec-valid inputs, symmetric in the quizzes, and monotonic in each component. |

I used deterministic grids from `itertools` instead of Hypothesis, so the suite needs only `pytest`.

## 3. Defects found in `calc.py`

**D1: `total_score` lab upper bound is wrong (spec/implementation mismatch).**

- The spec says lab is 0–40. The code checks `lab > 50`, although its own error message says "0-40".
- Lab values from 40.01 to 50 are wrongly accepted.
- This also breaks the spec guarantee that the result is always 0–100: `total_score(10, 50, 10, 10, 30)` returns 110.
- Fix: change `lab > 50` to `lab > 40`.
- Four tests are marked `xfail(strict=True)` for this defect:
  - `test_lab_just_above_40_rejected`
  - `test_lab_41_rejected`
  - `test_lab_50_rejected`
  - `test_result_never_exceeds_100_for_any_accepted_input`
- Because they are strict, they will XPASS and fail once the bug is fixed. That reminds you to remove the markers.

I found no mismatch in `letter_grade`, `gpa` or `scholarship`. The docstring says bugs were planted, but my analysis found only D1. Other mutants may exist that these tests don't expose. Running a mutation tool such as `mutmut` against this suite would be the way to check.

## 4. Command

```
python -m pytest test_calc.py -v -rxX
```

Run it from the folder that contains `calc.py` and `test_calc.py`. If pytest is missing, run `pip install pytest` first.

I ran this command against the uploaded `calc.py` in my environment. The result was **138 passed, 4 xfailed, 0 failed**, and the 4 xfails are the D1 tests above.

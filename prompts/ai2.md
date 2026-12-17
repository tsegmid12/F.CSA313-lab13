# Claude test-generation run

- Provider/product: Anthropic Claude (claude.ai)
- Model: Claude Sonnet 5.5
- Run date: 2026-12-17
- Run environment for verification: Python <fill in>, pytest <fill in> (my run used a Linux container; re-verify on your own machine)
- Provenance: generated in this Claude conversation; this record describes this run only.

## Exact task prompt

Lab 13 — AI Test Generation Task
You are a Software Quality Assurance engineer.
Analyze the attached `calc.py` source code. Use its module docstring as the authoritative specification.
Generate a complete, independent pytest test package covering:

1. Functional tests for all four functions: `letter_grade`, `gpa`, `scholarship`, `total_score`
2. Boundary-value tests.
3. Negative and invalid-input tests.
4. Decision-table tests for scholarship conditions.
5. Exception-contract tests.
6. Property or invariant tests where appropriate.

Important requirements:
* Do not modify `calc.py`.
* Do not assume the implementation is correct.
* Identify specification/implementation mismatches.
* For known mismatches, use `pytest.mark.xfail(strict=True)` and explain why.
* Do not invent execution results.
* Produce executable Python pytest code.
* Include meaningful test names and clear assertions.

Return: 1. The complete test file. 2. A brief explanation of the test design. 3. Any defects discovered in `calc.py`. 4. The exact pytest command to execute the tests.

## Generated response

The generated pytest package is stored verbatim as `tests_ai2/test_calc.py`. It contains functional tests, boundary partitions, invalid-input checks, a 12-rule scholarship decision table plus an exhaustive grid compared against an independent oracle, exception-contract tests (only `ValueError` may escape), and invariant tests (GPA range, scholarship monotonicity, `total_score` equals the sum and stays within 0-100 for spec-valid inputs).

Defect found: **D1** — `total_score` checks `lab > 50`, while the specification (and the code's own error message) says lab is 0-40. Lab values above 40 up to 50 are accepted, so `total_score(10, 50, 10, 10, 30)` returns 110, violating the "always 0-100" guarantee. Four tests are marked `xfail(strict=True)` for this defect:
`test_lab_just_above_40_rejected`, `test_lab_41_rejected`, `test_lab_50_rejected`, `test_result_never_exceeds_100_for_any_accepted_input`.

No mismatch was found in `letter_grade`, `gpa` or `scholarship`.

## Verification

Command: `python -m pytest tests_ai2/test_calc.py -v -rxX`

Result (in the Claude run environment): `138 passed, 4 xfailed`

The four XFAIL cases are expected evidence of the existing `calc.py` defect D1; they do not indicate incorrect AI-generated tests. The separate GPT-6 run is documented in `prompts/ai1.md`.
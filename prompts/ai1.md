# GPT-6 test-generation run

- Provider/product: OpenAI ChatGPT
- Model: GPT-6
- Run date: 2026-12-17
- Run environment for verification: Python 3.14.3, pytest-8.4.2
- Provenance: generated in this ChatGPT conversation; this record describes this run only.

## Exact task prompt

Using the supplied `calc.py` source and its module docstring as the specification, generate a standalone pytest test package. Cover functional behavior, valid boundaries, invalid/out-of-range inputs, decision-table thresholds, and exception contracts for `letter_grade`, `gpa`, `scholarship`, and `total_score`. Do not modify the implementation. For any test that exposes a known specification/implementation mismatch, mark it with `pytest.mark.xfail(strict=True)` and state the reason. Keep tests deterministic and save them as `tests_ai1/test_calc.py`. Do not claim a bug is an AI mistake unless the source evidence supports that conclusion.

## Generated response

The generated pytest package is stored verbatim as `tests_ai1/test_calc.py`. It contains boundary partitions, invalid-input checks, scholarship decision-table cases, GPA contract checks, and strict expected-failure tests for lab values 41 and 50 because the docstring specifies a maximum of 40 while the current implementation accepts values through 50.

## Verification

Command: `python -m pytest tests_ai1/test_calc.py -v -rxX`

Result: `32 passed, 2 xfailed`

The two XFAIL cases are expected evidence of the existing `test_calc.py` defect; they do not indicate AI-generated incorrect advice. The separate Claude run is documented in `prompts/ai2.md` and its verification output is saved in `results/pytest-ai2-after.txt`.

# GPT-6 test-generation run

- Provider/product: OpenAI ChatGPT
- Model: GPT-6
- Run date: 2026-12-17
- Run environment for verification: Python 3.13.5, pytest 9.0.2
- Provenance: generated in this ChatGPT conversation; this record describes this run only.

## Exact task prompt

Using the supplied `calc.py` source and its module docstring as the specification, generate a standalone pytest test package. Cover functional behavior, valid boundaries, invalid/out-of-range inputs, decision-table thresholds, and exception contracts for `letter_grade`, `gpa`, `scholarship`, and `total_score`. Do not modify the implementation. For any test that exposes a known specification/implementation mismatch, mark it with `pytest.mark.xfail(strict=True)` and state the reason. Keep tests deterministic and save them as `tests_ai_gpt6/test_spec_contracts.py`. Do not claim a bug is an AI mistake unless the source evidence supports that conclusion.

## Generated response

The generated pytest package is stored verbatim as `tests_ai_gpt6/test_spec_contracts.py`. It contains boundary partitions, invalid-input checks, scholarship decision-table cases, GPA contract checks, and strict expected-failure tests for lab values 41 and 50 because the docstring specifies a maximum of 40 while the current implementation accepts values through 50.

## Verification

Command: `python -m pytest -q tests_ai_gpt6`

Result: `32 passed, 2 xfailed`

The two XFAIL cases are expected evidence of the existing `calc.py` defect; they do not indicate AI-generated incorrect advice. The Claude run has not been performed or attributed in this record.

# AI suite B — retrospective prompt record

**Tool:** OpenAI Python SDK (as recorded; original invocation not independently verified)
**Model:** Not exposed in this environment
**Date:** 2026-12-15
**Prompt provenance:** This text is a retrospective prompt record, not a verified transcript of the original invocation.

Given calc.py and its docstring specification, write an independent pytest suite.
Target uncovered branches and missing lines identified by coverage. Use decision
tables and field-by-field boundary tests. Do not change the implementation.

**Generated test artifact:** `tests_ai2/test_spec_and_missing_branches.py`
**Pytest artifacts:** `results/pytest-ai2-before.txt` and `results/pytest-ai2-after.txt`
**Raw assistant response:** Not separately archived; the test file is the preserved output.

An earlier version of this record described this as a Copilot run and concluded
that the different-AI-tools requirement was not satisfied. That conflicts with
the tool field above. Neither the tool attribution nor the
requirement status can be independently verified from the retained evidence.

To strengthen the evidence in a future run, use a different available tool (for example
Claude, ChatGPT, or Cursor), then record its exact product, model/version if
available, date, exact prompt, generated test files, and full output. Compare the
new run against the specification and regenerate its pytest/coverage artifacts.

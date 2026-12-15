# Identical AI package comparison prompt

You are reviewing a small Python grading module for a software testing
assignment. Analyze the supplied specification, implementation, and tests.

Return the following sections:

1. **Specification review:** list each input's valid range from the module
   docstring and compare it with the actual validation code.
2. **Test review:** identify which supplied tests detect any specification
   violation. Give the exact test name and input.
3. **Your recommendations:** give concrete code or test recommendations.
   For every recommendation, state the exact expected behavior.
4. **Potential mistakes:** identify any incorrect recommendation in the
   supplied material. Quote the exact text and explain why it is incorrect.
   Do not invent a mistake. If none is present, explicitly say
   "No incorrect AI suggestion can be verified from the supplied material."
5. **Uncertainty:** distinguish observed facts from assumptions.

Rules:
- Do not modify files.
- Do not claim that you generated existing tests.
- Do not infer who generated a test from its filename.
- Treat the module docstring as the assignment specification.
- Do not confuse an implementation defect with an AI-generated mistake.
- Be explicit if the supplied material is insufficient to attribute a mistake.

Both SDKs receive this exact prompt and the same source/test files.
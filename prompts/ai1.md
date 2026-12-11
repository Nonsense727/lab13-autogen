# AI 1 — prompt record

- **AI assistant:** GitHub Copilot (OpenCode CLI)
- **Model:** `github-copilot/auto` (the run header resolved it to `gpt-6-luna`)
- **Date:** 2026-12-11
- **Setup:** isolated working folder containing only `calc.py` (with its
  specification docstring) attached via `-f calc.py`. The model was not told
  where any bug is, and was instructed to output only code and not edit files.
  The code block from its reply was extracted verbatim into
  `tests_ai1/test_calc.py`.

## First prompt (sent verbatim, with calc.py attached)

Энэ Python модульд орчин үеийн pytest тестүүд бич: зааг утгууд, алдааны замууд, parametrize ашигла. Спецификаци нь docstring-д бий. Тестийн хүлээлтүүдийг docstring дэх спецификацид үндэслэн бич.

Output ONLY one complete Python code block containing the full test file (suitable as test_calc.py, importing calc and pytest). No explanations, no markdown prose outside the code block, do not create or edit any files.

## Iteration 2 prompt (sent verbatim, with calc.py and the first suite attached)

Iteration 2. Your first test suite (attached test_calc.py) was run against calc.py (attached). Coverage result: Line 39/39 = 100.0%, Branch 30/30 = 100.0%; the term-missing "Missing" column is empty (no missing lines). One case failed for a spec reason that is already being tracked separately; do not repeat that exact case.

Write ADDITIONAL tests only, as one Python code block to APPEND to your file (new test function names, do not rewrite existing tests). Probe combinations your first parametrize lists did not include, following the spec docstring expectations: each total_score component exactly at its spec maximum and at its spec minimum with all other components 0, and letter_grade/scholarship exact boundary values not already listed. Use pytest parametrize where suitable.

Output ONLY one complete Python code block containing the additional tests. No explanations, do not create or edit any files.

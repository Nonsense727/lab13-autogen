# AI 2 — prompt record

- **AI assistant:** NVIDIA Nemotron (OpenCode CLI)
- **Model:** `nvidia/nvidia/nemotron-3-nano-omni-30b-a3b-reasoning`
- **Date:** 2026-12-11
- **Setup:** isolated working folder containing only `calc.py` (with its
  specification docstring) attached via `-f calc.py`. The model was not told
  where any bug is, and was instructed to output only code and not edit files.
  The code block from its reply was extracted verbatim into
  `tests_ai2/test_calc.py`.

## First prompt (sent verbatim, with calc.py attached)

Энэ Python модульд орчин үеийн pytest тестүүд бич: зааг утгууд, алдааны замууд, parametrize ашигла. Спецификаци нь docstring-д бий. Тестийн хүлээлтүүдийг docstring дэх спецификацид үндэслэн бич.

Output ONLY one complete Python code block containing the full test file (suitable as test_calc.py, importing calc and pytest). No explanations, no markdown prose outside the code block, do not create or edit any files.

## Iteration 2 prompt (sent verbatim, with calc.py and the first suite attached)

Iteration 2. Your first test suite (attached test_calc.py) was run against calc.py (attached). Coverage result: Line 39/39 = 100.0%, Branch 30/30 = 100.0%; the term-missing "Missing" column is empty (no missing lines). Reviewing your suite against the spec, several spec cases were not parametrized: in your total_score invalid tests, att, lab and quiz1 cover only the below-minimum side.

Write ADDITIONAL tests only, as one Python code block to APPEND to your file (new test function names, do not rewrite existing tests). For total_score, add an above-maximum invalid case for EVERY component (att spec 0-10, lab spec 0-40, quiz1/quiz2 spec 0-10, exam spec 0-30), with all other components 0, expecting ValueError per the spec. Also add each component exactly at its spec maximum with all others 0, expecting its sum. Use pytest parametrize where suitable.

Output ONLY one complete Python code block containing the additional tests. No explanations, do not create or edit any files.

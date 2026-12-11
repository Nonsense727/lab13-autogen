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

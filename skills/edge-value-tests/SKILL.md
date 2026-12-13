---
name: edge-value-tests
description: Write Playwright tests for a form field's rule (length, range, format) using edge values, where the code, not the model, decides pass or fail. Use when asked to test a form field, an input limit, or a validation rule.
---

# Edge value tests for a form field

Use this skill when someone asks you to test a field rule such as
"password must be 8 to 64 characters" or "age must be 18 to 120".

## Steps

1. Write the rule as a small Python function that returns True or False.
   Put it in its own file. Never put the rule only in a prompt.
2. Build the inputs:
   - every limit, one below it and one above it (for 8 to 64: 7, 8, 9, 63, 64, 65)
   - empty, only spaces, leading and trailing spaces
   - accented letters and one emoji (count length the way the browser does)
   - one very long value (twice the maximum)
3. Write one parametrized Playwright test. For each input: fill the field,
   submit, read what the page shows, then compare it with the rule function.
4. On every mismatch, save a screenshot and the input to an `evidence/` folder.
5. Report mismatches as "rule says X, page did Y for input Z". Do not guess
   why it failed and do not change the rule to make a test pass.

## Never

- Never let the model decide if a test passed.
- Never delete or skip a failing case to get a green run.
- Never type real passwords or personal data into a test.

Working example: https://github.com/Kihungufrancis/playwright-ai-test-agent

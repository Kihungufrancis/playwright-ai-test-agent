<div align="center">

# Playwright AI Test Agent

**The model suggests inputs. Your code judges them.**

A small, working Python + Playwright project that shows how to use AI in testing without letting it lie to you.

[![tests](https://github.com/Kihungufrancis/playwright-ai-test-agent/actions/workflows/tests.yml/badge.svg)](https://github.com/Kihungufrancis/playwright-ai-test-agent/actions/workflows/tests.yml)
![Python](https://img.shields.io/badge/python-3.10%2B-111111)
![Playwright](https://img.shields.io/badge/playwright-python-16a34a)
![License: MIT](https://img.shields.io/badge/license-MIT-111111)
[![Course](https://img.shields.io/badge/full%20course-Udemy-16a34a)](https://www.udemy.com/course/build-ai-agents-for-software-testing-python-playwright/?referralCode=66FCEF1E9251710210CC)

</div>

## The problem

You ask an AI to test a signup form. It types a few nice passwords. Everything passes.

Then a real user pastes a 65 character password into a field that allows 64, or a password made of 8 spaces, and the form accepts it.

The AI did not lie on purpose. It guessed, and nobody checked the guess. Most "AI testing" demos have this hole: the model writes the inputs **and** decides whether the test passed.

## The fix

Split the job in two.

![How it works](docs/how-it-works.png)

1. **Write the rule as code.** `agent/rules.py` says what is valid. This is the judge.
2. **Ask the model for inputs as data, not chat.** JSON only. Junk is dropped. Fixed edge values (7, 8, 64, 65, spaces, emoji) always run, even with no model at all.
3. **Playwright types each input** into the real page and reads what the page did.
4. **Your code gives the verdict** and saves a screenshot for every mismatch.

## See it catch real bugs in 60 seconds

```bash
git clone https://github.com/Kihungufrancis/playwright-ai-test-agent.git
cd playwright-ai-test-agent
pip install -r requirements.txt
python -m playwright install chromium
python -m pytest --page buggy
```

The demo signup page has two hidden bugs. The happy path never finds them. This does:

![Real run output](docs/run-output.png)

Open `evidence/` for the screenshots and `results.json`. Then run the fixed page and watch everything pass:

```bash
python -m pytest --page fixed
```

Test your own page with `--url https://your-site.example/signup` (edit the selectors in `tests/test_signup_password.py` first).

## Add a free local model (optional)

No API key, no bill. Install [Ollama](https://ollama.com), then:

```bash
ollama pull llama3.2
export OLLAMA_MODEL=llama3.2      # Windows PowerShell: $env:OLLAMA_MODEL="llama3.2"
python -m pytest --page buggy
```

The model's ideas are merged with the fixed edge values. If the model is off, slow or returns nonsense, the run still works. The prompt is in `prompts/edge-values.prompt.md`. Note that it tells the model never to say what should pass.

## Use it inside your coding agent

`skills/edge-value-tests/SKILL.md` is a ready skill file. Drop it into your agent's skills folder (Claude Code and other agents that read SKILL.md files) and ask: *"write edge value tests for the age field"*. It follows the same rule: code judges, the model only suggests.

## What is inside

```
agent/
  rules.py         the judge: rules as plain Python
  edge_values.py   fixed edge values that always run
  suggest.py       optional local model, validated JSON, safe fallback
demo/
  signup.html      demo page with 2 hidden bugs
  signup-fixed.html
tests/
  test_rules.py              fast tests, no browser
  test_signup_password.py    the agent loop with Playwright
prompts/edge-values.prompt.md
skills/edge-value-tests/SKILL.md
CHECKLIST.md       10 checks before you trust an AI test agent
```

CI runs two checks on every push: the fixed page must pass, and the buggy page must be caught.

## Three lessons you can use today

- **Lesson:** keep business rules out of prompts. If a rule only lives in a prompt, nothing can test it.
- **Lesson:** count length the way the browser does. Python counts an emoji as 1, JavaScript as 2. That gap creates fake bugs.
- **Lesson:** every bug you find becomes a saved input. Rerun the whole list after each prompt or model change.

More in [CHECKLIST.md](CHECKLIST.md).

## Want to build the full agent?

This repo is one lesson. The course **Build AI Agents for Software Testing (Python & Playwright)** builds the whole thing step by step: test cases from user stories, structured model output, a Playwright agent with a short list of allowed actions, evidence reports and a regression set.

**[Start the course on Udemy](https://www.udemy.com/course/build-ai-agents-for-software-testing-python-playwright/?referralCode=66FCEF1E9251710210CC)**

*I made this course and earn from enrollments. The code here is free and MIT licensed either way.*

## Help other testers find this

If this caught a bug for you or saved you an afternoon, a star helps other testers find it. Ideas and pull requests are welcome, see [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT

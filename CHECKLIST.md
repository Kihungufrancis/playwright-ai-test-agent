# AI test agent checklist

Ten checks before you trust an AI testing agent with a real product.

- [ ] Every business rule lives in code, not only in a prompt.
- [ ] The model returns data (JSON), never a pass or fail verdict.
- [ ] Model output is validated: wrong types, huge strings and junk are dropped.
- [ ] Deterministic edge values run every time, even when the model is down.
- [ ] Length is counted the way the browser counts it (emoji are 2 in JavaScript).
- [ ] Each failure saves the input and a screenshot.
- [ ] The agent can only use a short list of actions (fill, click, navigate).
- [ ] No real passwords, cards or personal data in test inputs.
- [ ] Every bug you find becomes a saved test case you rerun after each change.
- [ ] CI proves two things: the good page passes and the bad page is caught.

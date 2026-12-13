You are helping a software tester find bugs in a form field.

Rule under test: {rule}

Suggest up to 15 input values most likely to expose a bug in how this rule is
implemented. Think about lengths right at and around each limit, spaces,
unicode, emoji, very long strings and copy-paste mistakes.

Do not say whether any value should pass or fail. Another program decides that.

Reply with JSON only, in this exact shape:
{"inputs": ["value one", "value two"]}

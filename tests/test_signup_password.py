"""The agent loop: suggested inputs in, Playwright evidence out.

The model (optional) only adds inputs. The verdict comes from PasswordRule.
"""
import hashlib

import pytest
from playwright.sync_api import Page

from agent.rules import PasswordRule
from agent.suggest import suggest_inputs

RULE = PasswordRule()
INPUTS = suggest_inputs(RULE)


def label(value: str) -> str:
    shown = value if len(value) <= 12 else value[:6] + "..." + value[-3:]
    return f"len{len(value)}:{shown!r}"


@pytest.mark.parametrize("value", INPUTS, ids=[label(v) for v in INPUTS])
def test_password_rule_in_the_browser(page: Page, target_url, evidence_log, value):
    page.goto(target_url)
    page.fill("#password", value)
    page.click("#submit")
    actual = page.inner_text("#result").strip() == "Account created"
    expected = RULE.is_valid(value)

    row = {"input_length": len(value), "input": value, "expected": expected, "actual": actual}
    if actual != expected:
        tag = hashlib.md5(value.encode("utf-8")).hexdigest()[:6]
        shot = f"evidence/fail-len{len(value)}-{tag}.png"
        page.screenshot(path=shot)
        row["screenshot"] = shot
    evidence_log.append(row)

    assert actual == expected, (
        f"Rule says {'accept' if expected else 'reject'}, "
        f"page did {'accept' if actual else 'reject'} for {label(value)}"
    )

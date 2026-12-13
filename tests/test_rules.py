"""Fast unit tests for the judge. No browser needed."""
from agent.rules import PasswordRule, browser_length
from agent.suggest import _clean, suggest_inputs

RULE = PasswordRule()


def test_limits():
    assert not RULE.is_valid("a" * 7)
    assert RULE.is_valid("a" * 8)
    assert RULE.is_valid("a" * 64)
    assert not RULE.is_valid("a" * 65)


def test_spaces_only_rejected():
    assert not RULE.is_valid(" " * 10)


def test_emoji_counts_like_the_browser():
    assert browser_length("\U0001F600") == 2


def test_model_output_is_cleaned():
    assert _clean(["ok", 5, None, {"x": 1}, "a" * 1000]) == ["ok"]
    assert _clean("not a list") == []


def test_edge_values_always_present_without_a_model(monkeypatch):
    monkeypatch.delenv("OLLAMA_MODEL", raising=False)
    values = suggest_inputs(RULE)
    for n in (7, 8, 64, 65):
        assert "a" * n in values

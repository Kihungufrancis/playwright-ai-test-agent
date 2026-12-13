"""Deterministic edge values. These run every time, with or without a model."""
from .rules import PasswordRule


def length_edges(rule: PasswordRule, fill: str = "a") -> list[str]:
    lo, hi = rule.min_len, rule.max_len
    lengths = [0, 1, lo - 1, lo, lo + 1, hi - 1, hi, hi + 1, hi * 2]
    values = [fill * n for n in sorted(set(n for n in lengths if n >= 0))]
    values += [
        " " * lo,              # only spaces, long enough
        " " + "a" * lo,        # leading space
        "a" * lo + " ",        # trailing space
        "ñ" * lo,              # accented letters
        "a" * (lo - 1) + "\U0001F600",  # emoji counts as 2 in the browser
    ]
    return values

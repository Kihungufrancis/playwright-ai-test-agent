"""Business rules written as code.

This file is the judge. The model never decides pass or fail.
If a rule lives only in a prompt, nobody can test it.
"""
from dataclasses import dataclass


def browser_length(value: str) -> int:
    """Count characters the way the browser does (UTF-16 code units).

    Python counts an emoji as 1, JavaScript counts most emoji as 2.
    If your rule and your page count differently, you get fake bugs.
    """
    return len(value.encode("utf-16-le")) // 2


@dataclass(frozen=True)
class PasswordRule:
    min_len: int = 8
    max_len: int = 64

    def is_valid(self, value: str) -> bool:
        length = browser_length(value)
        if value.strip() == "":
            return False
        return self.min_len <= length <= self.max_len

    def describe(self) -> str:
        return (
            f"Password must be {self.min_len} to {self.max_len} characters "
            "and must not be only spaces."
        )

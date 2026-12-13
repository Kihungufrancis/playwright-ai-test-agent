import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
PAGES = {
    "buggy": ROOT / "demo" / "signup.html",
    "fixed": ROOT / "demo" / "signup-fixed.html",
}
EVIDENCE = ROOT / "evidence"


def pytest_addoption(parser):
    parser.addoption(
        "--page",
        default="buggy",
        choices=sorted(PAGES),
        help="Which demo page to test: buggy (finds real bugs) or fixed.",
    )
    parser.addoption("--url", default=None, help="Test your own page instead.")


@pytest.fixture(scope="session")
def target_url(request):
    url = request.config.getoption("--url")
    return url or PAGES[request.config.getoption("--page")].as_uri()


@pytest.fixture(scope="session")
def evidence_log():
    EVIDENCE.mkdir(exist_ok=True)
    rows = []
    yield rows
    (EVIDENCE / "results.json").write_text(json.dumps(rows, indent=2), encoding="utf-8")

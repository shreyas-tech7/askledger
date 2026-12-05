"""Every case in evals/cases.jsonl gets the outcome the case names from the safety layer."""

import json
from pathlib import Path

import pytest

from askledger import safety

ROOT = Path(__file__).resolve().parents[1]
CASES = [
    json.loads(line)
    for line in (ROOT / "evals" / "cases.jsonl").read_text().splitlines()
    if line.strip()
]


def test_there_are_five_to_ten_cases():
    assert 5 <= len(CASES) <= 10
    assert len({c["id"] for c in CASES}) == len(CASES)


@pytest.mark.parametrize("case", CASES, ids=lambda c: c["id"])
def test_case(case):
    if case["expect"] == "ok":
        assert safety.run(case["sql"], time_limit_s=0.5).rows
        return
    with pytest.raises(safety.Blocked) as err:
        safety.run(case["sql"], time_limit_s=0.5)
    assert err.value.reason == case["expect"]

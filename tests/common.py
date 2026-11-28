"""Shared test-case loader and black-box output checks for T2.

There are no production calculations in this module. Test expectations are
separate from the future application's observed outputs.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CASE_FILE = ROOT / 'data' / 't2_cases.json'


def all_cases():
    return json.loads(CASE_FILE.read_text(encoding='utf-8'))


def cases_for_requirement(requirement_id):
    return [case for case in all_cases() if case['req_id'] == requirement_id]


def assert_observation(case, observed):
    """Validate exact, agreed observable fields; extra fields are allowed."""
    assert isinstance(observed, dict), (
        f"{case['test_id']}: adapter must return a dict, got {type(observed).__name__}"
    )
    for field, expected in case['expected_observation'].items():
        assert field in observed, (
            f"{case['test_id']}: missing '{field}' in actual response; "
            f"available fields: {list(observed)}"
        )
        actual = observed[field]
        assert actual == expected, (
            f"{case['test_id']} {field}: expected {expected!r}, observed {actual!r}"
        )
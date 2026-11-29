"""Shared black-box result assertions (no JSON dataset or business logic)."""


def assert_observation(case, observed):
    """Compare actual system observations against the case's expected values."""
    assert isinstance(observed, dict), (
        f"{case['test_id']}: expected a dict, got {type(observed).__name__}"
    )
    for field, expected in case["expected_observation"].items():
        assert field in observed, (
            f"{case['test_id']}: missing {field!r} in observed values {list(observed)}"
        )
        actual = observed[field]
        assert actual == expected, (
            f"{case['test_id']} {field}: expected {expected!r}, observed {actual!r}"
        )
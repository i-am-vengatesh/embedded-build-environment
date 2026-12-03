"""
Temporary test to demonstrate CI failure handling.
"""


def test_intentional_ci_failure():
    assert 1 == 0, "Intentional failure for Phase 5 CI validation"

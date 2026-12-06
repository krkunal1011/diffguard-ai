import pytest
from pydantic import ValidationError
from backend.agents.bug_hunter import BugFinding


def test_valid_bug_finding():
    finding = BugFinding(
        title="Incorrect calculation",
        description="The function adds instead of multiplying.",
        severity="high",
        file_path="calculator.py",
        line_number=2,
        reasoning="The changed operation produces an incorrect total."
    )

    assert finding.severity == "high"
    assert finding.line_number == 2


def test_invalid_severity():
    with pytest.raises(ValidationError):
        BugFinding(
            title="Incorrect calculation",
            description="Wrong operation",
            severity="extreme",
            file_path="calculator.py",
            line_number=2,
            reasoning="Invalid severity value"
        )
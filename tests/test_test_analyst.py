import pytest
import json
from unittest.mock import MagicMock
import backend.agents.test_analyst as test_analyst
from pydantic import ValidationError

from backend.agents.test_analyst import (
    TestGap,
    build_test_analyst_prompt
)


def test_valid_test_gap():
    finding = TestGap(
        title="Missing edge case",
        description="No test checks negative input.",
        severity="medium",
        file_path="calculator.py",
        line_number=5,
        recommendation="Add a test for negative values."
    )

    assert finding.severity == "medium"
    assert finding.line_number == 5


def test_invalid_severity():
    with pytest.raises(ValidationError):
        TestGap(
            title="Missing test",
            description="Test coverage is insufficient.",
            severity="critical",
            file_path="calculator.py",
            line_number=5,
            recommendation="Add more tests."
        )


def test_build_test_analyst_prompt():
    analysis_input = {
        "filename": "calculator.py",
        "added_lines": ["return price + quantity"],
        "deleted_lines": ["return price * quantity"],
        "relevant_context": [
            {"structure_name": "calculator_total"}
        ]
    }

    prompt = build_test_analyst_prompt(analysis_input)

    assert "calculator.py" in prompt
    assert "return price + quantity" in prompt
    assert "missing or insufficient tests" in prompt

def test_analyze_test_gaps(monkeypatch):
    analysis_input = {
        "filename": "calculator.py",
        "added_lines": ["return price + quantity"],
        "deleted_lines": ["return price * quantity"],
        "relevant_context": []
    }

    mock_client = MagicMock()
    mock_response = MagicMock()

    mock_response.choices[0].message.content = json.dumps({
        "findings": [
            {
                "title": "Missing edge case",
                "description": "Negative input is not covered.",
                "severity": "medium",
                "file_path": "calculator.py",
                "line_number": 5,
                "recommendation": "Add a test for negative values."
            }
        ]
    })

    mock_client.chat.completions.create.return_value = mock_response

    monkeypatch.setattr(
        test_analyst,
        "get_groq_client",
        lambda: mock_client
    )

    result = test_analyst.analyze_test_gaps(analysis_input)

    assert len(result) == 1
    assert result[0].title == "Missing edge case"
    assert result[0].severity == "medium"

    mock_client.chat.completions.create.assert_called_once()
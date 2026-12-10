from backend.orchestration import orchestrator
def test_run_analysis(monkeypatch):
    analysis_input = {
        "filename": "calculator.py",
        "added_lines": ["return price + quantity"],
        "deleted_lines": ["return price * quantity"],
        "relevant_context": []
    }

    source_code = "def calculator_total(price, quantity):\n    return price + quantity"

    # Fake agent responses
    bug_result = [{"title": "Incorrect calculation"}]
    security_result = [{"title": "Hardcoded password"}]
    test_result = [{"title": "Missing edge case"}]

    # Replace real agents with mock responses
    monkeypatch.setattr(
        orchestrator,
        "analyze_code",
        lambda data: bug_result
    )

    monkeypatch.setattr(
        orchestrator,
        "scan_with_bandit",
        lambda code, filename: security_result
    )

    monkeypatch.setattr(
        orchestrator,
        "analyze_test_gaps",
        lambda data: test_result
    )

    result = orchestrator.run_analysis(
        analysis_input,
        source_code
    )

    assert result["filename"] == "calculator.py"
    assert result["bug_findings"] == bug_result
    assert result["security_findings"] == security_result
    assert result["test_findings"] == test_result
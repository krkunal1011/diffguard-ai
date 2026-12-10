from backend.agents.bug_hunter import analyze_code
from backend.agents.security_agent import scan_with_bandit
from backend.agents.test_analyst import analyze_test_gaps

def run_analysis(analysis_input: dict, source_code: str) -> dict:
    filename = analysis_input["filename"]

    bug_findings = analyze_code(analysis_input)

    security_findings = scan_with_bandit(
        source_code,
        filename
    )
    test_findings = analyze_test_gaps(analysis_input)
    return{
        "filename": filename,
        "bug_findings": bug_findings,
        "security_findings": security_findings,
        "test_findings": test_findings
    }
SEVERITY_WEIGHTS = {
    "critical": 10,
    "high": 7,
    "medium": 4,
    "low": 1
}

def get_risk_level(score: int) -> str:
    if score == 0:
        return "No Risk"
    if score <= 20:
        return "Low"
    if score <= 50:
        return "Medium"
    return "High"

def calculate_risk_score(analysis_result: dict) -> dict:
    agents = [
        "bug_findings",
        "security_findings",
        "test_findings",
    ]

    severity_breakdown = {
        severity: 0 for severity in SEVERITY_WEIGHTS
    }
    total_findings = 0
    raw_score = 0

    for agent in agents:
        for finding in analysis_result.get(agent, []):
            severity =(
                finding.get("severity")
                if isinstance(finding, dict)
                else finding.severity 
            )  

            severity = severity.lower()
        
            if severity not in SEVERITY_WEIGHTS:
                raise ValueError(f"Unknown severity: {severity}")
            severity_breakdown[severity] += 1
            total_findings += 1
            raw_score += SEVERITY_WEIGHTS[severity]
        
    risk_score = min(raw_score, 100)
        
    return {
        "filename": analysis_result["filename"],
        "risk_score": risk_score,
        "risk_level": get_risk_level(risk_score),
        "total_findings": total_findings,
        "severity_breakdown": severity_breakdown,
    }
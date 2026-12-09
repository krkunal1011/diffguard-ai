from backend.agents.security_agent import scan_with_bandit

def test_detect_hardcoded_password():
    source = 'password = "admin"'
    findings = scan_with_bandit(source, "auth.py")
    assert len(findings) > 0

def test_detect_eval_usage():
    source = """
user_input = "2 + 2"
result = eval(user_input)
"""
    findings = scan_with_bandit(source, "calculator.py")
    assert any(finding.test_id == "B307" for finding in findings)
def test_safe_code():
    source ="""
def add(a, b):
    return a + b

"""
    findings = scan_with_bandit(source, "calculator.py")
    assert findings == []

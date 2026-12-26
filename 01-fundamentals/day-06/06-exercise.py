vulnerabilities = [
    {"id": "CVE-001", "package": "zip", "score": 9.8},
    {"id": "CVE-002", "package": "undici", "score": 7.5},
    {"id": "CVE-003", "package": "react-router", "score": 9.1},
    {"id": "CVE-004", "package": "openssl", "score": "invalid"},
    {"id": "CVE-005", "package": "curl", "score": -1},
    {"id": "CVE-006", "package": "openssl", "score": 8.1},
    {"id": "CVE-007", "package": "zlib"},
    {"id": "CVE-008", "package": "nginx", "score": 12},
    {"id": "CVE-009", "package": "python", "score": None},
    {"id": "CVE-010", "package": "git", "score": 5.3},
    {"id": "CVE-011", "package": "curl", "score": True},
    {"id": "CVE-012", "package": "bash", "score": 3.2}
]

#1 Validate type and range -> Float
def validate_score(score):
    pass

#2 Validate required fields and score -> dict
def validate_record(vulnerabilities):
    pass

#3 Classify valid CVSS score -> str
def classify_severity(score: float) -> str:
    if score >= 9:
        return "Critical"
    elif score >= 7:
        return "High"
    elif score >= 4:
        return "Medium"
    elif score > 0: 
        return "Low"
    else:
        return "None"
#4 Seperate valid and invalid record -> tuple
def process_vulnerabilities(vulnerabilities):
    pass

#5 Count severity categories -> dict
def count_severities(vulnerabilities: dict) -> dict:
    number_severities = {}
    for vul in vulnerabilities:
        severity = classify_severity(vul["score"])
        number_severities[severity] = number_severities.get(severity, 0) + 1
    return number_severities

#6 Calculate average valid score -> float or None
def calculate_average_score(vulnerabilities) -> float:
    # Handle: dividion by zero
    if  len(vulnerabilities) == 0:
        return 0.0 
    
    total_score = 0   
    for vul in vulnerabilities:
        total_score += vul['score']    
    return total_score/len(vulnerabilities)

#7 Display results and errors -> None
def display_report(valid, errors):
    pass

#8 Coordinate execution 
def main():
    pass


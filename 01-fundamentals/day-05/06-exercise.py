# list[dic]
vulnerabilities = [
    {"id": "CVE-001", "package": "zip", "score": 9.8},
    {"id": "CVE-002", "package": "undici", "score": 7.5},
    {"id": "CVE-003", "package": "react-router", "score": 9.1},
    {"id": "CVE-004", "package": "openssl", "score": 5.3},
    {"id": "CVE-005", "package": "curl", "score": 3.2},
    {"id": "CVE-006", "package": "openssl", "score": 8.1},
    {"id": "CVE-007", "package": "zlib", "score": 0.0}
] 

#1. Validate CVSS score: boolean
def is_valid_score(score: float) -> bool:
    return 0 <= score <= 10
 
#2. Determine severity : String
def classify_severity(score: float) -> str:
    if not is_valid_score(score):
        return "Invalid Score"
    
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
 
#3. Count each severity category: Dictionary
def count_severities(vulnerabilities: dict) -> dict:
    number_severities = {}
    for vul in vulnerabilities:
        severity = classify_severity(vul["score"])
        number_severities[severity] = number_severities.get(severity, 0) + 1
    return number_severities


#4.Filter High and Critical vulnerabilities: List
def get_priority_vulnerabilities(vulnerabilities):
    priority_vulnerabilities = []
    for vul in vulnerabilities:
        severity = classify_severity(vul["score"])
        # if severity in ('Critical', 'High'):
        if severity == 'Critical' or severity == 'High': 
            #vul['severity'] = severity ===> modifying the original dictionary
            item = vul.copy()
            item['severity'] = severity
            priority_vulnerabilities.append(item)   
    return priority_vulnerabilities
       
 #5. Identify unique packages: Set
def get_affected_packages(vulnerabilities) -> set:
    affected_packages = set()
    for vul in vulnerabilities:
        affected_packages.add(vul['package'])
    return affected_packages
 
#6. Calculate average CVSS score: Float
def calculate_average_score(vulnerabilities) -> float:
    # Handle: dividion by zero
    if  len(vulnerabilities) == 0:
        return 0.0 
    
    total_score = 0   
    for vul in vulnerabilities:
        total_score += vul['score']    
    return total_score/len(vulnerabilities)
 
#7. Display the final report: None
def display_report(vulnerabilities):
    total_vulnerabilities = len(vulnerabilities)
    number_severities = count_severities(vulnerabilities)
    priority_severities = get_priority_vulnerabilities(vulnerabilities)
    affected_packages = get_affected_packages(vulnerabilities)
    average_cvss_score = calculate_average_score(vulnerabilities)
    
    print("=== VULNERABILITY REPORT ===")
    print(f"Total vulnerabilities: {total_vulnerabilities}")
    print(f"Affected packages: {len(affected_packages)}")
    print(f"Average CVSS score: {average_cvss_score:.2f}")
    
    print()
    print("=== SEVERITY SUMMARY ===")
    for severity, count in number_severities.items():
        print(f"{severity}: {count}")  
    
    print()
    print("=== PRIORITY VULNERABILITIES ===")   
    for vul in  priority_severities:
        print(
            f"{vul['id']} | " f"{vul['package']} | " f"{vul['score']} | " f"{vul['severity']}"
        )
    
    print(f"Total priority vulnerabilities: {len(priority_severities)}")
    
    print()
    print("=== AFFECTED PACKAGES ===")
    #print(affected_packages)
    for package in sorted(affected_packages):
        print(f"- {package}")
       
#8. Coordinate program execution: None
def main():    
    display_report(vulnerabilities)
    
if __name__ == "__main__":
    main()
    

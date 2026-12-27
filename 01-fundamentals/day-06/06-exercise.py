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
    if isinstance(score, bool):
        raise TypeError("Boolean values are not valid score")
    if not isinstance(score, (int, float)):
        raise TypeError("CVSS score must be numberic")
    if not 0 <= score <= 10:
        raise ValueError("CVSS score must be between 0 and 10")
    return float(score)

 #2 Classify valid CVSS score -> str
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
    

#3 Validate required fields and score -> dict
def validate_record(record):
    if not isinstance(record, dict):
        raise TypeError("Record must be a dictionaty")
    
    required_field = ["id", "package", "score"]
    for field in required_field:
        if field not in record:
            raise ValueError(f"Missing required field: {field}")
    
    score = validate_score(record["score"])
    
    return {
        "id": record["id"], 
        "package": record["package"],
        "score": score,
        "severity": classify_severity(score)
            }   

    
#4 Seperate valid and invalid record -> tuple
def process_vulnerabilities(records):
    valid_records = []
    invalid_records = []
    
    for record in records:        
        try: 
            check_record = validate_record(record)
            valid_records.append(check_record)
        except (ValueError, TypeError) as e:
            record["error"] = e
            invalid_records.append(record)
    return (valid_records, invalid_records)
    

#5 Count severity categories -> dict
def count_severities(records: dict) -> dict:
    number_severities = {}
    for vul in records:
        severity = classify_severity(vul["score"])
        number_severities[severity] = number_severities.get(severity, 0) + 1
    return number_severities

#6 Calculate average valid score -> float or None
def calculate_average_score(records) -> float:
    # Handle: dividion by zero
    if  len(records) == 0:
        return 0.0 
    
    total_score = 0   
    for vul in records:
        total_score += vul['score']    
    return total_score/len(records)

#7 Display results and errors -> None
def display_report(valid, errors):
    total = len(valid) + len(errors)

    if total > 0:
        success_rate = len(valid) / total * 100
    else:
        success_rate = 0.0

    counts = count_severities(valid)
    average = calculate_average_score(valid)

    print("===== VULNERABILITY ANALYSIS =====")
    print(f"Total records: {total}")
    print(f"Valid records: {len(valid)}")
    print(f"Invalid records: {len(errors)}")
    print(f"Processing success rate: {success_rate:.2f}%")

    print("\n===== SEVERITY SUMMARY =====")

    for severity, count in counts.items():
        print(f"{severity}: {count}")

    if average is None:
        print("Average CVSS score: N/A")
    else:
        print(f"Average CVSS score: {average:.2f}")

    # Display High and Critical vulnerabilities
    print("\n==== PRIORITY VULNERABILITIES ====")
    for record in valid:
        if record["severity"] in ("High", "Critical"):
            print(f"{record["id"]} | {record["package"]} | {record["score"]} | {record["severity"]}")
    
    # Display processing errors
    print("\n==== PROCESSING ERRORS ====")
    for error in errors:
        print(f"{error["id"]}: | {error["error"]}")   
        
    print("\n===== PROCESSING COMPLETED =====")

#8 Coordinate execution 
def main():    
    valid, invalid = process_vulnerabilities(vulnerabilities)
    display_report(valid, invalid)

if __name__ == "__main__":
    main()


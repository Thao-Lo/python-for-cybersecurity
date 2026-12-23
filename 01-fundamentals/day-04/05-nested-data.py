# Combine different data strutures

# 5.1 List of Dictionary: list = [{}, {}, {}]
vulnerabilities = [
    {
        "id": "CVE-A",
        "score": 9.8,
        "severity": "Critical"
    },
    {
        "id": "CVE-B",
        "score": 7.5,
        "severity": "High"
    },
    {
        "id": "CVE-C",
        "score": 4.3,
        "severity": "Medium"
    }
]

print(vulnerabilities[0]) # access each dictionary
print(vulnerabilities[0]["id"]) # access a specific ditionary value

# 5.2 Processing nested data with loops 
for vul in vulnerabilities:
    print(f"ID: {vul['id']}")
    print(f"Scores: {vul['score']}")
    print("-------")
    
for vul in vulnerabilities:
    if vul['score'] >= 7.0:
        print(f"{vul['id']}: {vul['severity']}")
        
# 5.3 Dictionary containing Lists: dic = {key:value. key:[], key:[]}
print("*** Dictionary containing Lists ***")
scan_result = {
    "target": "192.168.1.10",
    "open_ports": [22, 80, 443],
    "closed_ports": [21, 23, 25]
}
print(scan_result)
print(scan_result["open_ports"])

for port in scan_result["open_ports"]:
    print(f"Open port: {port}")
    
# 5.4 List comprehension (bonus) - provide a shorter way to create a new list 
scores = [9.8, 7.5, 4.3, 2.1]
high_scores = []

for score in scores:
    if score >= 7:
        high_scores.append(score)

print(high_scores)

# Comprehension list 
high_scores_comp = [score for score in scores if score >= 7.0]
print(high_scores_comp)
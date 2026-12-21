
while True: 
    vuls = int(input("Enter number of vulnerabilities: "))    
    if vuls > 0:
        break       
    print("Number must be greater than 0. Try again")
    
critical = 0
high = 0
medium = 0
low = 0
none = 0
total = 0.0

for i in range(vuls):
    score = float(input(f"Enter CVSS score #{i+1}: "))
    
    while score < 0 or score > 10:        
        print("Invalid score must be between 0 and 10")        
        score = float(input(f"Enter CVSS score #{i+1}: "))              
        
    if 9.0 <= score <= 10.0:
        print("Severity: Critical")
        critical +=1
    elif 7.0 <= score <= 8.9:
        print("Severuty: High")
        high += 1
    elif 4.0 <= score <= 6.9:
        print("Severity: Medium")
        medium += 1
    elif 0.1 <= score <= 3.9:
        print("Severity: Low")
        low += 1
    else: 
        print("Severity: None")
        none += 1
    total += score


print("==== VULENERABILITY SUMMARY ====")
print(f"Total vulnerabilities: {vuls}")
print(f"Critical: {critical}")
print(f"High: {high}")
print(f"Medium: {medium}")
print(f"Low: {low}")
print(f"None: {none}")
print(f"Average CVSS score: {(total/vuls): .2f}")

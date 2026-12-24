# "return" keyword: allows a function to send a result back to the code that called it

# 3.1 Basic return statement: 
def calculate_pass_rate(passed, total):
    rate = passed / total * 100
    return rate

# the return number is assigned to "result"
result = calculate_pass_rate(10, 12)
print(f"Pass rate: {result:.2f}%")

# Print vs return
# Using print()
def add(a, b):
    print(a+b)

result = add(3,4) # display: 7
print(type(result)) # display: NoneType
print(result) # display: None => the function displays the result but does not return a value. A function without an explicit return value returns None.

# Using return()

def add_return(a, b):
    return a + b

sum = add_return(5, 20)
print(f"double: {sum * 2}") # can reuse the returned value

# 3.3 Return Boolean values:
# Shorter version: return 1<= port<= 65535
print("=== RETURN BOOLEAN ===")
def is_valid_port(port):
    if 1 <= port <= 65535:
        return True
    else:
        return False

print(is_valid_port(0))
print(is_valid_port(80))

# 3.4 Returning different values
def classify_severity(score):
    if not 0 <= score <= 10: 
        return "Invalid"
    elif score >= 9:
        return "Critical"
    elif score >= 7: 
        return "High"
    elif score >= 4: 
        return "Medium"
    elif score > 0:
        return "Low"
    else:
        return "None"
    
severity = classify_severity(9.8)
print(severity)

scores = [9.8, 7.5, 5.3, 3.2, 8.1]
for score in scores:
    severity = classify_severity(score)
    print(f"CVSS: {score} - {severity}")
    
# 3.5 Returning multiple values: packed into a tuple
print("=== TUPLE ===")
def calculate_results(total, passed):
    failed = total - passed
    pass_rate = passed / total * 100
    return failed, pass_rate # tuple (faield, pass_rate)

failed, rate = calculate_results(11, 10) #tuple unpacking

print(f"Failed: {failed}")
print(f"Pass rate: {rate:.2f}%")

# 3.6 Returning a dictionary: functions can return any Python data type, including dictionaries
print("===DICTIONARY ===")
def generate_test_summary(total, passed):
    return {
        "total": total,
        "passed": passed,
        "failed": total - passed,
        "pass_rate": passed/total * 100
    }

summary = generate_test_summary(12, 8) # sumary is now a dictionary sumary["key"]
print(f"Failed: {summary["failed"]}")
print(f"Pass rate: {summary["pass_rate"]:.2f}%")


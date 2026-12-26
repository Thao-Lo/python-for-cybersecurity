# 3 main categories: syntax error, runtime error, logical error

# 1.1 Syntax errors:
# Python cannot execute a script containing invalid syntax
""" if score >= 9 
        print("Critical") => missing :
"""

# 1.2 Runtime errors: syntax is correct, but an error occurs during execution
total = float("invalid") # invalid data type
print(total)

# 1.3 Logical errors:

def classify_severity(score):
    if score >= 7:
        return "High"
    elif score >= 9:
        return "Critical"
    
print(classify_severity(9.8)) # print: High 

# 1.4 Common python exceptions

# 1.5 Understand a traceback
def convert_score(value):
    return float(value)

convert_score("invalid") # when reading a traceback, start from the bottom 


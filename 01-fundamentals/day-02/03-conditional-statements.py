# if: checks the 1st condition
# elif: checks another condition if previous conditions are False
# else: executes when all previous conditions are False

# Example 1: if
failed_attempts = 5

if failed_attempts >= 5: 
    print("Security alert triggered") #only execute if the condition is True
    

# Example 2: if and else
port = int(input("Enter port number: "))

if port >= 1 and port <= 65535: 
    print("Valid port number")
else:
    print("Invalid port number") 

# Example 3: if, elif, and else
score = float(input("Enter CVWW score: "))

if score < 0 or score > 10:
    print("Invalid CVSS score")
elif score >= 9.0: 
    print("Critical")
elif score >= 7.0:
    print("High")
elif score >= 4.0:
    print("Medium")
elif score >= 0:
    print("Low")
else:
    print("None")
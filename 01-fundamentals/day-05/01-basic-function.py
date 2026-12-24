# Funtion: is a reusable block of code designed to perform a specific task

# 1.1 why do we need functions: 
def check_vulnerability(score):
    if score >= 7:
        print("Priority vulnerability")
        
check_vulnerability(9.1)

# 1.2 Creating a function: def - define a function
def greet():
    print("Welcome to Python for CyberSecurity")
    
# 1.3 Function definition vs function call
def security_alert():
    print("Suspicious activity detected!")

print("Starting security monitoring")
security_alert()
print("Monitor completed")

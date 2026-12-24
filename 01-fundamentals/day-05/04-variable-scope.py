# 4.1 Local variables: created inside a function and is normally accessible only within that function
print("=== LOCAL VARIABLE ===")
def calculate():
    score = 9.8
    print(score)

calculate()

# 4.2 Globale variables: defined at the MODULE level, outside functions
print("=== GLOBAL VARIABLES ===")
alert_threshold = 3 # global variable

def check_attempts(attempts):
    if attempts >= alert_threshold:
        print("Security alert")

check_attempts(4)

# 4.3 The global keyword: modify a global variable from inside a function using "global"
print("=== 'GLOBAL' KEYWORD ===")
alert_count = 0

def generate_alert():
    global alert_count
    alert_count += 1
    
generate_alert()
generate_alert()
print(alert_count)

# Best practice: Prefer passing values into functions through parameters and returning results rather than modifying global variables.
print("=== BETTER APPROACH === ")
def generate_alert(count):
    return count + 1
alert_count = 0

alert_count = generate_alert(alert_count)
alert_count = generate_alert(alert_count)

print(alert_count)


# Debugging is the process of identifying, investigating and correcting problems in a program

# 5.1: Prepare a program with a logical error
def classify_severity(score):
    if score >= 7:
        return "High"

    elif score >= 9:
        return "Critical"

    elif score >= 4:
        return "Medium"

    elif score > 0:
        return "Low"

    else:
        return "None"
    
def main():
    scores = [9.8, 7.5, 5.3]
    
    for score in scores:
        severity = classify_severity(score)
        print(f"{score}: {severity}")
        
if __name__ == "__main__":
    main()
    
# 5.2 Start the VSCode debugger: Run -> Start Debugging -> Python Debugger -> Python File 

# 5.3 Syntax validation
# python3 -m py_compile 05-debugging.py => no terminal output is expected
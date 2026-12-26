# 3.1 Seperate exception handlers:
# Different exceptions may require different responses

def calculate_average(total, count):
    try:
        return float(total) / int(count)
    except ValueError:
        print("Invalid numeric value")
    except ZeroDivisionError:
        print("Cannot divide by zero")
    except TypeError:
        print("Invalid data type")
        
calculate_average("abc", 1)
calculate_average(20, 0)
calculate_average(None, 5)

# 3.2 Handling multiple exceptions together: same response, group into a tuple
# => avoid duplicating exception handling code
try:
    score = float(None)
except (ValueError, TypeError) as e:
    print(f"Invalid score: {e}")
    
# 3.3 Handling missing dictionary keys:
vulnerability = {
    "id":"CVE-001",
    "package":"openssl"    
}

try: 
    score = vulnerability["score"] # better option: vulnerability.get("score")
    print(score)
except KeyError as e:
    print(f"Missing required field: {e}")
    

# 3.4 Avoid catching every exception unnecessarily 
# Best practice: Catch specific exceptions whenever possible
# poor approach 
try:
    score = float("Invalid")
except: # or except Exception as e:
    print("Something went wrong")
    
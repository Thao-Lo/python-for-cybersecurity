# 4.1: need both input validation and exception handling

# 4.2: Raising an exception
# raise keyword: allows to deliberately raise an exception when a requirement is violated

def validate_score_test(score):
    if not 0 <= score <= 10:
        raise ValueError("CVSS score must be between 0 and 10")
    
    return score

try: 
    score = validate_score_test(12)
    print(score)
except ValueError as e:
    print(f"Validation failed {e}")

# 4.4 Checking data types using isinstance()
# isinstance(): checks whether an object belongs to a specified type

print(isinstance(9.8, float))
print(isinstance(9, int))
print(isinstance("9.8", float))
print(isinstance(9.8, (int, float))) # check multiple acceptabletupes using tuple
print(isinstance(True, int)) # True/False is a subclass of Int 

# 4.5 Building a robust CVSS validation function
print()
print("=== A ROBUST VALICATION FUNCTION ===")
def validate_score(score):
    if isinstance(score, bool):
        raise TypeError("Boolean values are not valid score.")
    
    if not isinstance(score, (int, float)):
        raise TypeError("CVSS score must be numberic")
    
    if not 0 <= score <= 10:
        raise ValueError("CVSS score must be between 0 and 10")
    
    return float(score)

test_scores = [9.8, 7, -1, 12, "abc", None, True]

# without try exception, "raise" alone will crash the app
# except catch the error raised in "raise"
for score in test_scores:
    try:
        result = validate_score(score)
        print(f"{score}: Valid")
    except (ValueError, TypeError) as e:
        print(f"{score}: {e}")

    
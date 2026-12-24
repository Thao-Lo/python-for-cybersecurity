# 5.1 Function naming convension 
# snake_case: check_ip_address(), is_valid_port() 

# 5.2 Single responsible principle: one clear responsibility
# easy to debug, code reuse, maintenance, and independent testing 

# 5.3 Docstring: when multiple developers work on the same project
# help(call function)
def culculate_pass_rate(passed, total):
    """ Calculate the percentage of passed test cases. """
    return passed/total * 100

help(culculate_pass_rate)

def is_valid_port(port):
    """
    Check whether a port is between 1 and 65535.

    Args:
        port: Integer port number.

    Returns:
        True if valid, otherwise False.
    """

    return 1 <= port <= 65535

# 5.4 Type hints: specify the expected data types of parameters and return values
def calculate_pass_rate_type_hint(total: int, passed: int) -> float:
    return passed / total * 100

# 5.5 Functions calling other functions: 
def is_valid_score(score):
    return 0 <= score <= 10

def classify_severity(score):
    if not is_valid_score:
        return "Invalid"
    
    if score >= 9:
        return "Critical"
    elif score >= 7:
        return "High"
    elif score >= 4:
        return "Medium"
    elif score > 0:
        return "Low"
    else:
        return "None"

print(classify_severity(-1))
print(classify_severity(7))

# 5.6 The main() function: organise the main program inside a function called main()
def main():
    port = int(input("Enter port: "))
    
    if is_valid_port(port):
        print("Valid port")
    else:
        print("Invalid port")

if __name__ == "__main__":
    main()
# 2.1 try and except
# The try clock contains code that may raise an exception.
# The except block handles a matching exception

try: 
    score = float(input("Enter CVSS score: "))
    print(f"Score: {score}")
    
except ValueError:
    print("Invalid input. Enter a number")
    
print("Program completed")

# 2.3 Capturing the original error message
# use: "as e" to access the exception object
print()
print("as e")
try: 
    score = float("Invalid")
except ValueError as e: 
    print(f"Conversion failed: {e}")

# 2.4 try, except and else
# The "else" block executes only when the "try" block complete WITHOUT raising an exception
print()
print("ELSE")
try:
    number = float(input("Enter CVSS score: "))
except ValueError:
    print("Invalid number input")
else:
    print(f"Successfull converted: {number}")
    
# 2.5 finally
# the "finally" block normally executes REGARLESS OF whether an exception occurs 
print()
print("FINALLY")
try:
    total = float(input("Enter CVSS score: "))
except ValueError:
    print("Invalid number input") # execute only HAS exception
else:
    print(f"Successfull converted: {total}") # execute ONLY no exception
finally: 
    print("Input process completed") # execute anyway
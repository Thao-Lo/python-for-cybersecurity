# break: terminates the current loop immediately 
# continue: skips the remaining code in the current iteration
# pass: does nothing, acts as a placeholder 

# Example 1: break
scores = [3.5, 5.2, 7.8, 9.5, 4.2]

for score in scores:
    print(f"Cheking score: {score}")
    
    if score >= 9.0:
        print("Critical vulnerability detected")
        break #stop at 9.5 and not execute 4.2
    
print("Review completed")

# Example 2: Unlike break, continue does not terminate the entire loop.
scores = [3.5, 5.2, 7.8, 9.5, 4.2]

for score in scores:
    if score < 7.0:
        continue  # skip the remaining code
    
    print(f"Priority vulnerability: {score}")
    

# Example 3: pass
for i in range(5):
    pass

# Example 4: While True with break
# while True creates a loop that continues indefinitely until break is executed or the program is otherwise interrupted.
while True:
    port = int(input("Enter port number: "))
    
    if 1 <= port <= 65535:
        print(f"Valid port {port}")
        break # stop the loop
    
    print("Invalid port. Try again") # failed if clause

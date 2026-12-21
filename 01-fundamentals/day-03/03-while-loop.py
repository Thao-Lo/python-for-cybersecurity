# A while loop repeatedly executes a block of code as long as a condition remains True.
# Press Ctrl + C to interrup infinite loop

count = 1

while count <= 5:
    print(count)
    count += 1
    
print("Loop completed")

# Practical example: Input validation
port = int(input("Enter port number: "))

while port < 1 or port > 65535: 
    print("Invalid port number, try again")
    port = int(input("Enter port number: "))

print(f"Valid port: {port}")
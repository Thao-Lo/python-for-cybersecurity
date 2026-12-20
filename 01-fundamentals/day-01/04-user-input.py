target_ip = input("Enter target IP: ")
port = input ("Enter port number: ")

print(f"Target IP {target_ip}")
print(f"Port {port}")

print(type(port)) # the input() function always returns a string

total_test = int(input("Enter total test cases: "))
print(f"Total test cases: {total_test}")
print(type(total_test))

# int() float() str() bool(): type conversion 
# try entering letters instead a number, you will receive a ValueError 
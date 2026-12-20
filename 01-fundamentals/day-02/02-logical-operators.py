port = 443

# and: both condition must be true
is_valid = port >= 1 and port <= 65535

print(f"and: {is_valid}")

# or: at least one condition must be True
port_ssh = 22

is_ssh_valid = port_ssh == 22 or port_ssh == 23

print(f"port ssh: {port_ssh}")
print(f"or: {is_ssh_valid}")

# not: reverses the boolean result 
is_authenticated = False
print(f"not: {not is_authenticated}")

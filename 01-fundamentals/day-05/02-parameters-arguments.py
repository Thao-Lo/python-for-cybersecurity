# parameter: allow functions to retrieve information from other parts of your program 
# parameter: receives a value
# arguments: actual value provided

# 2.1: Single parameter
def check_ip(ip_address):
    print(f"Checking IP address: {ip_address}")
    
check_ip("192.168.1.10")

# 2.2 Multiple parameters:
# 2.3 Positional arguments: assigns arguments to parameters based on their positions 
def check_conection(ip, port):
    print(f"Target IP: {ip}")
    print(f"Target port: {port}")
    
check_conection("192.168.1.10", 443)

# 2.4 Keyword arguments: allows to explicitly specify which parameter receives each value
check_conection(port=443, ip="192.1698.1.1")

# 2.5 Default parameters: can assign default value to parameter
# parameter without a default follows parameter with a default
def check_security(score, ip="192.168.1.10", ):
    print(f"Checking security: {ip} - Score: {score}")
    
check_security(7.8) # not provide IP, use default
check_security(8.9, "192.168.1.50") # overwrite default 

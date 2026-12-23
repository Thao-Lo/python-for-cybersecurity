# Tuples is similar to List, but it is IMMUTABLE: cannot ADD, REMOVE, or REPLACE
# When should you use tuples? When you have FIXED RECORD or VALUES that should not be modified accidentally.
# use () parenthesis 

# 2.1 Creating a tuple
common_ports = (22, 80, 443)

print(common_ports)
print(type(common_ports))
print(common_ports[0])

# 2.2 Immutable
# common_ports[0] = 21  cannot change index 0 to 21 in tuple

# 2.3 Tuple unpacking
connection = ("192.168.1.10", "192.168.1.20", 443)

source_ip, destination_ip, port = connection  #mapping

print(f"Source IP: {source_ip} - Destination IP: {destination_ip} - Destination port: {port}")

# 2.4 Single-element tuples:
port = (443)
print(f"Without Comma type: {type(port)}") #int  

port_tuple = (443, ) #with a trailing commna
print(f"With Comma type: {type(port_tuple)}")


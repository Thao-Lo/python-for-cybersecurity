# A list is an ordered collection of values that can be modified after creation.
# slicing: tools[start:stop:step]

# 1.1 Creating a list
tools = ["Nmap", "Nikto", "Masscan", "Dmitry"]

print(tools)
print(type(tools)) # list

# a list can contain different data types:
target = ["192.168.1.10", 443, True]

# Accessing list elements - Indexing
print(tools[0])
print(tools[3])
print(tools[-1])
print(tools[-4]) 

# 1.2 List slicing
print(tools[0:3:2])
print(tools[0:2])
print(tools[:1])
print(tools[1:])
print(tools[::-1]) #reverse list

# 1.3 Modifying lists
tools[1] = "SQLmap" #originally: Nikto
print(tools)

# 1.4 Other functions
ports = [22, 80, 443]

ports.append(8080)
print(f"Append: {ports}")

ports.insert(2, 21) # add 21 at index 2, not replace
ports.insert(4, 22)
print(f"Insert: {ports}")

ports.remove(22) # remove the first matched value
print(f"Remove: {ports}")

ports.pop() #remove the last index
ports.pop()
print(f"Pop: {ports}")

# 1.5 Userful built-in functions
scores = [9.8, 7.5, 5.3, 3.2, 8.1]
print(len(scores))
print(min(scores)) # Lowest value
print(max(scores)) # Highest value
print(sum(scores))
print(sum(scores) / len(scores)) # average

# 1.6 Membership operators 
# The in and not in operators check whether a value exists in a collection.
blocked_ips = ["192.168.1.10", "192.168.1.20"]

target_ip = input("Enter IP address: ")

if target_ip in blocked_ips:
    print("Access denied")
else:
    print("Access permitted")
    
# 1.7 Enumerate, enumerate() function allows you to access both the index and value when looping through a collection.
for index, tool in enumerate(tools, start = 1): # start: index starts number 
    print(f"{index}. {tool}")
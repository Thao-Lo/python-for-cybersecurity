# key-value pairs 
# mutable: can add, update, remove

# 4.1: Creating a dictionary 
# Using keys to access values, not index
vulnerability = {
    "id": "CVE-EXAMPLE",
    "score": 9.8,
    "resolved": False
}

# 4.2 Accessing dictionary values  dic[key]
print(vulnerability["id"])
print(vulnerability["resolved"])

# using get(): provide a safer way to access optional keys
print(vulnerability.get("description")) # display: None for none existing key, rather than KeyError 
print(vulnerability.get("priotity", "Not Available"))  # customise a default value, for missing field 

# 4.3 Adding and updating values 
vulnerability["severity"] = "Critical"
vulnerability["resolved"] = True 

print(vulnerability)

# Common methods: get(key), keys(), values(), items() retrieve key-value pairs, update(), pop(key) remove key and return value, clear()

# 4.4 Looping through dictionaries
# Looping through keys:
print("** Looping through Keys **") 
for key in vulnerability.keys():
    print(key)

# Looping through values 
print("** Looping through Values ** ")
for value in vulnerability.values():
    print(value)

# Looping through both keys and values
print("** Looping through both keys and values **")
for key, value in vulnerability.items():
    print(f" Pair: {key}: {value}")
    
# 4.5 Practical Example: Counting failed login attempts
failed_logins = [
    "192.168.1.10",
    "192.168.1.20",
    "192.168.1.10",
    "192.168.1.30",
    "192.168.1.10",
    "192.168.1.20"
]
attempts = {}

for ip in failed_logins:
    if ip not in attempts:        
        attempts[ip] = 1
    else:
        attempts[ip] += 1

print(attempts)

attempts_get = {}
for ip in failed_logins:
    attempts_get[ip] = attempts_get.get(ip, 0) + 1 # Add the IP = if the IP exist, get() return the current count + 1, not exist add IP and count = 1
    
print(f"Attempts using get: {attempts_get}")

# Basic security alert: 
for ip, count in attempts.items():
    if count >= 3: 
        print(f"ALERT: {ip} - {count} failed login")
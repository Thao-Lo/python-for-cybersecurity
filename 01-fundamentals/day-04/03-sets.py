# A set is a collection of UNIQUE ELEMENTS, useful for removing DUPPLICATES and COMPARING collection of data
# use {} BUT empty_set = set()
# no index, no order

# 3.1 Creating a set
ip_addresses = {"192.168.1.10", "192.168.1.20", "192.168.1.10"}

print(ip_addresses) # display only 2 IP addresses

# 3.2 Removing duplicates from a list 
source_ips = ["192.168.1.10", "192.168.1.20", "192.168.1.10", "192.168.1.30", "192.168.1.20"]

unique_ips = set(source_ips) # call set function

print(f"Total source IPs: {len(source_ips)} - {source_ips}")
print(f"Unique IPs: {len(unique_ips)} - {unique_ips}")

# Set methods add(x), remove(x), discard(x), update(items) add multiple items, clear() remove all items 
blocked_ports = {22,23}
blocked_ports.add(3389)
# blocked_ports.remove(21) => will get warning
blocked_ports.discard(21) # still execute without warning
blocked_ports.discard(22)
print(f"Blocked port: {blocked_ports}") 

# Create an empty set set(), not using {}
empty_set = set()

# 3.4 Set operations
previous_scan = {"CVE-A", "CVE-B", "CVE-C"}
current_scan = {"CVE-B", "CVE-C", "CVE-D"}

all_vul = previous_scan | current_scan # A | B: all unique elements in both
new_vuls = current_scan - previous_scan # B - A: Elements only in B 
no_longer_detected = previous_scan - current_scan # A - B: Elements only in A
remaining_vuls = previous_scan & current_scan # A & B: common elements in both sets 
dif_vuls = previous_scan ^ current_scan # A ^ B: elements in either set, not include the common ones

print(f"All: {all_vul}")
print(f"New: {new_vuls}")
print(f"No longer detected: {no_longer_detected}")
print(f"Remaining: {remaining_vuls}")
print(f"Diff vuls: {dif_vuls}")
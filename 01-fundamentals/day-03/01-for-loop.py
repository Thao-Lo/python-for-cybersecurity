tools = ["Nmap", "Nikto", "Masscan", "Dmitry", "Fping"]

for tool in tools: 
    print(tool)
    
ip_address = [ "192.168.1.10", "192.168.1.20", "192.168.1.30"]

for ip in ip_address:
    print(f"Checking IP address: {ip}")
ip_addresses = ["192.168.1.10", "192.168.1.20", "192.168.1.30"]

ports = [22, 80, 443]

for ip in ip_addresses:
    for port in ports:
        print(f"Checking {ip}: {port}")
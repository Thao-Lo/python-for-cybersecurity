# Sample dataset
logs = [
    {"ip": "192.168.1.10", "status": "FAILED"},
    {"ip": "192.168.1.20", "status": "SUCCESS"},
    {"ip": "192.168.1.10", "status": "FAILED"},
    {"ip": "192.168.1.30", "status": "FAILED"},
    {"ip": "192.168.1.10", "status": "FAILED"},
    {"ip": "192.168.1.20", "status": "FAILED"},
    {"ip": "192.168.1.40", "status": "SUCCESS"},
    {"ip": "192.168.1.30", "status": "FAILED"},
    {"ip": "192.168.1.10", "status": "FAILED"},
    {"ip": "192.168.1.30", "status": "FAILED"}
]
success_count = 0
failed_count = 0
unique_ip = set()

failed_login_attempts = {}
alert_threshold = 3
sus_ips = []

# 1. Calculate the total number of log entries.
print("=== SECURITY LOG ANALYSIS ===")

total_logs = len(logs)
print(f"Total log entries: {total_logs}")

# 2. Count successful and failed login events.
for log in logs:
    if log["status"] == "FAILED":
        failed_count += 1
    else:
        success_count += 1

print(f"Successful logins: {success_count}")
print(f"Failed login: {failed_count}")

failed_rate = (failed_count / total_logs) * 100
print(f"Failed login rate: {failed_rate: .2f}%")

# 3. Identify all unique source IP addresses using a set.
for log in logs:
    unique_ip.add(log["ip"])

print(f"Unique source IP: {len(unique_ip)}")

# 4. Count failed login attempts for each IP using a dictionary.
print("=== FAILED LOGIN ATTEMPTS ===")
for log in logs:
    if log["status"] == "FAILED":
        failed_login_attempts[log["ip"]] =  failed_login_attempts.get(log["ip"], 0) + 1

print(failed_login_attempts)

# 5. Calculate the failed login percentage.

# 6. Identify suspicious IP addresses with three or more failed login attempts.
print("=== SECURITY ALERT ===")
for ip, attempts in failed_login_attempts.items():
    if attempts >= alert_threshold:
        print(f"ALERT: {ip} - {attempts} failed attempts")
        sus_ips.append(ip)

# 7. Display a security analysis summary.
print(f"Total suspicious IPs: {len(sus_ips)}")

print("=======")
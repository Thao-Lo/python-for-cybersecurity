# Day 07 – Mini Cybersecurity Project

## 1. SOC Security Concepts

| Concept | Description | Example |
|---|---|---|
| Event | Recorded system activity | Successful SSH login |
| Alert | Activity matching a detection rule | Repeated failed logins |
| Incident | Security activity with determined adverse impact | Confirmed unauthorised access |
| Aggregation | Group individual events into summaries | Failed attempts per IP |
| Normalisation | Convert data into a consistent format | failed becomes FAILED |
| Detection threshold | Minimum condition required to generate an alert | 5 failed attempts |
| False positive | Benign activity incorrectly identified as suspicious | Legitimate user repeatedly entering an incorrect password |
| False negative | Malicious activity that is not detected | Suspicious activity below the detection threshold |

## 2. Python Modules

A module is a Python file containing reusable functions,
variables or other code.

| Syntax | Purpose |
|---|---|
| `import validators` | Import a module |
| `from validators import validate_ip` | Import a specific function |
| `import validators as val` | Import using an alias |
| `from validators import *` | Import public names; generally avoid |

Example:

```python
from math import sqrt

print(sqrt(16))
```

Output:

```text
4.0
```

Benefits:
- Code organisation.
- Reusable functions.
- Independent testing.
- Easier debugging and maintenance.
- Separation of responsibilities.

## 3. Project Architecture

| File | Responsibility |
|---|---|
| security_events.py | Store sample authentication events |
| validators.py | Validate and normalise incoming data |
| detectors.py | Aggregate activity and detect suspicious patterns |
| reporter.py | Generate security reports |
| main.py | Coordinate program execution |
| test_analyser.py | Verify program functionality |
| notes.md | Store learning notes |

## 4. String Methods

| Method | Purpose | Example | Result |
|---|---|---|---|
| strip() | Remove surrounding whitespace | `" admin ".strip()` | `"admin"` |
| upper() | Convert to uppercase | `"failed".upper()` | `"FAILED"` |
| lower() | Convert to lowercase | `"ADMIN".lower()` | `"admin"` |
| strip().upper() | Remove whitespace and normalise casing | `" failed ".strip().upper()` | `"FAILED"` |
| bool() | Check truthiness | `bool("".strip())` | False |

Example:

```python
status = "  failed  "

print(status.strip().upper())
```

Output:

```text
FAILED
```

Preserve username casing unless the authentication system
explicitly treats usernames as case-insensitive.

## 5. IP Address Validation

The ipaddress module is part of the Python standard library.

```python
from ipaddress import ip_address

address = ip_address("192.168.1.10")

print(address)
print(address.version)
```

Output:

```text
192.168.1.10
4
```

| Example | Expected result |
|---|---|
| `ip_address("192.168.1.10")` | IPv4Address object |
| `ip_address("2001:db8::1")` | IPv6Address object |
| `ip_address("999.168.1.10")` | ValueError |
| `str(ip_address("192.168.1.10"))` | "192.168.1.10" |

Handle invalid addresses using try and except.

```python
try:
    ip_address("invalid")
except ValueError:
    print("Invalid IP")
```

Output:

```text
Invalid IP
```

## 6. Data Validation

```python
def validate_text(value, field):
    if not isinstance(value, str):
        raise TypeError(f"{field} must be a string")

    if not value.strip():
        raise ValueError(f"{field} cannot be empty")

    return value.strip()
```

| Example | Expected result |
|---|---|
| `validate_text(" admin ", "username")` | "admin" |
| `validate_text("", "username")` | ValueError |
| `validate_text("   ", "username")` | ValueError |
| `validate_text(None, "username")` | TypeError |

Validation workflow:
1. Check record type.
2. Check required fields.
3. Check individual field types.
4. Check acceptable values.
5. Normalise data.
6. Return validated record.
7. Preserve rejected records and error messages.

## 7. Dictionary Aggregation

Aggregate authentication events by source IP.

```python
ips = ["10.0.0.1", "10.0.0.2", "10.0.0.1"]

counts = {}

for ip in ips:
    counts[ip] = counts.get(ip, 0) + 1

print(counts)
```

Output:

```text
{'10.0.0.1': 2, '10.0.0.2': 1}
```

Useful for:
- Failed authentication attempts per IP.
- Security alerts per endpoint.
- Network events per source.
- Vulnerabilities per package.

## 8. Nested Dictionaries and Sets

```python
activity = {
    "192.168.1.10": {
        "failed": 5,
        "successful": 1,
        "failed_usernames": {"admin"}
    }
}

print(activity["192.168.1.10"]["failed"])

print(len(
    activity["192.168.1.10"]["failed_usernames"]
))
```

Output:

```text
5
1
```

Sets are useful for identifying unique IP addresses,
usernames, hostnames and other security attributes.

## 9. Tuples as Dictionary Keys

A tuple containing hashable values can be used
as a dictionary key.

```python
key = ("192.168.1.10", "admin", "SSH")

attempts = {}

attempts[key] = 5

print(attempts[key])
```

Output:

```text
5
```

This allows multiple attributes to be used together
when tracking authentication activity.

## 10. Security Detection Rules

| Detection | Condition | Example severity |
|---|---|---|
| Possible brute-force activity | At least 5 failures from one IP | High |
| Possible password spraying | Failures against at least 3 unique usernames from one IP | Medium |
| Success after repeated failures | Success after 5 failures for the same IP, username and service | High |

These are simplified educational detection rules.

Important:
- An alert does not prove an incident occurred.
- Password spraying cannot be confirmed from usernames alone.
- Event order matters for sequence-based detection.
- Real detection rules require appropriate time windows.
- Shared IP addresses may represent multiple users.
- Thresholds and severity levels depend on organisational context.

## 11. Detection Thresholds

Example:

```python
failed_attempts = 5
threshold = 5

print(failed_attempts >= threshold)
```

Output:

```text
True
```

| Failed attempts | Threshold | Alert |
|---|---|---|
| 3 | 5 | No |
| 5 | 5 | Yes |
| 8 | 5 | Yes |
| 5 | 6 | No |

Lower thresholds generally increase detection sensitivity
but may increase false positives.

Higher thresholds may reduce alerts but increase
the risk of missing suspicious activity.

## 12. List extend() vs append()

| Method | Purpose |
|---|---|
| append() | Add one object to a list |
| extend() | Add individual elements from an iterable |

Example:

```python
alerts = ["Alert 1"]

alerts.extend(["Alert 2", "Alert 3"])

print(alerts)
```

Output:

```text
['Alert 1', 'Alert 2', 'Alert 3']
```

Using append instead:

```python
alerts = ["Alert 1"]

alerts.append(["Alert 2", "Alert 3"])

print(alerts)
```

Output:

```text
['Alert 1', ['Alert 2', 'Alert 3']]
```

## 13. Custom Sorting

```python
severity_rank = {
    "High": 3,
    "Medium": 2,
    "Low": 1
}

alerts = [
    {"severity": "Medium"},
    {"severity": "High"},
    {"severity": "Low"}
]

def get_rank(alert):
    return severity_rank[alert["severity"]]

result = sorted(
    alerts,
    key=get_rank,
    reverse=True
)

for alert in result:
    print(alert["severity"])
```

Output:

```text
High
Medium
Low
```

| Parameter | Purpose |
|---|---|
| key | Function determining the sorting value |
| reverse=True | Descending order |
| reverse=False | Ascending order |

sorted() returns a new list without modifying
the original collection.

## 14. F-string Formatting

| Syntax | Purpose | Example |
|---|---|---|
| `:<10` | Left-align | `f"{'SSH':<10}"` |
| `:>10` | Right-align | `f"{5:>10}"` |
| `:^10` | Centre-align | `f"{'SSH':^10}"` |
| `:.2f` | Two decimal places | `f"{72.727:.2f}"` |
| `:03d` | Zero-padded integer | `f"{7:03d}"` |

Example:

```python
print(f"{'Service':<12}{'Failures':>10}")
print(f"{'SSH':<12}{5:>10}")
```

Output:

```text
Service       Failures
SSH                  5
```

## 15. Authentication Failure Rate

Formula:

Failed authentication attempts / Valid authentication events * 100

```python
failed = 8
valid = 11

rate = failed / valid * 100

print(f"{rate:.2f}%")
```

Output:

```text
72.73%
```

Handle empty datasets before division.

```python
rate = 0.0

if valid > 0:
    rate = failed / valid * 100
```

## 16. Automated Testing

Test returned values:

```python
assert validate_status("failed") == "FAILED"
```

Test expected exceptions:

```python
try:
    validate_ip("invalid")
except ValueError:
    print("PASS")
else:
    raise AssertionError("Invalid IP accepted")
```

Output:

```text
PASS
```

Test complete processing:

```python
valid, errors = process_events(security_events)

assert len(valid) == 11
assert len(errors) == 3
```

Important test categories:
- Normal inputs.
- Invalid inputs.
- Boundary conditions.
- Empty datasets.
- Detection thresholds.
- Event sequences.
- Integration between modules.

## 17. Terminal Commands

| Command | Purpose | Expected result |
|---|---|---|
| `python3 main.py` | Execute the SOC analyser | Investigation report |
| `python3 test_analyser.py` | Execute automated tests | Test results |
| `python3 -m py_compile main.py` | Validate Python syntax | No output on success |
| `python3 -m compileall .` | Compile Python files in current folder and subfolders | Compilation messages |

## 18. Practical Project

Project: SOC Security Alert Analyser

Workflow:
1. Collect authentication events.
2. Validate and normalise records.
3. Separate valid and invalid events.
4. Aggregate authentication activity.
5. Apply security detection rules.
6. Classify and sort alerts.
7. Generate investigation report.
8. Execute automated tests.

Expected results:

| Metric | Result |
|---|---|
| Total events | 14 |
| Valid events | 11 |
| Invalid events | 3 |
| Successful authentications | 3 |
| Failed authentications | 8 |
| Authentication failure rate | 72.73% |
| Unique valid source IPs | 4 |
| Brute-force alerts | 1 |
| Password-spraying alerts | 1 |
| Success-after-failures alerts | 1 |
| Total alerts | 3 |
| High alerts | 2 |
| Medium alerts | 1 |
| Suspicious source IPs | 2 |

## 19. Project Limitations

- Uses simulated authentication data.
- Processes an in-memory list of dictionaries.
- Assumes events are chronologically ordered.
- Does not parse actual timestamp values.
- Does not implement detection time windows.
- Does not confirm malicious activity.
- Does not connect to a real SIEM platform.

These limitations will be addressed progressively
in future learning phases.

## 20. Best Practices

- Separate validation, detection and reporting.
- Use descriptive module and function names.
- Validate data before performing analysis.
- Preserve processing errors.
- Avoid treating missing data as safe.
- Use configurable detection thresholds.
- Distinguish suspicious activity from confirmed incidents.
- Test individual functions and integrated workflows.

## Key Takeaway

Python fundamentals can be combined to build a modular
security event processing and detection program.

The same workflow is applicable to security log analysis,
SIEM alert processing, threat detection and SOC automation.

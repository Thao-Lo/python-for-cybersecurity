#6 Automated test

from security_events import security_events
from validators import (
    validate_text,
    validate_ip,
    validate_status,
    validate_event,
    process_events
)
from detectors import (
    aggregate_activity,
    detect_brute_force,
    detect_password_spraying,
    detect_success_after_failures,
    detect_alerts
)

# 1: Test Validation
# assert validate_text("username", "") == "Value is empty"
assert validate_text("username", " admin ") == "admin"
assert validate_ip("192.168.0.1") == "192.168.0.1"
assert validate_status("failed") == "FAILED"
assert validate_event(security_events[0])
assert process_events(security_events)
print("Validation tests passed")

# 2: Test expected exceptions
try:
    validate_ip("999.1.0.1")
except ValueError:
    print("PASS: invalid IP rejected")
else:
    raise AssertionError("FAIL: invalid IP accepted")


# 3: Test event processing
valid, errors = process_events(security_events)
assert len(valid) == 11
assert len(errors) == 3
assert len(valid) + len(errors) == 14
print("Event proccessing tests passed")

# 4: Test aggregation
activities =  aggregate_activity(valid)
assert len(activities) == 4
assert activities['192.168.1.10']['failed'] == 5
assert activities['192.168.1.10']['successful'] == 1
assert len(activities['192.168.1.30']['failed_username']) == 3
print("Aggregation tests passed")

# 5: Test detection functions
brute_force = detect_brute_force(activities)
assert len(brute_force) == 1
assert brute_force[0]["ip"] == "192.168.1.10"

spraying = detect_password_spraying(activities)
assert len(spraying) == 2
assert spraying[1]["ip"] == "192.168.1.30"

success_alerts = detect_success_after_failures(valid)
assert len(success_alerts) == 1

alerts = detect_alerts(valid)
assert len(alerts) == 4
print("Detection tests passed")


# 6: Test empty datasets
valid, errors = process_events([])
assert valid == []
assert errors == []
assert aggregate_activity([]) == {}
assert detect_alerts([]) == []
print("Empty dataset tests passed")
print("All automated tests passed!")
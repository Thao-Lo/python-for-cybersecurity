#1 Sample authentication logs

security_events = [
    {
        "id": "EVT-001",
        "timestamp": "2026-12-28T10:00:00Z",
        "ip": "192.168.1.10",
        "username": "admin",
        "service": "SSH",
        "status": "FAILED"
    },
    {
        "id": "EVT-002",
        "timestamp": "2026-12-28T10:00:10Z",
        "ip": "192.168.1.10",
        "username": "admin",
        "service": "SSH",
        "status": "FAILED"
    },
    {
        "id": "EVT-003",
        "timestamp": "2026-12-28T10:00:20Z",
        "ip": "192.168.1.20",
        "username": "john",
        "service": "SSH",
        "status": "SUCCESS"
    },
    {
        "id": "EVT-004",
        "timestamp": "2026-12-28T10:00:30Z",
        "ip": "192.168.1.10",
        "username": "admin",
        "service": "SSH",
        "status": "FAILED"
    },
    {
        "id": "EVT-005",
        "timestamp": "2026-12-28T10:00:40Z",
        "ip": "192.168.1.30",
        "username": "root",
        "service": "SSH",
        "status": "FAILED"
    },
    {
        "id": "EVT-006",
        "timestamp": "2026-12-28T10:00:50Z",
        "ip": "192.168.1.10",
        "username": "admin",
        "service": "SSH",
        "status": "FAILED"
    },
    {
        "id": "EVT-007",
        "timestamp": "2026-12-28T10:01:00Z",
        "ip": "192.168.1.30",
        "username": "admin",
        "service": "SSH",
        "status": "FAILED"
    },
    {
        "id": "EVT-008",
        "timestamp": "2026-12-28T10:01:10Z",
        "ip": "192.168.1.10",
        "username": "admin",
        "service": "SSH",
        "status": "FAILED"
    },
    {
        "id": "EVT-009",
        "timestamp": "2026-12-28T10:01:20Z",
        "ip": "192.168.1.30",
        "username": "john",
        "service": "SSH",
        "status": "FAILED"
    },
    {
        "id": "EVT-010",
        "timestamp": "2026-12-28T10:01:30Z",
        "ip": "192.168.1.10",
        "username": "admin",
        "service": "SSH",
        "status": "SUCCESS"
    },
    {
        "id": "EVT-011",
        "timestamp": "2026-12-28T10:01:40Z",
        "ip": "192.168.1.40",
        "username": "alice",
        "service": "SSH",
        "status": "SUCCESS"
    },
    {
        "id": "EVT-012",
        "timestamp": "2026-12-28T10:01:50Z",
        "ip": "192.168.1.50",
        "username": "bob",
        "service": "SSH",
        "status": "UNKNOWN"
    },
    {
        "id": "EVT-013",
        "timestamp": "2026-12-28T10:02:00Z",
        "username": "admin",
        "service": "SSH",
        "status": "FAILED"
    },
    {
        "id": "EVT-014",
        "timestamp": "2026-12-28T10:02:10Z",
        "ip": "192.168.1.60",
        "username": None,
        "service": "SSH",
        "status": "FAILED"
    }
]
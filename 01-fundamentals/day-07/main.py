#5 Program entry point
from security_events import security_events
from validators import process_events
from detectors import (detect_alerts, aggregate_activity)
from reporter import display_report

def main(): 
    valid, errors = process_events(security_events)
    activities = aggregate_activity(valid)
    alerts = detect_alerts(valid)
    display_report(valid, errors, activities, alerts)
    
if __name__ == "__main__":
    main()

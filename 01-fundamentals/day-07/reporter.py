#4 Report generation
from security_events import security_events
from validators import process_event
from detectors import (detect_alerts, aggregate_activity)

# Function 11: create a severity ranking dictionary
def get_severity_rank(alert) -> int:
    if alert['severity'] == 'High':
        return 3
    elif alert['severity'] == 'Medium':
        return 2
    else: 
        return 1


# Function 12: investigation summary, IP activity, security alerts, alert summary, processing errors
valid, errors = process_event(security_events)
activities = aggregate_activity(valid)
alerts = detect_alerts(valid)

def display_report(valid, errors, activities, alerts):    
    valid_events_count = len(valid)    
    error_events_count = len(errors)
    total_events_count = valid_events_count + error_events_count
    success_login_count = 0
    failed_login_count = 0
    auth_failure_rate = 0.0
    unique_source_ip = set()
    total_alerts_count = len(alerts)
    high = 0
    med = 0
    low = 0
    sus_ip = set()
    
    for event in valid:
        if event.get('status') == 'SUCCESS':
            success_login_count += 1
        if event.get('status') == 'FAILED':
            failed_login_count += 1
                        
        unique_source_ip.add(event.get('ip')) # Unique source IP
   
        
    if valid_events_count == 0:
        auth_failure_rate = 0.0
    else:
        auth_failure_rate = failed_login_count / valid_events_count * 100
  
            
    print("===== SOC SECURITY ALERT ANALYSER =====")
    print("\n===== INVESTIGATION SUMMARY =====")
    print(f"Total events: {total_events_count}")
    print(f"Valid events: {valid_events_count}")
    print(f"Invalid events: {error_events_count}")
    print(f"Successful logins: {success_login_count}")
    print(f"Failed login: {failed_login_count}")
    print(f"Authentication failure rate: {auth_failure_rate:.2f}%")
    print(f"Unique source IPs: {len(unique_source_ip)}")
    
    print("\n===== SOURCE IP ACTIVITY =====")
    print(f"{'IP Address':<18}{'Failed':>8}{'Success':>10}")
    for ip, activity in activities.items():
        print(f"{ip:<18}{activity['failed']:>8}{activity['successful']:>10}")
    
    print("\n===== SECURITY ALERTS =====")
    if total_alerts_count == 0:
        print("No Alert detected")
    else:        
        for severity in ('High', 'Medium', 'Low'): 
            for alert in alerts:
                if alert['severity'] == severity:
                    sus_ip.add(alert['ip'])
                    print(f"\n[{severity.upper()}] {alert['type']}")
                    print(f"Source IP: {alert['ip']}")
                    print(f"Details: {alert['description']}")
                    
                    if alert['severity'] == 'High':
                        high +=1
                    elif alert['severity'] == 'Medium':
                        med += 1
                    else:
                        low += 1
                    
            
    print("\n===== ALERT SUMMARY =====")
    print(f"Total alerts: {total_alerts_count}")
    print(f"High: {high}")
    print(f"Medium: {med}")
    print(f"Low: {low}")
    print(f"Suspicious source IPs: {len(sus_ip)}")
    
    print("\n===== PROCESSING ERRORS =====")
    if error_events_count == 0: 
        print("No errors detected")
    else:
        for error in errors:
            print(f"{error['id']}: {error['message']}") 
        
    print("\n===== INVESTIGATION COMPLETED =====")
display_report(valid, errors, activities, alerts)
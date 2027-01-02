#3 Security detection rules

# Function 6: Group validated events by source IP, count success and failed logins
from security_events import security_events
from validators import process_events

valid_events = process_events(security_events)[0]

def aggregate_activity(valid_events) -> dict:
    aggregate_events = {}    
    for event in valid_events:
        # dictionary store values of "ip" key
        ip_value = event["ip"]
        if ip_value not in aggregate_events:            
            aggregate_events[ip_value] = {
                    "failed" : 0,
                    "successful": 0,
                    "failed_username": set()
                }
        if event['status'] == 'FAILED':
            aggregate_events[ip_value]['failed'] += 1
            aggregate_events[ip_value]['failed_username'].add(event['username'])
        else:           
            aggregate_events[ip_value]['successful'] += 1   
            
    return aggregate_events

# print(aggregate_activity(security_events))
#aggregate_events = aggregate_activity(valid_events)
        
# Function 7: Loop through the aggregrated IP activity, check whether failed attempts reach the threshold, High severity
def detect_brute_force(aggregate_activity, threshold = 5) -> list:
    alerts = []
    # ip is a key, activity is a value that store a dictionary
    for ip, activity in aggregate_activity.items(): 
        new_alert = {}
        if activity['failed'] >= threshold:
            new_alert['ip'] = ip
            new_alert['type'] = "Possible brute-force activity"  
            new_alert['severity'] = "High"
            new_alert['description'] = "5 failed authentication attempts"
            alerts.append(new_alert)
    return alerts
#print(detect_brute_force(aggregate_events, threshold = 5))

# Function 8: count unique failed username, generate Medium severity
def detect_password_spraying(aggregate_activity, threshold = 3) -> list:
    alerts = []
    for ip, activity in aggregate_activity.items(): 
        new_alert = {}
        if activity['failed'] >= threshold:
            new_alert['ip'] = ip
            new_alert['type'] = "Possible password-spraying activity"  
            new_alert['severity'] = "Medium"
            new_alert['description'] = f"Failed attempts against {len(activity['failed_username'])} unique username"
            alerts.append(new_alert)
    return alerts
#print(detect_password_spraying(aggregate_events, threshold = 3))

# Function 9: create a dictionary to track failed attempts
def detect_success_after_failures(valid_events, threshold = 5) -> list:
    # valid_events = process_event(events)[0]
    attempts = {}
    alerts = []    
    for event in valid_events:
        # create a tuple as a key in dict {(tuple1): 0, (tuple2): 1}
        key = (event['ip'], event['service'], event['username'])    
        if event['status'] == 'FAILED':
            attempts[key] = attempts.get(key, 0) + 1          
          
        elif event['status'] == 'SUCCESS':
            failed_count = attempts.get(key, 0)
            if failed_count >= threshold:
                ip, service, username = key # tuple mapping
                new_event = {
                    'ip': ip,
                    "type": "Successful login after repeated failures",
                    "severity": "High",
                    "description": f"{username} authenticated to {service} after {failed_count} failures"
                }                          
                alerts.append(new_event)                
            attempts[key] = 0
    return alerts
#print(detect_success_after_failures(security_events, threshold=5))

# FUntion 10: execute all three detection functions, use extend() to combine their results
def detect_alerts(events) -> list[dict]:
    activities = aggregate_activity(events)
    alerts = []
    alerts.extend(detect_brute_force(activities, threshold = 5))
    alerts.extend(detect_password_spraying(activities, threshold = 3))
    alerts.extend(detect_success_after_failures(events, threshold = 5))
    
    return alerts
#print(aggregate_activity(valid_events))
#print(detect_alerts(valid_events))
    
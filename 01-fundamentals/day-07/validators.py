#2 Event validation
#Step 1: Data Validation

from ipaddress import ip_address
from security_events import security_events


# Function 1: Check whether value is a string; otherwise, raise TypeError 
def validate_text(field, value) -> str:
    if not isinstance(value, str):
        raise TypeError(f"{field} mus be a string")
    
    checked_value = value.strip()
    if not checked_value:
        raise ValueError("Value is empty")
    
    return checked_value
    

# Function 2: Use ip_address() to validate IPv4 or IPv6 addresses
def validate_ip(value) -> str:    
    #return ip_address(value) => return IPV4 or IPV6 object
    return str(ip_address(value))
    

# Function 3: Convert the status to uppercase, accept only SUCCESS or FAILED
def validate_status(status) -> str:
    normalised_status = status.upper().strip()
    if not normalised_status in ('SUCCESS', 'FAILED'):
        raise ValueError(f"Invalid status: {normalised_status}")
    
    return normalised_status

        

# Function 4: use 3 previous validate functions, convert service names to uppercase, return a new validated dict
def validate_event(event) -> dict:
    if not isinstance(event, dict):
        raise TypeError(f"Invalid data type {type(event)}, required dictionay")
    
    new_event = {}
    
    # Check all six required fields: id, timestamp, ip, username, service, status.
    keys = ('id', 'timestamp', 'ip', 'username', 'service', 'status')
    for key in keys:
            if key not in event:
                raise ValueError(f"{key} is missing") 
            
    for key, value in event.items():                              
        if key == 'ip':            
           new_event[key] = validate_ip(validate_text(key, value))             
        elif key == 'status':           
            new_event[key] = validate_status(validate_text(key, value))
            
        # Convert service names to uppercase and preserve username casing.        
        elif key == 'service':
            new_event[key] = validate_text(key, value).upper()                 
        else:
            new_event[key] = validate_text(key, value)
        
    return new_event
            
            

# Function 5: create valid_events and errors list. store ID and error message in errors, use Unknown if ID is unvailable
def process_events(events) -> tuple:
    valid_events = []
    errors = []
    for event in events:
        try:
            new_event = validate_event(event)
            valid_events.append(new_event)
            
        # Store its ID and error message in errors. Use "Unknown" if the ID is unavailable.
        except (ValueError, TypeError) as e:
            error = {}
            error['id'] = event.get('id', "Unknown")
            error['message'] = str(e)
            errors.append(error)
    return (valid_events, errors)

valid_events, errors = process_events(security_events)

#print(valid_events)
#print("")
#print(errors)
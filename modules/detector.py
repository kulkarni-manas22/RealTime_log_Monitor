import logging
logger = logging.getLogger(__name__)   

# Detection of Alerts and Errors
def show_event(event):
    
    if event['Status'] == 'Failure' and event['Event'] == 'Failed Login':
        logger.warning("Login failed for user '%s': invalid credentials ", event['Username'] )
        
        return {
            "Timestamp":event['Timestamp'],
            "Username":event['Username'],
            "Ip_address":event['Ip_address'],
            "Event":event['Event'],
            "Status":event['Status'],
            "Target_resource":event.get('Target_resource'),
            'Alert_type':'Failed Login Attempt',
            'Description':f"A login attempt failed for the {event.get('Username','unknown')} user from the source {event.get('Ip_address','unknown')}.",
            'Severity':'Low'
        }
    elif event['Status'] == 'Failure' and event['Event'] == 'Account Locked':
        
        logger.warning("Account locked for user '%s' too many failed attempts", event['Username']) 
        return {
                    "Timestamp":event['Timestamp'],
                    "Username":event['Username'],
                    "Ip_address":event['Ip_address'],
                    "Event":event['Event'],
                    "Status":event['Status'],
                    "Target_resource":event.get('Target_resource'),
                    'Alert_type':'Account Locked,Too many attempts',
                    'Description':'The Account was Locked cause too many unsuccessful attempts',
                    'Severity':'Medium'
                }
    return None

 
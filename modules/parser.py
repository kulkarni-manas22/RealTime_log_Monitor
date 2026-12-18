# from itertools import zip_longest
import logging
logger = logging.getLogger(__name__)   

# Parsing each line and Storing
def parse_log(line):
    parts= line.split("|")
    if len(parts) < 5 or len(parts)>6:
        logger.warning("Invalid log format: incorrect number of fields")
        return None
        
    if any(not field.strip() for field in parts[:5]):
        logger.warning("Invalid log record: required fields are missing")
        return None
        
    parts_dict = {
        "Timestamp":parts[0],
        "Username":parts[1],
        "Ip_address":parts[2],
        "Event":parts[3],
        "Status":parts[4],
        "Target_resource":parts[5] if len(parts) == 6 else None
        
    }
   
    return parts_dict



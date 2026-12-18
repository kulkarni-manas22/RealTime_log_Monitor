from .parser import parse_log
from .detector import show_event
from .reporter import report_generation,json_report,store_detection_history,review_detection
import time
import logging
logger = logging.getLogger(__name__)   
# if not os.path.exists("data"):
#     os.makedirs("data")
def monitor_file(file_path):
    logger.info("Monitoring Started!!!")
    try:
        with open(file_path,"r")as file:
            file.seek(0,2)
            while True:
                line = file.readline().rstrip("\n")
                if line:
                    event = parse_log(line)
                    # file_size = file.tell()
                    if event is not None:

                        result = show_event(event)  
                        if result is not None:
                            report_generation(result)
                            json_report(result)
                            store_detection_history(result)
                            
                time.sleep(1)
    except FileNotFoundError:
        logger.error("The file not found!!")

   
        
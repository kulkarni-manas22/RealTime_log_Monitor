import os
from pathlib import Path
import json
import logging
logger = logging.getLogger(__name__)   


os.makedirs("reports", exist_ok=True)

# Text report
def report_generation(result):
    try:
        with open("reports/report.txt","a") as f:
            # f.write(f"Security Alert Report\n\n")
            f.write("-" * 30 + "\n")
            f.write(f"\nAlert : {result['Alert_type']}\n")
            # f.write(f"Alert-id : {len(result)+1}\n")
            f.write(f"Severity : {result['Severity']}\n")
            f.write(f"Username : {result['Username']}\n")
            f.write(f"Ip-address: {result['Ip_address']}\n")
            f.write(f"Description : {result['Description']}\n")
            f.write("-" * 30 +"\n")
        
        logger.info("Text file created: %s", Path("reports/report.txt"))
    except OSError as e:
        logger.error("Failed to write TXT report: %s", e)
# json report 
def json_report(result):
    try:
        report = []
        if Path("reports/report.json").exists():
            try:
                with open("reports/report.json","r") as fj:
                    report = json.load(fj)
            except json.JSONDecodeError:
                logger.error("Invalid %s File", Path("reports/report.json"))
                
            if not isinstance(report,list):
                report = []

        report.append({
             'Title':'Security Alert Report',
             'Alert-id':len(report)+1,
             'Alert':result['Alert_type'],
             'Severity':result['Severity'],
             'Username':result['Username'],
             'Ip-address':result['Ip_address'],
             'Description':result['Description']
         })
        with open("reports/report.json","w") as f:
             json.dump(report,f,indent=4)
        
        logger.info("JSON file created: %s", Path("reports/report.json"))
    except OSError as e:
          logger.error("Failed to write Json report: %s", e)

# history of findings
def store_detection_history(result):
    try:
        history=[]
        if Path("reports/detection-history.json").exists():
            try:
                with open("reports/detection-history.json","r")as df:
                    history = json.load(df)

            except json.JSONDecodeError:
                logger.error("Invalid %s File", Path("reports/detection-history.json"))
                

                print("invalid json")
                
            if not isinstance(history, list):# isinstance(obj, class) returns True if obj is an instance of class or any of its subclasses, otherwise False. ⁠
                history = []

        
        history_record = result.copy()
        history_record["Alert-id"] = len(history) + 1
        history.append(history_record)
        with open("reports/detection-history.json","w")as detect_file:
            json.dump(history,detect_file,indent=4)
        
        logger.info("History file created: %s", Path("reports/detection-history.json"))   
    except OSError as e:
          logger.error("Failed to write History report: %s", e)


# printing history onto terminal
def review_detection():
    review = []
    try:
        with open("reports/detection-history.json","r")as rf:
            review = json.load(rf)
    except FileNotFoundError:
        logger.error("Json File not Found")
        logger.error("File %s Not Found", Path("reports/detection-history.json"))
        print("File not found")
    except json.JSONDecodeError:
        # l
        logger.error("Invalid %s file", Path("reports/detection-history.json"))
        print("Invalid json file")
        print("No historical alerts are available.")
    if not isinstance(review,list):
        review = []
    if not review:
        logger.warning("File is empty: %s", Path("reports/detection-history.json"))
    
        return []
    for r in review:
        print(f"Alert-Id : {r.get('Alert-id')}")
        print(f"Timestamp : {r.get('Timestamp')}")
        print(f"Severity : {r.get('Severity')}")
        print(f"Event : {r.get('Event')}")
        print(f"Username : {r.get('Username')}")




 




from modules.monitor import monitor_file
from modules.reporter import review_detection
import logging
import os
folder="data"
file_name = "sample_logs.log"

if not os.path.exists(folder):
    os.makedirs(folder)
os.makedirs("logs", exist_ok=True)
logging.basicConfig(filename="logs/application.log",filemode="a", format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",level=logging.DEBUG)
logger = logging.getLogger(__name__)

def main():
    logger.info("SOC Log Monitoring Application started")
    file_path = os.path.join(folder, file_name)

    while True:
        print("\n===== SOC LOG MONITORING SYSTEM =====")
        print("1. Start Live Monitoring")
        print("2. Review Detection History")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            monitor_file(file_path)

        elif choice == "2":
            review_detection()

        elif choice == "3":
            logger.info("Application stopped")
            print("Exiting...")
            break

        else:
            print("Invalid choice. Try again.")
    
if __name__ == "__main__":
    main()


import subprocess
import time
import json
import os
from datetime import datetime
from check_carbon import get_carbon_intensity

THRESHOLD = 750  
CHECK_INTERVAL = 60 
BASE_DIR = "/home/vernekar/DEVOPS/EcoAgri"

def log_carbon_report(carbon_val):
    # Now saving to the results folder
    report_path = os.path.join(BASE_DIR, "results/carbon_report.json")
    log_entry = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "intensity": carbon_val,
        "status": "GREEN_EXECUTION"
    }
    with open(report_path, "a") as f:
        f.write(json.dumps(log_entry) + "\n")
    print(f"Report logged to {report_path}")

def start_job():
    print("Grid is Green. Launching AI...")
    try:
        compose_path = os.path.join(BASE_DIR, "docker-compose.yml")
        subprocess.run(["docker", "compose", "-f", compose_path, "up"], check=True)
        return True
    except:
        return False

if __name__ == "__main__":
    print("--- [Carbon-Aware Scheduler Active] ---")
    while True:
        val = get_carbon_intensity()
        if val <= THRESHOLD:
            if start_job():
                log_carbon_report(val)
                break
        else:
            print(f"Dirty Grid ({val}). Waiting...")
        time.sleep(CHECK_INTERVAL)

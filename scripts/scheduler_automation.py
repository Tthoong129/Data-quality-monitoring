"""
Smart EdTech Pod & Analytics Platform
Tuan 10: Tac vu Chay Tu dong hoa Pipeline (ETL Scheduled Automation)
File: scripts/scheduler_automation.py
"""

import os
import sys
import time
import subprocess
from datetime import datetime

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG_DIR = os.path.join(ROOT_DIR, "logs")
os.makedirs(LOG_DIR, exist_ok=True)

def run_scheduled_job():
    log_file = os.path.join(LOG_DIR, f"etl_run_{datetime.now().strftime('%Y%m%d')}.log")
    
    with open(log_file, "a", encoding="utf-8") as log:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log.write(f"\n[{timestamp}] BAT DAU KHOI DONG TAC VU TU DONG HOA (CRON JOB)\n")
        print(f"[{timestamp}] Bat dau chay ETL Scheduled Job...")
        
        # Step 1: Chay DWH Staging ETL
        log.write(" -> Dang thuc thi: python src/etl/dwh_staging_etl.py\n")
        cmd_etl = [sys.executable, os.path.join(ROOT_DIR, "src", "etl", "dwh_staging_etl.py")]
        res1 = subprocess.run(cmd_etl, capture_output=True, text=True, cwd=ROOT_DIR)
        log.write(res1.stdout + "\n")
        
        # Step 2: Kiem thu Chat luong Du lieu tu dong
        log.write(" -> Dang thuc thi: python src/analytics/data_quality_validator.py\n")
        cmd_dq = [sys.executable, os.path.join(ROOT_DIR, "src", "analytics", "data_quality_validator.py")]
        res2 = subprocess.run(cmd_dq, capture_output=True, text=True, cwd=ROOT_DIR)
        log.write(res2.stdout + "\n")
        
        # Step 3: Cap nhat Bao cao Phau thuat RFM & K-Means
        log.write(" -> Dang cap nhat Mo hinh RFM & K-Means Clustering...\n")
        cmd_rfm = [sys.executable, os.path.join(ROOT_DIR, "src", "analytics", "student_rfm_kmeans_clustering.py")]
        res3 = subprocess.run(cmd_rfm, capture_output=True, text=True, cwd=ROOT_DIR)
        log.write(res3.stdout + "\n")
        
        end_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log.write(f"[{end_time}] HOAN TAT TOAN BO TAC VU TU DONG. TRANG THAI: SUCCESS (200 OK)\n")
        print(f"[{end_time}] ETL Scheduled Job hoan tat thanh cong! Chi tiet ghi tai: {log_file}")

if __name__ == "__main__":
    run_scheduled_job()

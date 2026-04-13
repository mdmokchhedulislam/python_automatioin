import psutil
import os
import time
import datetime

LOG_FILE = "system_health.log"

def write_log(message):
    with open(LOG_FILE, "a") as f:
        f.write(message + "\n")

while True:
    timestamp = datetime.datetime.now()

    # CPU & RAM
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent

    # Disk usage
    disk = psutil.disk_usage('/').percent

    # Nginx check (Linux/WSL only)
    nginx_status = os.system("systemctl is-active nginx > /dev/null")

    print(f"[{timestamp}] CPU: {cpu}% | RAM: {ram}% | DISK: {disk}%")

    log_msg = f"[{timestamp}] CPU:{cpu}% RAM:{ram}% DISK:{disk}%"

    # Alerts
    if cpu > 80:
        print("🔥 ALERT: High CPU")
        log_msg += " | ALERT: CPU HIGH"

    if ram > 80:
        print("🔥 ALERT: High RAM")
        log_msg += " | ALERT: RAM HIGH"

    if disk > 85:
        print("🔥 ALERT: Low Disk Space")
        log_msg += " | ALERT: DISK HIGH"

    if nginx_status != 0:
        print("⚠️ ALERT: Nginx is NOT running")
        log_msg += " | ALERT: NGINX DOWN"

    write_log(log_msg)

    time.sleep(5)
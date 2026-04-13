import psutil
import os
import time
import datetime

COMPANY = "spectrum software consulting Pvt limited"

logfile = "server_monito.log"

def log(message):
    with open(logfile, "a") as f:
        f.write(message + "\n")


def check_service(service_name):
    return os.system(f"systemctl is-active {service_name} > /dev/null")

print(f" Starting Monitoring System for {COMPANY}")


while True:
    timestamp = datetime.datetime.now()

    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    disk= psutil.disk_usage('/').percent

    nginx_status = check_service('nginx')

    status = f"[{timestamp}] CPU: {cpu}% RAM: {ram}% disk: {disk}%"

    print(status)


    if cpu>80:
        print("Alert: High cpu usages")
        log(status + "| cpu alert")
    if ram>80:
        print("Alert: High RAM usages")
        log(status + "| RAM alert")
    if disk>80:
        print("Alert: High disk usages")
        log(status + "| disk alert")
    if nginx_status !=0:
        print("nginx is down, trying restart")
        log(status + "| nginx down")
        os.system("systemctl restart nginx")
    
    log(status)

    time.sleep(5)
import time
import psutil

while True:
    cpu_usage=psutil.cpu_percent()
    print('CPU Percent: ',cpu_usage,'%')
    time.sleep(2)
    if cpu_usage>80 and cpu_usage<90:
        print('Alert !! CPU reaches threshold')
    elif cpu_usage>90:
         print('Alert, CPU reached critical')
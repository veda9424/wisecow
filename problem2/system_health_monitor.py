import logging
import psutil

logging.basicConfig(filename="health.log", level=logging.INFO,
                    format="%(asctime)s %(levelname)s %(message)s")
T = {"cpu": 80, "mem": 80, "disk": 80, "procs": 400}

def alert(msg):
    print("ALERT:", msg)
    logging.warning(msg)

cpu = psutil.cpu_percent(interval=1)
mem = psutil.virtual_memory().percent
disk = psutil.disk_usage("/").percent
procs = len(psutil.pids())

if cpu > T["cpu"]: alert(f"CPU usage high: {cpu}%")
if mem > T["mem"]: alert(f"Memory usage high: {mem}%")
if disk > T["disk"]: alert(f"Disk usage high: {disk}%")
if procs > T["procs"]: alert(f"Too many processes: {procs}")
logging.info(f"cpu={cpu} mem={mem} disk={disk} procs={procs}")
print(f"cpu={cpu}% mem={mem}% disk={disk}% procs={procs}")

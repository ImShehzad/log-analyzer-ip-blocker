import os

SAFE_MODE = True
THRESHOLD = 3

failed_attempts = {}

with open("logs.txt", "r") as file:
    for line in file:
        parts = line.strip().split(" - ")
        ip = parts[0]
        status = parts[1].strip()

        if status == "FAILED":
            if ip in failed_attempts:
                failed_attempts[ip] += 1
            else:
                failed_attempts[ip] = 1

for ip, count in failed_attempts.items():
    if count >= THRESHOLD:
        if SAFE_MODE:
            print(f"[SIMULATION] {ip} would be blocked after {count} failed attempts")
        else:
            os.system(f"sudo iptables -A INPUT -s {ip} -j DROP")
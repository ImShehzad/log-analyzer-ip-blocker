# 🔐 Log Analyzer & IP Blocking Simulator

## 📌 Overview

This project is a Python-based cybersecurity tool that analyzes server log files to detect suspicious login activity and simulate blocking malicious IP addresses.

It demonstrates real-world SOC (Security Operations Center) workflows including threat detection and incident response.

---

## 🎯 Problem Statement

Attackers often perform brute-force attacks by repeatedly attempting to log in with different credentials.

Such behavior must be detected and stopped to prevent unauthorized access.

---

## 💡 Solution

This script:

* Reads log files
* Extracts IP addresses and login status
* Counts failed login attempts
* Detects suspicious IPs based on a threshold
* Simulates blocking those IPs

---

## ⚙️ Technologies Used

* Python
* File Handling
* Basic Security Concepts
* Linux Firewall (iptables)

---

## 🧠 How It Works

1. Opens the log file
2. Reads each line
3. Splits IP and status
4. Tracks failed attempts per IP
5. Compares against threshold (default = 3)
6. Flags suspicious IPs
7. Simulates or executes blocking

---

## 🧪 Sample Log File

192.168.1.1 - SUCCESS
192.168.1.2 - FAILED
192.168.1.2 - FAILED
192.168.1.2 - FAILED

---

## 🚨 Example Output

[SIMULATION] 192.168.1.2 would be blocked after 3 failed attempts

---

## 🔒 Safe Mode

SAFE_MODE = True → simulation only
SAFE_MODE = False → executes firewall command

⚠️ Use False only in controlled environment

---

## ▶️ How to Run

1. Clone the repository:
   git clone https://github.com/ImShehzad/log-analyzer-ip-blocker.git

2. Navigate to folder:
   cd log-analyzer-ip-blocker

3. Run the script:
   python log_analyzer.py

---

## ⚠️ Important Notes

* Ensure logs.txt is in the same directory
* Script is case-sensitive (FAILED vs failed)
* Firewall commands require sudo privileges

---

## 🔐 Security Concepts Covered

* Log Analysis
* Brute Force Detection
* Incident Response
* Firewall Automation

---

## 🚀 Future Improvements

* Real-time monitoring
* Email alerts
* Web dashboard
* Integration with SIEM tools

---

## ⚠️ Disclaimer

This project is for educational purposes only. Do not use firewall automation on production systems without proper understanding.

---

## 👨‍💻 Author

Muhammad Shehzad
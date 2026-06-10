with open("../Logs/security_events.txt", "r") as file:
    logs = file.read()

port_scans = logs.count("PORT_SCAN")
ssh_fails = logs.count("SSH_FAILED")

if port_scans >= 3:
    print("ALERT: Port Scan Detected")

if ssh_fails >= 5:
    print("ALERT: SSH Brute Force Detected")

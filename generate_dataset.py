import pandas as pd
import random
import os

issues = {
    "password_reset": [
        "I forgot my password and cannot login",
        "Password expired please reset",
        "Unable to access account password issue",
        "Login failed need password reset"
    ],
    "vpn_issue": [
        "VPN is not connecting",
        "Cannot connect to company VPN",
        "VPN keeps disconnecting",
        "Remote access not working"
    ],
    "email_not_working": [
        "Email is not sending",
        "Outlook not receiving mails",
        "Mailbox is not syncing",
        "Cannot open email account"
    ],
    "printer_issue": [
        "Printer is not printing",
        "Print job stuck in queue",
        "Unable to connect to office printer",
        "Printer showing offline"
    ],
    "software_installation": [
        "Need software installed on my system",
        "Application installation request",
        "Unable to install required software",
        "Please install approved software"
    ],
    "network_slow": [
        "Internet is very slow",
        "Network latency is high",
        "Websites are loading slowly",
        "Connection speed is poor"
    ],
    "system_crash": [
        "System keeps crashing",
        "Laptop restarts automatically",
        "Blue screen error occurred",
        "Computer freezes randomly"
    ],
    "access_request": [
        "Need access to shared folder",
        "Permission denied for application",
        "Requesting access to internal tool",
        "Cannot open restricted file"
    ]
}

solutions = {
    "password_reset": "Verify user identity and reset password using IAM portal.",
    "vpn_issue": "Check VPN credentials, internet connection, and restart VPN client.",
    "email_not_working": "Restart Outlook, check mailbox sync, and verify server settings.",
    "printer_issue": "Check printer connection, clear print queue, and reinstall printer driver.",
    "software_installation": "Verify software approval and install from company software center.",
    "network_slow": "Check network status, restart router, and escalate if latency remains high.",
    "system_crash": "Check event logs, update drivers, scan for malware, and restart system.",
    "access_request": "Validate manager approval and assign required access permissions."
}

noise_words = ["pls", "urgent", "asap", "help", "not working", "issue", "error"]

data = []

for i in range(5000):
    issue_type = random.choice(list(issues.keys()))
    text = random.choice(issues[issue_type])

    if random.random() < 0.30:
        text += " " + " ".join(random.sample(noise_words, 3))

    data.append({
        "ticket_id": i + 1,
        "ticket_text": text,
        "issue_type": issue_type,
        "solution": solutions[issue_type]
    })

df = pd.DataFrame(data)

os.makedirs("dataset", exist_ok=True)
df.to_csv("dataset/tickets.csv", index=False)

print("Dataset created successfully.")

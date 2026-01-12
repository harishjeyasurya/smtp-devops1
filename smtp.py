import csv
import os
import smtplib
from email.mime.text import MIMEText

HOST = "smtp.gmail.com"
PORT = 587

FROM_EMAIL = os.getenv("FROM_EMAIL")
PASSWORD = os.getenv("EMAIL_PASSWORD")

TO_EMAIL = []

with open("emails.csv", newline="") as file:
    reader = csv.reader(file)
    next(reader)
    for row in reader:
        if row and row[0].strip():
            TO_EMAIL.append(row[0].strip())

smtp = smtplib.SMTP(HOST, PORT)
status_code, response = smtp.ehlo()
print(f"[*] Echoing the response:{status_code} {response}")

status_code, response = smtp.starttls()
print(f"[*] Starting TLS Connection: {status_code} {response}")

status_code, response = smtp.login(FROM_EMAIL, PASSWORD)
print(f"[*] Logging in: {status_code} {response}")

body = "Hello 😊. This is a test email sent from a Python script by using Docker."

msg = MIMEText(body, "plain", "utf-8")
msg["Subject"] = "Test Email"
msg["From"] = FROM_EMAIL
msg["To"] = ", ".join(TO_EMAIL)

smtp.sendmail(FROM_EMAIL, TO_EMAIL, msg.as_string())
print("[*] Email sent successfully!")

smtp.quit()

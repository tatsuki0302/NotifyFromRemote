# -*- coding: utf-8 -*-
# notify_icloud.py
import os
import sys
import smtplib
from email.message import EmailMessage

SMTP_HOST = "smtp.mail.me.com"
SMTP_PORT = 587
SMTP_USER = os.getenv("SMTP_USER")
SMTP_PASS = os.getenv("SMTP_PASS") 
FROM      = os.getenv("MAIL_FROM")
TO        = os.getenv("MAIL_TO")

def send_mail(subject: str, body: str):
    msg = EmailMessage()
    msg["From"] = FROM
    msg["To"] = TO
    msg["Subject"] = subject
    msg.set_content(body)

    with smtplib.SMTP(SMTP_HOST, SMTP_PORT, timeout=20) as s:
        s.starttls()
        s.login(SMTP_USER, SMTP_PASS)
        s.send_message(msg)

if __name__ == "__main__":
    script_name = sys.argv[1] if len(sys.argv) > 1 else "demo.sh"
    subject = f"{script_name} finished"
    body = f"{script_name} is ended successfully."
    send_mail(subject, body)


"""EMAIL CLIENT FOR TESTING"""

import smtplib
from email.message import EmailMessage

# example sender: sender@example.com
# example rcpnt: recipient@example.com 

msg = EmailMessage() # creates a message object
msg['From'] = str(input("Please enter the email address to send from:\n")) # sets the sender
msg['To'] = str(input("Please enter the email address to send to:\n")) # sets the recipient
msg['Subject'] = str(input("Please enter the subject line:\n")) # sets the subject line
msg.set_content(str(input("Please enter the message body:\n"))) # sets body content of email

print("=" * 40)
print("         EMAIL CLIENT - TEST")
print("=" * 40)
print(f"  From    : {msg['From']}")
print(f"  To      : {msg['To']}")
print(f"  Subject : {msg['Subject']}")
print("-" * 40)
print("  [...] Connecting to 127.0.0.1:8025")

with smtplib.SMTP('127.0.0.1', 8025) as client: #initializes email client
    client.send_message(msg)
    print("Email sent")
    print("  [OK] Message delivered to server")

print("=" * 40)
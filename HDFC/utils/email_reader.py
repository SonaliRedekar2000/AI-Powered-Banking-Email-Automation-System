import imaplib
import email
from email.header import decode_header
import os
from dotenv import load_dotenv

load_dotenv()


EMAIL = os.getenv("EMAIL_ADDRESS")
PASSWORD = os.getenv("EMAIL_PASSWORD")


def fetch_latest_email():

    mail = imaplib.IMAP4_SSL("imap.gmail.com")    

    mail.login(EMAIL, PASSWORD)

    mail.select("inbox")

    status, messages = mail.search(None, "ALL")

    mail_ids = messages[0].split()

    latest_email_id = mail_ids[-1]

    status, msg_data = mail.fetch(latest_email_id, "(RFC822)")

    raw_email = msg_data[0][1]

    msg = email.message_from_bytes(raw_email)

    subject = decode_header(msg["Subject"])[0][0]

    if isinstance(subject, bytes):
        subject = subject.decode()

    body = ""

    if msg.is_multipart():

        for part in msg.walk():

            content_type = part.get_content_type()

            if content_type == "text/plain":

                body = part.get_payload(decode=True).decode()

                break
    else:
        body = msg.get_payload(decode=True).decode()

    return {
        "subject": subject,
        "body": body,
        "from": msg["From"]
    }
import email
import os
from app.email_client import connect_email


DOWNLOAD_DIR = "downloads"


def download_axis_statement():
    mail = connect_email()
    mail.select("inbox")

    status, messages = mail.search(None, '(SUBJECT "AXIS BANK : Statement")')

    mail_ids = messages[0].split()

    latest_email = mail_ids[-1]

    status, msg_data = mail.fetch(latest_email, "(RFC822)")                                                  # Contains the raw email content in bytes.

    raw_email = msg_data[0][1]

    msg = email.message_from_bytes(raw_email)                                                 # converts raw email bytes into a structured email object

    for part in msg.walk():                                                                                    # loops through every part of the email.

        if part.get_content_disposition() == "attachment":                                    # checks whether the current email part is an attachment.

            filename = part.get_filename()                                                    # gets the name of the attached file from the email part.

            if filename:

                filepath = os.path.join(DOWNLOAD_DIR, filename)

                with open(filepath, "wb") as f:
                    f.write(part.get_payload(decode=True))                                   # writes the attachment file data into a file on computer.

                print("Statement downloaded:", filename)
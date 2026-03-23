import imaplib                                                                                    # connect to an email server using the IMAP protocol.
from app.config import EMAIL_USER, EMAIL_PASS, IMAP_SERVER


def connect_email():
    mail = imaplib.IMAP4_SSL(IMAP_SERVER)                                                          # onnect securely to email server so can read emails
    mail.login(EMAIL_USER, EMAIL_PASS)
    return mail
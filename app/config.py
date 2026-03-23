import os
from dotenv import load_dotenv                                             # reads variables from a .env file and loads them into environment variables

load_dotenv()

EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASS = os.getenv("EMAIL_PASS")
IMAP_SERVER = os.getenv("IMAP_SERVER")
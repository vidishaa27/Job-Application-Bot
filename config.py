import os
from dotenv import load_dotenv

load_dotenv()

SENDER_NAME = os.getenv("SENDER_NAME")
RESUME_PATH = os.getenv("RESUME_PATH")
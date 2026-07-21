from dotenv import load_dotenv
import os

loaded = load_dotenv()


TEAM_NAME = os.getenv("TEAM_NAME")
TEAM_MEMBER = os.getenv("TEAM_MEMBER")
CONTACT_EMAIL = os.getenv("CONTACT_EMAIL")

MODEL = os.getenv("MODEL")
APPROACH = os.getenv("APPROACH")
VERSION = os.getenv("VERSION")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


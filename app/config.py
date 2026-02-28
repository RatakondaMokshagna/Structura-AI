import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    APP_NAME = "StructuraAI"
    MAX_FILE_SIZE_MB = 10
    MAX_REQUESTS_PER_SESSION = 5
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")

settings = Settings()
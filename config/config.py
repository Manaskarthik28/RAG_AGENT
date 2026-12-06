from dotenv import load_dotenv
import os

load_dotenv()

DATABASE_URL=os.getenv("POSTGRES_URL", "")
JWT_SECRET=os.getenv("JWT_SECRET", "")
JWT_ALGO=os.getenv("JWT_ALGO", "")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")

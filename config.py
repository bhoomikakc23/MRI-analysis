import os
from dotenv import load_dotenv

load_dotenv()
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "database", "brainmri.db")
API_KEY = os.getenv("ANTHROPIC_API_KEY", "").strip()
MODEL = os.getenv("AI_MODEL", "claude-sonnet-4-5")
DEMO_MODE = os.getenv("DEMO_MODE", "true").lower() == "true"
TIMEOUT = int(os.getenv("API_TIMEOUT_SECONDS", "60"))
MAX_UPLOAD_MB = int(os.getenv("MAX_UPLOAD_MB", "5"))
ALLOWED_EXT = {"png", "jpg", "jpeg"}
ALLOWED_MIME = {"image/png", "image/jpeg"}

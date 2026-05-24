import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

CHUNK_SIZE = 500
CHUNK_OVERLAP = 100

EMBED_MODEL = "models/gemini-embedding-001"
LLM_MODEL = "gemini-2.5-flash"
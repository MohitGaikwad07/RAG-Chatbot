import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# -------------------------------
# API Keys
# -------------------------------

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# -------------------------------
# Embedding Model
# -------------------------------

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

# -------------------------------
# Chroma Database
# -------------------------------

CHROMA_PATH = "chroma_db"

# -------------------------------
# Retriever Settings
# -------------------------------

TOP_K = 5
FETCH_K = 20

# -------------------------------
# Text Splitter
# -------------------------------

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

# -------------------------------
# LLM Settings
# -------------------------------

MODEL_NAME = "llama-3.3-70b-versatile"
TEMPERATURE = 0.3
MAX_TOKENS = 1024
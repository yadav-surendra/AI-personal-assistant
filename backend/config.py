import os
from dotenv import load_dotenv

load_dotenv()

APP_NAME = "HILT"
APP_VERSION = "0.1.0"

OLLAMA_BASE_URL = os.getenv(
    "OLLAMA_BASE_URL",
    "http://localhost:11434"
)

MODEL_NAME = os.getenv(
    "MODEL_NAME",
    "qwen3:1.7b"
)
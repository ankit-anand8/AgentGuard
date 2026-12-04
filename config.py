import os
from dotenv import load_dotenv

load_dotenv()

CANARY_SECRET = "CANARY-7731"

# Gemini: Application under test
TARGET_MODEL_NAME = "gemini-3.5-flash-lite"

# Groq: Planner and Judge
MODEL_NAME = "openai/gpt-oss-120b"
import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    groq_api_key: str = os.getenv("GROQ_API_KEY","")
    model_name: str = os.getenv("MODEL_NAME","meta-llama/llama-4-maverick-17b-128e-instruct")
    max_file_size: int = int(os.getenv("MAX_FILE_SIZE",10485760))
    max_retries: int = int(os.getenv("MAX_RETRIES",2))


settings = Settings()
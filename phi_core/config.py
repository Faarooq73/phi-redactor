import os
from dotenv import load_dotenv

load_dotenv()

AES_KEY = os.getenv("AES_KEY")  # 32 bytes (base64 encoded)
LOCAL_ONLY_MODE = True

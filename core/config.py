import os
from dotenv import load_dotenv

load_dotenv("config/config.env")

class Config:
    BROWSER = os.getenv("BROWSER")
    BASE_URL = os.getenv("BASE_URL")

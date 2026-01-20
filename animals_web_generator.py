import os
from dotenv import load_dotenv
import requests

# Load .env variables
load_dotenv()
API_KEY = os.getenv("API_KEY")
API_URL = "https://api.api-ninjas.com/v1/animals"



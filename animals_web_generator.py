import os
from dotenv import load_dotenv
import requests

# Load .env variables
load_dotenv()
API_KEY = os.getenv("API_KEY")
API_URL = "https://api.api-ninjas.com/v1/animals"

def main():
    animal_name = input("Please enter an animal: ").strip()
    animals = fetch_data(animal_name)
    editing_html(animals)

if __name__ == "__main__":
    main()

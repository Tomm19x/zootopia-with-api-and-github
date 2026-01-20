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

def fetch_data(animal_name):
    """Fetches animal data from the Ninja API"""
    headers = {"X-Api-Key": API_KEY}
    params = {"name": animal_name}
    response = requests.get(API_URL, headers=headers, params=params)

    if response.status_code == 200:
        return response.json()
    else:
        print("API error:", response.status_code, response.text)
        return []

if __name__ == "__main__":
    main()

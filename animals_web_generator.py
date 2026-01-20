import os
from dotenv import load_dotenv
import requests

# Load .env variables
load_dotenv()
API_KEY = os.getenv("API_KEY")
API_URL = "https://api.api-ninjas.com/v1/animals"

def main():
    """
    Prompts the user for an animal name, fetches related data from an external API,
    and generates an HTML webpage displaying the animal information.
    """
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

def editing_html(animals):
    """
    Inserts generated animal HTML into a template file and writes the output file.
    """
    try:
        # Read the HTML template
        with open("animals_template.html", "r", encoding="utf-8") as f:
            html_template = f.read()

        try:
            html_output = html_template.replace(
                "{{ANIMALS}}",
                generate_html(animals)
            )
        except Exception as e:
            raise RuntimeError("Error while generating HTML content") from e

        with open("animals_output.html", "w", encoding="utf-8") as f:
            f.write(html_output)

        print("Website generated successfully: animals_output.html")

    except FileNotFoundError as e:
        print(f"File not found: {e.filename}")

    except PermissionError as e:
        print(f"Permission denied when accessing file: {e.filename}")

    except UnicodeDecodeError:
        print("Encoding error while reading the template file")

    except IOError as e:
        print(f"General file I/O error: {e}")

    except Exception as e:
        print(f"Unexpected error: {e}")

def generate_html(data):
    """Generates the full HTML block from a list of animals"""
    return "".join(serialize_animal(animal) for animal in data)

def serialize_animal(animal):
    """Converts one animal dictionary to an HTML card"""
    name = animal.get("name", "Unknown")
    characteristics = animal.get("characteristics", {})
    diet = characteristics.get("diet", "No information")
    location = " and ".join(animal.get("locations", ["No information"]))
    animal_type = characteristics.get("type", "No information")

    return f'''
        <li class="cards__item">
          <div class="card__title">{name}</div>
          <p class="card__text">
              <strong>Diet:</strong> {diet}<br/>
              <strong>Location:</strong> {location}<br/>
              <strong>Type:</strong> {animal_type}<br/>
          </p>
        </li>
    '''

if __name__ == "__main__":
    main()

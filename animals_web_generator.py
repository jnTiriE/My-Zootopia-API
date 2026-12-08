"""Generate an HTML animal catalogue from the JSON data."""

import os
from html import escape

import requests
from dotenv import load_dotenv


def load_data(animal_name):
    """Fetch animal data from the Animals API."""
    load_dotenv()
    api_key = os.getenv("API_KEY")

    if not api_key:
        raise ValueError("API_KEY is missing from the .env file.")

    response = requests.get(
        "https://api.api-ninjas.com/v1/animals",
        headers={"X-Api-Key": api_key},
        params={"name": animal_name},
        timeout=15,
    )
    response.raise_for_status()
    return response.json()


def serialize_animal(animal_obj):
    """Create the HTML card for one animal."""
    characteristics = animal_obj.get("characteristics") or {}
    locations = animal_obj.get("locations") or []
    name = animal_obj.get("name") or "Unknown animal"

    details = [
        ("Diet", characteristics.get("diet")),
        ("Location", locations[0] if locations else None),
        ("Type", characteristics.get("type")),
        ("Skin type", characteristics.get("skin_type")),
        ("Lifespan", characteristics.get("lifespan")),
        ("Habitat", characteristics.get("habitat")),
    ]

    # Escape special characters before inserting data into HTML.
    output = '<li class="cards__item">\n'
    output += f'  <div class="card__title">{escape(str(name))}</div>\n'
    output += '  <div class="card__text"><ul class="animal-details">\n'

    for label, value in details:
        # Skip fields that are missing from the JSON data.
        if value:
            output += (
                f'    <li class="animal-details__item">'
                f'<strong>{label}:</strong> {escape(str(value))}</li>\n'
            )

    output += '  </ul></div>\n</li>\n'
    return output


def choose_skin_type(animals):
    """Show the available skin types and ask the user to select one."""
    skin_types = set()

    for animal in animals:
        skin_type = (animal.get("characteristics") or {}).get("skin_type")
        if skin_type:
            skin_types.add(skin_type)

    skin_types = sorted(skin_types)
    print("Available skin types: " + ", ".join(skin_types))
    print("Press Enter to display all animals, including missing skin types.")

    while True:
        choice = input("Enter a skin type: ").strip()

        if not choice:
            return None

        for skin_type in skin_types:
            if choice.casefold() == skin_type.casefold():
                return skin_type

        print("Please enter a skin type from the list, or press Enter for all.")


def main():
    """Select animals and insert their cards into the HTML template."""
    animal_name = input("Enter a name of an animal: ").strip()
    while not animal_name:
        print("Please enter an animal name.")
        animal_name = input("Enter a name of an animal: ").strip()

    animals = load_data(animal_name)
    selected_skin_type = None

    # An empty selection includes every animal.
    output = ""
    for animal in animals:
        skin_type = (animal.get("characteristics") or {}).get("skin_type")
        if selected_skin_type is None or skin_type == selected_skin_type:
            output += serialize_animal(animal)

    # Show a message on the website when no animals were found.
    if not animals:
        output = f'<h2>The animal "{escape(animal_name)}" does not exist.</h2>'

    # Replace the template placeholder with the generated animal cards.
    with open("animals_template.html", "r", encoding="utf-8") as file:
        template = file.read()

    html = template.replace("__REPLACE_ANIMALS_INFO__", output)

    with open("animals.html", "w", encoding="utf-8") as file:
        file.write(html)

    print("Website was successfully generated to animals.html.")


if __name__ == "__main__":
    main()

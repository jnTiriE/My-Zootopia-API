"""Generate an HTML animal catalogue using data from the Animals API."""

from html import escape

import requests

import data_fetcher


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

    # Escape animal data before adding it to the HTML.
    output = '<li class="cards__item">\n'
    output += f'  <div class="card__title">{escape(str(name))}</div>\n'
    output += '  <div class="card__text"><ul class="animal-details">\n'

    for label, value in details:
        # Leave out fields that are missing from the API response.
        if value:
            output += (
                f'    <li class="animal-details__item">'
                f'<strong>{label}:</strong> {escape(str(value))}</li>\n'
            )

    output += '  </ul></div>\n</li>\n'
    return output


def main():
    """Ask for an animal and generate a page with the API results."""
    animal_name = input("Enter a name of an animal: ").strip()

    while not animal_name:
        print("Please enter an animal name.")
        animal_name = input("Enter a name of an animal: ").strip()

    try:
        animals = data_fetcher.fetch_data(animal_name)
    except ValueError as error:
        print(error)
        return
    except requests.RequestException as error:
        print(f"Could not fetch animal data: {error}")
        return

    if animals:
        output = ""
        for animal in animals:
            output += serialize_animal(animal)
    else:
        # The template places the output inside a list.
        safe_name = escape(animal_name)
        output = f'<li><h2>The animal "{safe_name}" does not exist.</h2></li>'

    # Insert the generated cards or message into the template.
    with open("animals_template.html", "r", encoding="utf-8") as file:
        template = file.read()

    html = template.replace("__REPLACE_ANIMALS_INFO__", output)

    with open("animals.html", "w", encoding="utf-8") as file:
        file.write(html)

    print("Website was successfully generated to animals.html.")


if __name__ == "__main__":
    main()

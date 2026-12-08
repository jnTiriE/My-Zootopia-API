"""Fetch animal information from the API Ninjas Animals API."""

import os

import requests
from dotenv import load_dotenv


def fetch_data(animal_name):
    """Return a list of animals matching the given name."""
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

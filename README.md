# My Zootopia with API

This project creates an HTML page with animal information from the
API Ninjas Animals API.

## Installation

1. Install Python.
2. Install the required packages:

   python -m pip install -r requirements.txt

3. Create an account at https://api-ninjas.com/ and obtain an API key.
4. Create a file named `.env` in the project folder:

   API_KEY=your_api_key

The `.env` file is ignored by Git and should not be uploaded.

## Usage

Run the program from the project folder:

    python animals_web_generator.py

Enter an animal name, such as `Fox` or `Monkey`. Open the generated
`animals.html` file in a browser. If no animal is found, the page
displays a message instead.

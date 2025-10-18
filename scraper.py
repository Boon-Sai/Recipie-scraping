
from dotenv import load_dotenv
import os
import psycopg2
import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

# Load environment variables
load_dotenv()

# Database connection function
def get_connection():
    return psycopg2.connect(
        host=os.getenv("POSTGRES_HOST"),
        port=os.getenv("POSTGRES_PORT"),
        dbname=os.getenv("POSTGRES_DB"),
        user=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD")
    )

def scrape_recipe_page(recipe_url):
    """Scrape a single recipe page."""
    response = requests.get(recipe_url)
    if response.status_code != 200:
        return None

    soup = BeautifulSoup(response.text, 'html.parser')

    # Extract title
    title_tag = soup.find("h1", class_="headline heading-content")
    title = title_tag.get_text(strip=True) if title_tag else "No title"

    # Extract ingredients
    ingredients_tags = soup.select("span.ingredients-item-name")
    ingredients = [i.get_text(strip=True) for i in ingredients_tags]
    ingredients_text = ", ".join(ingredients)

    # Extract instructions
    instructions_tags = soup.select("li.subcontainer.instructions-section-item div.section-body")
    instructions = [i.get_text(strip=True) for i in instructions_tags]
    instructions_text = " ".join(instructions)

    return {
        "title": title,
        "ingredients": ingredients_text,
        "instructions": instructions_text,
        "url": recipe_url
    }

def scrape_recipes_list(list_url, max_recipes=5):
    """Scrape multiple recipes from a listing page."""
    response = requests.get(list_url)
    if response.status_code != 200:
        return []

    soup = BeautifulSoup(response.text, 'html.parser')
    recipe_links = [a['href'] for a in soup.select("a.mntl-card-list-items")]
    print(recipe_links)

    recipes = []
    for link in recipe_links[:max_recipes]:
        recipe = scrape_recipe_page(link)
        if recipe:
            recipes.append(recipe)
        time.sleep(1)  # polite scraping
    return recipes

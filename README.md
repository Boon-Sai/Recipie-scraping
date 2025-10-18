# Recipe Scraping Project

This project is designed to scrape recipe data from websites, process it, and store it in a PostgreSQL database for further analysis and use. It uses Python for scraping, a Dockerized PostgreSQL instance for data storage, and a Jupyter notebook for interactive development and exploration.

## Table of Contents
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Prerequisites](#prerequisites)
- [Setup and Installation](#setup-and-installation)
  - [1. Clone the Repository](#1-clone-the-repository)
  - [2. Configure Environment Variables](#2-configure-environment-variables)
  - [3. Set Up the Python Environment](#3-set-up-the-python-environment)
  - [4. Launch the PostgreSQL Database](#4-launch-the-postgresql-database)
  - [5. Test the Database Connection](#5-test-the-database-connection)
  - [6. Set Up the Database Schema](#6-set-up-the-database-schema)
- [Usage](#usage)
  - [Using the Jupyter Notebook (`main.ipynb`)](#using-the-jupyter-notebook-mainipynb)
  - [Using the Python Scraper (`scraper.py`)](#using-the-python-scraper-scraperpy)
- [Project Structure](#project-structure)

## Features
- **Web Scraping**: Extracts recipe details like title, ingredients, and instructions.
- **Data Persistence**: Stores scraped data in a robust PostgreSQL database.
- **Containerized Database**: Uses Docker and Docker Compose for easy and consistent database setup.
- **Interactive Exploration**: A Jupyter Notebook (`main.ipynb`) provides a step-by-step guide to the scraping and data insertion process.
- **Modular Code**: A dedicated Python script (`scraper.py`) for scraping logic.

## Tech Stack
- **Backend**: Python 3.10
- **Database**: PostgreSQL 15
- **Containerization**: Docker, Docker Compose
- **Python Libraries**:
  - `recipe-scrapers`: For easy scraping of recipe websites.
  - `requests` & `beautifulsoup4`: For manual HTTP requests and HTML parsing.
  - `psycopg2-binary`: For connecting to the PostgreSQL database.
  - `python-dotenv`: For managing environment variables.
  - `pandas`: For data manipulation and display in the notebook.
  - `jupyterlab`, `notebook`: For interactive development.

## Prerequisites
Before you begin, ensure you have the following installed on your system:
- **Python** (version 3.10 or higher)
- **Docker**
- **Docker Compose**

## Setup and Installation

Follow these steps to get the project up and running.

### 1. Clone the Repository
```bash
git clone <your-repository-url>
cd "Recipie scraping"
```

### 2. Configure Environment Variables
This project uses a `.env` file to manage sensitive information and environment-specific configurations.

Create a file named `.env` in the root of the project directory and add the following content. You can change the values if you wish, but these defaults will work with the provided `docker-compose.yml`.

```env
# PostgreSQL Database Configuration
POSTGRES_USER=myuser
POSTGRES_PASSWORD=mypassword
POSTGRES_DB=recipes_db
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
```

**Important**: The `docker-compose.yml` file is configured to read `POSTGRES_USER`, `POSTGRES_PASSWORD`, and `POSTGRES_DB` directly from this `.env` file when starting the database container.

### 3. Set Up the Python Environment
It is highly recommended to use a virtual environment to manage project dependencies.

```bash
# Create a virtual environment
python3 -m venv venv

# Activate the virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate

# Install the required Python packages
pip install -r requirements.txt
```

### 4. Launch the PostgreSQL Database
The project includes a `docker-compose.yml` file to easily set up and run the PostgreSQL database in a Docker container.

```bash
# Start the database container in detached mode
docker-compose up -d
```
This command will:
- Pull the `postgres:15` image if you don't have it.
- Create and run a container named `recipiescraping-db`.
- Set up the database, user, and password based on your `.env` file.
- Map port `5432` on your host to port `5432` in the container.
- Persist database data in the `./pgdata` directory.

You can verify that the container is running with:
```bash
docker ps
```
You should see `recipiescraping-db` in the list of running containers.

### 5. Test the Database Connection
A simple script, `test_connection.py`, is provided to verify that your Python environment can successfully connect to the database.

```bash
python test_connection.py
```
If the connection is successful, you will see the message: `Connected successfully!`

### 6. Set Up the Database Schema
This project contains two different database schemas. Choose the one that best fits your needs.

#### Option A: Simple Schema (from `main.ipynb`)
The Jupyter Notebook defines a simple, structured table for recipes. This is good for getting started quickly.

- **To create this schema**, run the second code cell in the `main.ipynb` notebook under the "Create Tables" section.
- **Structure**:
  ```sql
  CREATE TABLE recipes (
      id SERIAL PRIMARY KEY,
      title TEXT NOT NULL,
      ingredients TEXT NOT NULL,
      instructions TEXT NOT NULL,
      url TEXT UNIQUE,
      created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
  );
  ```

#### Option B: Advanced Schema (from `sql/schema.sql`)
The `sql/schema.sql` file defines a more flexible schema that stores raw HTML and uses a JSONB column for recipe data. This is more robust for handling varied data from different sources.

- **To create this schema**, first connect to the database using a `psql` shell:
  ```bash
  # The -it flag gives you an interactive terminal
  docker exec -it recipiescraping-db psql -U $POSTGRES_USER -d $POSTGRES_DB
  ```
  *Note: You may need to replace `$POSTGRES_USER` and `$POSTGRES_DB` with the actual values from your `.env` file if your shell doesn't expand them.*

- Inside the `psql` shell, you can create the tables by running the schema file. Since the file is not inside the container, you will need to copy its content and paste it into the `psql` prompt.

- **Structure**:
  ```sql
  CREATE TABLE recipes (
      id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
      url TEXT UNIQUE,
      domain TEXT,
      scraped_at TIMESTAMPTZ DEFAULT now(),
      raw_html TEXT,
      data JSONB
  );

  CREATE TABLE scrape_logs (
      id SERIAL PRIMARY KEY,
      url TEXT,
      status TEXT,
      message TEXT,
      logged_at TIMESTAMPTZ DEFAULT now()
  );
  ```

## Usage

### Using the Jupyter Notebook (`main.ipynb`)
The `main.ipynb` notebook is the best place to start. It provides an interactive, cell-by-cell walkthrough of the entire process:
1.  **Setup**: Imports libraries and connects to the database.
2.  **Table Creation**: Creates the simple schema (Option A).
3.  **Scraping**: Scrapes a predefined list of URLs from `allrecipes.com` using the `recipe-scrapers` library.
4.  **Data Insertion**: Inserts the scraped recipes into the database.
5.  **Querying**: Fetches the data from the database and displays it in a `pandas` DataFrame.

To run the notebook, start Jupyter Lab:
```bash
jupyter lab
```
Then, open `main.ipynb` and run the cells in order.

### Using the Python Scraper (`scraper.py`)
The `scraper.py` script contains functions for scraping recipe data using `requests` and `BeautifulSoup`. It is designed to be more manual than `recipe-scrapers`.

As of now, this script contains functions but does not have a main execution block. You can modify it to run as a standalone script. For example, you could add the following to the end of the file to scrape a list of recipes and print the results:

```python
if __name__ == "__main__":
    list_url = "https://www.allrecipes.com/recipes/76/appetizers-and-snacks/"
    scraped_recipes = scrape_recipes_list(list_url, max_recipes=3)
    
    # Here you would add code to insert scraped_recipes into the database
    
    for recipe in scraped_recipes:
        print(f"Title: {recipe['title']}\n")
```

## Project Structure
```
.
├── .env                  # Holds environment variables (you must create this)
├── .gitignore            # Files and directories ignored by Git
├── docker-compose.yml    # Defines the Docker services (PostgreSQL)
├── main.ipynb            # Jupyter Notebook for interactive scraping and analysis
├── requirements.txt      # Python dependencies
├── scraper.py            # Main Python script with scraping functions
├── test_connection.py    # Script to test the database connection
├── sql/
│   └── schema.sql        # Advanced PostgreSQL database schema
└── pgdata/               # (Generated) Directory for persistent PostgreSQL data
```
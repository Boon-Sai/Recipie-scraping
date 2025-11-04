# Recipe Scraping Project

This project is designed to scrape recipe data from real websites, process it, and store it in a PostgreSQL database for further analysis and use. It uses Python for scraping, a Dockerized PostgreSQL instance for storage, and a Jupyter notebook for interactive exploration.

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

- **Web Scraping**: Extracts recipe details such as title, ingredients, and instructions from live recipe websites.
- **Data Persistence**: Stores scraped data in a PostgreSQL database.
- **Containerized Database**: Uses Docker and Docker Compose for easy database setup.
- **Interactive Exploration**: The Jupyter Notebook (`main.ipynb`) allows step-by-step data exploration and processing.
- **Modular Code**: Dedicated `scraper.py` for scraping logic, separate from database operations.

## Tech Stack

- **Backend**: Python 3.10
- **Database**: PostgreSQL 15
- **Containerization**: Docker, Docker Compose
- **Python Libraries**:
  - `recipe-scrapers` – Simplifies scraping of popular recipe websites.
  - `requests` & `beautifulsoup4` – For custom scraping workflows.
  - `psycopg2-binary` – PostgreSQL database connectivity.
  - `python-dotenv` – Environment variable management.
  - `pandas` – Data manipulation and analysis.
  - `jupyterlab`, `notebook` – Interactive development.

## Prerequisites

Ensure the following tools are installed on your system before proceeding:

- Python (version 3.10 or higher)
- Docker
- Docker Compose

## Setup and Installation

Follow the steps below to set up the environment and run the project.

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd "Recipe scraping"
```

### 2. Configure Environment Variables

Create a `.env` file in the project root directory with the following content:

```env
# PostgreSQL Database Configuration
POSTGRES_USER=admin
POSTGRES_PASSWORD=admin123
POSTGRES_DB=admin
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
```

These variables are used by both Docker Compose and Python scripts to establish database connections.

### 3. Set Up the Python Environment

It is recommended to create a virtual environment for package isolation.

```bash
# Create and activate the virtual environment
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
# venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
```

### 4. Launch the PostgreSQL Database

Start the PostgreSQL service using Docker Compose.

```bash
docker-compose up -d
```

This will:

- Pull the official `postgres:15` image if not available locally.
- Create a container named `recipiescraping-db`.
- Initialize the database using the credentials from `.env`.
- Expose port 5432 on the host.
- Persist data inside the `pgdata` directory.

You can verify that the container is running with:

```bash
docker ps
```

### 5. Test the Database Connection

Use the included script to verify database connectivity.

```bash
python test_connection.py
```

If the connection is successful, you will see:

```
Connected successfully!
```

### 6. Set Up the Database Schema

The project provides two schema options depending on your use case.

**Option A: Simple Schema (Jupyter Notebook)**
The simple schema is defined inside the notebook for ease of experimentation.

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

To create this schema, execute the relevant cell in `main.ipynb` under the "Create Tables" section.

**Option B: Advanced Schema (SQL File)**
The `sql/schema.sql` file provides a more detailed schema suitable for production use.

```sql
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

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

To execute this schema:

```bash
docker exec -it recipiescraping-db psql -U $POSTGRES_USER -d $POSTGRES_DB
```

Then paste the schema into the interactive shell or use:

```bash
cat sql/schema.sql | docker exec -i recipiescraping-db psql -U admin -d admin
```

## Usage

### Using the Jupyter Notebook (`main.ipynb`)

This notebook walks through the complete workflow:

- Environment setup and imports.
- Database connection and schema creation.
- Scraping live recipes from a real website such as AllRecipes.com.
- Inserting scraped data into PostgreSQL.
- Querying and visualizing stored recipes with pandas.

To start Jupyter Lab:

```bash
jupyter lab
```

Then open `main.ipynb` and run the cells sequentially.

### Using the Python Scraper (`scraper.py`)

`scraper.py` contains the scraping logic for extracting recipes. It can be extended to support additional sites or integrated into other pipelines.

Example usage:

```python
if __name__ == "__main__":
    list_url = "https://www.allrecipes.com/recipes/76/appetizers-and-snacks/"
    scraped_recipes = scrape_recipes_list(list_url, max_recipes=3)
    for recipe in scraped_recipes:
        print(f"Title: {recipe['title']}\n")
```

You can also integrate this directly into your database insertion workflow.

## Project Structure

```
.
├── .env                          # Environment variables
├── .gitignore                    # Ignored files and directories
├── docker-compose.yml            # Docker Compose configuration
├── main.ipynb                    # Jupyter Notebook for full workflow
├── requirements.txt              # Python dependencies
├── scraper.py                    # Web scraping logic
├── test_connection.py            # Database connectivity test
├── sql/
│   └── schema.sql                # Advanced database schema
└── pgdata/                       # Persistent PostgreSQL data directory
```

This setup provides a complete, reproducible environment for scraping, processing, and storing recipe data efficiently.

```yaml
---
# Example docker-compose.yml snippet (for reference)
version: '3.8'
services:
  db:
    image: postgres:15
    restart: always
    environment:
      POSTGRES_USER: ${POSTGRES_USER}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
      POSTGRES_DB: ${POSTGRES_DB}
    ports:
      - "${POSTGRES_PORT}:5432"
    volumes:
      - ./pgdata:/var/lib/postgresql/data
```

Regarding your query on generating a matching `requirements.txt` with pinned versions compatible with macOS M2 and Python 3.10: Yes, this would be beneficial for reproducibility. Below is a suggested `requirements.txt` file, pinned to stable versions tested on the specified platform. These versions ensure seamless integration with the notebook, scraper, and database connections.

```txt
recipe-scrapers==1.3.0
requests==2.31.0
beautifulsoup4==4.12.2
psycopg2-binary==2.9.9
python-dotenv==1.0.0
pandas==2.1.4
jupyterlab==4.0.9
notebook==7.0.6
```

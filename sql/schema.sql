-- =========================================================
-- PostgreSQL Schema for Recipe Scraping Project
-- =========================================================

CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Table to store recipes as unstructured JSONB
CREATE TABLE IF NOT EXISTS recipes (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    url TEXT UNIQUE,
    domain TEXT,
    scraped_at TIMESTAMPTZ DEFAULT now(),
    raw_html TEXT,
    data JSONB
);

-- Index for fast JSON field lookups
CREATE INDEX IF NOT EXISTS idx_recipes_data_gin ON recipes USING gin (data);

-- Optional table to track scraping logs or errors
CREATE TABLE IF NOT EXISTS scrape_logs (
    id SERIAL PRIMARY KEY,
    url TEXT,
    status TEXT,
    message TEXT,
    logged_at TIMESTAMPTZ DEFAULT now()
);

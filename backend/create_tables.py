import psycopg2
import os

DATABASE_URL = "postgresql://postgres:postgres@localhost:5432/haha_intel"

CREATE_TABLES_SQL = """
-- Users table
CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    username VARCHAR,
    email VARCHAR,
    hashed_password VARCHAR,
    is_active BOOLEAN,
    is_admin BOOLEAN,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE
);
CREATE INDEX IF NOT EXISTS ix_users_email ON users(email);
CREATE INDEX IF NOT EXISTS ix_users_id ON users(id);
CREATE UNIQUE INDEX IF NOT EXISTS ix_users_username ON users(username);

-- Competitors table
CREATE TABLE IF NOT EXISTS competitors (
    id SERIAL PRIMARY KEY,
    name VARCHAR,
    region VARCHAR,
    website VARCHAR,
    description TEXT,
    logo_url VARCHAR,
    is_active BOOLEAN,
    strengths JSONB,
    weaknesses JSONB,
    opportunities JSONB,
    threats JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE
);
CREATE INDEX IF NOT EXISTS ix_competitors_id ON competitors(id);
CREATE INDEX IF NOT EXISTS ix_competitors_name ON competitors(name);
CREATE INDEX IF NOT EXISTS ix_competitors_region ON competitors(region);

-- Crawler tasks table
CREATE TABLE IF NOT EXISTS crawler_tasks (
    id SERIAL PRIMARY KEY,
    task_name VARCHAR,
    task_type VARCHAR,
    target_url VARCHAR,
    target_platform VARCHAR,
    target_region VARCHAR,
    status VARCHAR,
    progress FLOAT,
    items_crawled INTEGER,
    items_saved INTEGER,
    error_message TEXT,
    schedule_type VARCHAR,
    cron_expression VARCHAR,
    logs JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    started_at TIMESTAMP,
    completed_at TIMESTAMP,
    next_run_at TIMESTAMP
);
CREATE INDEX IF NOT EXISTS ix_crawler_tasks_id ON crawler_tasks(id);

-- Market intelligences table
CREATE TABLE IF NOT EXISTS market_intelligences (
    id SERIAL PRIMARY KEY,
    region VARCHAR,
    title VARCHAR,
    content TEXT,
    source_url VARCHAR,
    source_type VARCHAR,
    data_date TIMESTAMP,
    raw_data JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
CREATE INDEX IF NOT EXISTS ix_market_intelligences_id ON market_intelligences(id);
CREATE INDEX IF NOT EXISTS ix_market_intelligences_region ON market_intelligences(region);

-- Sentiment data table
CREATE TABLE IF NOT EXISTS sentiment_data (
    id SERIAL PRIMARY KEY,
    platform VARCHAR,
    region VARCHAR,
    content TEXT,
    author VARCHAR,
    post_url VARCHAR,
    post_date TIMESTAMP,
    engagement_score FLOAT,
    raw_data JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
CREATE INDEX IF NOT EXISTS ix_sentiment_data_id ON sentiment_data(id);
CREATE INDEX IF NOT EXISTS ix_sentiment_data_platform ON sentiment_data(platform);
CREATE INDEX IF NOT EXISTS ix_sentiment_data_region ON sentiment_data(region);

-- Battle cards table
CREATE TABLE IF NOT EXISTS battle_cards (
    id SERIAL PRIMARY KEY,
    title VARCHAR,
    target_competitor VARCHAR,
    target_region VARCHAR,
    haha_product VARCHAR,
    comparison_dimensions JSONB,
    haha_advantages JSONB,
    haha_disadvantages JSONB,
    competitor_advantages JSONB,
    competitor_disadvantages JSONB,
    advantage_scripts JSONB,
    weakness_responses JSONB,
    product_optimization TEXT,
    next_gen_definition TEXT,
    swot_data JSONB,
    radar_data JSONB,
    created_by INTEGER REFERENCES users(id),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE
);
CREATE INDEX IF NOT EXISTS ix_battle_cards_id ON battle_cards(id);
CREATE INDEX IF NOT EXISTS ix_battle_cards_target_competitor ON battle_cards(target_competitor);
CREATE INDEX IF NOT EXISTS ix_battle_cards_target_region ON battle_cards(target_region);

-- Competitor changes table
CREATE TABLE IF NOT EXISTS competitor_changes (
    id SERIAL PRIMARY KEY,
    competitor_id INTEGER REFERENCES competitors(id),
    change_type VARCHAR,
    field_name VARCHAR,
    old_value TEXT,
    new_value TEXT,
    source_url VARCHAR,
    detected_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    is_read BOOLEAN
);
CREATE INDEX IF NOT EXISTS ix_competitor_changes_id ON competitor_changes(id);

-- Competitor products table
CREATE TABLE IF NOT EXISTS competitor_products (
    id SERIAL PRIMARY KEY,
    competitor_id INTEGER REFERENCES competitors(id),
    name VARCHAR,
    model_number VARCHAR,
    category VARCHAR,
    specifications JSONB,
    pricing JSONB,
    product_url VARCHAR,
    image_urls JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE
);
CREATE INDEX IF NOT EXISTS ix_competitor_products_id ON competitor_products(id);

-- Knowledge documents table
CREATE TABLE IF NOT EXISTS knowledge_documents (
    id SERIAL PRIMARY KEY,
    title VARCHAR,
    file_path VARCHAR,
    file_type VARCHAR,
    file_size INTEGER,
    source VARCHAR,
    category VARCHAR,
    tags JSONB,
    is_processed INTEGER,
    processed_at TIMESTAMP,
    summary TEXT,
    uploaded_by INTEGER REFERENCES users(id),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
CREATE INDEX IF NOT EXISTS ix_knowledge_documents_id ON knowledge_documents(id);

-- Market reports table
CREATE TABLE IF NOT EXISTS market_reports (
    id SERIAL PRIMARY KEY,
    intelligence_id INTEGER REFERENCES market_intelligences(id),
    region VARCHAR,
    ai_model VARCHAR,
    prompt_template TEXT,
    trend_analysis TEXT,
    action_recommendations TEXT,
    risk_assessment TEXT,
    opportunities TEXT,
    findings JSONB,
    optimization TEXT,
    next_gen_definition TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
CREATE INDEX IF NOT EXISTS ix_market_reports_id ON market_reports(id);
CREATE INDEX IF NOT EXISTS ix_market_reports_region ON market_reports(region);

-- Sentiment analyses table
CREATE TABLE IF NOT EXISTS sentiment_analyses (
    id SERIAL PRIMARY KEY,
    sentiment_data_id INTEGER REFERENCES sentiment_data(id),
    aspect_scores JSONB,
    overall_sentiment FLOAT,
    mentioned_brands JSONB,
    mentioned_products JSONB,
    summary TEXT,
    comparison_insights TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
CREATE INDEX IF NOT EXISTS ix_sentiment_analyses_id ON sentiment_analyses(id);

-- Knowledge chunks table
CREATE TABLE IF NOT EXISTS knowledge_chunks (
    id SERIAL PRIMARY KEY,
    document_id INTEGER REFERENCES knowledge_documents(id),
    content TEXT,
    chunk_index INTEGER,
    embedding JSONB,
    meta_info JSONB
);
CREATE INDEX IF NOT EXISTS ix_knowledge_chunks_id ON knowledge_chunks(id);

-- Product comparisons table
CREATE TABLE IF NOT EXISTS product_comparisons (
    id SERIAL PRIMARY KEY,
    battle_card_id INTEGER REFERENCES battle_cards(id),
    dimension VARCHAR,
    haha_value VARCHAR,
    competitor_value VARCHAR,
    haha_score FLOAT,
    competitor_score FLOAT,
    winner VARCHAR,
    notes TEXT
);
CREATE INDEX IF NOT EXISTS ix_product_comparisons_id ON product_comparisons(id);

-- Alembic version table
CREATE TABLE IF NOT EXISTS alembic_version (
    version_num VARCHAR(32) NOT NULL PRIMARY KEY
);
INSERT INTO alembic_version (version_num) VALUES ('add_indexes') ON CONFLICT DO NOTHING;
"""

def init_database():
    print("Connecting to PostgreSQL...")
    conn = psycopg2.connect(DATABASE_URL)
    conn.autocommit = True
    cursor = conn.cursor()
    
    print("Creating tables...")
    cursor.execute(CREATE_TABLES_SQL)
    print("Tables created successfully!")
    
    cursor.close()
    conn.close()
    print("Database initialization complete!")

if __name__ == "__main__":
    init_database()

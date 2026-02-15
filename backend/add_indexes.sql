-- Performance indexes for HAHA Market Intelligence System

-- Competitor indexes
CREATE INDEX IF NOT EXISTS ix_competitors_name_region ON competitors(name, region);
CREATE INDEX IF NOT EXISTS ix_competitors_is_active ON competitors(is_active);

-- Competitor products indexes
CREATE INDEX IF NOT EXISTS ix_competitor_products_competitor_id ON competitor_products(competitor_id);
CREATE INDEX IF NOT EXISTS ix_competitor_products_name ON competitor_products(name);

-- Competitor changes indexes
CREATE INDEX IF NOT EXISTS ix_competitor_changes_competitor_id ON competitor_changes(competitor_id);
CREATE INDEX IF NOT EXISTS ix_competitor_changes_detected_at ON competitor_changes(detected_at);

-- Market intelligence indexes
CREATE INDEX IF NOT EXISTS ix_market_intelligences_region_type ON market_intelligences(region, source_type);
CREATE INDEX IF NOT EXISTS ix_market_intelligences_created_at ON market_intelligences(created_at);

-- Sentiment data indexes
CREATE INDEX IF NOT EXISTS ix_sentiment_data_platform_region ON sentiment_data(platform, region);
CREATE INDEX IF NOT EXISTS ix_sentiment_data_created_at ON sentiment_data(created_at);

-- Crawler tasks indexes
CREATE INDEX IF NOT EXISTS ix_crawler_tasks_status ON crawler_tasks(status);
CREATE INDEX IF NOT EXISTS ix_crawler_tasks_created_at ON crawler_tasks(created_at);

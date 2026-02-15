-- Insert competitors
INSERT INTO competitors (name, region, website, description, is_active, strengths, weaknesses, opportunities, threats, created_at, updated_at) VALUES
('Micromart', 'North America', 'https://micromart.com', 'Leading smart vending machine provider in North America', true, '["Tech Leader", "High Market Share"]', '["High Price", "Slow Support"]', '["AI Integration", "Market Expansion"]', '["New Competitors", "Price Wars"]', NOW(), NOW()),
('365', 'Europe', 'https://365retail.com', 'European unmanned retail solutions provider', true, '["Rich Products", "Europe Leader"]', '["Less Innovation", "Traditional Channel"]', '["Sustainability Trend", "Digital Transformation"]', '["Regulatory Changes", "Economic Uncertainty"]', NOW(), NOW()),
('vendera', 'ANZ', 'https://vendera.com.au', 'Australian vending machine company', true, '["Local Service", "Good Value"]', '["Small Scale", "Average Tech"]', '["Regional Growth", "Tourism Recovery"]', '["Supply Chain Issues", "Competition"]', NOW(), NOW()),
('sandstar', 'Japan Korea', 'https://sandstar.jp', 'AI-powered retail technology company', true, '["Strong AI", "Good UX"]', '["Limited Market", "Slow Expansion"]', '["Global AI Trend", "Smart City Projects"]', '["Talent Shortage", "IP Risks"]', NOW(), NOW()),
('Qingo', 'Southeast Asia', 'https://qingo.sg', 'Singapore-based smart retail startup', true, '["High Localization", "Affordable"]', '["Low Brand Awareness", "Simple Features"]', '["SEA Growth", "Mobile Payment Boom"]', '["Regulatory Hurdles", "Funding Challenges"]', NOW(), NOW());

-- Insert market intelligence
INSERT INTO market_intelligences (title, content, region, source_type, source_url, created_at) VALUES
('North America Smart Retail Growth', 'Smart retail market in North America expected to grow 15% annually over next 5 years.', 'North America', 'news', 'https://example.com/report1', NOW()),
('Europe Unmanned Retail Policy Update', 'EU releases new regulations requiring accessibility features for all smart retail devices.', 'Europe', 'policy', 'https://example.com/policy1', NOW()),
('Micromart New Product Launch', 'Micromart announces new AI-powered vending machine with vision recognition.', 'North America', 'competitor', 'https://example.com/news1', NOW()),
('Southeast Asia Mobile Payment Growth', 'Mobile payment adoption accelerating in Southeast Asia, creating opportunities for smart retail.', 'Southeast Asia', 'news', 'https://example.com/report2', NOW()),
('Japan Korea AI Retail Breakthrough', 'Japan and Korea achieve 99.5% accuracy in facial recognition for retail applications.', 'Japan Korea', 'news', 'https://example.com/news2', NOW());

-- Insert sentiment data
INSERT INTO sentiment_data (platform, region, content, author, post_url, engagement_score, created_at) VALUES
('Instagram', 'North America', 'Just tried the new Micromart vending machine. The AI recognition is amazing! #SmartRetail', 'user_john', 'https://instagram.com/p/1', 150, NOW()),
('Facebook', 'Europe', 'The 365 smart cabinet near my office is so convenient. Love the contactless payment!', 'sarah_eu', 'https://facebook.com/post/1', 89, NOW()),
('TikTok', 'Southeast Asia', 'Qingo vending machine in Singapore - super affordable and easy to use!', 'tiktok_user', 'https://tiktok.com/@user/video/1', 2500, NOW()),
('Google News', 'North America', 'Smart retail market continues to grow with new innovations.', 'news_aggregator', 'https://news.google.com/article/1', 45, NOW());

-- Insert users
INSERT INTO users (username, email, hashed_password, is_active, is_admin, created_at) VALUES
('admin', 'admin@haha.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.qO.1BoWBPfGK2e', true, true, NOW()),
('analyst', 'analyst@haha.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.qO.1BoWBPfGK2e', true, false, NOW());

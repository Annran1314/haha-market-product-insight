"""add performance indexes

Revision ID: add_indexes
Revises: 
Create Date: 2025-02-16

"""
from alembic import op
import sqlalchemy as sa


revision = 'add_indexes'
down_revision = '84640116520a'
branch_labels = None
depends_on = None


def upgrade():
    # Competitor indexes
    op.create_index('ix_competitors_name_region', 'competitors', ['name', 'region'], unique=False)
    op.create_index('ix_competitors_is_active', 'competitors', ['is_active'], unique=False)
    
    # Competitor products indexes
    op.create_index('ix_competitor_products_competitor_id', 'competitor_products', ['competitor_id'], unique=False)
    op.create_index('ix_competitor_products_name', 'competitor_products', ['name'], unique=False)
    op.create_index('ix_competitor_products_category', 'competitor_products', ['category'], unique=False)
    
    # Competitor changes indexes
    op.create_index('ix_competitor_changes_competitor_id', 'competitor_changes', ['competitor_id'], unique=False)
    op.create_index('ix_competitor_changes_change_type', 'competitor_changes', ['change_type'], unique=False)
    op.create_index('ix_competitor_changes_detected_at', 'competitor_changes', ['detected_at'], unique=False)
    op.create_index('ix_competitor_changes_is_read', 'competitor_changes', ['is_read'], unique=False)
    
    # Market intelligence indexes
    op.create_index('ix_market_intelligences_region_type', 'market_intelligences', ['region', 'source_type'], unique=False)
    op.create_index('ix_market_intelligences_created_at', 'market_intelligences', ['created_at'], unique=False)
    op.create_index('ix_market_intelligences_source_type', 'market_intelligences', ['source_type'], unique=False)
    
    # Market reports indexes
    op.create_index('ix_market_reports_intelligence_id', 'market_reports', ['intelligence_id'], unique=False)
    op.create_index('ix_market_reports_region', 'market_reports', ['region'], unique=False)
    op.create_index('ix_market_reports_ai_model', 'market_reports', ['ai_model'], unique=False)
    op.create_index('ix_market_reports_created_at', 'market_reports', ['created_at'], unique=False)
    
    # Sentiment data indexes
    op.create_index('ix_sentiment_data_platform_region', 'sentiment_data', ['platform', 'region'], unique=False)
    op.create_index('ix_sentiment_data_created_at', 'sentiment_data', ['created_at'], unique=False)
    op.create_index('ix_sentiment_data_engagement_score', 'sentiment_data', ['engagement_score'], unique=False)
    
    # Sentiment analysis indexes
    op.create_index('ix_sentiment_analyses_sentiment_data_id', 'sentiment_analyses', ['sentiment_data_id'], unique=False)
    op.create_index('ix_sentiment_analyses_overall_sentiment', 'sentiment_analyses', ['overall_sentiment'], unique=False)
    
    # Crawler tasks indexes
    op.create_index('ix_crawler_tasks_task_type', 'crawler_tasks', ['task_type'], unique=False)
    op.create_index('ix_crawler_tasks_status', 'crawler_tasks', ['status'], unique=False)
    op.create_index('ix_crawler_tasks_created_at', 'crawler_tasks', ['created_at'], unique=False)
    
    # Knowledge documents indexes
    op.create_index('ix_knowledge_documents_category', 'knowledge_documents', ['category'], unique=False)
    op.create_index('ix_knowledge_documents_is_processed', 'knowledge_documents', ['is_processed'], unique=False)
    op.create_index('ix_knowledge_documents_created_at', 'knowledge_documents', ['created_at'], unique=False)
    
    # Battle cards indexes
    op.create_index('ix_battle_cards_target_competitor', 'battle_cards', ['target_competitor'], unique=False)
    op.create_index('ix_battle_cards_target_region', 'battle_cards', ['target_region'], unique=False)
    op.create_index('ix_battle_cards_created_at', 'battle_cards', ['created_at'], unique=False)
    
    # Users indexes
    op.create_index('ix_users_username_unique', 'users', ['username'], unique=True)
    op.create_index('ix_users_email_unique', 'users', ['email'], unique=True)
    op.create_index('ix_users_is_active', 'users', ['is_active'], unique=False)


def downgrade():
    # Competitor indexes
    op.drop_index('ix_competitors_name_region', 'competitors')
    op.drop_index('ix_competitors_is_active', 'competitors')
    
    # Competitor products indexes
    op.drop_index('ix_competitor_products_competitor_id', 'competitor_products')
    op.drop_index('ix_competitor_products_name', 'competitor_products')
    op.drop_index('ix_competitor_products_category', 'competitor_products')
    
    # Competitor changes indexes
    op.drop_index('ix_competitor_changes_competitor_id', 'competitor_changes')
    op.drop_index('ix_competitor_changes_change_type', 'competitor_changes')
    op.drop_index('ix_competitor_changes_detected_at', 'competitor_changes')
    op.drop_index('ix_competitor_changes_is_read', 'competitor_changes')
    
    # Market intelligence indexes
    op.drop_index('ix_market_intelligences_region_type', 'market_intelligences')
    op.drop_index('ix_market_intelligences_created_at', 'market_intelligences')
    op.drop_index('ix_market_intelligences_source_type', 'market_intelligences')
    
    # Market reports indexes
    op.drop_index('ix_market_reports_intelligence_id', 'market_reports')
    op.drop_index('ix_market_reports_region', 'market_reports')
    op.drop_index('ix_market_reports_ai_model', 'market_reports')
    op.drop_index('ix_market_reports_created_at', 'market_reports')
    
    # Sentiment data indexes
    op.drop_index('ix_sentiment_data_platform_region', 'sentiment_data')
    op.drop_index('ix_sentiment_data_created_at', 'sentiment_data')
    op.drop_index('ix_sentiment_data_engagement_score', 'sentiment_data')
    
    # Sentiment analysis indexes
    op.drop_index('ix_sentiment_analyses_sentiment_data_id', 'sentiment_analyses')
    op.drop_index('ix_sentiment_analyses_overall_sentiment', 'sentiment_analyses')
    
    # Crawler tasks indexes
    op.drop_index('ix_crawler_tasks_task_type', 'crawler_tasks')
    op.drop_index('ix_crawler_tasks_status', 'crawler_tasks')
    op.drop_index('ix_crawler_tasks_created_at', 'crawler_tasks')
    
    # Knowledge documents indexes
    op.drop_index('ix_knowledge_documents_category', 'knowledge_documents')
    op.drop_index('ix_knowledge_documents_is_processed', 'knowledge_documents')
    op.drop_index('ix_knowledge_documents_created_at', 'knowledge_documents')
    
    # Battle cards indexes
    op.drop_index('ix_battle_cards_target_competitor', 'battle_cards')
    op.drop_index('ix_battle_cards_target_region', 'battle_cards')
    op.drop_index('ix_battle_cards_created_at', 'battle_cards')
    
    # Users indexes
    op.drop_index('ix_users_username_unique', 'users')
    op.drop_index('ix_users_email_unique', 'users')
    op.drop_index('ix_users_is_active', 'users')

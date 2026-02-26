import psycopg
import os
import traceback

print("开始 PostgreSQL 数据导入...")

DATABASE_URL = os.environ.get("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/haha_intel")

def execute_sql_file(cursor, file_path):
    print(f"\n执行文件: {file_path}")
    if not os.path.exists(file_path):
        print(f"文件不存在: {file_path}")
        return False
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            sql = f.read()
        print(f"读取文件成功，大小: {len(sql)} 字符")
        
        cursor.execute(sql)
        print(f"执行成功")
        return True
    except Exception as e:
        print(f"执行失败: {e}")
        return False

init_data_dir = os.path.join(os.path.dirname(__file__), 'init_data')
print(f"初始化数据目录: {init_data_dir}")

sql_files = [
    'users.sql',
    'competitors.sql',
    'market_intelligence.sql',
    'sentiment_data.sql',
    'battle_cards.sql',
    'knowledge_base.sql',
    'crawler_tasks.sql',
]

try:
    conn = psycopg.connect(DATABASE_URL)
    conn.autocommit = False
    cursor = conn.cursor()
    print("数据库连接成功")
    
    for sql_file in sql_files:
        file_path = os.path.join(init_data_dir, sql_file)
        success = execute_sql_file(cursor, file_path)
        if success:
            conn.commit()
            print(f"{sql_file} 事务提交成功")
        else:
            conn.rollback()
            print(f"{sql_file} 事务回滚")
    
    print("\n验证数据导入结果:")
    validation_queries = [
        ('用户数量', 'SELECT COUNT(*) FROM users'),
        ('竞品数量', 'SELECT COUNT(*) FROM competitors'),
        ('竞品产品数量', 'SELECT COUNT(*) FROM competitor_products'),
        ('竞品变更数量', 'SELECT COUNT(*) FROM competitor_changes'),
        ('市场情报数量', 'SELECT COUNT(*) FROM market_intelligences'),
        ('市场报告数量', 'SELECT COUNT(*) FROM market_reports'),
        ('舆情数据数量', 'SELECT COUNT(*) FROM sentiment_data'),
        ('情感分析数量', 'SELECT COUNT(*) FROM sentiment_analyses'),
        ('销售对垒卡片数量', 'SELECT COUNT(*) FROM battle_cards'),
        ('产品对比数量', 'SELECT COUNT(*) FROM product_comparisons'),
        ('知识文档数量', 'SELECT COUNT(*) FROM knowledge_documents'),
        ('知识分块数量', 'SELECT COUNT(*) FROM knowledge_chunks'),
        ('爬虫任务数量', 'SELECT COUNT(*) FROM crawler_tasks'),
    ]
    
    for table_name, query in validation_queries:
        try:
            cursor.execute(query)
            count = cursor.fetchone()[0]
            print(f"{table_name}: {count}")
        except Exception as e:
            print(f"查询 {table_name} 时出错: {e}")
    
    conn.close()
    print("\n数据库连接关闭成功")
    
except Exception as e:
    print(f"数据库操作失败: {e}")
    traceback.print_exc()

print("\n数据导入完成！")

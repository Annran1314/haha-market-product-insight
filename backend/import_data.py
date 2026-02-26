import sqlite3
import os
import traceback

print("开始数据导入...")

# 获取数据库文件路径
db_path = os.path.join(os.path.dirname(__file__), 'haha_intel.db')
print(f"数据库路径: {db_path}")

# 连接到数据库
try:
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    print("数据库连接成功")
except Exception as e:
    print(f"数据库连接失败: {e}")
    traceback.print_exc()
    exit(1)

# 禁用外键约束
try:
    cursor.execute('PRAGMA foreign_keys = OFF')
    print("禁用外键约束成功")
except Exception as e:
    print(f"禁用外键约束失败: {e}")
    traceback.print_exc()

# 执行初始化文件
def execute_sql_file(file_path):
    print(f"\n执行文件: {file_path}")
    if not os.path.exists(file_path):
        print(f"文件不存在: {file_path}")
        return
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            sql = f.read()
        print(f"读取文件成功，大小: {len(sql)} 字符")
        
        # 分割 SQL 语句并执行
        statements = sql.split(';')
        print(f"分割出 {len(statements)} 个 SQL 语句")
        
        executed = 0
        for statement in statements:
            statement = statement.strip()
            if statement:
                try:
                    cursor.execute(statement)
                    executed += 1
                except Exception as e:
                    print(f"执行语句时出错: {statement[:100]}...\n错误: {e}")
        print(f"成功执行 {executed} 个 SQL 语句")
    except Exception as e:
        print(f"处理文件时出错: {e}")
        traceback.print_exc()

# 执行顺序：用户 → 竞品 → 市场情报 → 舆情 → 销售对垒卡片 → 知识库 → 爬虫任务
init_data_dir = os.path.join(os.path.dirname(__file__), 'init_data')
print(f"初始化数据目录: {init_data_dir}")

# 1. 用户数据
execute_sql_file(os.path.join(init_data_dir, 'users.sql'))

# 2. 竞品和产品数据
execute_sql_file(os.path.join(init_data_dir, 'competitors.sql'))

# 3. 市场情报和报告数据
execute_sql_file(os.path.join(init_data_dir, 'market_intelligence.sql'))

# 4. 舆情数据和情感分析
execute_sql_file(os.path.join(init_data_dir, 'sentiment_data.sql'))

# 5. 销售对垒卡片和产品对比
execute_sql_file(os.path.join(init_data_dir, 'battle_cards.sql'))

# 6. 知识库数据
execute_sql_file(os.path.join(init_data_dir, 'knowledge_base.sql'))

# 7. 爬虫任务数据
execute_sql_file(os.path.join(init_data_dir, 'crawler_tasks.sql'))

# 恢复外键约束
try:
    cursor.execute('PRAGMA foreign_keys = ON')
    print("\n恢复外键约束成功")
except Exception as e:
    print(f"恢复外键约束失败: {e}")

# 验证总数据量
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

# 提交事务并关闭连接
try:
    conn.commit()
    print("\n事务提交成功")
except Exception as e:
    print(f"事务提交失败: {e}")
    traceback.print_exc()

try:
    conn.close()
    print("数据库连接关闭成功")
except Exception as e:
    print(f"数据库连接关闭失败: {e}")

print("\n数据导入完成！")

import sqlite3
import os

def init_db():
    """初始化数据库，创建健康数据表和对话日志表"""
    if not os.path.exists('data'):
        os.makedirs('data')
    
    conn = sqlite3.connect('data/elder_care.db')
    cursor = conn.cursor()
    
    # 1. 健康数据表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS health_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            heart_rate INTEGER,
            blood_pressure TEXT,
            blood_sugar REAL
        )
    ''')
    
    # 2. 对话日志表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS chat_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            user_input TEXT,
            bot_response TEXT
        )
    ''')
    
    conn.commit()
    conn.close()
    print("数据库初始化成功，位置：data/elder_care.db")

def save_health_record(ts, hr, bp, bs):
    """【关键：补上这个函数】将单条健康数据存入数据库"""
    conn = sqlite3.connect('data/elder_care.db')
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO health_data (timestamp, heart_rate, blood_pressure, blood_sugar)
        VALUES (?, ?, ?, ?)
    ''', (ts, hr, bp, bs))
    conn.commit()
    conn.close()
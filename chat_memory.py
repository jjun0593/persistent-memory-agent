from shelve import DbfilenameShelf
import sqlite3
import shutil
import os
from sqlite3 import dbapi2
from turtle import back

DB_FILE = "chat_memory.db"

#테이블 자동 생성
def create_table():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("""
    CREATE TABLE IF NOT EXISTS chat_memory(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        sender TEXT,
        message TEXT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)
    conn.commit()
    conn.close()
    print("✅ Table ready.")

#메세지 추가 + 커밋 후 자동 백업
def add_message(sender, message):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("INSERT INTO chat_memory (sender, message) VALUES (?, ?)", (sender, message))
    conn.commit()
    conn.close()

    safe_backup(DB_FILE)  # ✅ 메시지 저장 후 백업
    print(f"💾 Message saved and backed up: {sender} - {message}")

#✅ 전체 메세지 조회
def get_all_messages():
    conn= sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("SELECT sender, message, timestamp FROM chat_memory")
    rows = c.fetchall()
    conn.close()
    return rows

#✅ 전체 메세지 삭제 (백업 포함)
def clear_messages():
    safe_backup(DB_FILE)
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("DELETE FROM chat_memory")
    conn.commit()
    conn.close()
    print("✅  All messages cleared and backup created.")

# DB 파일 백업 .bak 생성
def safe_backup(db_path = DB_FILE):
    if os.path.exists(db_path):
        backup = db_path + '.bak'
        shutil.copy(db_path, backup)
        print(f"🗂️ Database safely backed up as {backup}")

import sqlite3
from pathlib import Path

DB_FOLDER = Path(__file__).parent / "database"
DB_FOLDER.mkdir(exist_ok=True)
DB_PATH = DB_FOLDER / "instagram.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def create_table():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS captions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            caption TEXT NOT NULL,
            category TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()


def save_caption(title, caption, category):
    conn = get_connection()
    conn.execute(
        "INSERT INTO captions (title, caption, category) VALUES (?, ?, ?)",
        (title, caption, category)
    )
    conn.commit()
    conn.close()


def get_captions():
    conn = get_connection()
    data = conn.execute(
        "SELECT * FROM captions ORDER BY id DESC"
    ).fetchall()
    conn.close()
    return data


def update_caption(caption_id, title, caption, category):
    conn = get_connection()
    conn.execute("""
        UPDATE captions SET title=?, caption=?, category=?
        WHERE id=?
    """, (title, caption, category, caption_id))
    conn.commit()
    conn.close()


def delete_caption(caption_id):
    conn = get_connection()
    conn.execute("DELETE FROM captions WHERE id=?", (caption_id,))
    conn.commit()
    conn.close()


def search_captions(keyword):
    conn = get_connection()
    data = conn.execute("""
        SELECT * FROM captions
        WHERE title LIKE ? OR caption LIKE ? OR category LIKE ?
        ORDER BY id DESC
    """, (f"%{keyword}%", f"%{keyword}%", f"%{keyword}%")).fetchall()
    conn.close()
    return data


def create_hashtag_table():
    conn = get_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS hashtags (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category TEXT NOT NULL,
            tags TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()


def save_hashtags(category, tags):
    conn = get_connection()
    conn.execute(
        "INSERT INTO hashtags (category, tags) VALUES (?, ?)",
        (category, tags)
    )
    conn.commit()
    conn.close()


def get_hashtags():
    conn = get_connection()
    data = conn.execute(
        "SELECT * FROM hashtags ORDER BY id DESC"
    ).fetchall()
    conn.close()
    return data


def search_hashtags(keyword):
    conn = get_connection()
    data = conn.execute("""
        SELECT * FROM hashtags
        WHERE category LIKE ? OR tags LIKE ?
        ORDER BY id DESC
    """, (f"%{keyword}%", f"%{keyword}%")).fetchall()
    conn.close()
    return data


def delete_hashtags(hashtag_id):
    conn = get_connection()
    conn.execute("DELETE FROM hashtags WHERE id=?", (hashtag_id,))
    conn.commit()
    conn.close()


def create_schedule_table():
    conn = get_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS scheduled_posts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            caption TEXT NOT NULL,
            scheduled_date TEXT NOT NULL,
            scheduled_time TEXT NOT NULL,
            media_path TEXT,
            status TEXT DEFAULT 'Scheduled',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()


def save_scheduled_post(title, caption, date, time, media_path=""):
    conn = get_connection()
    conn.execute("""
        INSERT INTO scheduled_posts
        (title, caption, scheduled_date, scheduled_time, media_path)
        VALUES (?, ?, ?, ?, ?)
    """, (title, caption, date, time, media_path))
    conn.commit()
    conn.close()


def get_scheduled_posts():
    conn = get_connection()
    data = conn.execute("""
        SELECT * FROM scheduled_posts
        ORDER BY scheduled_date ASC, scheduled_time ASC
    """).fetchall()
    conn.close()
    return data


def delete_scheduled_post(post_id):
    conn = get_connection()
    conn.execute("DELETE FROM scheduled_posts WHERE id=?", (post_id,))
    conn.commit()
    conn.close()


def update_scheduled_post(post_id, title, caption, date, time, media_path=""):
    conn = get_connection()
    conn.execute("""
        UPDATE scheduled_posts
        SET title=?, caption=?, scheduled_date=?, scheduled_time=?, media_path=?
        WHERE id=?
    """, (title, caption, date, time, media_path, post_id))
    conn.commit()
    conn.close()


def create_engagement_table():
    conn = get_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS engagement_tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task_title TEXT NOT NULL,
            description TEXT,
            task_date TEXT NOT NULL,
            status TEXT DEFAULT 'Pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()


def save_engagement_task(title, description, task_date):
    conn = get_connection()
    conn.execute("""
        INSERT INTO engagement_tasks (task_title, description, task_date)
        VALUES (?, ?, ?)
    """, (title, description, task_date))
    conn.commit()
    conn.close()


def get_engagement_tasks():
    conn = get_connection()
    data = conn.execute("""
        SELECT * FROM engagement_tasks ORDER BY task_date ASC
    """).fetchall()
    conn.close()
    return data


def update_engagement_status(task_id, status):
    conn = get_connection()
    conn.execute(
        "UPDATE engagement_tasks SET status=? WHERE id=?",
        (status, task_id)
    )
    conn.commit()
    conn.close()


def delete_engagement_task(task_id):
    conn = get_connection()
    conn.execute("DELETE FROM engagement_tasks WHERE id=?", (task_id,))
    conn.commit()
    conn.close()


create_table()
create_hashtag_table()
create_schedule_table()
create_engagement_table()

import os
import time
from db.database import get_connection


# ---------------------------
# FILE STORAGE (data folder)
# ---------------------------
def save_to_files(title, text, summary):
    os.makedirs("data/raw", exist_ok=True)
    os.makedirs("data/processed", exist_ok=True)

    # safer filename
    safe_title = "".join(c for c in title if c.isalnum() or c in (" ", "_"))[:40]
    safe_title = safe_title.replace(" ", "_")

    timestamp = int(time.time())

    raw_path = f"data/raw/{timestamp}_{safe_title}.txt"
    summary_path = f"data/processed/{timestamp}_{safe_title}_summary.txt"

    # save raw article
    with open(raw_path, "w", encoding="utf-8") as f:
        f.write(text)

    # save summary
    with open(summary_path, "w", encoding="utf-8") as f:
        f.write("\n".join(summary))


# ---------------------------
# DATABASE FUNCTIONS
# ---------------------------
def save_article(title, text, summary, sentiment, bias_score):
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO history (title, summary, sentiment, bias_score)
        VALUES (?, ?, ?, ?)
        """, (title, " ".join(summary), sentiment, bias_score))

        conn.commit()

        # 🔥 ALSO SAVE TO FILE SYSTEM
        save_to_files(title, text, summary)

    except Exception as e:
        print("Error saving article:", e)

    finally:
        if conn:
            conn.close()


def get_history(limit=20):
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
        SELECT * FROM history 
        ORDER BY id DESC 
        LIMIT ?
        """, (limit,))

        return cursor.fetchall()

    except Exception as e:
        print("Error fetching history:", e)
        return []

    finally:
        if conn:
            conn.close()


def clear_history():
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("DELETE FROM history")
        conn.commit()

    except Exception as e:
        print("Error clearing history:", e)

    finally:
        if conn:
            conn.close()
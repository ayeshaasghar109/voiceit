import sqlite3
def create_table():
    conn=sqlite3.connect('history.db')
    cursor=conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS history(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    text Text,
    language Text,
    timestamp TEXT
     )
    """)
    conn.commit()
    conn.close()
def insert_entry(text,language,timestamp):
    conn=sqlite3.connect('history.db')
    cursor=conn.cursor()
    cursor.execute("INSERT INTO history(text,language,timestamp) VALUES (?,?,?)",(text,language,timestamp)
  )
    conn.commit()
    conn.close()

def get_all_entries():
    conn=sqlite3.connect('history.db')
    cursor=conn.cursor()
    cursor.execute("SELECT * FROM history")
    entries=cursor.fetchall()
    conn.close()
    return entries  # type: ignore
def delete_entry(id):
    conn=sqlite3.connect('history.db')
    cursor=conn.cursor()
    cursor.execute("DELETE FROM history WHERE id=?", (id,))
    conn.commit()
    conn.close()
def create_cache_table():
    conn = sqlite3.connect('history.db')
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS translation_cache(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT,
            lang_code TEXT,
            translated_text TEXT
        )
    """)
    conn.commit()
    conn.close()
def get_cached_translation(text, lang_code):
    conn = sqlite3.connect('history.db')
    cursor = conn.cursor()
    cursor.execute("SELECT translated_text FROM translation_cache WHERE text=? AND lang_code=?", (text, lang_code))
    result = cursor.fetchone()  # fetchone not fetchall — we only need one result
    conn.close()
    if result:
        return result[0]  # return the translated_text value
    return None
def save_to_cache(text, lang_code, translated_text):
    conn = sqlite3.connect('history.db')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO translation_cache(text, lang_code, translated_text) VALUES (?,?,?)", (text, lang_code, translated_text))
    conn.commit()
    conn.close()

    

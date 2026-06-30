import sqlite3


def create_db():

    con = sqlite3.connect("scraper.db")
    cur = con.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS scraped_data (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        url TEXT,
        scraped_at TEXT
    )
    """)

    con.commit()
    con.close()


def save_data(title, url, time):

    con = sqlite3.connect("scraper.db")
    cur = con.cursor()

    cur.execute("""
    INSERT INTO scraped_data(title, url, scraped_at)
    VALUES(?,?,?)
    """, (title, url, time))

    con.commit()
    con.close()


def get_data():

    con = sqlite3.connect("scraper.db")
    cur = con.cursor()

    cur.execute("SELECT * FROM scraped_data")
    rows = cur.fetchall()

    con.close()
    return rows
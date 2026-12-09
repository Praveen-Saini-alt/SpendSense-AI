"""STEP 2 - Yaad rakhna (Store): save every expense in a small SQLite database file (kharcha.db)."""
import sqlite3, datetime as dt
DB = "kharcha.db"

def _con():
    con = sqlite3.connect(DB)
    con.execute("""CREATE TABLE IF NOT EXISTS expenses(
        id INTEGER PRIMARY KEY AUTOINCREMENT, spent_on DATE, item TEXT, amount REAL, category TEXT, note TEXT)""")
    return con

def add(expenses, note, day=None):
    day = (day or dt.date.today()).isoformat()
    with _con() as con:
        con.executemany("INSERT INTO expenses(spent_on,item,amount,category,note) VALUES(?,?,?,?,?)",
                        [(day, e["item"], e["amount"], e["category"], note) for e in expenses])

def all_rows():
    with _con() as con:
        return con.execute("SELECT id, spent_on, item, amount, category FROM expenses ORDER BY spent_on DESC, id DESC").fetchall()

def delete(row_id):
    with _con() as con:
        con.execute("DELETE FROM expenses WHERE id=?", (row_id,))

import sqlite3
from pathlib import Path

db = Path(__file__).parent / "maintenance.db"
if not db.exists():
    print("No records yet. Run main.py first.")
else:
    conn = sqlite3.connect(db)
    for row in conn.execute("SELECT * FROM complaints ORDER BY id"):
        print(row)
    conn.close()

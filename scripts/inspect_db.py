import sqlite3
from pathlib import Path
p = Path(__file__).resolve().parents[1] / "db.sqlite3"
print("Using DB:", p)
conn = sqlite3.connect(str(p))
cur = conn.execute("PRAGMA table_info('firstapp_cart')")
rows = cur.fetchall()
if not rows:
    print('No table or no columns returned')
else:
    for r in rows:
        print(r)
print('\nMIGRATIONS TABLE:')
try:
    cur2 = conn.execute("SELECT app, name FROM django_migrations WHERE app='firstapp'")
    for r in cur2.fetchall():
        print(r)
except Exception as e:
    print('Could not read django_migrations:', e)
conn.close()

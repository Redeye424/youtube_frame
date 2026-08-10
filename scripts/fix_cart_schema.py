import sqlite3
from pathlib import Path
p = Path(__file__).resolve().parents[1] / "db.sqlite3"
print("Using DB:", p)
conn = sqlite3.connect(str(p))
cur = conn.execute("PRAGMA table_info('firstapp_cart')")
cols = [r[1] for r in cur.fetchall()]
conn.close()
print('\nNow checking firstapp_cartitem')
conn = sqlite3.connect(str(p))
cur = conn.execute("PRAGMA table_info('firstapp_cartitem')")
cols = [r[1] for r in cur.fetchall()]
print('Existing cartitem columns:', cols)
needed_item = [
    ("created_at", "TEXT"),
    ("bought", "INTEGER NOT NULL DEFAULT 0"),
    ("shoe_type", "TEXT"),
    ("shoe_color", "TEXT"),
    ("shoe_material", "TEXT"),
    ("first_name", "TEXT"),
    ("last_name", "TEXT"),
    ("email", "TEXT"),
    ("total_amount", "INTEGER NOT NULL DEFAULT 0"),
    ("cart_id", "INTEGER"),
]
for name, ddl in needed_item:
    if name not in cols:
        stmt = f"ALTER TABLE firstapp_cartitem ADD COLUMN {name} {ddl};"
        print('Executing:', stmt)
        conn.execute(stmt)
        conn.commit()
    else:
        print(f"Column {name} exists, skipping")

print('\nUpdated cartitem schema:')
cur = conn.execute("PRAGMA table_info('firstapp_cartitem')")
for r in cur.fetchall():
    print(r)
conn.close()
print('Existing columns:', cols)
needed = [
    ("shoe_type", "TEXT NOT NULL DEFAULT ''"),
    ("shoe_color", "TEXT NOT NULL DEFAULT ''"),
    ("shoe_material", "TEXT NOT NULL DEFAULT ''"),
    ("first_name", "TEXT NOT NULL DEFAULT ''"),
    ("last_name", "TEXT NOT NULL DEFAULT ''"),
    ("email", "TEXT"),
    ("total_amount", "INTEGER NOT NULL DEFAULT 0"),
]
for name, ddl in needed:
    if name not in cols:
        stmt = f"ALTER TABLE firstapp_cart ADD COLUMN {name} {ddl};"
        print('Executing:', stmt)
        conn.execute(stmt)
        conn.commit()
    else:
        print(f"Column {name} exists, skipping")

print('\nUpdated schema:')
cur = conn.execute("PRAGMA table_info('firstapp_cart')")
for r in cur.fetchall():
    print(r)
conn.close()

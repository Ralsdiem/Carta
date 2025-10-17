import sqlite3

conn = sqlite3.connect("lab_inventory.db")
c = conn.cursor()

# Add the new column (if it doesn't already exist)
try:
    c.execute("ALTER TABLE equipment ADD COLUMN last_inspected TEXT")
    print("✅ Column 'last_inspected' added.")
except sqlite3.OperationalError as e:
    print("⚠️ Column might already exist or another issue:", e)

conn.commit()
conn.close()

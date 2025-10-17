import os

db_path = "lab_inventory.db"

try:
    os.remove(db_path)
    print("✅ lab_inventory.db deleted successfully.")
except FileNotFoundError:
    print("⚠️ Database file not found (already deleted).")
except PermissionError:
    print("❌ Permission error — make sure no app or terminal is using the database.")
except Exception as e:
    print("⚠️ Unexpected error:", e)

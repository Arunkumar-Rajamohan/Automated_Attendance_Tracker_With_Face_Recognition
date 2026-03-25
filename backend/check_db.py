from database import Database

# Create database instance
db = Database()

# Check what attributes it has
print("\n📋 Database object attributes:")
for attr in dir(db):
    if not attr.startswith('_'):
        print(f"  - {attr}")

# Check for connection-related attributes
print("\n🔌 Connection-related attributes:")
if hasattr(db, 'conn'):
    print("  ✅ Has 'conn'")
if hasattr(db, 'connection'):
    print("  ✅ Has 'connection'")
if hasattr(db, 'db'):
    print("  ✅ Has 'db'")
if hasattr(db, 'cursor'):
    print("  ✅ Has 'cursor'")

# Try to find the actual connection
print("\n🔍 Looking for SQLite connection:")
for attr in dir(db):
    if not attr.startswith('_'):
        val = getattr(db, attr, None)
        if 'sqlite3.Connection' in str(type(val)):
            print(f"  ✅ Found connection at: db.{attr}")
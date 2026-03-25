import sqlite3
import os

# Connect to database
conn = sqlite3.connect('attendance.db')
cursor = conn.cursor()

# Get Karthi's data
cursor.execute("SELECT user_id, name, username FROM users WHERE username = 'Karthi'")
result = cursor.fetchone()

if result:
    user_id, name, username = result
    print(f"\n✅ Found user: {name} ({user_id})")
    
    # Check for face folder - try different naming patterns
    possible_paths = [
        f"static/faces/{name}_{user_id}",
        f"static/faces/{username}_{user_id}",
        f"static/faces/{name}",
        f"static/faces/{user_id}",
    ]
    
    print("\n📁 Checking for face folders:")
    for path in possible_paths:
        exists = os.path.exists(path)
        if exists:
            files = os.listdir(path)
            image_files = [f for f in files if f.endswith(('.jpg', '.jpeg', '.png'))]
            print(f"  ✅ {path} - EXISTS ({len(image_files)} images)")
        else:
            print(f"  ❌ {path} - NOT FOUND")
    
    # List ALL folders in static/faces
    print("\n📂 All folders in static/faces:")
    if os.path.exists("static/faces"):
        for folder in os.listdir("static/faces"):
            if os.path.isdir(f"static/faces/{folder}"):
                files = os.listdir(f"static/faces/{folder}")
                image_count = len([f for f in files if f.endswith(('.jpg', '.jpeg', '.png'))])
                print(f"  - {folder} ({image_count} images)")
    else:
        print("  ❌ static/faces directory doesn't exist!")

conn.close()
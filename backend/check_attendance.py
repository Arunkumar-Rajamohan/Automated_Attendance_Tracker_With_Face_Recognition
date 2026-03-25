from database import Database
from datetime import datetime

db = Database()

# Get today's date
today = datetime.now().strftime('%Y-%m-%d')

print(f"\n{'='*70}")
print(f"📅 ATTENDANCE CHECKER - {today}")
print(f"{'='*70}\n")

# Get attendance for today
conn = db.get_connection()
cursor = conn.cursor()

print("📊 Today's Attendance:\n")

cursor.execute('''
    SELECT user_id, name, date, time, type 
    FROM attendance 
    WHERE date = ?
    ORDER BY time DESC
''', (today,))

records = cursor.fetchall()

if records:
    print(f"✅ Found {len(records)} attendance record(s) today:\n")
    for i, record in enumerate(records, 1):
        print(f"  {i}. {record[1]} (ID: {record[0]})")
        print(f"     Type: {record[4]}")
        print(f"     Time: {record[3]}")
        print(f"     Date: {record[2]}")
        print()
else:
    print("❌ No attendance records for today\n")

# Show last 10 attendance records (all dates)
print("\n" + "="*70)
print("📋 Last 10 Attendance Records (All Time):\n")

cursor.execute('''
    SELECT user_id, name, date, time 
    FROM attendance 
    ORDER BY date DESC, time DESC 
    LIMIT 10
''')

all_records = cursor.fetchall()

if all_records:
    for i, record in enumerate(all_records, 1):
        print(f"  {i}. {record[1]} ({record[0]}) - {record[2]} at {record[3]}")
else:
    print("  ❌ No attendance records in database")

# Count total records
cursor.execute('SELECT COUNT(*) FROM attendance')
total = cursor.fetchone()[0]

print("\n" + "="*70)
print(f"📈 Total attendance records in database: {total}")
print("="*70 + "\n")

conn.close()
import sqlite3

# Connect to database
conn = sqlite3.connect("student.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT,
    age INTEGER,
    city TEXT
)
""")
D
# Display existing records
print("Student Records:")
cursor.execute("SELECT * FROM students")

for row in cursor.fetchall():
    print(row)

# Modify student data
student_id = int(input("\nEnter Student ID to modify: "))

new_name = input("Enter new name: ")
new_age = int(input("Enter new age: "))
new_city = input("Enter new city: ")

cursor.execute("""
UPDATE students
SET name = ?, age = ?, city = ?
WHERE id = ?
""", (new_name, new_age, new_city, student_id))

conn.commit()

if cursor.rowcount > 0:
    print("Data modified successfully!")
else:
    print("Student ID not found!")

# Close database
conn.close()
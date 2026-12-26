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

# Input and save data
name = input("Enter student name: ")
age = int(input("Enter student age: "))
city = input("Enter student city: ")

cursor.execute(
    "INSERT INTO students (name, age, city) VALUES (?, ?, ?)",
    (name, age, city)
)

conn.commit()
print("Data saved successfully!")

# Search data
search_name = input("Enter name to search: ")

cursor.execute(
    "SELECT * FROM students WHERE name = ?",
    (search_name,)
)

result = cursor.fetchall()

if result:
    print("\nStudent Records:")
    for row in result:
        print("ID:", row[0])
        print("Name:", row[1])
        print("Age:", row[2])
        print("City:", row[3])
else:
    print("No record found!")

# Close database
conn.close()
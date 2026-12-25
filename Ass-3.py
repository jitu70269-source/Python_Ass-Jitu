# Write data to a file
f = open("data.txt", "w")
f.write("Hello Python\n")
f.close()

# Append data to the file
f = open("data.txt", "a")
f.write("Welcome to Programming")
f.close()

print("Data written and appended successfully.")
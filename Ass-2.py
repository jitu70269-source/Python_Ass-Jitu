f = open("student.txt", "w")
f.write("Welcome to Python Programming")
f.close()

f = open("student.txt", "r")
print(f.read())
f.close()
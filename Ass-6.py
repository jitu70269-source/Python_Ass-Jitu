class Student:
    def show(self):
        print("This is Polymorphism.")

class Teacher:
    def show(self):
        print("This is also Polymorphism.")

class Account:
    def __init__(self):
        self.__balance = 5000

    def display(self):
        print("Balance:", self.__balance)

# Polymorphism
s = Student()
t = Teacher()
s.show()
t.show()

# Encapsulation
a = Account()
a.display()
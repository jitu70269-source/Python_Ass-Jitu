class Father:
    def show(self):
        print("This is the Father class.")

class Son(Father):
    def display(self):
        print("This is the Son class.")

obj = Son()
obj.show()
obj.display()
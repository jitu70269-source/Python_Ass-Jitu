fruits = {}

while True:
    print("\n--- Fruit Inventory Management ---")
    print("1. Add Fruit")
    print("2. View Inventory")
    print("3. Update Quantity")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter fruit name: ")
        quantity = int(input("Enter quantity: "))
        fruits[name] = quantity
        print("Fruit added successfully!")

    elif choice == "2":
        print("\nFruit Inventory:")
        for name, quantity in fruits.items():
            print(name, ":", quantity)

    elif choice == "3":
        name = input("Enter fruit name: ")
        if name in fruits:
            quantity = int(input("Enter new quantity: "))
            fruits[name] = quantity
            print("Quantity updated successfully!")
        else:
            print("Fruit not found!")

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
try:
    age = int(input("Enter your age: "))

    if age <= 0:
        print("Error: Age must be a positive number.")
    else:
        print("Age entered is valid.")

        if age % 2 == 0:
            print("The age is even.")
        else:
            print("The age is odd.")

except ValueError:
    print("Error: Please enter a valid number for age.")

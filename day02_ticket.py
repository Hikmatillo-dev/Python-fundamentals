user_age = int(input("Enter age: "))

if user_age < 0:
    print("Invalid age")
elif user_age < 6:
    print("Ticket price:", 0)
elif user_age < 18:
    print("Ticket price:", 5)
elif user_age < 65:
    print("Ticket price:", 10)
else:
    print("Ticket price:", 5)


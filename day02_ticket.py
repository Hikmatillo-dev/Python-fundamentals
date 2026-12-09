user_age = int(input("Enter age: "))

if user_age < 0:
    ticket = "Invalid age"
elif user_age < 6:
    ticket = "0"
elif  user_age < 18:
    ticket = "5"
elif user_age < 65:
    ticket = "10"
else:
    ticket = "5" 

print("Ticket price:", ticket)

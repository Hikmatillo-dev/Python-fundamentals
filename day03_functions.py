def greet(name):
    return "Hello, " + name


def add(a, b):
    return a + b


def calculate_total(price, quantity, discount_percent=0):
    subtotal = price * quantity
    discount = subtotal * discount_percent / 100
    return subtotal - discount


print(greet("Hikmatullo"))
print(add(3, 7))
print(calculate_total(10, 3))
print(calculate_total(10, 3, 20))

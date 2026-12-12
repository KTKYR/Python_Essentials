def add(x, y):
    return x + y


def Subtract(x, y):
    return x - y


def Multiply(x, y):
    return x * y


def Divide(x, y):
    if y == 0:
        return "Error: Division by zero"
    return x / y


print("=== CALCULATOR ===")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")
print()

choose = int(input("Choose: "))
first_number = int(input("First number: "))
second_number = int(input("Second number: "))
print()

if choose == 1:
    result = add(first_number, second_number)
elif choose == 2:
    result = Subtract(first_number, second_number)
elif choose == 3:
    result = Multiply(first_number, second_number)
elif choose == 4:
    result = Divide(first_number, second_number)
else:
    print("Invalid input")
    result = None

print(f"result: {result}")

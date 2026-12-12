# name = input("Enter your name: ")
# age = int(input("Enter your age: "))

# print("Hello, " + name)
# print("You are " + str(age) + " years old.")
# print("Next year, you will be " + str(age + 1) + " years old.")

# '''
# print(type(name))
# print(type(age))
# '''

#-----------------------------------------------------------------------------------------------

price = float(input("Enter price: "))
quantity = int(input("Enter quantity: "))

total = price * quantity
print("Total:", total)
print("Total:", str(total) + " THB")

# f-string
print(f"Total: {total} THB")
print(f"Total: {total:.3f} THB")
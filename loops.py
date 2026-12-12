# for loop ใช้เมื่อรู้จำนวนรอบ
# while loop ใช้เมื่อไม่รู้จำนวนรอบ และเมื่อเงื่อนไขเป็นจริง จะทำซ้ำไปเรื่อย ๆ จนกว่าเงื่อนไขจะเป็นเท็จ

#----------------------------------------------------------------------------------------------------------------------------------------------------

# For Loop
# range(start, stop, step) - start คือจุดเริ่มต้น, stop คือจุดสิ้นสุด (ไม่รวม), step คือจำนวนที่เพิ่มขึ้นในแต่ละรอบ (ค่าเริ่มต้นคือ 1)

# for i in range(5):
#     print("Hello, World!")

# # นับจาก 1 ถึง 10 (สิ้นสุดก่อนถึงตัวที่ 11)
# for i in range(1, 11):
#     print(i)

# for i in range(1, 6):
#     print("Hello Python", i)

# # นับเลขคี่จาก 1 ถึง 10
# for i in range(1, 11, 2):
#     print(i)

# # นับถอยหลังจาก 10 ถึง 1
# for i in range(10, 0, -1):
#     print(i)


# # ถึง 5 และหยุดทำงาน
# for i in range(1,11):
#     if i == 5:
#         break
#     print("Hello Python", i)

# # ข้ามรอบที่ 5
# for i in range(1,11):
#     if i == 5:
#         continue
#     print("Hello Python", i)

#-----------------------------------------------------------------------------------------------------------------------------------------------------

# While Loop

'''
i = 2

while i <= 5:
    print("Hello Python", i)
    i += 1
'''

'''
password = ""

while password != "1234":
    password = input("Enter password: ")

print("Login successful!")
'''

while True:
    password = input("Enter password: ")
    if password == "1234":
        print("Login successful!")
        break
    print("Wrong password. Please try again.")
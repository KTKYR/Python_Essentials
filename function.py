# function ชุดของคำสั่งที่สามารถเรียกใช้งานได้หลายครั้ง และช่วยแยกโปรแกรมออกเป็นส่วนย่อย ๆ ทำให้โปรแกรมอ่านง่ายขึ้น

# def add(a,b):
#     result = a + b
#     return result

# answer = add(10,20)

# print(answer)

# -------------------------------------------------------------------------------------------------------------------------------------------------

# def sum(a,b):
#     print(a + b)

# ans = sum(10,20)

# print(ans) # None เพราะฟังก์ชัน sum ไม่มี return ค่าออกมา

# ---------------------------------------------------------------------------------------------------------------------------------------------------------------

# def greet(name):
#     print(f"Hello, {name}!")

# greet("Alice")

# def calculate_total(price, quantity):
#     return price * quantity

# result=calculate_total(300,5)
# print(result)


# def is_pass(score):
#     return score >= 50

# result = is_pass(75)
# print(result)


def create_student(name, age, score):
    student = {"name": name, "age": age, "score": score}
    return student


result = create_student("Annie", 23, 91)

print(result)
print(result["name"])
print(result["age"])
print(result["score"])

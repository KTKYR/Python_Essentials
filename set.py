# set เก็บข้อมูลที่ไม่ซ้ำกัน (unique) และไม่มีลำดับ (unordered) สามารถเพิ่มและลบค่าได้

'''
numbers = {10, 20, 30, 40}
# numbers = {10, 20, 30, 40,30,20,10} # จะเก็บค่าแค่ 10,20,30,40 เพราะ set เก็บค่าไม่ซ้ำกัน

print(numbers)

numbers.add(90)

print(numbers)
'''

student_a = {"Python","HTML","CSS"}
student_b = {"Python","JavaScript","CSS"}

common_skill = student_a & student_b # หาค่าที่เหมือนกันของทั้งสอง set
print(common_skill)
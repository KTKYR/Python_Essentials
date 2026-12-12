# dicts เก็บในรูปแบบ key-value pair โดย key ต้องไม่ซ้ำกัน และสามารถเข้าถึงค่าได้โดยใช้ key

# student = {
#     "Name" : "Alice",
#     "Age" : 20,
#     "City" : "Bangkok",
#     "Pet" : "Dog"
# }

# print(student)
# print(student["Name"])
# print(student["Pet"][0])

# student.update({"Country" : "Thailand"}) # เพิ่มค่าใน dict
# print(student)

# print(student.keys()) # แสดง key ทั้งหมด
# print(student.values()) # แสดง value ทั้งหมด
# print(student.get("Pet")) # แสดงค่า value ของ key ที่กำหนด
# print(student.get("Email", "Not Found")) # แสดงค่า value ของ key ที่กำหนด ถ้าไม่มี key นั้นจะแสดงค่า Not Found

#-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# student = {
#     "Name" : "Alice",
#     "Age" : 20,
#     "City" : "Bangkok",
#     "Pet" : "Dog"
# }

# for k,v in student.items():
#     print(k,v)

# for k in student.keys():
#     print(k)

# for v in student.values():
#     print(v)

#-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

students = [{
    "Name" : "Alice",
    "Score" : 85
},
{
    "Name" : "Peter",
    "Score" : 56
},
{
    "Name" : "Charlie",
    "Score" : 40
}]

print(students[0]["Name"])

for student in students:
    print(student["Name"],student["Score"])
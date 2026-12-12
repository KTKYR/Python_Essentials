# List เก็บได้หลายค่าในตัวแปรเดียว
# List สามารถเก็บข้อมูลได้หลายประเภท เช่น int, float, str, bool

fuits = ["Apple", "Banana", "Orange","Pineapple"]

print(fuits)
print(fuits[0])
print(fuits[1])
print(fuits[-1])

# Slicing
print(fuits[1:3])  # แสดงค่าจาก index 1 ถึง 2
print(fuits[:3])   # แสดงค่าจาก index 0 ถึง 2
print(fuits[1:])   # แสดงค่าจาก index 1 ถึง 3

# เพื่มค่าใน List
fuits.append("Mango")
fuits.insert(1, "Grapes")  # เพิ่มค่าใน index ที่กำหนด

print(fuits)

for fuit in fuits:
    print(fuit)

print(len(fuits))  # แสดงจำนวนค่าที่อยู่ใน List
# list

student1= int(input("Enter the student number 1: "))
student2= int(input("Enter the student number 2: "))
student3= int(input("Enter the student number 3: "))
student4= int(input("Enter the student number 4: "))
student5= int(input("Enter the student number 5: "))

studentsMarks=[student1,student2,student3,student4,student5]
print(studentsMarks)
print(studentsMarks.append(100))
print(studentsMarks)
studentsMarks.insert(1,20)
print(studentsMarks)
print(studentsMarks.remove(student4))
print(studentsMarks)
print("max mark :" , max(studentsMarks))
print("min mark :" , min(studentsMarks))
print("total mark :" , sum(studentsMarks))
print("avg marks :" , sum(studentsMarks) / len(studentsMarks))
print(sorted(studentsMarks))

count=0
for i in studentsMarks:
    if i>75:
        count+=1
print(count)


for i in studentsMarks:
    if i>50:
        print(i)

#tuple

ProductNames=("hp","acer","apple","samsung","asus")
print(ProductNames)
print(ProductNames[0] ,ProductNames[4])
print(ProductNames[:3])
print("apple" in ProductNames)
print(ProductNames.count("apple"))
print(ProductNames.index("apple"))
NewProducts=("lenovo","vivo")
combinedproducts=ProductNames+NewProducts
print(combinedproducts)
repeat=NewProducts*2
print(repeat)


for i in combinedproducts:
    print(i)
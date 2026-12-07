#set

number1=int(input("Enter the first number: "))
number2=int(input("Enter the second number: "))
number3=int(input("Enter the third number: "))
number4=int(input("Enter the fourth number: "))
number5=int(input("Enter the fifth number: "))
number6=int(input("Enter the sixth number: "))
number7=int(input("Enter the seventh number: "))
number8=int(input("Enter the eighth number: "))
number9=int(input("Enter the ninth number: "))
number10=int(input("Enter the tenth number: "))

numbers={number1,number2,number3,number4,number5,number6,number7,number8,number9,number10}
print(numbers)
numbers.add(11)
print(numbers)
numbers.discard(11)
print(numbers)
if 2 in numbers:
    print("the number existed")
else:
    print("the number does not exist")
NewNumbers={11,12,13,14,15}
print(numbers.union(NewNumbers))
print(numbers.intersection(NewNumbers))
print(numbers.difference(NewNumbers))
print(len(numbers))

#Dictionary

Employee={
    "EmpName":"Luffy",
    "EmpId":101,
    "EmpDept":"Action",
    "EmpAge":19,
    "EmpSalary":3000,
}
print(Employee)
print(Employee["EmpName"])
print(Employee["EmpSalary"])
Employee["EmpExp"]=3
Employee["EmpSalary"]=3000000
print(Employee.pop("EmpAge"))
print(Employee.keys())
print(Employee.values())
for key,value in Employee.items():
    print(key," ",value)
if "EmpDept" in Employee:
    print("exist")
else:
    print("not exist")
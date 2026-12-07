firstName=input("Enter your first name: ")
lastName=input("Enter your last name: ")
fullName=firstName+" "+lastName
print("Full Name {}".format(fullName))
print(fullName.upper())
print(fullName.lower())
print(len(fullName))
for i in fullName:
    if i ==" ":
        continue
    print(i)
letter=input("Enter your letter: ")
if fullName.lower().startswith(letter.lower()):
    print("The name starts with the letter " + letter)
else:
    print("The name does not starts with the letter" + letter)

print("first 3 letters :" + fullName[:3])
print("last 3 letters :"+fullName[-3:])
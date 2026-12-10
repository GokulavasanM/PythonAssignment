class Student:
    def __init__(self, name, marks):
        self.__name = name
        self.__marks = marks

    def update_marks(self,new_marks):
        self.__marks = new_marks
        print("Marks updated :",self.__marks)

    def display_details(self):
        print("Student name :",self.__name)
        print("Marks obtained :",self.__marks)

s1=Student("Luffy", 90)
s1.update_marks(95)
s1.display_details()
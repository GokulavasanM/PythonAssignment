#Encapsulation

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


#Inheritence

class Vehicle:

    def __init__(self,Bname,Modelname):
        self.Brandname=Bname
        self.Modelname=Modelname

    def vehicle_display(self):
        print("Brand Nmane :",self.Brandname)
        print("Model name :",self.Modelname)

class Car(Vehicle):

    def __init__(self,Bname,Modelname,fueltype,seats):
        super().__init__(Bname,Modelname)
        self.fuel_type=fueltype
        self.seats=seats

    def car_display(self):
        self.vehicle_display()
        print("Fuel type :",self.fuel_type)
        print("Seats :",self.seats)

class Bike(Vehicle):

    def __init__(self,Bname,Modelname,Ecapacity,milege):
        super().__init__(Bname,Modelname)
        self.Engine_capacity=Ecapacity
        self.mileage=milege

    def bike_display(self):
        self.vehicle_display()
        print("Engine capacity :",self.Engine_capacity)
        print("Mileage :",self.mileage)

cars=Car("Honda","civic","petrol","5")
cars.car_display()
bikes=Bike("yamaha","MT15","155cc",50)
bikes.bike_display()
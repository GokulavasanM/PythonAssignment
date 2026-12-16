class developer:
    def CalculateCompletionDays(self):
        Totalworkunits=50
        Efficiency=1
        Required = Totalworkunits / Efficiency
        print("it takes",Required,"to complete")

class Seniordeveloper(developer):
    def CalculateCompletionDays(self):
        Totalworkunits=50
        Efficiency=2.5
        Required = Totalworkunits / Efficiency
        print("it takes",Required,"to complete")
class Juniordeveloper(Seniordeveloper):
    def CalculateCompletionDays(self):
        Totalworkunits=50
        Efficiency=0.5
        Required = Totalworkunits / Efficiency
        print("it takes", Required, "to complete")


obj1= developer()
obj2=Seniordeveloper()
obj3=Juniordeveloper()

obj1.CalculateCompletionDays()
obj2.CalculateCompletionDays()
obj3.CalculateCompletionDays()
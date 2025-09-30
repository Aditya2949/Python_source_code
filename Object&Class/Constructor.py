class Student:
    name = "Karan"
    def __init__(self,fullname,marks):
        self.name = fullname
        self.marks = marks
        print("Adding the all studentes data in datbase")
    
    
s1 = Student("Aditya",98)
print(s1.name,s1.marks)

s2 = Student("Adi",99)
print(s2.name,s1.marks)
        
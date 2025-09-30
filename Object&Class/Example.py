class Student():
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks

    def Avg(self):
        sum = 0
        for valu in self.marks:
            sum += valu/3
        print(self.name,"Your Avg Score is",sum)

s1 = Student("Aditya",[99,98,97])

print(s1.name,s1.marks)
s1.Avg()
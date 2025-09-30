''' 
class Circle:
    def __init__(self,radius):
        self.radius = radius
    
    def Area(self):
        return ((22/7)*self.radius*self.radius)
    
    def perimeter(self):
        return (2*(22/7)*self.radius)
    
area = Circle(5)
print("Area of circle is = ",area.Area())

print("Perimeter of circle is = ",area.perimeter())

'''

# Q.2
'''
class Employee:
    def __init__(self,role,depat,salary):
        self.role = role
        self.depat = depat
        self.salary = salary


    def Show_details(self):
        print("role =",self.role,"\n","depat =",self.depat,"\n","salary =",self.salary)

class Engineer(Employee):
    def __init__(self,name,age):
        self.name = name 
        self.age = age
        super().__init__("Software Engineer","Technical",1000000)

engi = Engineer("Aditya",20)
engi.Show_details()

'''


# Q.3

class Order:
    def __init__(self,item,price):
        self.item = item
        self.price = price

    def __gt__(self,ord2): 
        return self.price > ord2.price

ord1 = Order("Chips",20)
ord2 = Order("Fruti",10)

print(ord1 > ord2)
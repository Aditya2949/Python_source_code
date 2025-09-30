class Car:

    @staticmethod
    def start():
        print("Car is stared...")

    @staticmethod
    def stop():
        print("Car is Stoped ...")

class toyotaCar(Car): #Inherites the Car  functions
    def __init__(self,name):
        self.name =name

car1 = toyotaCar("fourtuner")
car2 = toyotaCar("prius")

print(car1.start(),car1.name)


class Car:

    def __init__(self,type):
        self.type =type

    @staticmethod
    def start():
        print("Started")

    @staticmethod
    def stop():
        print("Stop")

class Toyota_Car(Car):
    def __init__(self,name,type):
        super().__init__(type)
        super().start()


car1 = Toyota_Car("Fourtuner","Electric")
print(car1.type,car1.start)



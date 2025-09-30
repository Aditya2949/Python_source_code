class Complex:
    def __init__(self,real,imag):
        self.real = real
        self.imag = imag

    def show(self):
        print(self.real,"i +",self.imag,"j")

    #use ddunder function
    def __add__(self,num2):
        newReal = self.real + num2.real
        newimag = self.imag + num2.imag
        return Complex(newReal,newimag) 

num = Complex(2,4)
num.show()

num2 = Complex(1,1)
num2.show()

num3 = num + num2
num3.show()
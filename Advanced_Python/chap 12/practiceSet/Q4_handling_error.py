#  WAP to display a/b where a and b are integers. if b = 0 , then display infinite by using the ZeroDivisionError

a=int(input("enter the first element: "))
b=int(input("enter the second element: ")) 
try:
    print(a/b)
except ZeroDivisionError :
    print("Infinite")

#Average of 3 numbers
# def Calcu_Avg(a,b,c):
#     return (a+b+c)/3

# print(Calcu_Avg(5,4,2))


# Q.1 WAP to print the length of the list.(list is tha parameter)

# cityis = ["goa",'pune,solapur','latur','sangli','satara']
# heroes = ['Shaktiman','Iornman','CaptianAmerica','Spiderman']
# def print_length(list):
#     print(len(list))
# print_length(cityis)
# print_length(heroes)


# Q.2 WAP to print the elements of a list in a single line (list is the parametr) 
# Ek line me print karne ke liye hum end=" " ye indefined attribute use karte hai

# cityis = ["goa",'pune','solapur','latur','sangli','satara']
# def print_list(list):
#     for items in list:
#         print(items,end=" ")

# print_list(cityis)


# Q.3 WAP to calculate the factorial of a n. (n is the parameter)

# def cal_factorial(n):
#     fact = n
#     while n>1:
#         n-=1
#         fact*=n
#     print(fact)

# cal_factorial(5)

# anotehr logic 

# def cal_factorial(n):
#     fact = 1
#     for i in range(1,n+1):
#         fact*=i
#     print(fact)

# cal_factorial(5)


# Q. WAP to convert USD to INR 

# doller=int(input("Enter the Dollrs $ : "))
# indprice = 88.0954
# def cal_USD_to_INR():
#     Rupees=(doller*indprice)
#     print(doller,"Dollers","=",Rupees,"Indian Ruppes")
# cal_USD_to_INR() 

def check_odd_even(n):
    if((n%2) == 0):
        print("Even")
    else:
        print("ODD")
check_odd_even(7)


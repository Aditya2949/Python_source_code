#Finding a lenth of string
# name = (input("Enter the name"))
# print(len(name))


# Finding a occurence of $ how many time they occure
# str = "Hii $my name is Aditya $$"
# print(str.count("$"))


# Grad based students mark

# mark = int (input ("enter the maark : "))
# if(mark>=90) :
#     print("You Passed with grade A")
# elif(mark>=80 and mark<90) :
#     print("You Passed with grade B")
# elif(mark>=70 or mark<=79) :
#     print("You Passed with grade C")
# elif(mark<70) :
#     print("You passed with grade D")
# else :
#     print("enter the correct marks")


# CHECK IF NUMBER IS EVEN OR ODD

# num = int(input("Enter the number: "))
# if((num%2)==0):
#     print("Entered number is Even")
# else:
#     print("Entered number is Odd")

# find the GRETEST NUMBER OF 3 numbers ENTERD BY USER

# a= int (input("Enter the numbers a b c: "))
# b= int (input("Enter the numbers a b c: "))
# c= int (input("Enter the numbers a b c: "))
# if(a>=b and a>=c):
#     print(a ,"is greter")
# elif(b>=c):
#     print(b,"is greter number")
# else:
#     print(c,"is grater number")


#CHECK THE NUMBER IS MULTIPLE OF 7

# num = int(input("Enter the number: "))
# if((num%7)==0):
#     print(num,"is multiple of 7")
# else:
#     print(num,"not multiple of 7")


# find the GRETEST NUMBER OF 4 numbers ENTERD BY USER

# a= int (input("Enter the numbers a: "))
# b= int (input("Enter the numbers b: "))
# c= int (input("Enter the numbers c: "))
# d= int (input("Enter the numbers d: "))

# if(a>=b and a>=c and a>=d):
#     print(a ,"is greter")
# elif(b>=c and b>=d):
#     print(b,"is greter number")
# elif(c>=d):
#     print(c,"is greter number")
# else:
#     print(d,"is greater number")

#DAY = 2.

# Change the string
# str = "I am Mr.robot"
# print(str.replace("robot","coder"))

# str = ''' Adi's "frind" '''
# print(str)

# DAY 3

# Q. WAP calculate Area of a rectangle
# Width = int(input("Enter the Width: "))
# Height = int (input("Enter the heigth: "))
# t = Width * Height
# print(t)

Student = input("Enter a name of student:  ")
Year = int (input("ENter the year of students : "))
if(Year == 3):
    print("Eligible for DBMS subject")
elif(Year == 2):
    print("Eligible for M3 subject")
elif(Year == 1):
    print("Eligible for M2")
else:
    print("Enter correct year")

ut = int(input("enter ut mark: "))
mid = int(input("enter mid mark: "))
end = int(input("enter end mark: "))
print("Percentage = ",(ut+mid+end)/100*100 ,"%")
print(Student[0:6], "\n", Student[7: ])

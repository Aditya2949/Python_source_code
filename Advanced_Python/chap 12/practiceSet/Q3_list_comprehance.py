# Write a list compresion to print a list which containce the multiplication table of a user entered number

ele = int(input("Enter the number : "))
lis = [ele*i for i in range(1,11)]                          
print(lis)


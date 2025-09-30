#print values in list by using loops
# list =[1,4,2,3,5,67,9]
# for value in list:
#     print(value)


#find the x value in tuple using loop
# tup = (1,3,2,44,6,7,8)
# x = 44
# inx = 0
# for value in tup:
#     if(value==x):
#         print("Found")
#         print("number found at index ",inx)
#         break  # ek baaar element mil jaye tho aage na traverse kar kke check kare iss liye
#     inx+=1

#######################################          ############################################
                        #RANGE()
# seq = range(5)
# print(seq)   --> o/p : range(0, 5)


#We are able to use range() in three ways
# for i in range(5): # range(Stop)
#     print(i)

# for i in range(2,10):  #range(start,stop) last value include nahi hoti
#     print(i)

# for i in range(2,10,2):  # range(strart,stop,step)
#     print(i)





##################################
#Q.print a number upto 1 to 100 
# for value in range(1,101):
#     print(value)

#Q.2 print a numbers 100 to 1
# for value in range(100,0,-1):
#     print(value)


#Q.print a multiplication table of n 
# n = int(input("Enter the element: "))
# for el in range(1,11):
#     print(el*n)
try :
    a = input("Enter the number")
    c = 1/int(a)
    print(c)
except ValueError as e:
   print("Plese enter a valid value")
else:
    print("We are successful") # ye tab hiee run hoga gap condition try se withount error leke aaye gi tab direct else print hoga
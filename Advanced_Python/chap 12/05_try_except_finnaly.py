try :
    a = input("Enter the number")
    c = 1/int(a)
    print(c)
except ValueError as e:
   print("Plese enter a valid value")
   exit() # progrram exit karo gr fir bhi finally exicute hoga matlab hoga hie
finally:    # finally run hoga matlb hoga hei 
    print("We are Done") 
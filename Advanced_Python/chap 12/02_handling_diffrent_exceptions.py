try :
    a = input("Enter the number")
    c = 1/int(a)
    print(c)
except ValueError as e:
   print("Plese enter a valid value")

except ZeroDivisionError as e:
    print("Make sure are you not dividing with 0 ")

print("thanks for using code!")


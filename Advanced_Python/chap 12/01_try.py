while(True):
    print("Type q for quit the game")
    a=input("Enter the number : ")
    if(a=='q'):
       break
    try:
        a = int(a)
        if(a>6):
            print("Entered number greater than 6")
    except Exception as e:  # they are handle the
        # print(e)
        print(f"Your inputed result is an error {e}")
    
print("Thank you for playing game")

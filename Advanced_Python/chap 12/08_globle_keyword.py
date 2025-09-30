a = 54  #globle variable
def function():
    global a
    print(f"Stetment1 : {a}")
    a=8 # local variable if gloable keyword is not used
    print(f"Stetment 2: {a}")

function()
print(f"Stetment 3 : {a}")
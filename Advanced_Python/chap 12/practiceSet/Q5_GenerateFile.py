#  Store the multiplication tables generated in problem  3 in a file named Tables.txt

ele = int(input("Enter the number : "))
Table = [ele*i for i in range(1,11)]                          
print(Table)
with open("Tables.txt","a") as f:
    f.write(str(Table))
    f.write("\n")

# You check Tables.txt has created and stored data successfuly
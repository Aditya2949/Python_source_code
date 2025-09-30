# nums = [1,2,3,4,5]
# for value in nums:
#     print(value) # it prints values in numes steps by step

# now print string values
# students = ["Adi","chaitanya","Parag","Romeo"]
# for name in students:  #students ki andher ki values name ke andher ja rahi hai one by one 
#     print(name)

# now print string
# str = "AdityaPatil"
# for char in str:
#     print(char)

# Use of the else stetment in for loop
str = "AdityaPatil"
for char in str:
    if(char=='i'):
        break
    print(char)
else:              #For loop ke sath else tabhi execute hota hai jab pura loop bina break ke complete ho jaye. Agar loop me kahi bhi break aa gaya, toh else wala part skip ho jayega
    print("End")
#Yaha jaise hi 'i' milta hai, loop break ho jata hai aur else execute nahi hota. Agar string me 'i' hota hi nahi, toh loop pura chalega aur baad me "End" print hoga.
    

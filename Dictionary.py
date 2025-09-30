# dict = {
#     "name" : "Aditya" ,
#     "CGPA" : 9.0,
#     "Mark" : [10,13,40],
#     "topic" : ("History","End of Era","Begning") #tuple bbhi store kar sakte hai
# }
# print(dict)
# print(dict["name"])



# Q. Store folllowing word menings in dictionarya
# table = "a pice of furniture","list of figure and facts"
#     "cat":"A small animal"

# dict = {
#     "table":["a pice of furniture","list of figure and facts"], #hum isse lists me or tuples me bhi store kar sakte hai
#     "cat":"A small animal"
# }
# print(dict)

'''
Q.WAP to enter mark of 3 subjects from the user and store them in a dictionary.Start with an empty dictionary and add one by one use subject name as a key and marks as value 
dict ={}
mark = int(input("Enter the marks of phy : "))
dict["phy"] = mark # entering the key and values in Dictionary
mark = int(input("Enter the marks of chem : "))
dict["chem"] = mark
mark = int(input("Enter the marks of phy : "))
dict["math"] = mark
print(dict)

Output:
Enter the marks of phy : 23
Enter the marks of chem : 12
Enter the marks of phy : 45
{'phy': 23, 'chem': 12, 'math': 45}
'''
# OR UNOTHER WAY BY USING UPDATE FUNCTION
dict ={}
mark = int(input("Enter the marks of phy : "))
dict.update({"phy":mark})

mark = int(input("Enter the marks of chem : "))
dict.update({"chem":mark})

mark = int(input("Enter the marks of math : "))
dict.update({"math":mark})

print(dict)
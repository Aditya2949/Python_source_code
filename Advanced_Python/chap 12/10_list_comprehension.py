a = [2,5,22,56,2,4,66,33]
# b=[]
# for item in a:
#     if item%2==0 :
#         b.append(item)
# print(b)

# Sortcut to write the same:
# ------# by using list comprehension ----------------
b=[i for i in a if i%2==0]
print(b) 


# ----------#Set comprehension -----------
c = [1,1,3,4,5,3,5,8,9]
s = {i for i in c}
print(s)
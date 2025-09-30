def square(num):
    return num*num

# l = [2,4,6]
# # Method 1
# l2 = []
# for item in l:
#     l2.append(square(item))
# print(l2)


# map function use:
# method 2 
# print(map(square,l)) # it gives obj so we convert it into list
print(list(map(square,l)))
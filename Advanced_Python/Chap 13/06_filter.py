def greter_than_5(num):
    if num>5:                   # it takes greater than 5
        return True
    else:
        return False
g10 = lambda num : num > 10     # it takes greater than 10
l = [3,11,23,32,55,6,76,8,2,44]
print(list(filter(greter_than_5,l)))
print(list(filter(g10,l)))
def incrment(num):
    try:
        return int(num)+1
    except:
        raise ValueError ("THis is not good bhai")
# a = incrment(33)
a =incrment('ad44')
print(a)

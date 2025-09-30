# def fact(n):
#     if(n==0 or n==1):
#         return 1
#     return fact(n-1)*n
# print(fact(5))



#Q. Write a recursive function to calculate the sum of first n natural numbers

# def cal_sum(n):
#     if(n==0):
#         return 0
#     return cal_sum(n-1)+n 
# print(cal_sum(3))


# Q.2  Write a recursive function to print all elements in a list.
# hint: use list & index as parameters


def print_list(list,idx=0):
    if(idx == len(list)):
        return
    print(list[idx]) 
    print_list(list,idx+1)

cityies = ['Solapur','Sangli','Satara','Pandharpur']
print_list(cityies)

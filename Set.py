# Q. Your are given a list of subject of students.Assume one classroom are required for 1 subject,how many classrom are nedded for following subjects
'''
subjects = {
    "java","python","C++","python","javascript","java","python","java","C++","C"
}
print(subjects) # Set considerd same value as 1 time or neglect.
print(len(subjects))

'''

# Q.Figure out way of store 9 and 9.0 as seperate values in set.
# (you can take help of built-in data type)
'''
vlaues = {
    9,9.0  #output {9} ye dega matlab python me 9 or 9.0 hashtable ek hie manta hai 
}
print(vlaues)
'''

# 1st way to solve
# value = { 
#     9,"9.0" #output {9, '9.0'} ye output dega 
#             # matlab ye ek tari ka hai ki hum ek ko integer assine kar de or dusre ko string
# }
# print(value)

# 2nd way to solve

value = { 
    ("int",9),
    ("float",9.0) # it gives output {('int', 9), ('float', 9.0)} 
                    # yani isme hum tuple ki form me bhi values store kar sakte hai
}
print(value)
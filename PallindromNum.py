list = [1,2,2,1]
copy_list = list.copy()
list.reverse()   # returns None , list.reverse() returns None, so comparison fails or gives unexpected results. 
# list.reverse() actually modifies the list in-place
if(copy_list == list): # Some time we write here if(copy_list == ReverseList) but it gives error so we write list
    print("Pallindrome")
else:
    print("Not Palindrom")


    # DRY RUN

'''
🔍 Step-by-Step Dry Run:
🟢 Line 1:
list = [1, 2, 2, 1]
list ban gaya: [1, 2, 2, 1]
🟢 Line 2:
copy_list = list.copy()
copy_list ban gaya: [1, 2, 2, 1]
Yeh list ka ek shallow copy hai.
🟠 Line 3:
reverced = list.reverse()
Important Point: list.reverse() actually modifies the list in-place and returns None.
Ab list ho gaya: [1, 2, 2, 1] → reversed → [1, 2, 2, 1] (same in this case)
reverced = None
🟢 Line 4:
if(copy_list == list):
copy_list = [1, 2, 2, 1]
list = [1, 2, 2, 1] (reversed, but same)
Comparison: [1, 2, 2, 1] == [1, 2, 2, 1] → ✅ True
🟢 Line 5:
print("Pallindrome")
Output: ✅ Pallindrome
⚠️ Common Confusion You Mentioned:
"Some time we write here if(copy_list == ReverseList) but it gives error..."
❌ Wrong Way:
ReverseList = list.reverse()  # returns None
if(copy_list == ReverseList):  # copy_list == None ❌
list.reverse() returns None, so comparison fails or gives unexpected results.
✅ Correct Way to Reverse List Without Modifying Original:
If you don’t want to modify the original list, use slicing:
list = [1, 2, 2, 1]
copy_list = list.copy()
reversed_list = list[::-1]

if copy_list == reversed_list:
    print("Pallindrome")
else:
    print("Not Palindrom")
🔚 Final Output for Your Code:
Pallindrome
'''   
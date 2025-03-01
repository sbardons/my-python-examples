list1 = [10, 15, 20, 25, 30, 35, 40]
list2 = [25, 40, 35]

"""How to find the difference between lists"""

# Method 1: Use “in” to Find the Difference Between Two Lists in Python
temp3 = []
for element in list1:
    if element not in list2:
        temp3.append(element)

print(temp3)

#Method 2: Use set() and list comprehensions
# to Find the Difference Between Two Lists in Python

s = set(list2)
temp3 = [x for x in list1 if x not in s]
print(temp3)

# Method 3:  Without using the set()

def Diff(list1, list2):
    list_dif = [i for i in list1 + list2 if i not in list1 or i not in list2]
    return list_dif

# Driver Code
list3 = Diff(list1, list2)
print(list3)

# Method 5: Use Numpy to Find the Difference Between Two Lists in Python
# using setdiff https://numpy.org/doc/stable/reference/generated/numpy.setdiff1d.html
import numpy as np
li1 = np.array([10, 15, 20, 25, 30, 35, 40, 30])
li2 = np.array([25, 40, 35, 19])

dif1 = np.setdiff1d(li1, li2)
dif2 = np.setdiff1d(li2, li1)

temp3 = np.concatenate((dif1, dif2))
print(list(temp3))

####test ####
col1 = np.array(['blue','red', 'green'])
col2 = np.array(['blue', 'yellow', 'pink'])
diff1 =np.setdiff1d(col1, col2)  # this is an array
print(list(diff1))
diff2 =np.setdiff1d(col2, col1)
print(list(diff2))
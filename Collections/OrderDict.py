# -*- coding: utf-8 -*-
"""
Created on Fri Jul  1 12:23:48 2022

@author: bardos
"""

# A Python program to demonstrate working
# of OrderedDict

from collections import OrderedDict


od = OrderedDict()
od["a"] = 1
od["b"] = 2
od["c"] = 3
od["d"] = 4

print("Before Deleting")
for key, value in od.items():
    print(key, value)

# deleting element
od.pop("a")

# Re-inserting the same
od["a"] = 1

print("\nAfter re-inserting")
for key, value in od.items():
    print(key, value)
##############

# If the value of a certain key is changed, the position of the key remains unchanged in OrderedDict

print("Before:\n")
od = OrderedDict()
od["a"] = 1
od["b"] = 2
od["c"] = 3
od["d"] = 4
for key, value in od.items():
    print(key, value)

print("\nAfter:\n")
od["c"] = 5
for key, value in od.items():
    print(key, value)

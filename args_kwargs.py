# sum_integers_args.py
def my_sum(*args):
    result = 0
# Iterating over the Python args tuple
    for x in args:
        result += x
    return result

print(my_sum(1, 2, 3))


# concatenate.py

def concatenate(**kwargs):   #unpacking operator (**)
    result = ""
    # Iterating over the Python kwargs dictionary
    for arg in kwargs.values():
        result += arg
    return result

print(concatenate(a="Real", b="Python", c="Is", d="Great", e="!"))

#if you don’t specify .values(), your function will iterate over the keys 
# #of your Python kwargs dictionary

##############
# function that takes a changeable number of both positional and named arguments?
# Order counts!
##############

# correct_function_definition.py
def my_function(a, b, *args, **kwargs):
    pass

#examples of unpacking
# extract_list_body.py
my_list = [1, 2, 3, 4, 5, 6]

a, *b, c = my_list

print(a)
print(b)
print(c)


#merge two dictionaries
# merging_dicts.py
my_first_dict = {"A": 1, "B": 2}
my_second_dict = {"C": 3, "D": 4}
my_merged_dict = {**my_first_dict, **my_second_dict}

print(my_merged_dict)
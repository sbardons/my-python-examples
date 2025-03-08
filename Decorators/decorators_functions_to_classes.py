""" A decorator can replace a function wit a callable class instance.
Doing so allows to add properties and even methods to the decorate function."""

import random


class Elephant:  # class decorator
    def __init__(self, fnc):
        self._fnc = fnc
        self._memory = []

    def __call__(self):

        retval = self._fnc()
        self._memory.append(retval)
        return retval

    def memory(self):

        return self._memory


@Elephant
def random_odd_digit():
    return random.choice([1, 5, 6, 7, 9])


print(random_odd_digit())
print(random_odd_digit.memory())
print(random_odd_digit())
print(random_odd_digit.memory())

# 5
# [5]
# 9
# [5, 9]

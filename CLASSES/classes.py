""" from https://www.youtube.com/playlist?list=PLR-r0edywujedM6cbbrvWec18K6Rdk9W1
    1,2                 """

import statistics


class NumberList:
    def __init__(self, *numbers):
        self._data = numbers
        self.lenghta = len(numbers)

    def mean(self):
        return statistics.mean(self._data)

    @property  # better than above
    def lenght(self):
        return len(self._data)


# Create an object of type NumberList
fibo = NumberList(1, 1, 2, 3, 5)

# Call the NumberList.mean() method
print("mean: {}".format(fibo.mean()))
print("length1: {}".format(fibo.lenghta))

# Get the NumberList.lenght property
print("length2: {}".format(fibo.lenght))

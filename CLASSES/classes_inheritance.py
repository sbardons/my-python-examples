import statistics


class NumberList(list):  # inherits from list
    def __init__(self, *numbers):

        for number in numbers:
            if not isinstance(number, (int, float)):
                raise TypeError("Expecting numbers")
        super().__init__(numbers)  # class we are building upon

    def mean(self):
        return statistics.mean(self)

    @property
    def lenght(self):
        return len(self)


# Create an object of type NumberList
fibo = NumberList(1, 1, 2, 3, 5)
for number in fibo:
    print(number)

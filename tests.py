# alphas = np.logspace(-6, 6, 200)


# import pandas as pd
# data = {"a":[2,3,4], "b":[5,6,0], "c":[0,0,4]}
# df = pd.DataFrame(data)

# df1 = df.where(df !=0, 1)


# def my_sum(*args):
#     result = 0
# # Iterating over the Python args tuple
#     for x in args:
#         result += x
#     return result


# def main():
#     print("Iterating over")
#     numbers_list = [1,2,3]
#     somma = my_sum(numbers_list)
#     print(f"Somma is {somma}")

# if __name__ == '__main__':
#     main

from datetime import date
from datetime import datetime as dt

dt(2023, 5, 1).date()
dt(2023, 5, 1).datetime()

dt.strptime("2021-10-17 00:00:00", "%Y-%m-%d %H:%M:%S")

type(dt.strptime("2021-10-17 00:00:00", "%Y-%m-%d %H:%M:%S"))


from datetime import datetime

date_string = "21 June, 2018"

print("date_string =", date_string)
print("type of date_string =", type(date_string))

date_object = datetime.strptime(date_string, "%d %B, %Y")

print("date_object =", date_object)
print("type of date_object =", type(date_object))

import sys

try:
    sys.exit("This is an exit!")
except SystemExit as message:
    print(message)

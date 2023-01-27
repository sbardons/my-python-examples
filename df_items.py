"""The items() method generates an iterator object of the DataFrame, 
allowing us to iterate each column of the DataFrame."""


import pandas as pd

data = {
  "firstname": ["Sally", "Mary", "John"],
  "age": [50, 40, 30],
  "favourite color": ['blue', 'red', 'green']
}

df = pd.DataFrame(data)

for x, y in df.items():
  print(x)
  print(y)
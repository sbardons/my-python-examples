from my_package.module import *


data = {
    "firstname": ["Sally", "Mary", "John"],
    "age": [50, 40, 30],
    "favourite color": ["blue", "red", "green"],
}

df = pd.DataFrame(data)  # but error here: pd is not defined
df.head()

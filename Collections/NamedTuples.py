"""NamedTuple: factory function for creating tuple subclasses with named fields
https://docs.python.org/3/library/collections.html#collections.namedtuple
"""

from collections import namedtuple

##### the issue, readability
color = (55, 155, 255)
color[0]

# dictionary, this is not immutable any longer, maybe we wanted this
# they require typing
color = {"red": 55, "green": 155, "blue": 255}
print(color["red"])

# namedtuple, good compromise
Color = namedtuple("Color", ["red", "green", "blue"])

color = Color(blue=55, green=155, red=255)
white = Color(255, 255, 255)
white.blue

print(color.blue)
print(color[1])  # this will still work

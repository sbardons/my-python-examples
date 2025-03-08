# dirty trick
import sys

sys.path.append("../libs")

from my_package.classes import MyClass

if __name__ == "__main__":
    a = MyClass("a")
    print(a)

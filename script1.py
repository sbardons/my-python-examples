# Explanation of __name___ == "__main__"

https://www.youtube.com/watch?v=o4XveLyI6YU


# print(dir())

# print(f"script1's __name__ is equal to {__name__}")


def do_something():
    print('Running one million lines of code')


if __name__ == '__main__':
    do_something()
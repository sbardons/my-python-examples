# from https://k0nze.dev/posts/python-relative-imports-vscode/


from libs.my_package.classes_basic_example import MyClass

if __name__ == "__main__":
    a = MyClass("a")
    print(a)


from libs.my_package import module

data = {
    "firstname": ["Sally", "Mary", "John"],
    "age": [50, 40, 30],
    "favourite color": ["blue", "red", "green"],
}

df = pd.DataFrame(data)

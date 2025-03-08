class MyClass:
    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return self.name


# Example
class User:
    """Description"""

    def __init__(self, full_name, birthday):
        self.name = full_name
        self.birthday = birthday

        # Extract first and last name
        name_pieces = full_name.split(" ")
        self.first_name = name_pieces[0]
        self.last_name = name_pieces[1]


user = User("Dave Bowman", "19761209")
print(user.name)
print(user.last_name)

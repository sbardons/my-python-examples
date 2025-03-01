"""F strings and classes"""

name = 'Silvia'
print(f"Hello, My name is {name}")


#Frequent use in our pipelines
tables = ['SRS', 'DAP']
for table in tables:
    aggregate_table = cluster.sql(f'SELECT * FROM config_adr_{table}')


#Example of how getattr works with attributes and methods of a class to make them dynamic

class Member:
    def __init__(self, name, surname):
        self.first_name = name
        self.surname = surname



#initialise object
member = Member('Silvia', 'Bardoni')
member.first_name
member.surname

#getattr
getattr(member, 'first_name')
getattr(member, 'surname')


#cases where we do not know in advance which attribute we want
for x in ['first_name', 'surname']:
    member.x             #THIS IS NOT POSSIBLE

#This is possible
for x in ['first_name', 'surname']:
    getattr(member, x)


#It means we can use f strings
for x in ['first_', 'sur']:
    getattr(member, f'{x}name')


                                #####################################

#This applies to methods as well:
#example
class Member:
    def __init__(self, name, surname):
        self.first_name = name
        self.surname = surname

    def say_hello(self, x):
        print (f"Good {x} {self.first_name}!")
        return

    def say_bye(self, x):
        print (f"Have a nice {x} {self.first_name}!")
        return

member = Member('John', 'Smith')
member.first_name

member.say_hello('day')
getattr(member, 'say_hello')('day')
getattr(member, 'say_bye')('day')


#It means we can use f strings
for x in ['say_hello', 'say_bye']:
    getattr(member, f'{x}')('day')




#########################################################


"""Difference between extend and append"""
x = [1, 2, 3]
x.append([4, 5])  #appends a specified object at the end of the list
print(x)


y = [1, 2, 3]
y.extend([4, 5])  #extends the list by appending elements from the specified iterable
print(y)

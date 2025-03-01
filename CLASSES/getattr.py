class Yeah(object):
    def __init__(self, name):
        self.name = name
    # Gets called when an attribute is accessed
    def __getattribute__(self, item):
        print ('__getattribute__ '), item
        # Calling the super class to avoid recursion
        return super(Yeah, self).__getattribute__(item)
    # Gets called when the item is not found via __getattribute__
    def __getattr__(self, item):
        print ('__getattr__ '), item
        return super(Yeah, self).__setattr__(item, 'orphan')

y1 = Yeah('yes')
y1.name

y1.foo

y1.foo

y1.goo

y1.__dict__
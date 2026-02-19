# don't just decorate, decorate tastefully

# IMPORTING
# if the user has correctly installed rising-registry from pypi as shown below
# (in terminal run "pip install rising-garnish" or pip install --upgrade rising-garnish)
from garnish import garnish

# CREATING A BASIC DECORATOR USING 'garnish'

# create a function which takes a func parameter
# and decorate it with @garnish

@garnish
def example(func):
    func.is_decorated = True
    return func

# USING A BASIC DECORATOR CREATED USING 'garnish'

# there are two ways to use a garnish decorator

@example
def f1():
    # function to be decorated
    pass

print(f1.is_decorated) # -> True

def f2():
    # function to be decorated
    pass

f2 = example @ f2
# or f2 @= example_decorator

print(f2.is_decorated) # -> True

# CREATING AN ADVANCED DECORATOR USING GARNISH

# nothing changes except the parameters
# garnish allows you to add extra parameters and keywords to your decorators with ease

@garnish
def example2(func, is_decorated=True):
    func.is_decorated = is_decorated
    return func

# USING AN ADVANCED GARNISH DECORATOR

# basic use:
# if your parameter is optional, you can use it as usual
@example2
def f3():
    pass

print(f3.is_decorated) # -> True (the default value)

# advanced use

@example2.use(False)
def f4():
    pass

print(f4.is_decorated) # -> False
# now your decorator's behavior can change depending on the parameters you pass in

# STORING AN ADVANCED DECORATION FOR MULTIPLE USE

# when you use .use() it creates a new decorator object
# which always uses the arguments you passed in
not_decorated = example2.use(False)

@not_decorated
def f5():
    pass

print(f5.is_decorated) # -> False







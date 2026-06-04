# We use args when we combine all incoming inputs together in a formm of tupple , so args is a tuple
def sum(*args):
    print(type(args))
    print(args)

sum(5,7,0,8)
sum(1,8,0)

# Now write the sum fuction efficiently
from functools import reduce
def sum(a,b):
    return a+b

def add(*args):
    # args is a tupple now we can use reduce
    return reduce(sum,args)
print(add(4,9,12,20))

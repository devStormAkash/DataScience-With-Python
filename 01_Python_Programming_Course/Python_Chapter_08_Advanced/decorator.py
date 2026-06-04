# Decorator is a function that takes function as parameter and modify our old function and return a new function
def decorator(func):
    def wrapper():
        print("I want to greet my Indian brothers and sisters....")
        func()
        print("I have done my job thank you.....")
    return wrapper
@decorator
def greet():
    print("Hello Indians")
# greet()
# But we want to decorate the greet function
# After decorating the greet function we are going to use it
# f = decorator(greet)
# f()
# But it can be done simply by adding @decorator in greet
greet()

# Another example

def repeat(n):
    def deco(hello):
        def wrap(str):
            for i in range(1,n+1):
                hello(str)
        return wrap
    return deco        

@repeat(10)
def hello(a):
    print(f"Hello ! {a}")

hello("Humans")    


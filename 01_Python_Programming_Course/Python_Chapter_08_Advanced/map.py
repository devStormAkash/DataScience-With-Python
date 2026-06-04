#In Python, map() is used for applying a function to each item in an iterable (like a list or tuple) and returning a map object, which is an iterator. It's a powerful tool for transforming data efficiently without needing explicit loops

# Example of 1st map
lst = [3,8,0,5,7,23,19]
def days(a):
    c = a**3 - a**2
    return f"{c} Days"
result = map(days,lst)
print(type(result))
print(result)# Now 'result' is a map object . we will typecast it to the list
result = list(result)
print(result)

# Example of 2nd map using the lambda function
a = [1,2,3,4,0,9,7,6]
square = list(map(lambda x : x**2 ,a))
print(square)

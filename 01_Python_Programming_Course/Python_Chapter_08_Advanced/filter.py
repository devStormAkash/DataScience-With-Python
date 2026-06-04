#In Python, filter() is used to filter elements from an iterable based on a specified condition. It applies a function that returns True or False for each item, keeping only those that satisfy the condition.

# Examaple of filter
def divisible_by_5(a):
    return a%5 == 0

lst = [4,7,10,46,25,9,95,5,1,4]
multiple_of_5 = filter(divisible_by_5,lst)
print(type(multiple_of_5)) # It is filter object 
multiple_of_5 = list(multiple_of_5)# Typecast filter into list
print(multiple_of_5)
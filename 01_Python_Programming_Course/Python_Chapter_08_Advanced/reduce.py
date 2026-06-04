#In Python, reduce() is used to apply a function cumulatively to the elements of an iterable, reducing them to a single value. It's part of the functools module.

from functools import reduce

# 1st example of reduce
lst = [1,2,3,4,5,6,7,8]
'''   [2,3,4,5,6,7,8]
      [6,4,5,6,7,8]
      [24,5,6,7,8]
      [120,6,7,8]
      [720,7,8]
      [5040,8]
      [40320]
'''
def mul(a,b):
    return a*b
result = reduce(mul,lst) # Int type
print(type(result))
print(result)
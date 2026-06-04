# Creating list
marks = [34,78,9,59,66,23,9]
print(marks)
marks.append(89)
print(marks)
print("The number of occurrences of {} is {}".format(9,marks.count(9)))
marks.reverse()
print(marks)
marks2 = [0,1,2,3]
marks.extend(marks2)
print(marks)
marks.sort()
print((marks))
# List comprehension
# Create table
arr = []
for i in range(1,11):
    arr.append(8*i)
print(arr)    

# Now do it in one line
arr2 = [8*i for i in range(1,11)]
print(arr2)
arr2.append(1000)
print(arr2)
# Exponential table
arr3 = [i**2 for i in range(1,101)]
print((arr3))

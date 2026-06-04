# Default arguements
def division(a,b, add = 0):
    return (a+add)/b

# Without passing default arguement
print("Without passing default arguement")
print(division(10,5))
print(division(18,3))

# Now pass default arguement value
print("Now pass default arguement value")
print(division(10,5,9))
print(division(18,3,6))


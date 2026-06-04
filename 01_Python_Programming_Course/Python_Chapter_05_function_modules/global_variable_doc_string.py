def exponential(a,b):
    y = 10
    return a**b

print((exponential(2,4)))
# print(y) can not print , as y is local variable

def floorDivision(a,b):
    global z # Here we globalize the z first
    z = 17  
    return a//b

print(floorDivision(19,4))
print(z)

# Understanding doc strings
def sum(a,b):
    '''
    Prametrs 
    a : first number
    b : second number

    Return
    sum of a & b   
    '''
    return a+b

print(sum.__doc__)
    


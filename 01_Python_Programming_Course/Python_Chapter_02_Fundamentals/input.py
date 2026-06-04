a = input("Enter 1st Number : ") # Always input is string
print(a)

b = input("Enter 2nd Number : ")
print(b)

print(int(a)+4)

# Now taking input as integer by typecasting string into integer

c = int(input("Enter 1st Number : "))
print(c)

d = int(input("Enter 2nd Number : "))
print(d)

print("The sum of c & d is : " + str(c + d))

# format strings , f-strings
name = input("Enter name : ")
age = int(input("Enter age : "))
print(f"Hello {name} , you are {age} years old")
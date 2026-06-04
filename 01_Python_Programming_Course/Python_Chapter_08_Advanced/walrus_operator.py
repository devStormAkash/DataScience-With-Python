#The walrus operator (:=) in Python is used for assignment within expressions, allowing you to assign a value to a variable while still using it in an expression. It helps make code more concise and improves readability.

# Typically useful in loops, conditions, and list comprehensions where you’d otherwise need separate assignments.

# Exaple - 1
flag = True
print(flag)
flag = False
print(flag)
# Can be done by walrus operator
print(flag:= True)

# Example - 2
def slow_function():
    print("Something else.....")
    print("Something else.....")
    print("Something else.....")
    print("Something else.....")
    print("Something else.....")
    return 8
if (a:=slow_function())>4:
    print(a)
else:
    print("It is not greater than 4")    

# Example - 3
foods = list()    
while True:
    food = input("Enter food name : ")
    if(food == "q"):
        break
    foods.append(food)

# But we can do it by walrus operator by in few lines
fruits = list()    
while (fruit:=input("Enter fruit name : ")) != "q":
    fruits.append(fruit)

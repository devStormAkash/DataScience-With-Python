while True:
    a = int(input("Enter value 1 : "))
    b = int(input("Enter value 2 : "))

    if b == 0 :
        raise ValueError("Division by zero is not defined") # When we  raise error it stops execution and throw an error
    print(a/b)

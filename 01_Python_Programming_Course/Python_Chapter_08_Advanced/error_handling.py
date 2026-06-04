'''
while True:
    try:
        a = int(input("Enter 1st number : "))
        b = int(input("Enter 2nd number : "))
        print((a/b))
    except:
        print("An unknown error occured")    


'''
'''
while True:
    try:
        a = int(input("Enter 1st number : "))
        b = int(input("Enter 2nd number : "))
        print((a/b))
    except Exception as e:
        e.add_note("You are not giving right values")
        print("Unkonwn error occurred!",e)    


'''
while True:
    try:
        a = int(input("Enter 1st number : "))
        b = int(input("Enter 2nd number : "))
        print((a/b))
    except ValueError:
        print("Don't perform wrong typecast")    
    except NameError:
        print(f"string {a} and {b} is not defined")    
    except ZeroDivisionError:
        print("Division by Zero is not defined")    
    except Exception as e:    
        print("Unkonwn error occurred!",e)    

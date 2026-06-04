while True:
    try :
        a = int(input("Enter value 1 : "))
        b = int(input("Enter value 2 : "))
        print(a/b)

    except Exception as e:
        print(e)    
    finally: # It will always execute irrespective of exception
        print("Have a nice day...")     
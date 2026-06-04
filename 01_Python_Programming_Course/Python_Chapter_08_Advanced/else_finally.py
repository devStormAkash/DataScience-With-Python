try :
    a = int(input("Enter value 1 : "))
    b = int(input("Enter value 2 : "))
    print(a/b)

except Exception as e:
    print(e)    
else: # It executes only when there is no exception
    print("Your division is done")   

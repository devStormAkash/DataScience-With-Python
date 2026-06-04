import argparse

if __name__ == "__main__":

    parser = argparse.ArgumentParser(description="Simple Calculator")
    # Add argument 
    parser.add_argument("num1",type=float,help="Enter first number")
    parser.add_argument("num2",type=float,help="Enter second number")
    parser.add_argument("operation",choices=["add","mul","sub","div"],help="Operation to perform")

    # Parse the arguements
    args = parser.parse_args()
    # print(args.num1)
    # print(args.num2)
    # print(args.operation)
    a = int(args.num1)
    b = int(args.num2)
    if(args.operation == "add"):
        print(f"The sum of {a} and {b} is {a+b}")
    elif(args.operation == "mul"):
        print(f"The multiplication of {a} and {b} is {a*b}")
    elif(args.operation == "div"):
        print(f"The division of {a} and {b} is {a/b}")
    elif(args.operation == "add"):
        print(f"The subtraction of {a} and {b} is {a-b}")
    else: 
        raise NameError("Some Error Occurred!!")    
        

luckyNumber  = int(input("Enter lucky number between 1 to 10 : "))

match luckyNumber :
    case 1 : print("RCB will win the trophy in 2025")
    case 2 : print("You won $2")
    case 5 : print("There is no substitute of hard work")
    case _ : print("Better luck next time")
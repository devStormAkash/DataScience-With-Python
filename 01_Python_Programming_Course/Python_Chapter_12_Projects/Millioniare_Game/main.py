quiz = [
    ["What is the capital of France?", "Paris", "London", "Berlin", "Madrid", 1],
    ["Which planet is known as the Red Planet?", "Earth", "Mars", "Jupiter", "Venus", 2],
    ["Who wrote 'Romeo and Juliet'?", "Charles Dickens", "Leo Tolstoy", "William Shakespeare", "Mark Twain", 3],
    ["What is the boiling point of water?", "90°C", "80°C", "100°C", "120°C", 3],
    ["Which gas do plants use for photosynthesis?", "Oxygen", "Carbon Dioxide", "Hydrogen", "Nitrogen", 2],
    ["Who was the first president of the United States?", "Abraham Lincoln", "George Washington", "John Adams", "Thomas Jefferson", 2],
    ["What is the largest mammal?", "Elephant", "Whale Shark", "Blue Whale", "Giraffe", 3],
    ["Which continent is the Sahara Desert located in?", "Asia", "Australia", "Africa", "Europe", 3],
    ["What is the smallest prime number?", "1", "2", "3", "0", 2],
    ["In which year did World War II end?", "1942", "1944", "1945", "1946", 3],
    ["What is the main language spoken in Brazil?", "Spanish", "Portuguese", "French", "English", 2],
    ["Which element has the symbol 'O'?", "Osmium", "Oxygen", "Gold", "Silver", 2],
    ["What is the square root of 144?", "11", "12", "13", "14", 2],
    ["Which is the longest river in the world?", "Amazon", "Nile", "Yangtze", "Ganges", 2],
    ["Which instrument has keys, pedals, and strings?", "Guitar", "Violin", "Piano", "Flute", 3]
]

point = 0
for question in quiz:
    print(question[0])
    print(f"1.{question[1]}\n2.{question[2]}\n3.{question[3]}\n4.{question[4]}")
    ans = int(input("Enter correct option : "))
    if ans == question[5] :
        print("Correct ✅")
        point+=1
    else:
        print("Wrong ❌")
        print("Correct answer is :",question[question[5]])
        print("Better Luck Next Time!")
        break
print(f"Your score is {point}/15") 

if point in range(1,3):
    print("Don't be broken down fight for future")
elif point in range(3,8):
    print("You won a Cricket Bat")
elif point in range(8,13):
    print("You won Iphone Apple 12 PRO Max")
elif point in range(13,16):
    print("You won Rolls Royace")

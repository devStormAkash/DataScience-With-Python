# When we use kwargs then all the data stored in combined form as dictionary by name kwargs
def studentMarks(**kwargs):
    print(type(kwargs))
    print(kwargs)
 
studentMarks(Akash = 9.5,Ankan = 9.7,Rupam = 8.9, Aniruddha = 8.5)

# Creating Marks function with kwargs efficiently
def student_marks(**kwargs):
    for item in kwargs.keys():
        print(f"{item} obtained the cgpa {kwargs[item]}")

student_marks(Akash = 9.5,Ankan = 9.7,Rupam = 8.9, Aniruddha = 8.5)

class Student:
    def __init__(self,name,cgpa):
        self.name = name
        self.cgpa = cgpa
    @property    # It is getter
    def first_name(self):
        list = self.name.split(" ")    
        return list[0]
    @first_name.setter # Remember always the name of function used in getter and setter is same
    def first_name(self,first_name):
        list = self.name.split(" ")
        self.name = f"{first_name} {list[1]}"




s = Student("Akash Giri",9.5)        
print(s.name)
s.age = 19
print(s.age)

# Now we want the first name of student

'''
print(s.first_name())
s.first_name_change("Aparna")        
print(s.name)
'''
# Now we can do it by getter setter
print(s.first_name)
s.first_name = "Sankar"
print(s.name)
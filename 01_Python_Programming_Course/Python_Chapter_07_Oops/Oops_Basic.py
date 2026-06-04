# Creating a class of employee
class Employee:
    company = "HP"
    def get_salary(self): # self is a reference to the current instance of the class. It allows you to access instance attributes and methods within the class.

        return 15500
    

# Creating object of the class
e1 = Employee() # An object of class employee is created
e2 = Employee() 
print(e1.get_salary())
print(e2.get_salary())
print(e1.company)

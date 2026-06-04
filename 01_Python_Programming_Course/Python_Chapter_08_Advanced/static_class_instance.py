class Employee:
    company = "HP"
    def __init__(self, name , salary):
        self.name = name
        self.salary = salary
    # Instance method(default)
    def get_info(self):
        return print(f"The name of employee is {self.name} and salary is {self.salary}")    

    # Write a function for adding
    '''
    It will work but we don't want to supply heavy object self , we want only the addition
    def sum(self,x,y):
        return x + y
    
    '''
    # Static Method
    @staticmethod
    def sum(x,y):
        return x+y
    
    # Class Method
    # Using cls, you can access class attributes, modify class-level variables, and even create new instances of the class within the method

    @classmethod
    def company_name(cls):
        return cls.company
    
    @classmethod
    def change_company(cls,new_name):
        cls.company = new_name       


e1 = Employee("Akash Giri",50000)
e1.get_info()
# print(e1.sum(7,9)) it will not work until function of sum used instance variable(self) 
print(e1.sum(5,6))
print(e1.company_name())
e1.change_company("ASUS")
print(e1.company_name())
print(Employee.company)

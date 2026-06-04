class Employee:
    company = "Google" # It is Class attribute
    def __init__(self, id, name , salary , bond,company):
        self.id = id
        self.name = name
        self.salary = salary
        self.bond = bond
        self.company = company

    def get_salary(self):
        return self.salary
    def get_info(self):
        return print(f"{self.name} with ID : {self.id} has a salary of {self.salary} in the company {self.company} for {self.bond} years")
    

e1 = Employee("24D80062","Akash Giri",57000,8,"Microsoft")
print(e1.name)
print(e1.company) # It will always print the instance attribute whenever present , if not present then prints the class attribute
print(Employee.company) # It will always prints the class attribute

# Object Introspection
# It shows all the the methods related to that object
print(dir(e1))
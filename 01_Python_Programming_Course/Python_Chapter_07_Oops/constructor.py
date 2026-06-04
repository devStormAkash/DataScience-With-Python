# Creating a class with constructor
class Employee:
    company = "Google"
    def __init__(self, id, name , salary , bond):
        self.id = id
        self.name = name
        self.salary = salary
        self.bond = bond

    def get_salary(self):
        return self.salary
    def get_info(self):
        return print(f"{self.name} with ID : {self.id} has a salary of {self.salary} in the company {self.company} for {self.bond} years")
    
    
# Creating the object
e1 = Employee("24D80062","Akash Giri",45000,7)
print(e1.bond)
print(e1.get_salary())
e2 = Employee("24D80063","Ankan Mandal",50000,6)
e2.get_info()
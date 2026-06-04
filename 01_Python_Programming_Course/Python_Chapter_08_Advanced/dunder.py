class Employee:
    # 4 examples of dunder or magic methods
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary
    def  __str__(self):
        return f"The name of employee {self.name} and his salary is {self.salary}"
    def __repr__(self): # Mostly used by developper for debugging
        return f"name : {self.name}\nsalary : {self.salary}"
    def __len__(self):
        return len(self.name)
    
e = Employee("Utkarsh Gupta",56787)
print(str(e))
print(repr(e))
print(len(e))
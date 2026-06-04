# Class
class Animal:
    location = "New Zealand"
    def __init__(self, name):
        self.name = name
    def get_sound(self):
        return print("A generic sound..")
    

class Dog(Animal): # Inherited from its parent class Animal
    def get_sound(self):
        super().get_sound() # We are using the get_sound method of parent
        return print("Woow woow")
    

class Puppy(Dog):  # Inherited from its parent class Dog
    def get_sound(self):
        print("Maamaa mamaa...")

        
# Object
print("Object of Animal")
a = Animal("dog")    
a.get_sound()
print()

print("Object of Dog , which is inherited from Animal")
b = Dog("Bruno")
b.get_sound()
print()

print("Object of puppy , which is inherited from dog")
c = Puppy("Muku")
print(c.name)
c.get_sound()


class Point:
    def __init__(self,x,y):
        self.x = x
        self.y = y
    def sum(self,p):
        return Point((self.x + p.x),(self.y+p.y))
    def print_point(self):
        print(f"(x,y) == ({self.x},{self.y})")
    def __add__(self,p):
        return  Point((self.x + p.x),(self.y+p.y)) 


p1 = Point(2,7)    
p2 = Point(4,1)
p1.print_point()
p2.print_point()
# Now we add p1 and p2
p = p1.sum(p2)
p.print_point()
# Can we do p = p1 + p2 , yes by operator overloading
p = p1 + p2 # We overloaded the + operator by writing __add__ function
p.print_point()
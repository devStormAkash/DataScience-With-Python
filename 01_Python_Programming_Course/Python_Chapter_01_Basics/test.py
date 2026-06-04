a = list(range(10))
print(a)
b = list(range(10))
print(b)
c = list(zip(a,b))
print(c)
d = [x+y for x,y in c]
print(d)
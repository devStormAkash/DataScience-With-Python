# tuple is ordered, immutable and collection of same or different datatype
tupl = (5,9,12,3,0,1,5,12)
print(tupl)
tupl1 = (1)
print(type(tupl1))
tupl2 = (1,)
print(type(tupl2))
print(tupl[2])
# tupl[2] = 78 not allowed as tuple is immutable
print(tupl.count(5))
print(tupl.index(12))

# Tuple unpacking
my_tuple = (5,9,0,2)
a,b,c,d = my_tuple
print(a,b,c,d)

# Mixed datatype in tuple
tupl3 = ("NIT Durgapur",2025,9.55)
print(tupl3)
institute,year,cgpa = tupl3
print("Institute : ",institute)
print("Year : ",year)
print("CGPA : ",cgpa)


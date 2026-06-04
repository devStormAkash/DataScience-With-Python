name = "Akash0123456789"

#  A   k   a   s   h   0   1   2   3   4   5   6   7   8   9
#  0   1   2   3   4   5   6   7   8   9   10  11  12  13  14 

print(name[1:9])
print(name[4:13])
print(name[:7]) # if first place is empty then it is considered to 0
print(name[3:]) # if second place is empty then it is considered to length
print(name[4:-10]) # name[4:-10] is equivalent to name[4: 15-10] =~ name[4:5]
print(name[4:-13]) # name[4:-13] is equivalent to name[4: 15-13] =~ name[4:2] which is not valid so will not printed but not give error

print(name[1:13:1]) # print first character then skips 1-1 character and then again start printing
print(name[1:13:2]) # print first character then skips 2-1 character and then again start printing
print(name[1:13:3]) # print first character then skips 3-1 character and then again start printing



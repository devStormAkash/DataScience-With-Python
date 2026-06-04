# Usage of break keyword
for i in range(1,16):
    print(i)
    if(i == 10):
        break # break or stop the whole loop when condtion becomes true
      
print()

# Usage of continue keyword
for i in range(1,16):
    if(i == 10):
        continue # continue the loop from this line without executing the lines below the continue keyword for this iteration
    print(i)
print()

#Usage of pass keyword

a = 6
if(a==6):
    pass  # pass means do nothing when the condition becomes true
print("End of programme.....")


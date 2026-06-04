name = "hello World to Swami vivekananda"
# name[0] ="n" not allowed as string are immutable
print(name)
print(len(name))
print(name.upper())
print(name.lower())
print(name.title())
print(name.capitalize())


text = " \thello brother  "
print(text)
print(text.strip())
print(text.lstrip()) # left strip
print(text.rstrip()) # right strip

text2 = "Python is very fun"
print(text2)
print(text2.find("is"))
print(text2.replace("fun","awesome"))

text3 = "Apple,Banana,Coconut,Grapes"
fruits = text3.split(",")
print(fruits)
fruits = "_".join(fruits)
print(fruits)

text4  = "Akash124"
print(text4.isalpha())
print(text4.isalnum())  
print(text4.isdigit())
print(text4.isspace())







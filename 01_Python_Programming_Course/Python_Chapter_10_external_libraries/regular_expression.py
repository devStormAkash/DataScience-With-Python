import re
text = "The quick brown fox jump over the lazy dog and the dog bites the fox in anger."
# Through search we can only find the first occurence of that object
r = re.search("fox",text)
print(type(r))
print(r)
if r:
    print("Match found")
    print("Start index : ",r.start())
    print("End index : ",r.end())

# Find all occurrence 
matches = re.findall("the",text,re.IGNORECASE)     # case insensetive search
print("Matches : ",matches)

# Now replace one word by another
new_text = re.sub("fox", "elephant",text)
print(new_text)

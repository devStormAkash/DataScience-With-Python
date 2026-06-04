marks = {
    "Akash" : 89,
    "Rupam" : 90,
    "Ankan" : 99,
    "Aniruddha" : 78,
    "Adyan" : 67,
    "Subhayan" : 83
}
print(marks.keys()) #dict_keys(['Akash', 'Rupam', 'Ankan', 'Aniruddha', 'Adyan', 'Subhayan'])
print(marks.values()) #dict_values([89, 90, 99, 78, 67, 83])
print(marks.items()) #dict_items([('Akash', 89), ('Rupam', 90), ('Ankan', 99), ('Aniruddha', 78), ('Adyan', 67), ('Subhayan', 83)])
marks.pop("Akash") # {'Rupam': 90, 'Ankan': 99, 'Aniruddha': 78, 'Adyan': 67, 'Subhayan': 83}
print(marks) 
marks.clear()
print(marks) # Empty dictionary

# Comprehension
square = {i: i**2 for i in range(0,21)}
print(square)
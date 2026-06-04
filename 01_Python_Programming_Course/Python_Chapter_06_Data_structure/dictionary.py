# Dictionary is key value pair and mutable, Fast look up and structured data
bio = {
    "Name" : "Akash Giri",
    "Age"  : 19 ,
    "CGPA" : 9.5,
    "Year" : 2025,
    "Institute" : "NIT DGP"
}
print(bio,type(bio))
print(bio["Institute"])
print(bio["Year"])
bio["Age"] = 20
print(bio)
bio["Institute"] = "IIT KGP"
print(bio)
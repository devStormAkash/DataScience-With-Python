import requests
r = requests.get("https://api.github.com/users/akash")
print(r.text)

with open("akash.txt","w") as f:
    f.write(r.text)

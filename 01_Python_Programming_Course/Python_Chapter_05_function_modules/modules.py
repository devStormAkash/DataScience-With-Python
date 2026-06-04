# Two types of module in python
# 1. Built in module
# 2. External modules

# Built in Modules
import math
import os
print(math.sqrt(144))
print(math.cbrt(512))

# External modules
import hello
hello.greet()

import requests
r = requests.get("https://www.youtube.com")
print(r.text)


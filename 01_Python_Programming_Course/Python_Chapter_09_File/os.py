import os
a = os.listdir("C:\DataScience\Python_Programming_Course\Python_Chapter_09_File.py\MyFolder")
print(a)
print(type(a)) # It is list type
print(os.getcwd())
# Both the file paths exist here so it returns true
print(os.path.exists("C:\DataScience\Python_Programming_Course\Python_Chapter_09_File.py\MyFolder"))
print(os.path.exists("Python_Chapter_09_File.py"))

# Below file path doesnot exist so return false
print(os.path.exists("HARRY"))

# Remove files not directory using the os remove

#os.remove("Python_Chapter_09_File.py\MyFolder\jhon.txt") # Successfully removed the jhon.txt which was once prresent in MyFolder

# Remove the Directory  , it can delete only the empty directory
os.rmdir("Python_Chapter_09_File.py\MyFolder") # [WinError 145] The directory is not empty:
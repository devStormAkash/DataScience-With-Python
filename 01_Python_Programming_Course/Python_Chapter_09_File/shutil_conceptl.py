
# By using rmtree in shutil it deletes the whole directory empty or may not be empty both , use care fully
import shutil
# shutil.rmtree("C:\DataScience\Python_Programming_CoursePython_Chapter_09_File.py\MyFolder\Future")
#shutil.rmtree("C:\DataScience\Python_Programming_Course\Python_Chapter_09_File.py\MyFolder\Future")  successfully removed the 'Future' directory

shutil.copy("Python_Chapter_09_File.py\MyFolder\Dir\gom.txt","Python_Chapter_09_File.py\MyFolder\Dir\jhon.txt")

# Same we can move one file in another directory

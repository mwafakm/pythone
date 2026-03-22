



# Syntax of a class
# constructor = a special method that is called when an object is created
# self = a reference to the current instance of the class
# instance variable = a variable that is associated with an instance of a class
# class variable = a variable that is associated with a class
# __init_()  = a special method that is called when an object is created
#   any __ __ it is name   dander magic method




import pprint


class Member :

    def __init__(self):  # Self is argument that is passed to the constructor method
    
        print("This is the constructor method")

Member()
Member()
Member()

Member_one = Member()
Member_two = Member()
Member_three = Member()

print(Member_one.__class__)

# print(dir(Member))
# ليش منستخدم oop 

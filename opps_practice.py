'''First Understand: What is OOP?

OOP = Object-Oriented Programming

It is a way of writing programs by representing real-world things as:
--> objects
--> and blueprints called classes.'''

# 1. creating a class
class Person:
    pass

# 2. creating an object of the class
person1 = Person() #Person() This creates an object (or) this is a constructor which will create an object of the class Person and assign it to the variable person1
print(person1)
# now we creating 3 seperate objects of the class Person
'''
person2 = Person()
person3 = Person()
person4 = Person()
print(person2)
print(person3)
print(person4)
'''
'''
Class does NOT store actual student data.

The OBJECT stores actual data.
'''

# adding data to the object
person1.name = 'Abdul Rehman'
person1.age = 22
person1.city = 'Bengaluru'
print(person1.name)
print(person1.age)  
print(person1.city)

'''
But This Method is BAD

Why?

Because every time:

we must manually add data.

This becomes dangerous and messy.'''

'''
Solution → Constructor

Now we learn one of the MOST IMPORTANT topics in OOP.

Constructor (__init__)
Why Constructor Exists

Suppose every student MUST have:

name
age

Instead of manually assigning every time:

s1.name = "Abdul"

Python gives a better system:

constructor.
'''

# ---------- Example of Constructor ----------
class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age
'''
------------------- Understanding __init__

This is called:

-->constructor
-->initializer

It automatically runs when object is created.---------------------
'''
'''
Understanding self
self is a special keyword in Python. It represents the instance of the class. It is used to access the attributes and methods of the class in Python. When we create an object of a class, self refers to that specific object. It allows us to differentiate between different instances of the class and access their unique attributes and methods.
self means:
“Current object”
'''
# example how self look like
'''
s1 = Student("Abdul", 22)
self = s1
'''
'''
self.name = name
s1.name = "Abdul
'''
# let create by using constructor

class Student:
    def __init__(self,name,age,city):
        self.name = name
        self.age = age
        self.city = city
s1 = Student("Abdul Rehman",22,"Bengaluru")
print(s1.name)
print(s1.age)
print(s1.city)


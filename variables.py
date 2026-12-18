# Variables

#  defination : A variable in Python is a name used to store a value in memory so that the program can use or change it later.


# Syntax :-  Variable_name = value

# part of the syntax | Part | Meaning         
'''   
age   variable name   
=    assignment operator 
22    value stored     
'''
# examples
# age = 22
# name = 'Abdul Rehman'
# print(age)
# print(name)

# Multiple variables
a = 30
b = 40
c = 50
print(a, b, c)

#  Assiign Multiple values in one line
x, y, z = 10, 20, 30
print(x)
print(y)    
print(z)

''' --> example for multiple values are 


name,age,city = 'Abdul Rehman', 22, 'bengaluru'
print(name, age, city)
'''

# Same Value to Multiple Variables
p = q = r = 100
print(p)
print(q)
print(r)

''' --> example for same value to multiple variables


abdul = rehman = shariff = "Abdul Rehman "
print(abdul)
print(rehman)
print(shariff)
'''

# Variable Naming Rules
'''
1. Variable names must start with a letter (a-z, A-Z) or an underscore (_).
2. Variable names can contain letters, digits (0-9), and underscores (_).
3. Variable names are case-sensitive (e.g., age and Age are different variables).
4. Variable names cannot be the same as Python keywords (e.g., if, else, while, etc.).
5. Variable names should be descriptive and meaningful to improve code readability.
'''
''' --> example for variable naming rules

age = 22 
student_name = "Abdul"
city_ = bengaluru
'''

'''
---> examples for variable naming rules


city_ = "bengaluru"  # Allowed
print(city_) 

city2 = "bengaluru"  # Allowed
print(city2)

_city = "bengaluru"  # Allowed
print(_city)

2city = "bengaluru"  # Not Allowed
print(2city)

city@ = "bengaluru"  # Not Allowed
print(city@)

student-name = "Ali"  # Not Allowed
class = 10   # Not Allowed


keywords can not be used as variable names, for example:
if
else
while
for
class
def
return
import

etc
'''



# Dynamic Typing in Python 

# Defination :- Dynamic typing means that you can change the type of a variable after it has been created. In Python, you can assign a value of any type to a variable, and you can reassign a different type of value to the same variable without any issues.
name2 = "Abdul Rehman"
name2 = 22
print(name2)


# Checking Variable Type

# Defination :- To check the type of a variable in Python, you can use the built-in type() function. This function returns the type of the specified variable.

age = 22
print(type(age))  # Output: <class 'int'>
name  = "Abdul Rehman"
print(type(name))  # Output: <class 'str'>



# Case Sensitivity
age = 22
Age = 23
print(age)  # Output: 22
print(Age)  # Output: 23
# In this example, age and Age are treated as two different variables because variable names in Python are case-sensitive.


# Deleting Variables
# Defination :- In Python, you can delete a variable using the del statement. This removes the variable from memory, and you will no longer be able to access it.
age = 1000
print(age)  # Output: 1000
del age
# print(age)  # This will raise a NameError because the variable 'age' has been deleted.


age1 = 'rehman'
age2 = age1 + ' shariff'
print(age2)
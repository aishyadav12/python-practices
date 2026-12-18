# class A:
#     a = 100
#     b = 200
#     c = 300
# print(A.a)
# print(A.b)
# A.a = 2000
# print(A.a)
# creating a class
# class Person:
#     name = "Abdul Rehman"
#     age = 22
#     city = "Bengaluru"
# # creating an object of the class
# person1 = Person()
# print(person1.name)
# print(person1.age)
# print(person1.city)
# print(person1)

# create a class which will perform basic arthimetich operation for the 3 different objects.
# class operations:
#     a = 3
#     b = 5 
#     c = 6 
#     add = a + b + c
#     sub = c - b - a
#     mul = a * b * c

# print(operations.add,operations.sub,operations.mul)
# class operations:
#     def __init__(self,a,b,c):
#         self.a = a
#         self.b = b
#         self.c = c
#     def add(self):
#         return self.a + self.b + self.c
#     def sub(self):
#         return self.c - self.b - self.a
#     def mul(self):
#         return self.a * self.b * self.c
#         # print(add(),sub(),mul())
# op1 = operations(3,5,6)
# print(op1.add())
# print(op1.sub())
# print(op1.mul())

# # create persons personal details and need to display. the details are name,phno,age,gender,location etc.
# class person:
#     def __init__(self,name,phno,age,gender,location,nationality):
#         self.name = name
#         self.phno = phno
#         self.age = age
#         self.gender = gender
#         self.location = location
#         self.nationality = nationality
#     def display(self):
#         print(f"Name: {self.name}")
#         print(f"Phone Number: {self.phno}")
#         print(f"Age: {self.age}")
#         print(f"Gender: {self.gender}")
#         print(f"Location: {self.location}")
#         print(f"Nationality: {self.nationality}")
# person1 = person("Abdul Rehman",9999999999,23,'Male','Bengaluru','Indian')
# person1.display()

# # create a class called as college where 4 to 5 generic attributes and create 6 objects attributes as marks and disply the student result based on the marks.

# class college:
#     def __init__(self,name,location,course,student_name):
#         self.name = name
#         self.location = location
#         self.course = course
#         self.student_name = student_name
#     def result(self,english,kannada,hindi,maths,social,science):
#         total = english + kannada + hindi + maths + social + science
#         percentage = (total/600)*100
#         print(f"Student Name: {self.student_name}")
#         print(f"Total Marks: {total}")
#         print(f"Percentage: {percentage}%")
# student1 = college("KNS College","Bengaluru","AIML","Abdul")
# student1.result(85,90,80,95,88,92)                                                                                                                          

    
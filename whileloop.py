n = [9,3+4j,5.8,6,6.6,7.8,8+7j,2.3,5]
out = 0
i = 0
while(i<len(n)):
    if type(n[i])== int and 1 % 2 ==0 :
        out += n[i]
    i += 1
print(out)

# questions
# 1. n = [1,4,5,98,87,65,89,-2.0]
# out -> max = 98,min = -2 no in build function

n = [1,4,5,98,87,65,89,-2.0]
max = n[0]
i = 0
while(i<len(n)):
    if n[i]>max:
        max = n[i]
    i += 1
print(max)


min = n[0]
i = 0
while(i<len(n)):
    if n[i]<min:
        min = n[i]
    i += 1
print(min)

# 2.n=[1,2,3,4,5,6,7,8,9]
# k = number of sub lists
# if k ==3 out -> [[1,2,3],[4,5,6],[7,8,9]]
# if k == 2 out -> [[1,2],[3,4],[5,6],[7,8],[9]]
# if k == 4 out -> [[1,2,3,4],[5,6,7,8],[9]]


n = [1,2,3,4,5,6,7,8,9]
k = 5
out = []
i = 0
while(i<len(n)):
    out.append(n[i:i+k])
    i += k
print(out)


n1 = [1,2,'a','b','c',6,7]
n2  = [5,2,'c',4,7]
out = []
i = 0
while(i<len(n1)):
#     if n1[i] in n2:
#         out.append(n1[i])
#     i += 1
# print(out)
    if(n1[i] in n2) and (n1[i] not in out):
        out.append(n1[i])
    i += 1
print(out)



# class A:
#     a = 10
#     b = 20
# class B(A):
#     c = 30
#     d = 40
# class C(B):
#     e = 50
#     f = 60
# class D(C):
#     g = 60
#     h = 70
# obj = D()
# print(obj)

class A:
    a =  10
    b= 20
    def __init__(self):
        self.c = 100
        self.d = 200
    def display(self):
        print('class a object attributes')
        print(self.c, self.d)

class B(A):
    c = 30
    d = 40
    def __init__(self):
        super().__init__()
        self.x = 300
        self.y  = 400
    def display(self):
        super().display()
        print('class b object attributes')
        print(self.x,self.y)
class C(B):
    e = 50
    f = 60
    def __init__(self):
        super().__init__()
        self.p = 'hai'
        self.q = [1,2,3]

    def display(self):
        super().display()
        print('class c object attributers')
        print(self.p, self.q)

obj = C()
print(obj.__dict__)
obj.display()



class Person:
    def __init__(self):
        self.name = 'Abdul Rehman'
        self.age = 22
        self.city = 'Bengaluru'

    def display(self):
        print("Name : ", self.name)
        print('Age : ',self.age)
        print('City : ',self.city)

class Student(Person):
    def __init__(self):
        super().__init__()
        self.college = 'ABC College of Engineering'
        self.place = 'Banglore'
        self.email = 'abd123@gmail.com'
    def display(self):
        super().display()
        print('college_name : ',self.college)
        print('college_place :',self.place)
        print('college_email :',self.email)
class Cgpa(Student):
    def __init__(self):
        super().__init__()
        self.cgpa = 7.5
        self.backlogs = 0
    
    def display(self):
        super().display()
        print('cgpa :', self.cgpa)
        print('backlogs :',self.backlogs)

object = Cgpa()
print(object.__dict__)
object.display()
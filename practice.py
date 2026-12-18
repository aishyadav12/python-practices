# a = int(input("Enter a number"))
# if a % 6 == 0 & a% 8 == 0:
#     print("hot hot")
# elif a % 6 == 0:
#     print("sweet")
# elif a % 8 == 0:
#     print("hot")
# else:
#     print('Gay')

# a = 24
# if(a %6 == 0 and a % 8 == 0):
#     print("hott")
# elif a % 6 == 0:
#     print("sweet")
# elif a % 8 == 0:
#     print("hot")
# else:
#     print('Gay')

# a = 2026
# while(a == 2026):
#     print("present year")
#     break
# else:
#     print("not present year")
# a = 0
# while a <= 100 : 
#     print(a)
#     a +=1
#     if(a == 51):
#         print("half century")

# a = 0
# while a <= 100 : 
#     print(a)
#     a +=1
#     if(a == 51):
#         print("half century")
#         continue

# Print numbers from 1 to 10 using a while loop.
# Print all even numbers from 1 to 20.
# Print numbers from 10 to 1 (reverse order).
# Calculate the sum of first N natural numbers (take N as input).
# Print the multiplication table of a number (input from user).
# Count how many digits are in a given number.
# Reverse a number (e.g., 123 → 321).
# Check if a number is palindrome (121 → yes).

# a = 1 
# while(a <= 10):
#     print(a)
#     a += 1

# a = 1
# while(a <= 100):
#     if( a % 2==0):
#         print(a)
#     a +=1
    
# a = 10
# while(a <=10):
#     print(a)
#     a -= 1
#     if(a == 0):
#         break




# display numbers between 200 to 500
# a = 200
# while(a <= 500):
#     print(a)
#     a += 1

# # 100 to 1
# a = 100
# while(a >= 1):
#     print(a)
#     a -=1

# -1 to -100

# a = -1
# while(a >= -100):
#     print(a)
#     a -=1

# a = 0
# while(a <=100):
#     if(a % 2 == 0):
#         print(a)
#     a +=1

# # print odd numbers from 1 to 100
# a = 1
# while(a <= 100):
#     if(a % 2 != 0):
#         print(a)
#     a +=1   

# a = 1
# while(a <=100):
#     if(a % 3 == 0):
#         print(a)
#     a +=1

# # display multiples of 3 and 5 from 200 to 500
# a = 200
# while(a <= 500):
#     if(a % 3 == 0 and a % 5 == 0):
#         print(a)
#     a +=1


# a = 200
# while(a <= 500):
#     if(a % 3 == 0 and a % 7 == 0):
#         print(a)
#     a +=1

# # print multiples of 3 and 7  which are odd from 1 to 100
# a = 1 
# while(a <= 100):
#     if(a % 3==0 and a% 7==0 and a % 2 != 0):
#         print(a)
#     a+=1

# # to print mu;tiplies of 5 which is divisible by 9 from 1 to 500
# a = 1
# while(a <= 500):
#     if(a % 5 == 0 and a % 9 == 0):
#         print(a)
#     a +=1
# # write a program to print the factors
# name = 'Abdul'
# times_to_print = 5
# i = 0
# while(i < times_to_print):
#     print(name)
#     i+=1

# a = 20
# j = 1
# while(j <= a):
#     if(a % j == 0):
#         print(j)
#     j +=1

# def add(a,b):
#     print(a + b)
# add(5,6)
# add(10,20)
# add(100,200)
# add(1.5, 2.5)



def is_palindrome(L):
    if L == L[::-1]:
        return "palindrome"
    else:
        return "not palindrome"



print(is_palindrome("Abdul"))
print(is_palindrome("madam"))


def is_palindrome(L):
    if L == L[::-1]:
        print("palindrome")
    else:
        print("not palindrome")

is_palindrome("Abdul")
is_palindrome("madam")
print(is_palindrome)



def passfunction ():
    pass
passfunction()


def newfunction(args1,args2):
    print('hello' , args1,args2)
newfunction("Abdul","Rehman")

# Write a function to print "Hello, World!".
# Create a function that takes a number and returns its square.
# Write a function to add two numbers and return the result.
# Create a function that checks if a number is even or odd.
# Write a function that takes a name and prints:
# "Hello, <name>"
# Create a function to find the maximum of two numbers.
# Write a function to calculate the area of a circle (use parameter for radius).
# write a program to find the entire string s palindrome or not

def number_to_square(num):
    print(num ** 2)
number_to_square(5)

def number_to_square(num):
    return num ** 2
print(number_to_square(6))


def add_numbers(a,b):
    return a + b
print(add_numbers(10,20))

def check_even_or_odd(num):
    if(num % 2 == 0):
        return 'even'
    else:
        return 'odd'
print(check_even_or_odd(5))
print(check_even_or_odd(10))


def reverse_a_number(num):
    return int(str(num)[::-1])
print(reverse_a_number(123))

def is_palindrome(name):
    if(name == name[::-1]):
        name = name.upper()
        return name
    else:
        name = name[0].upper() + name[1 : -1] + name[-1].upper()
        return name
    
print(is_palindrome("madam"))
print(is_palindrome("Abdul"))


# def print_name(name):
#     take_name = name

# def a function to generate n fibonacci numbers
def fibonacci(n):
    a = 0
    b = 1
    count = 0
    while(count < n):
        print(a)
        a, b = b, a + b
        count += 1
fibonacci(7)

# define a function to accept 5 input as a number from user and find the maximum number among them 


def find_max(num1, num2, num3, num4, num5):
    if(num1 >= num2 and num1 >= num3 and num1 >= num4 and num1 >= num5):
        return num1
    elif(num2 >= num1 and num2 >= num3 and num2 >= num4 and num2 >= num5):
        return num2
    elif(num3 >= num1 and num3 >= num2 and num3 >= num4 and num3 >= num5):
        return num3
    elif(num4 >= num1 and num4 >= num2 and num4 >= num3 and num4 >= num5):
        return num4
    else:
        return num5
print(find_max(10, 20, 5, 15, 2))

def find_max(num1, num2, num3, num4, num5):
    return max(num1, num2, num3, num4, num5)
print(find_max(12,23,42,54,21))

# write a programme to accept a user input for 3 different names along with their age and find the elder one among them
def find_elder(name1, age1 , name2,age2,name3, age3):
    if(age1> age2 and age1 > age3):
        return name1 , age1
    elif(age2 > age1 and age2 > age3):
        return name2 , age2
    else:        
        return name3 , age3
print(find_elder("Abdul", 25, "Rehman", 30, "siddiq", 28))
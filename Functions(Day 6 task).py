#Function
def greet():
    print("Namaste..🙏How are you?")
greet()

#Function with parameters
#Ex1
def greet(name):
    print("Hello",name)
greet("Rahul")

#Ex2:
def add(a,b):
    print(a+b)
add(5,3)

#Function with return statement
#Ex1
def add(a,b):
    return a+b
result=add(10,20)
print(result)

#Ex2
def square(n):
    return n*n
answer=square(5)
print(answer)

#Function with multiple parameters
def student(name,age,course):
    print("name",name)
    print("age",age)
    print("course",course)
student("Sanjana",20,"BCA")

# Default parameter
def greet(name="student"):
    print("Hello",name)

greet()
greet("Sanjana")

#programs
#Check number is even or odd
def check_number(n):
    if n%2==0:
        print("Even number")
    else:
        print("odd number")
check_number(23)
check_number(56)
check_number(893)

#Find the square of a number
def square(n):
    return n*n
print(square(4))
print(square(5))
print(square(10))

#Find the largest of two numbers
def largest(a,b):
    if a>b:
        print("a is largest")
    else:
        print("b is largest")
largest(10,20)

#Ex 2:
def largest(a,b):
    if a>b:
        return a
    else:
        return b
print(largest(10,20))

#Write a program that prints your name
def my_name(name):
    print(name)
my_name("Sanjana")

#Write a program that adds the three numbers
def add_three(a,b,c):
    print("addition of three numbers",a+b+c)
add_three(20,20,30)

def add_three(a,b,c):
    return a+b+c
print(add_three(2,3,8))

#program to find the cube 
def cube(n):
    return n**3
print(cube(2))

#program to check whether the given number is positive or negative
def check_positive_negative(n):
    if n>0:
        print("Positive number")
    elif n<0:
        print("Negative number")
    else:
        print("Zero")
check_positive_negative(8)

#Program to find the area of a rectangle
def rectangle(length,breadth):
    return length*breadth
print(rectangle(2,3))

#Homework
#Calculate the square of a number
def square(n):
    return n*n
print(square(3))

#Function to check whether even or odd
def check_even_odd(n):
    if n%2==0:
        print("Even")
    else:
        print("odd")
check_even_odd(3)

#find the largest of three numbers
def largest(a,b,c):
    if a>b:
        print("a is greatest")
    elif b>c:
        print("b is greatest")
    else:
        print("c is largest")
largest(10,60,30)
    
#operators
#example 1
a=10
b=5
print(a+b)
#Addition
#ex 1:
a=10
b=5
result=a+b
print(result)
# ex2:
a=20
b=30
c=a+b
print("Addition of a and b:",c)

#division opeartor
#Ex 1:
a=15
b=3
print(a/b)
print(a//b)

#ex2 :
a=19
b=3
print(a/b)
print(a//b)

#modulus
#ex1:
a=10
b=3

print(a%b)

#ex2:
a=56
b=2

print(a%b)

#Real world example on modulus

num=20

if num%2==0:
    print("Even number")
else:
    print("Odd number")
#Comparison operator
a=20
b=10
print(a==b)
print(a!=b)
print(a<b)
print(a>b)
print(a<=b)
print(a>=b)

#real world Application
#the new one company is opened in gadag so,they hiring the new employees but they want the employees must be scored minimum 60 marks
score=75

if score>=60:
    print("eligible to apply")
else:
    print("Not eligible to apply")

#Logical operator:AND,OR,NOT
#1.And
age=20
marks=56

print(age>=18 & marks<=89)
print(age>=18 and marks<=60)

#2.OR
Python=True
Java=False
print(Python or Java)

x=10
y=20

print(x>=20 or y<20)

#Not
is_raining=False
print(not is_raining)

#Assignment operator
# = Operator
a=5
print(a)
a+=5
print(a)
a-=5
print(a)
a*=5
print(a)
a/=5
print(a)
a//=5
print(a)

#opearator precedence
result=10+5*3
print(result)

#ex 2:
result=not(2+3)*2**2//2-2>10 and False or True
print(result)

#practical program
sub1=80
sub2=63
sub3=89

total=sub1+sub2+sub3

percentage=(total/300)*100
# ex 3:
print("total==",total)
print("percentage==",percentage)

a = 12
b = 5

print(a + b)
print(a - b)
print(a * b)

print(20//3)
print(20%3)
#program to check whether a number is even or odd
a=55

if a%2==0:
    print("Even number")
else:
    print("odd number")

# Area of a rectangle
length=3
breadth=4

area=length*breadth
print(area)

#HomeWork
#write a program to add,sub,multi,div of two numbers
a=20
b=10

print("Addition of two numbers:",a+b)
print("Subtraction of two numbers:",a-b)
print("Multiplication of two numbers:",a*b)
print("division of two numbers:",a/b)

#To check even or odd
num=23

if num%2==0:
    print("Even")
else:
    print("odd")

# Area of arectangle
w=20
l=30

area=w*l
print("area is:",area)

#Find the percentage of five subjects:
C=80
Cpp=60
Python=89
Java=89
Php=78

Actual_marks=500
total=C+Cpp+Python+Java+Php
percentage=total*100/Actual_marks
print(total)
print(percentage)

#compare two numbers and print greatest number
a=10
b=20

if b>a:
    print(f"{b} is a greatest number:")
else:
    print(f"{b} is a smallest number:")
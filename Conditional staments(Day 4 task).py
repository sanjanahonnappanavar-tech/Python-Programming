#Python programs
#if statement
#Ex1:
age=20
if age>=18:
    print("Eligible to vote")
#Ex 2:
temperature = 35

if temperature > 30:
    print("It is a hot day")

#if-else statement

number = 7

if number % 2 == 0:
    print("Even number")
else:
    print("Odd number")

#if-elif-else statement
marks = 85

if marks >= 90:
    print("Grade A")
elif marks >= 80:
    print("Grade B")
elif marks >= 70:
    print("Grade C")
elif marks >= 40:
    print("Grade D")
else:
    print("Fail")

#Nested if statement
marks = 75
degree_completed = True

if marks >= 60:
    if degree_completed:
        print("Eligible for interview")
    else:
        print("Degree requirement not satisfied")
else:
    print("Minimum marks not satisfied")

#practical Programs
#program to find the greatest value
a = 25
b = 40

if a > b:
    print("A is greater")
else:
    print("B is greater")

#Check positive,negative or zero
number = -5

if number > 0:
    print("Positive number")
elif number < 0:
    print("Negative number")
else:
    print("Zero")

#Find the gretaest of three numbers
a = 10
b = 25
c = 15

if a >= b and a >= c:
    print("A is greatest")
elif b >= a and b >= c:
    print("B is greatest")
else:
    print("C is greatest")

#Simple login verification
username = "student"
password = "python123"

if username == "student" and password == "python123":
    print("Login successful")
else:
    print("Invalid login")
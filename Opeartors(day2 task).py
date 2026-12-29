#operators : is a symbol that performs on variables or values
a=10
b=5
print(a+b) #here '+' is an opearator

#Arithmatic opeartors
a=20
b=10

print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a//b)
print(a%b)
print(a**b)


#comparison operator:is a operator that compares the values and it gives eithet true or false
a=30
b=10
print(a==b)
print(a!=b)
print(a>b)
print(a<b)
print(a>=b)
print(a<=b)

#Assignment operator
a=10
a+=5
print(a)
b=5
b-=2
print(b)
c=8
c*=6
print(c)
d=6
d/=3
print(d)

#Logical operators
age1=50
age2=30
print(age1>=18 and age2>=32)
print(age1>=18 or age2>=32)
print(not (age1==50))

#practical program
#average of 3 students marks
mark1=56
mark2=63
mark3=65

total=mark1+mark2+mark3
print("Total marks",total)
average=total/3
print("Average marks:",average)

#Python practice tasks
# 1.Create variables for your name, age and college. Print all three.
name="sanjana"
age=25
college="JT BCA COLLEGE GADAG"

print(name)
print(age)
print(college)

#2.Store two numbers and display their sum, difference, product and division.
x=50
y=30

print(x+y)
print(x-y)
print(x*y)
print(x/y)

#3.Find the remainder when 25 is divided by 4.
x=25
y=4

z=x/y
print(z)

#4.Calculate the area of a rectangle using length and breadth.
length=int(input("Enter the length of a rectangle"))
breadth=int(input("Enter the breadth of a rectangle"))

area=length*breadth
print("area of the rectangle",area)

#5.Swap two variables.
a=10
b=20

print("Before Swap:")
print("a==",a)
print("b==",b)
temp=a
a=b
b=temp

print("After Swap:")
print("a==",a)
print("b==",b)
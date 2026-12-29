# variable is used to store a value
name="sanjana"
age=20
skill="learning coding"

print(name)
print(age)
print(skill)

name="Sanjana"
age=20
College="KLE JT BCA Gadag"

print(name)
print(age)
print(College)

#Data Types
#int
#float
#boolean
#string
#list
#tuple
#set
#dictionary
#none type
#Integer(int)
a=10
b=25
c=-5

print(a)
print(b)
print(c)

print(type(a))

#float
d=2.5
e=7.2
f=3.6

print(d)
print(e)
print(f)

print(type(d))

#String
name="Rahul"
Course="BCA"
College="JT College"

print(name)
print(Course)
print(College)

print(type(name))

#bool
a=10
b=20

print(a>b)
print(a<b)

x=True
y=False

print(type(x))

#List
a=[10,20,30,40,50]
print(a)
print(a[4])
print(a[0:4])
print(a[:3])
print(a[2:])
print(type(a))
a[1]=60
print(a)


#tuple
a=(10,20,30,40,50)
print(a)
print(a[3])
print(a[2:5])
print(a[2:])
print(a[:4])
print(type(a))

#set
series={"k-drama","mahabharat","ramayana"}
print(type(series))

#in set elements are not accessible through indexing
#instead using a for loop they perform accessing the elements
for i in series:
    print(i)

mylist=list(series)
print(mylist[0])

#dict
dict1={"name":"Sanjana","age":21,"course":"BCA"}
print(dict1)
print(dict1["name"])
print(dict1["age"])
dict1["name"]="Cindrella"
print(dict1)
print(type(dict1))     

#none type
a=None
print(a)
print(type(a))

#introduction to input and output
name=input("Enter your name")
print("Hi",name)

age=int(input("Enter your age:"))
print("so,my age is:😊",age)

marks=float(input("Enter your marks:"))
print("marks are:",marks)

a=int(input("Enter the a value:"))
b=int(input("Enter the b value:"))

c=a+b
print("addition of a and b is:",c)

a=30
b=50.0
c=int(b)
d=a+c
print("d",d)

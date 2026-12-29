#Lists
#Ex1
student_marks=[90,65,78,96,23]
print(student_marks)

#Ex2
names=["priya","Sona","Shashi"]
numbers=[10,20,30,40]
mixed=["Sanjana",12,35.36,True]
empty=[]
print(names)
print(numbers)
print(mixed)
print(empty)

#Accesiing the elements(Indexing)
#Indexing starts at 0
#Positive Indexing

fruits=["Apple","Banana","Mango"]
print(fruits[0])
print(fruits[1])
print(fruits[2])

#negative Indexing
Fruits=["Mango","Apple","Grapes"]
print(Fruits[-1])
print(Fruits[-2])

#Updating the list elements
#Lists are changeable
marks=[23,56,89,45]
marks[3]=89
print(marks)
#Adding the eelements
#Append() method

Animals=["Giraffe","Lion","tiger"]
Animals.append("kangaroo")
print(Animals)

#insert() method
Animals=["Giraffe","Lion","Tiger"]
Animals.insert(1,"Cheetah")
print(Animals)

#Removing elements
#remove():remove the element by its value name
birds=["Peacock","Parrot","Cuckoo"]
birds.remove("Parrot")
print(birds)

#pop():remove the last element
birds=["Peacock","Parrot","cuckoo"]
birds.pop()
print(birds)

#del:delete the element by its index
birds=["peacock","parrot","cuckoo"]
del birds[0]
print(birds)

#Finding the length()
#using the len() function
city=["Bengaluru","mysuru","mandya"]
print(len(city))

#Iterating through a list
#A for loop can visit every element
names=["Sanjana","Shashi","Premalu"]
for name in names:
    print(name)

#Practical programs
#1 find the sum of a numbers
numbers=[10,20,30,40]
print(numbers)
total=0
for number in numbers:
    total=total+number
print("total",total)

numbers=[15,45,25,60,30]
largest=numbers[0]

for number in numbers:
    if number>largest:
        largest=number
print("Largest",largest)

#Count the even number
numbers=[2,5,8,11,14]
count=0

for number in numbers:
    if number%2==0:
        count=count+1
print("no of even number",count)

#Exercise questions
#Create a list of three cities andprint the second city
cities=["Bengaluru","Mysuru","Gadag"]
print(cities[1])

#Add 50 at the end of the list
#using append method
list=[10,20,30,40]
list.append(50)
print(list)

#Find the sum of numbers
numbers=[5,10,15]
print(numbers)
total=0
for number in numbers:
    total=total+number
print("sum of numbers is:",total)
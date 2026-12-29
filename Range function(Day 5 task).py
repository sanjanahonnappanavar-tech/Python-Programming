#loops: is used execute a block of code
#for loop:A for loop is used when we want to repeat something known times or iterate through a sequence
#Ex1:
for i in range(5):#prints 0 to 4
    print(i)
#print numbers from 1 to 5
for i in range(1,5):#prints 1 to 4
    print(i)
for i in range(1,10,2):#prints 1,3,5,7,9
    print(i)


#print even numbers
for i in range(2,11,2):
    print(i)

#print the multiplication table
for i in range(1,11):
    print(5,"x",i,"=",5*i)

#sum of first 5 natural numbers
total=0
for i in range(1,6):
    total=total+i
print("sum=",total)

#while loop:is used to execute as long as a given condition
i=1
while i<=5:
    print(i)
    i=i+1

# break
#ex
for i in range(1,6):
    if i==3:
        break
    print(i)

#continue
for i in range(1,6):
    if i==3:
        continue
    print(i)

#python exercise questions
#print numbers from 1 to 10
for i in range(1,11):
    print(i)

#print odd numbers from 1 to 15
for i in range(1,16,2):
    print(i)

#find the sum of numbers from 1 to 10
total=1
for i in range(1,11):
    print(i)
    i=i+1

#print the multiplication table of 7
for i in range(1,11):
    print(7,"x",i,"=",7*i)
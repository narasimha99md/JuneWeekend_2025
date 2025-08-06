"""
name = 'Akash'
age = 25
workinginIt = True
salaryPermonth = 180000.50

print(name,age,workinginIt,salaryPermonth)
print("Type of Name is: ",type(name))
print("Type of age is: ",type(age))
print("Type of workinginIt is: ",type(workinginIt))
print("Type of salaryPermonth is: ",type(salaryPermonth))

# type casting( coverting one data type to another)
marksInMaths = '70.25'
marksInPysics = '95.75'
print("Type of marksInMaths", type(marksInMaths))
print("Type of marksInPysics", type(marksInPysics))
totalMarks = marksInMaths + marksInPysics
print(totalMarks)
print("Type of totalMarks",type(totalMarks))
# type casting(convert into int)
totalMarks_after_cast = float(marksInMaths) + float(marksInPysics)
print(totalMarks_after_cast)
print("Type of totalMarks_after_cast",type(totalMarks_after_cast))


# Downcasting and Upcasting

num1 = 10.20
num2 = 20.30

print("Addition is :", num1+num2)
#Down casting
print("Additio  is :", int(num1)+int(num2))


#Control statements - which decide the execution of the program
#if ,if ..else, if ..elif ..else
# Check the person is eligible for vote based on age
age =20

if age >= 18:
#if (age >= 18) == True:
    print("Person is eligible to Votw")
else:
    print("Person is NOT eligible to Votw")


# if ..elif ..else
marks = 65
if (marks >= 65):
    print("First Grade")
elif (marks >= 45):
    print("Second Grade")
elif (marks >= 35):
    print("Third Grade")
else:
    print("Fail")
print("Result declared")



## range

for x in range(6):
    print(x)


for x in range(6):
    if x>0:
        print(x)


# range (start index ,end index,step)
# by default start index 0 and step is 1
for x in range(1,6):
    print(x)

for x in range(1,6,1):
    print(x)

# print odd/even numbers
for x in range(2,10,2):
    print(x)



# while loop( continue untill condition is true
num=1
while num <= 10:
    print(num)
    num = num + 2

# collections : group of things/items
name1 = "Arvind"
name2 = "Rakesh"
name3 = "Siva"
print(name1)
print(name2)
print(name3)

#is we store all names in single variable is called collections
# List - stores group of items (empid) -can accept duplicates, can add ,remove items(mutable)
# Tuple - stores group of items (empid) - can accept duplicates, can't add ,remove items(immutable)
# Set - stores group of items (empid) can't accept dups (mutable)
# Dictionary - stores group of items with key and value pair(empid:name)

empList = ["Akash","Roshan","Rakesh","Roshan"]
print ("empList Type: ", type(empList))
print ("Items in the list: ", empList)
# add one more employee
empList.append("Narasimha")
print ("Revised Items in the list: ", empList)
#remove item
empList.remove("Akash")
print ("Revised-2 Items in the list: ", empList)

l=len(empList)
print(l)
print(empList[l-1])


# using for loop, we can print

empList = ["Akash","Roshan","Rakesh","Roshan"]
l=len(empList)

for x in range(0,l,1):
    print(empList[x])
# USe while loop to print all


empTuple = ("Akash","Roshan","Rakesh","Roshan")
l=len(empTuple)
print(l)
#print(empTuple)
print("----for---")
#for x in empTuple:
    #print(x)
for x in range(l):
    print(empTuple[x])


empSet = {"Akash","Roshan","Rakesh","Roshan"}
l=len(empSet)
#print(empSet) # prints distinct values
#print(empSet[0]) # wont work 

for item in empSet:
    print(item)
"""
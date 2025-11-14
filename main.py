x = 6
y = 8 
print(x+y)
print(x-y)
print(x/y)
print(x*y)
print(x%y)
print(x**y)
print(x//y)
print("this is python")
print('hello')
a =3
b="hello"
print(type(a))#type function is used to check the data type of variable or value
print(type(b))
x=5
y=4
print(bool(x +y))# used to test true or false
print(bool(x))
x=""
print(bool(x))
x="e"
print(bool(x))
my_var=40
print(my_var)
x,y,z="30","40","50"
x="30","40","50",
print(x)
x=y=z="apple"
print(x)
fruits=["apple","banana","cherry"]
x,y,z=fruits
x=y=z=fruits
print(x)
fruits =[2,4,7,8,34,36]
print(fruits)
print(type(fruits))
x="this is python"
print(x)
x="python"
y="is"
z="good"
print(x,y,z)
print(x+y+z)

x="good"

def my_function():
    print("python is "+x)
my_function()

def my_function():
    global x
    x="good"
my_function()
print("python is " + x)
 
 #DataTypes   
x=5
print(type(x))
x= "name"
print(type(x))
x=5.6
print(type(x))
x=1j
print(type(x))
x=({"apple","banana"})
print(type(x))
x="good"
print(range)
 #list

my_list=["apple", "banana"]
print(type(my_list))
print(my_list)
print(len(my_list))
my_list=["apple","banana","cherry"]
print(my_list[1])
print(my_list[-1])
my_list=["apple","banana","cherry","sjc","bkdcsgkx","vbhsvc"]
print(my_list[2:5])
print(my_list[-4:-2])
print(my_list[-4:0])
print(my_list[-4:])
my_list[1]="mango"
print(my_list)
my_list=["apple","banana",1,3,5,7]
my_list[2:5]="abc" # as here we replace 1,3,5with abc by using 2:5
print(my_list)
my_list=[1,2,4,5,6]
my_list.insert(2,"vishnu")#, it is used to insert values in between after writing its number, we write value we want to use.
my_list.append("uday")# append is used to add values
print(my_list)
list1=[1,2,3]
list2=[4,5,6]
list1.extend(list2)#it is used to add/ merge 2 list
print(list1)
#remove
list1=[1,2,3,"apple",4,5,6]
list1.remove("apple")#it is used to remove unwanted from list
list1.pop(3)#pop is used to remove specific elements  from index value by naming them if we leave pop empty it removes the last elements.
print(list1)

# #make a list where element we append insert remove pop
# # create a list
list1=[1,5,7,"cherry"]
list1.remove("cherry")
list1.append("banana")
list1.insert(2,6)
list1.pop()
print(list1)
list1.clear()
print(list1)
list1=[]
list1.append("hello")
print(list1)

# replacing elements
list1= ["apple", "banana", "mango"]
list1[1]="hello"   # first element change

print(list1)

#loops lists
list1=[1,2,3,4,4,4,5,6]
for x in list1:
    print(x)
    #sort
list=[2,5,1,4,8]
list.sort() # sort() list ke elements ko ascending order me arrange karta hai.
print(list)

list=[2,5,1,4,8]
list.sort(reverse=True)#Isme reverse=True, list descending order me sort hoti ha
print(list)
text="hello python"
print(text.upper())
print(text.lower())
print(text.strip())
print(text.replace("hello", "world"))
print(text.split())

#format string
x="bob"
y =20
print(f"my name is {x} and my  age is {y}")

# Assignment Operators in Python

x = 5
print("Initial value of x:", x)

x += 3     # x = x + 3
print("After x += 3:", x)

x -= 2     # x = x - 2
print("After x -= 2:", x)

x *= 4     # x = x * 4
print("After x *= 4:", x)

x /= 3     # x = x / 3
print("After x /= 3:", x)

x //= 2    # x = x // 2 (floor division)
print("After x //= 2:", x)

x %= 5     # x = x % 5
print("After x %= 5:", x)

x **= 2    # x = x ** 2 (power)
print("After x **= 2:", x)

x=5
y=10
print(x==y)
print(x!=y)
print(x>=y)
print(x<=y)
print(x>y)
print(x<y)

x=8
y=x
z=10
#print(y)
print(x is y)
print(x is not y)
#python tuples
colors={"red","green","blue"}
print(colors)
colors.add("yellow")
print(colors)
colors.remove("green")
print(colors)

colors={"red","green","blue"}
for x in colors:
    print(x)
    #python dictionaries
students={
    "name":"vishnu",
    "age":20,
    "grades":"A"
}
print(students)


#if else
age =20

if age<=18:
    print("you are adult")
else:
    print("you are not adult")    

    age =18

if age>=18:
    print("you are adult")
else:
    print("you are not adult")    

    # The if...elif...else
age = 16

if age >= 18:
    print("You are adult")

elif age == 18:
    print("You are teen")

elif age == 17:
    print("You are 17")

elif age == 16:
    print("You are 16")

else:
    print("You are not adult")


    #nested if
x=15
if x>10:
        print("x is greater than 10")
        if x>20:
            print("x is greater than 20")
        else:
            print("x is not greater than 20")       
# if and else for number
x = 3

if x % 2 == 0:
    print("x is Even")
else:
    print("x is Odd")
# using range()for loops
word="python"
for x in word:
    print(x)

for i in range(5):
 print(i)
 

for i in range(1,10,2):#as here in first we use range(start,stop,step):they denote as according to their positon
  print(i)    
#you can  put a loop inside for another loop
for i in range(1,4):
 for j in range(1,3):
     print(f"i={i},j={j}")
 #using breaks in for loops
for i in range(1, 6):
    if i == 4:
        break
    print(i)


#using else in for loops
for i in range(1, 4):
    print(i)
else:
    print("Loop is finished")
#  print all numbers from 1 to 20 using a for loop
for i in range(1, 21):
    print(i)
#print all even numbers using less than 30 using range()
for i in range(2, 30, 2):
    print(i)
#iterate over a lsit of your favourite colours and print each one
colours = ["blue", "black", "green", "red", "white"]

for colour in colours:
    print(colour)
#python functions
##2 function with parameters
def greet(name):
    print(f"hello,{name}")#name is parameter predefined
greet("alice")#these are call functions
greet("bob")

#function with return value
def add(a,b):
    return a+b
result=add(5,3)
print(result)#8

def greet(name="student"):
    print(f"hello,{name}")
greet()
greet("alice")    
#global and local varaibles in function

x=12#global variable
def my_func():
    y=5
    print(x,y)

my_func()
print(x)    
# #write a function greet()that prints ("Hello"!)
def greet():
    print("Hello!")
greet()    
# class
class Car:
    def __init__(self, brand, color):# init is used to initialise value
        self.brand = brand
        self.color = color

    def drive(self):
        print(f'{self.color} {self.brand} is driving')

car1 = Car("BMW", "black")
car1.drive()

# #python arrays:an array is a collection of items of the same type.
import array
numbers=array.array("i",{1,2,3,4,5})
print(numbers)

#numpy
# generate random integers
from numpy import random
x=random.randint(100)#randintmeans
print(x)
x=random.rand()#rand meaning float as its empty so it generate between 0 to 1
print(x)
# [54]
# [1,2,3,4,5]
# [{1,2,3},
#  {4,5,6}]

# [[[[1,2,3],# this is for understanding
#    [4,5,6]]
#    [[7,8,9],
    # [10,11,12]]]]
x=random.randint(100,size=(5))
print(x)
x=random.randint(100,size=(3,5))
print(x)
x=random.randint(100,size=(2,3,5))#make 2 blocks,3 rows and 5 columns
print(x)
x=random.randint(100,size=(2,2,3,5))
print(x)
x=random.choice([4,5,6],size=(5))
print(x)
x=random.choice([4,5,6],size=(2,3,5))
print(x)
#pandas
import pandas as pd
data=[10,20,30,40]
s=pd.Series(data)
print(s)

#creating a data frame
import pandas as pd
data={
    "name":["alice","bob","charlie","david"],
    "Age":[24,27,22,32],
    "City":["Delhi","Mumbai","Chennai","Kolkata"]
}
df=pd.DataFrame(data)
print(df)
#from numpy Array
import numpy as np
arr=np.array([1,2,3,4,5])
s=pd.Series(arr)
print(s)
#from a dictionary
data={"Math":90,"science":85,"English":78}
s=pd.Series(data)
print(s)


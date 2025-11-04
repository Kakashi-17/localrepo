#oops
#creating class
# class Student:

#     #default constructions
#     def __init__(self):
#         pass
        
#     #parameterized constructions
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks
#         print("adding new student in database..")
    

# #create object(instance)
# s1 = Student("karan",99)
# print(s1.name,s1.marks)

# s2 = Student("arjun",89)
# print(s2.name,s2.marks)

#another ex
# class Car:
#     colour = "Silver"
#     brand = "BMW"
    
# car1 = Car()
# print(car1.colour,car1.brand)

#class&instance attributes
# class Student:
#     college_name = "ABC College"
#     name = "anonymous" #class attr
        
#     def __init__(self,name,marks):
#         self.name = name #obj attr > class attr
#         self.marks = marks
#         print("adding new student in database..")

# s1 = Student("karan",90)
# print(s1.name,s1.marks) #karan
# #print(s1.name) 

# s2 = Student("arjun",88)
# print(s2.name,s2.marks)

# print(Student.college_name)

#method
# class Student:
#     college_name = "ABC college"

#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks

#     def welcome(self):
#         print("welcome student",self.name)

#     def get_marks(self):
#         return self.marks


# s1 = Student("gopi",89)
# s1.welcome()  
# print(s1.get_marks()) #method 

'''Q.Create student class that takes name & marks of 3 subjects as arguments in constructor.
then create a method to print the average.'''

# class Student:
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks

#     def get_avg(self):
#         sum = 0
#         for val in self.marks:
#             sum += val
#         print("hi",self.name,"your avg score is:",sum/3)

# student_1 = Student("jett yadav",[88,97,67])
# student_1.get_avg()

# student_1.name = "chamber yadav"
# student_1.get_avg()

#static method
# class Student:
#     @staticmethod
#     def college():
#         print("thakur college")

# Student.college() #imp obj 

#abstraction example

# class Car:
#     def __init__(self):
#         self.acc = False
#         self.brk = False
#         self.clutch = False

#     def start(self):
#         self.clutch = True
#         self.acc = True
#         print("car started..")

# car_1 = Car()
# car_1.start()

#another example
# class Bike:
#     def __init__(self):
#         self.key = False
#         self.brk = False
#         self.clutch = False
#         self.acc = False

#     def start(self):
#         self.key = True
#         self.brk = True
#         self.clutch = True
#         self.acc = True
#         print("Bike started..")

# bike_1 = Bike()
# bike_1.start()

'''Q2.create account class with 2 attributes-balance & account no.
create methods for debit,credit & printing the balance.'''
# class Account:
#     def __init__(self, bal, acc):
#         self.balance = bal
#         self.account_no = acc

#     #debit method
#     def debit(self,amount):
#         self.balance -= amount
#         print("Rs.",amount,"was debited")
#         print("total balance = ",self.get_balance())

#     def credit(self,amount):
#         self.balance += amount
#         print("Rs.",amount,"was credited")
#         print("total balance = ",self.get_balance())

#     def get_balance(self):
#         return self.balance


# acc1 = Account(10000,12345)
# acc1.debit(10000)
# acc1.credit(500)
# acc1.credit(40000)
# acc1.debit(10000)


# #del keyword
# class Student:
#     def __init__(self,name): #constructor
#         self.name = name

# s1 = Student("reyna")
# print(s1.name)
# del s1.name
# print(s1.name)

#public and private concept
# class Account:
#     def __init__(self,acc_no, acc_pass):
#         self.acc_no = acc_no
#         self.__acc_pass = acc_pass #private

#     def reset_pass(self):
#         print(self.__acc_pass)

# acc_1 = Account("12345", "abcd")

# print(acc_1.acc_no)
# #print(acc_1.__acc_pass)
# print(acc_1.reset_pass())

#ex of conceptual private
# class Person:
#     __name = "anonymous"

# p1 = Person()
# print(p1.__name)

#ex of method private
# class Person:
#     __name = "anonymous"

#     def __hello(self):
#         print("hello person!")

#     def welcome(self):
#         self.__hello()

# p1 = Person()

# #print(p1.__name)
# #print(p1.__hello())
# print(p1.welcome())

#inheritance 
#type single inheritance
# class Car:
#     color = "black"
#     @staticmethod
#     def start():
#         print("car started..")

#     @staticmethod
#     def stop():
#         print("car stopped..")

# class ToyotaCar(Car):
#     def __init__(self,name):
#         self.name = name

       
# car_1 = ToyotaCar("fortuner")
# car_2 = ToyotaCar("prius")

# print(car_1.name)
# print(car_1.start())
# print(car_1.color)

#type mult inheritance
# class Car:
#     color = "black"
#     @staticmethod
#     def start():
#         print("car started..")

#     @staticmethod
#     def stop():
#         print("car stopped..")

# class ToyotaCar(Car):
#     def __init__(self,brand):
#         self.brand = brand

# class Fortuner(ToyotaCar):
#     def __init__(self, type):
#         self.type = type

# car1 = Fortuner("diesel")
# car1.start()

#type multiple inheritance
# class A:
#     varA = "Welcome to class A"

# class B:
#     varB = "Welcome to class B"

# class C(A,B):
#     varC = "Welcome to class C"

# c1 = C()

# print(c1.varC)
# print(c1.varB)
# print(c1.varA)

#super method

# class Car:
#     def __init__(self,type): #Add extra constructor
#         self.type = type

#     @staticmethod
#     def start():
#         print("car started..")

#     @staticmethod
#     def stop():
#         print("car stopped..")

# class ToyotaCar(Car):
#     def __init__(self,name,type):
#         super().__init__(type)
#         self.name = name
#         super().start()
        

# car1 = ToyotaCar("prius", "electric")
# print(car1.type)

#class method
# class Person:
#     name = "anonymous"

#     # def changeName(self,name):
#     #    Person.name = name #1st method
#     #    #self.__class__.name = "rahul" #2nd method

#     @classmethod
#     def changeName(cls,name):
#         cls.name = name

# p1 = Person()
# p1.changeName("Rahul yadav")
# print(p1.name)
# print(Person.name)

#property

# class Student:
#     def __init__(self, phy, chem, math):
#         self.phy = phy
#         self.chem = chem
#         self.math = math
       
#     # def calcPercentage(self):
#     #         self.percentage = str((self.phy + self.chem + self.math) / 3) + "%"

#     @property
#     def percentage(self):
#         return str((self.phy + self.chem + self.math) / 3) + "%"


# s1 = Student(98, 97, 99)
# print(s1.percentage)
        
# # #change value | change marks
# # s1.phy = 86
# # print(s1.phy)
# # s1.calcPercentage()
# # print(s1.percentage)

# #property
# s1.phy = 86
# print(s1.percentage)

#polymorphism 
#operators and dunder functions

#basic math
# print(1 + 2) #3
# print(type(1))

# print("gopi" + "prajapati") #concatenate
# print(type("gopi"))

# print([1, 2, 3] + [4, 5, 6]) #merge
# print(type([1,2,3]))


# class Complex:
#     def __init__(self, real, img):
#         self.real = real
#         self.img = img

#     def showNumber(self):
#         print(f"{self.real} + {self.img}i")

#     def __add__(self, num2):
#         newReal = self.real + num2.real
#         newImg = self.img + num2.img
#         return Complex(newReal, newImg)  # return your own class

#     def __sub__(self, num2):
#         newReal = self.real - num2.real
#         newImg = self.img - num2.img
#         return Complex(newReal, newImg)
# # Use your custom class, not the built-in 'complex'
# num1 = Complex(1, 3)
# num1.showNumber()

# num2 = Complex(4, 6)
# num2.showNumber()

# # Use + (this calls __add__)
# num3 = num1 + num2
# num3.showNumber()

# #use -(this calls __sub__)
# num3 = num1 - num2
# num3.showNumber()

'''Q.define a circle class to create a cirlce with radius r using the constructor.
define an Area() method of the class which calculates the area of the circle.
define a perimeter() method of the class which allows you to calculate the perimeter of the circle'''

# class Circle:
#     def __init__(self, radius):
#         self.radius = radius

#     def area(self):
#         return (22/7) * self.radius ** 2
    
#     def perimeter(self):
#         return 2 * (22/7) * self.radius

# c1 = Circle(21)
# print(c1.area())
# print(c1.perimeter())

'''Q. define a Employee class with attributes role, department & salary.
this class also have showDetail() method
create an Engineer class that iheerits properites from employee and '''

# class Employee:
#     def __init__(self,role, dept, salary):
#         self.role = role
#         self.dept = dept
#         self.salary = salary

#     def showDetails(self):
#         print("role =", self.role)
#         print("dept =", self.dept)
#         print("salary =", self.salary)

# class Engineer(Employee):
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#         super().__init__("Engineer", "IT", "75,000")

        
  

# # e1 = Employee("accountant", "finance", "60,000")
# # e1.showDetails()
        
# engg1 = Engineer("Elon Musk", 40)
# engg1.showDetails()

'''Q.create a class called order which stores item & its price.
use dunder function __gt__() to convey that:
    order1>order2 if price of order1>price of order2'''

# class Order:
#     def __init__(self, item, price):
#         self.item = item
#         self.price = price

#     def __gt__(self, odr2):
#         return self.price > odr2.price
    
# odr1 = Order("chips", 20)
# odr2 = Order("tea", 15)

# print(odr1 > odr2) #true


# class Customer:
#     def __init__(self, customer_name, customer_id,):
#         self.customer_name = customer_name
#         self.customer_id = customer_id
       

# c_name = str(input("Enter your name : "))
# c_id = int(input("Enter your id number : "))

#nothing 

# import time

# print("TIME")
# timestamp = time.strftime("%H:%M:%S")
# print("Your country time is :",timestamp)

# timestamp = time.strftime("%H")
# print("Time Hour :",timestamp)

# timestamp = time.strftime("%M")
# print("Time Minutes :",timestamp)

# timestamp = time.strftime("%S")
# print("Time Second :",timestamp)


#matchcasestatements

# x= int(input("Enter the value of x: "))

# match x:
#     case 0:
#         print("x is zero")

#     case 4:
#         print("case is 4")

#     case _ if x!=90: #default
#         print(x," is not 90")
#     case _ if x!=80:
#         print(x, "is not 80")
#     case _:
#         print(x)

# #docstrings 
# def square(n):
#     '''Take in a number n, return the square of n'''
#     print(n ** 2)

# print(square.__doc__)
# square(5)


#time pass 
# import time

# # Lyrics of the song
# lyrics = [
#     "Oh, I love it and I hate it at the same time",
#     "You and I drink the poison from the same vine",
#     "Oh, I love it and I hate it at the same time",
#     "Hidin' all of our sins from the daylight",
#     "From the daylight, runnin' from the daylight",
#     "From the daylight, runnin' from the daylight",
#     "Oh, I love it and I hate it at the same time"
# ]

# def sing_song(lyrics, delay=2):
#     """Prints the song lyrics line by line with a delay."""
#     for line in lyrics:
#         print(line)
#         time.sleep(delay)  # Wait before printing next line

# if __name__ == "__main__":
#     print("🎶 Now playing: 'Daylight' 🎶\n")
#     sing_song(lyrics, delay=2)
#     print("\n🎵 End of song 🎵")

# user_input = int(input("Enter any value between 5 and 9 : "))
# if(user_input<5 or user_input>9):
#     print("Hello sir...")
  

# raise ValueError("value should be between 5 and 9 ")


#if else in one line

# a = 2
# b = 330
# print("a = ",a ) if a > b else print("b =", b)

x  = 330
y = 330
print("x") if x>y else print("=") if x==y else print("y")
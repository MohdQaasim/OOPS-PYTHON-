
#display student name and marks
#
# class student:
#     def set_details(self,name,marks):
#         self.name = name
#         self.marks = marks
#
#     def display_result(self):
#         print("Student name",self.name)
#         print("Marks",self.marks)
#
#
# s1 = student()
# s1.set_details("Qaasim",7.7)
# s1.display_result()


# parameterized python program to calculate area of rectangle using oops

#without using input

# class Rectangle:
#     def area(self,length,breadth):
#         result = length * breadth
#         print("The area of rectangle is: ",result)
# s1 = Rectangle()
# s1.area(10,20)

#with taking input from the user


# class Rectangle:
#     def get_values(self):
#         self.length = int(input("Enter the length of the rectangle: "))
#         self.width = int(input("Enter the width of the rectangle: "))
#
#     def area(self):
#         result = self.length * self.width
#         print("The area of the rectangle is ", result)
#
# s1 = Rectangle()
# s1.get_values()
# s1.area()

# Write a class with a method that accepts two numbers as parameters and returns the largest.

#with taking input from the user


# class LargestNumber:
#     def get_values(self):
#         self.num1 = int(input("Enter first number: "))
#         self.num2 = int(input("Enter second number: "))
#
#     def largest(self):
#         if self.num1 > self.num2:
#             print("First number is greater than second number which is: ",self.num1)
#         else:
#             print("Second number is greater than first number which is :",self.num2)
# #
# s1 = LargestNumber()
# s1.get_values()
# s1.largest()

#wihtout taking input from the user

    # class largestnumber:
    #     def largest(self,num1,num2):
    #         if num1 > num2:
    #             return num1
    #         else:
    #             return num2
    #
    # s1 = largestnumber()
    # s1.largest(10,20)
    # result = s1.largest(10,20)
    # print("Largest number is: ",result)


#Parameterized calculator oops

# class Arithmetic:
#     def add(self, a , b):
#         return a + b
#     def subtract(self, a, b):
#         return a - b
#     def multiply(self, a, b):
#         return a * b
#     def divide(self, a, b):
#         if b !=0:
#             return a / b
#         else:
#             return "Cannot divide by zero"
#
# calc = Arithmetic()
# print(calc.add(1, 2))
# print(calc.subtract(1, 2))
# print(calc.multiply(1, 2))
# print(calc.divide(1, 2))

#Write a Python program to define a class Employee with the following:
# • data members such as emp_id, name, basic_salary, and allowance

# class Employee:
#     def employee(self,emp_id,name,basic_salary,allowance):
#         self.emp_id = emp_id
#         self.name = name
#         self.basic_salary = basic_salary
#         self.allowance = allowance
#
#     def total_salary(self):
#         self.total_salary = self.basic_salary + self.allowance
#         return self.total_salary
#
#     def display_detial(self):
#         print("Employee name:", self.emp_id)
#         print("Employee basic salary: ", self.basic_salary)
#         print("Employee allowance: ", self.allowance)
#
# s1 = Employee()
# s1.employee(1,"<NAME>",1200.00,1)
# # print(s1.employee(1,"aasim",10000,11))
#
# s1.total_salary()
#
#
# s1.display_detial()
# print(s1.employee(1,"jasim",10000,11))

# class Employee:
#     def __init__(self,emp_id,name,basic_salary,allowance):
#         self.emp_id = emp_id
#         self.name = name
#         self.basic_salary = basic_salary
#         self.allowance = allowance
#
#     def total_salary(self):
#         total = self.basic_salary + self.allowance
#         return total
#
#     def display_detials(self):
#         print("Employee ID: ", self.emp_id)
#         print("Name: ", self.name)
#         print("Basic salary: ", self.basic_salary)
#         print("Allowance: ", self.allowance)
#         print("Total salary: ", self.total_salary())
#
# s1 = Employee(2,"Qaasim",20000,50)
# s1.total_salary()
# s1.display_detials()


#Define class and object. Write a class Student to store name and marks using methods.
# Create multiple objects and display details.

#
# class Student:
#     def __init__(self,name,maths,physics,chemistry,marks):
#         self.name = name
#         self.maths = maths
#         self.physics = physics
#         self.chemistry = chemistry
#         self.marks = marks
#
#
#     def result(self):
#         self.result = self.maths + self.physics + self.chemistry + self.marks
#         self.avg = self.result / 3
#
#
#
#     def display_details(self):
#         print("Name: ",self.name)
#         print("Maths: ",self.maths)
#         print("Physics: ",self.physics)
#         print("Chemistry: ",self.chemistry)
#         print("Marks: ",self.marks)
#         print("Total: ", self.result)
#         print("Average: ",self.avg)
#
# details = Student("Raju", 23,54,23,00)
# details.result()
# details.display_details()


# class Student:
#     def __init__(self,name,rollno):
#         self.name = name
#         self.rollno = rollno
#
# class marks(Student):
#     def __init__(self,name,roll,m1,m2,m3):
#         super().__init__(name,roll)
#         self.m1 = m1
#         self.m2 = m2
#         self.m3 = m3
#
#     def result(self):
#         self.total = self.m1 + self.m2 + self.m3
#         self.average = self.total / 3
#
#     def display_result(self):
#         print("Name: ",self.name)
#         print("Roll no: ",self.rollno)
#         print("m1: ",self.m1)
#         print("m2: ",self.m2)
#         print("m3: ",self.m3)
#         print("Total: ", self.total)
#         print("Average: ",self.average)
#
# s1 = marks("Qaasim",49,20,30,40)
# s1.result()
# s1.display_result()


#
# import numpy as np
#
# a = np.array([1,2,3])
# b = np.array([4,5,6])
# c = a + b
# print(c)


#

# def factorial(n):
#     # Input validation
#     if not isinstance(n, int):
#         print("Invalid input! Please enter an integer.")
#         return
#     if n < 0:
#         print("Invalid input! Factorial is not defined for negative numbers.")
#         return
#
#     # Factorial calculation
#     fact = 1
#     for i in range(1, n + 1):
#         fact *= i
#
#     print(f"Factorial of {n} is {fact}")


# class Employee:
#     def __init__(self,emp_id,name,salary,allowance):
#         self.emp_id = emp_id
#         self.name = name
#         self.salary = salary
#         self.allowance = allowance
#
#     def total_salary(self):
#         self.total = self.salary + self.allowance
#         self.avg_salary = self.total/3
#     def display(self):
#         print("emp_id", self.emp_id)
#         print("name", self.name)
#         print("salary", self.salary)
#         print("allowance", self.allowance)
#         print("total_salary", self.total_salary())
#
#
# s1=Employee("1","ujjawal",100000,2000)
# s1.total_salary()
# s1.display()

# import numpy as np
# a = np.arange(1,11)
# print("Sum: ",np.sum(a))

# import numpy as np
#
# arr = np.array([5,8,4,3,2,1])
# print(np.sort(arr))

# arr = "spiderman sad"
# print(arr.upper())
# print(arr.lower())
# print(arr.isalpha())
# print(arr.isdigit())
# print(arr.count(arr))


# import math
# print(math.sqrt(25))
# print(math.floor(3.12))
# print(math.factorial(5))
# print(math.gcd(20,30))
# print(round(31.86))


# def square(num):
#     return num * num
# def cube(num):
#     return num * num * num
#
# n = int(input("Enter a number: "))
# print("Square of the given number is: ", square(n))
# print("Cube of the given number is: ",cube(n))
#
# def string_length(s):
#     return len(s)
#
# sentence = input("Enter a string: ")
# print(string_length(sentence))
#
#
# def greatest_number(num1, num2, num3):
#     if num1 > num2:
#         return "num1 is greater than num2"
#     elif num2 > num3:
#         return "num2 is greater than num3"
#     else:
#         return "num3 is greater"
#
# n1 = int(input("Enter the first number: "))
# n2 = int(input("Enter the second number: "))
# n3 = int(input("Enter the third number: "))
# print(greatest_number(n1, n2, n3))

# def check_number(num):
#     if num % 2 == 0:
#         return "Even"
#     else:
#         return "Odd"

# n = int(input("Enter a number: "))
# print(check_number(n))


# def add(num1, num2):
#     return num1 + num2
#
# n1 = int(input("Enter number: "))
# n2 = int(input("Enter number: "))
# print(add(n1, n2))

# num = [4,5,8,1,2,9]
# print(sorted(num))
# print(max(num))
# print(min(num))

# def factorial(n):
#
#     if not isinstance(n, int):
#         return "The input is not an integer."
#
#     if n < 0:
#         return "Invalid input"
#
#     result = 1
#     for i in range(1, n + 1):
#         result = result * i
#
#     return result
#
# nim = int(input("Enter input: "))
# print(factorial(nim))


# def add(a,b):
#     return a + b, a - b
#
#
#
# num1 = int(input("Enter first number: "))
# num2 = int(input("Enter second number: "))
# print(add(num1,num2))


# def calculate(num1, num2):
#     add = num1 + num2
#     sub = num1 - num2
#     mul = num1 * num2
#
#     if num2 !=0:
#         div = num1 / num2
#     else:
#         div = "Undefined"
#
#     return add,sub,mul,div
#
#
# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# add,sub,mul,div = calculate(a,b)
# print("Addition", add)
# print("Subtraction", sub)
# print("Multiplication", mul)
# print("Division", div)
#
# def Student(english,hindi,ui):
#     total = english + hindi + ui
#     average = total / 3
#     if average >= 90:
#         Grade = "A"
#     elif average >=70:
#         Grade = "B"
#     elif average >= 60:
#         Grade = "C"
#     else:
#         Grade = "F"
#
#     return total,average,Grade
#
# eng = int(input("Enter the english grade: "))
# hin = int(input("Enter the hindi grade: "))
# u = int(input("Enter the unit grade: "))
#
# total,average,Grade = Student(eng,hin,u)
#
# print("English score: ",eng)
# print("Hindi score: ",hin)
# print("Ui/Ux score: ", u)
# print("Total score: ",total)
# print("Average score: ",average)
# print("Grade: ", Grade)


#
# def Calculator(a,b):
#     print("Enter 1 for addition: ")
#     print("Enter 2 for subtraction: ")
#     print("Enter 3 for multiplication: ")
#     print("Enter 4 for division: ")
#     selection = int(input("Enter your choice: "))
#     if selection == 1:
#         result = a + b
#     elif selection == 2:
#         result = a - b
#     elif selection == 3:
#         result = a * b
#     elif selection == 4:
#         if b!= 0:
#             result = a / b
#         else:
#             print("Invalid input")
#     else:
#         print("Invalid selection")
#
#     return result
#
#
# x= int(input("Enter a number: "))
# y = int(input("Enter a number: "))
# print(Calculator(x,y))
#
#
# def is_palindrome(text):
#
#     text = text.lower()
#
#     if text == text[::-1]:
#         return True
#     else:
#         return False
#
# string = input("Enter a string: ")
# if is_palindrome(string):
#     print("The string is a palindrome")
# else:
#     print("The string is not a palindrome")

# maths = int(input("Enter maths score: "))
# english = int(input("Enter english score: "))
# hindi = int(input("Enter hindi score: "))
# science = int(input("Enter science score: "))
# history = int(input("Enter history score: "))
#
# total = maths + english + hindi + science
# percentage = (total / 500) * 100
#
# if percentage >= 80 and percentage <=90:
#     print("A")
# elif percentage >=70 and percentage <=80:
#     print("B")
# elif percentage >=60 and percentage <=70:
#     print("C")
# elif percentage < 60:
#     print("F")

# temperature = int(input("Enter temperature: "))
#
# if temperature < 0:
#     print("Freezing cold")
# elif temperature >= 0 and temperature <=15:
#     print("cold")
# elif temperature >= 16 and temperature <=25:
#     print("pleasant climate")
# elif temperature >= 26 and temperature <=35:
#     print("warm")
# elif temperature > 35:
#     print("hot")


# age = int(input("Enter your age: "))
#
#
# if age < 12:
#     print("The fair would be 100")
# elif age >=13 and age <=19:
#     print("The fair would be 150")
# elif age >=20 and age <=59:
#     print("The fair would be 200")
# elif age > 60:
#     print("The fair would be 40")

# string = input("Enter a string: ")
# vowels = "aeiouAEIOU"
# vowels_count = 0
# consonant_count = 0
# for ch in string:
#     if ch in vowels:
#         vowels_count += 1
#     else:
#         consonant_count += 1
#
# print("Number of vowels: ", vowels_count)
# print("Number of consonants: ", consonant_count)

# a = int(input())
# b = int(input())
# a,b=b,a
# print("after swapping")
# print("a:",a)
# print("b:",b)

# for i in range(1,6):
    # print(i)

# n = int(input())
#
# if n % 5 == 0 or n % 2 == 0:
#     print("yes")
# else:
#     print("no")


# for i in range(5):
#     if i==3:
#         break
#     print(i)
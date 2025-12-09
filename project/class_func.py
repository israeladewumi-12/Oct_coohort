# moduule 1
# 1. Introduction to python
# installation
# vscode and anaconda prompt execution
# python code execution
# commenting
# Indentation
# python variables
# Rules of vaiable declaation
# types of variable declaratiom
# concatination

# module2:
# python data types
    # 1. number types
    # 2. text type
    # 3. boolean type
    # 4. Sequence type
    # 5. Mapping type
    # 6. Binary types
# python operators
    # 1. Arithemetic opeators
    # 2. Assignment operators
    # 3.comparison operators
    # 4.logical operators
    # 5. membership operators
    # 6. identity operators
    # 7. Bitwise Operators
# conditional statements

# module3:
# 1.Python strings and strings method
# 2. Python collections / arrays
    # i. list
    # ii. tuple
    # iii. set
    # iv. dictionary
# python loops
#   i. for loops
    # ii. while loops
# python functions
# OOP and components
# Modularisation
# scripts, module and library
# frame works
# Introduce some inbuilt modules
# Libraries

# Module4:
# Database management system
# Types of DBMS
# Xampp or Mysql workbench
# Installation
# Mysql with python
# Error Handling
# file handling
# Date TIme
# Regular Expression
# Pymath 
# Git
# version control system




# Python DATA TYPES
# 1.) Number type:
    # i. Integers e.g 10, 30, 343  int()
    # ii. Float e.g 10.3, 34.55 float()
    # iii. Complex e. 3 + 4j complex()

# num1 = 4
# num2 = 3.0

# print(num1 + num2)
# print(type(num))
# print(float(num))

# 2.) text type
    # string str() e.g 'Dami'

# text = 'Doctor'  'omoluabi'

# code = input('Enter code: ')
# text  = print('''
#         1. Open window
#         2. Close door
#         3. on Televison
#         4. On Light

# ''')


# if code ==  1234:
#     print(text)
# option = input('what to you want to do')
# if option == '1':
#         print('Window closed ')
# elif option == '2':
#         print('door closed')
# elif option == '3':
#         print('Light on')
# else:
#         print('Wrong Input')

# print(type(text))
# print(text[0:3])
# print(text.upper())
# print(text.lower())
# print(text.strip())


# 3.) Boolean Type bool() e.g True, False

# print('Register above 18 years')

# age = int(input('Enter age:'))
# condtion = age >= 18
# if condtion == True:
#     print('You are eligible to register')
# elif condtion == False:
#     print('wait till you are 18 years')
# else:
#     print('wrong input')
# isMarried = False
# print(isMarried)

# print(str(isMarried))
# 4.) sequence type
    # i.) tuple  tuple() e.g ( 'Ope', 'Mercy', 34, True )
    # ii.) List list() e.g [ 'Ope', 'Mercy', 34, True ]
    # iii.) Range  range() e.g range(20)

# list are ordered,
# list are mutable,
# list allow duplicate value.
# list can be indexed

# text  =  ''
# print(type(names))
# first_list = ['wumi', 'pelumi', 'Tolu', 'Ade', 'wumi']
# print(first_list.remove(['pelumi'][0]))
# print(first_list)
# print(first_list[0:3])
# first_list[-1] = 'Bayo'
# print(first_list)
# first_list[0:2] = 'Dami', 'Femi'

# print((first_list[-1]))

# while list is changeable turple is not
# first_turple = ('pelumi', 'Tolu', 'Ade', 'wumi', 'pelumi')
# print(first_turple[0:4])
# print(first_turple)
# myTuple =  ('Ope', 'Mercy', 34, True) #(['O' , 'p', 'e'], ...)
# myList = [ 'Ope', 'Mercy', 34, True ]
# print(tuple(myList))
# print(len(myTuple))


# create a list and turple of students  attendance register use indexing to print which student is available for class today

# students = ['Ayomide', 'Pelumi', 'Fatimah', 'Doc.']
# Class_available1 = students[0]
# Class_available2 = students[1]
# Class_available3 = students[-1]
# print(f'The available students are {Class_available1}, {Class_available2} and {Class_available3}')

# var = range(20)
# var = range(1, 21)
# var = range(1, 21, 2)

# print(list(var))

# 5. Mapping type 
    # i. dictionary dict() e.g {'name':'Dami', 'age': 20}

# person =  {
#     'name':'Dami',
#     'age': [20, 21, 22, 23, 24, 25],
#     'isMarried': True
    # }
# print(type(person))
# print(person.keys())
# print(person.values())
# print(person.items())
# print(person.pop('age'))
# person.update({'class':'beginner'})
# person.clear()
# print(person['age'][0])
# person.pop(['age'][0])
# person['age'] = 21
# print(person)
# print(person1)
# print(person1['name'])



# 6. set types
    # i. ) set set() e.g {'Ope', 'Mercy', 'Daniel', 'Aliya'}
    # ii.) frozen set

# 6. Set Types in Python

# i. set() – used to create a normal set (changeable)
# set is changeable
# it does not allow duplicate value 
# it is not ordered
# myset = {'Ope', 'Mercy', 'Daniel', 'Aliya', 'Ope'}
# myset.remove('Ope')
# myset.add(['Dami'][0])
# myset.remove('Victoria')
# myset.update(['Pelumi', 'Tolu'])
# myset.discard('Victoria')

# print(myset)

  
# myset.add('Dami')      
# myset.update(['John', 'Shola'])  
# myset.pop()   
# myset.clear()

# ii. frozenset() – used to create an immutable set (unchangeable)
# Example with numbers
# num = {9, 4, 5, 6, 7, 3, 2, 2, 1}

# A set automatically removes duplicate values
# print("Numbers Set:", num)

# print("Names Set:", myset)
# frozen_set = frozenset(myset)
# frozen_set.remove('Ope')
# print(frozen_set)

# Converting a normal set into an immutable frozenset
# frozen = frozenset(myset)
# print("Frozen Set:", frozen)



# Python has three main binary types:

# bytes

# bytearray

# memoryview

# Example: creating bytes
# name = bytes([68, 97, 109, 105])
# # name =  bytes([68])
# print(name)      
# print(type(name))  


# Example: creating a bytearray
# b = bytearray([68, 97, 109, 105])
# print(b)          

# You can modify a value
# b[0] = 70
# b[1] = 101
# print(b)         
# print(type(b))     


# print(ord('D'))   
# print(chr(97))    


# memoryview
# data = bytearray([65, 66, 67, 68])
# mem = memoryview(data)
# mem[1] = 90
# # print(mem)
# print(mem[1])        

# print(data)         









# Python Operators
# 1. Arithmentic => +, -, *, /, %, //, **
# print(5+3) 
# print(5-3) 
# print(5*3) 
# print(5/3) 
# print(5%3) 
# print(5//3) 
# print(5**3) 


# 2. assignment operator => =, += (increment), -=(decrement), *=, /=,//=, **=\

x = 5
# print(x)

# x += 3  
# x = x + 3
# print(x)

# x -= 2  
# print(x)
# x *= 4  
# print(x)

# x /= 2 
# print(x)

# x **= 2  
# print(x)

# x %= 3
# print(x)


# 3. comparison operator => ==, !=, >, <, >=, <=

# a = 10
# b = 7
# print(a > b)  
# print(a == b)  
# print(a != b) 
# print(a < b)
# print(a >= b)




# 


# 4. Logical operator => and, or, not
#           AND 
# A     B       result
# 1     1       1
# 0     1       0
# 1     0       0
# 0     0       0


#           OR
# A     B       result
# 1     1       1
# 0     1       1
# 1     0       1
# 0     0       0

#       NOT
# A         NOT A
# 1         0
# 0         1



# 5. Membership operator =>in,  not in

# students = ['Dami', 'Mercy', 'Aliya']
# # print('Dami' in students)  
# print('Dami' not in students)    
# print('Tunde' in students)  

# 6. identity operator => is, is not

# x = [1, 2, 3]
# # # y = x
# z = [1, 2, 3]

# # # print(x is y)     
# # print(x is z)      
# print(x == z)    

# a = [22, 35, 46]
# y = [22, 35, 46]
# print(a is y)

# a = 300
# b = 300
# print(a is b)


# fatimah = True
# camera = True

# if fatimah == True and camera == True:
#     print('Fatimah is present but sleeping')
# elif fatimah == True and camera == False:
#     print('fatimah is present ')
# else:
#     print('Fatimah is absent')


# conditional statement

# print('_________Simple Calculator__________')
# operatrors = ['Add', 'Subtract', 'Multiply', 'Divide']
# val1 = float(input('Enter first value: '))
# val2 = float(input('Enter second value: '))

# operation = input(f'choose your operation{operatrors}: ')
# if operation in operatrors:
#     if operation == 'Add':
#         print(f'{val1} + {val2} = {val1 + val2}')
#     elif operation == 'subtract':
#           print(f'{val1} - {val2} = {val1 - val2}')
#     elif operation == 'Multiply':
#           print(f'{val1} * {val2} = {val1 * val2}')
#     elif operation == 'Divide':
#           print(f'{val1} / {val2} = {val1 / val2}')
#     else:
#          print('Wrong Operation')
# else:
#      print('Wrong input.')


# print('_________Simple Calculator__________')
# operatrors = ['Add', 'Subtract', 'Multiply', 'Divide']
# val1 = float(input('Enter first value: '))
# val2 = float(input('Enter second value: '))

# operation = input(f'choose your operation{operatrors}: ')
# if operation in operatrors and operation == 'Add':
#     print(f'{val1} + {val2} = {val1 + val2}')
# elif operation in operatrors and operation == 'Subtract':
#     print(f'{val1} - {val2} = {val1 - val2}')
# elif operation in operatrors and operation == 'Multiply':
#     print(f'{val1} * {val2} = {val1 * val2}')
# elif operation in operatrors and operation == 'Divide':
#     print(f'{val1} / {val2} = {val1 / val2}')
# else:
#     print('Wrong Input ')

# Youth = int(input('Enter Age: '))
# vote = True
# if Youth > 17:
#     if vote == True:
#         print('You are eligible')
#     elif vote == False:
#         print('Why dont you vote, you are not qualified')
#     else:
#         print('Wait till you are 18')
# else:
#     print('Wrong input')

# Assignment: Build a simple USSD menu using conditional statements.
# 1. create a list  of different ussd codes you use  max of 3
# 2. use conditional statemtents to build a dashboard for ussd menu for each code using membership operator to confirm the ussd
# 3. Each ussd code should have at least 3 options
# 4. Each option should have atleast 3 inner navigations and a  message when selected.
# 5. Use nested conditional statements to achieve this.
# 6. Be mindful of exceptions like when use enter the wrong ussd code or wrong option and create code to handle this using 'else'. 





# print('_________Welcome To my USSD App.__________')
# Ussd = input('Enter Ussd Code: ')
# if Ussd == '*312#':
#     print('''
# 1. Dataplan.
# 2. Voice Offer.
# 3. Roaming/int'l.
# 4. Borrow Credit.
# 5. Reacharge.
# ''')
#     choice = input('Enter Choice: ')
#     if choice == '1':
#         print('''

#             1. Daily 
#             2. 2-3 Days
#             3. Weekly
#             4. Monthly
#             5. Social Bundle.

#             ''')
#         choice2 = input('Enter Choice: ')
#         if choice2 == '1':
#             print('You have successfully subscribed to daily data plan')
#         else:
#             print('Wrong Input')
        
#     elif  choice == '2':
#         print('''
#             1. Make a call.
#             2. Call Me Back.
#             3. Voice Mail.
#             ''')




# print('_________Grading App__________')
# score = int(input('Enter score: '))
# if score  >= 70 and score <= 100:
#     print(f'your grade is {score} Which is A')
# elif score >= 60 and score <= 69:
#     print(f'your grade is {score} Which is B') 
# elif score >= 50 and score <= 59:
#     print(f'your grade is {score} Which is C')
# elif score >= 45 and score <= 49:
#     print(f'your grade is {score} Which is D')
# elif score >= 40 and score <= 44:
#     print(f'your grade is {score} Which is E')
# elif score >= 0 and score <= 39:
#     print(f'your grade is {score} Which is F')
# else:
#     print('Invalid score')

# read on: match and case.


# Introduce multiple conditions:
# Introduce Nested Conditions
# Combining Conditions (and/or/not)
# Even or Odd Checker
# Temperature Alert
# Student Grading System
# Loan Approval System




# if num == 5:
#     print('num is 5')
# else:
#     print('num is not 5')


# name = input('Input your username: ')
# password = input('Input your password: ')
# confirm_password = input('Confirm password: ')


# print(name, password)

# password validation

# if(len(password) < 8 ):
#     print('Your password must be greater than 8 characters')

# else:
#     print('Strong password')

#         # nested if/else 
#     if(password == confirm_password):
#         print('passwords match. continue')
#     else:
#         print('password does not match')


# username = 'Dami'
# password = '12345'

# print('Login')
# inp_user = input('Username: ')
# inp_pass = input('Password: ')
# if(inp_user == username and inp_pass == password):
#     print('Login successfull')
# else:
#     print('wrong username or password')

# isActive = True

# if(not isActive):
#     print('Access denied.. login')
# else:
#     print('Access granted')


# isMarried = True
# if(not isMarried):
#     print('You no try aswear')

# else:
#     print('You do well oo. na man you be')



# num = 4
# num2 = 4

# print(num is not num2)


#  A simple calculator
# value1 = float(input('First value: '))
# value2 = float(input('Second value: '))

# print(
#     '''
#        Option;
    
#                 1.  Addition
#                 2.  Subtraction
#                 3.  Divison
#                 #.  Exit

#     '''
# )

# option = input('Option: ')
# if option == '1':
#     result = value1 + value2
#     print(f'Result: {result}')

# elif option == '2':
#     result = value1 - value2
#     print(f'Result: {result}')

# elif option == '3':
#     result = value1 / value2
#     print(f'Result: {result}')
# elif option == '#':
#     print('Goodbye...')
#     exit() 

# else:
#     print('Invalid option!')




# Assignment
# Write a Python script to check if a student qualifies for a scholarship, using a school grading system.

# Criteria: average score ≥ 70 and attendance ≥ 80%.

# If both are true → “Eligible for scholarship”

# Else → “Not eligible”

# Python Strings
# Strings are sequences of characters. They can be enclosed in single quotes or double quotes.
# student_name = 'Daniel' # ['D', 'a', 'n', 'i', 'e', 'l']
# print(len(student_name))
# print(student_name[-6])

# slicing
# print(student_name[:]) # ['D', 'a', 'n']

# print(type(student_name))

# print(student_name.lower())
# print(student_name.upper())

# expression = 'Daniel is a python programmer and a student at SQI college of ICT'
# print(expression.capitalize())
# print(expression.title())

# print('1. What is the capital of Nigeria \n a). Lagos b.) Abuja')
# ans = input('Your answer: ')
# if ans.lower().strip() == 'b':
#     print('Correct')
# else:
#     print('wrong')


# strip() removes both leading and trailing whitespaces

# print(expression.strip('-/'))

# print(expression.count('Daniel'))

# print(expression.split(' a '))

# item = ['+234', '9042823291']
# print(''.join(item))

# class activity
# 1. Name Formatter

# Input full name → output capitalized version.


# 2. Email Generator
# Escape characters 
# 3. Word Counter (for Data Analysts)


# Python collections/ array
# list, tuple, set, dictionary

# list - ordered, mutable or changeable, can be indexed, accept duplicate value

# Indexing and Slicing 
# 
students = ['mercy', 'ope', 'daniel', 'aliya', 'mercy']
# print(students[0])      
# print(students[-1])   
# print(students[1:4])    
# print(students[::1]) 
# print(students[::2])  
# print(students[::-1]) 
# print(students[::-2])  
# print(students[-4:-1]) 



# Updating Lists

#  mutable

# students[0] = 'Aminat'
# students[:2] = ['Ayomide', 'Pelumi']
# print(students)


# print(students)


# 4. Adding Elements 
# students.append('Ayomide')                 
# students.extend(['Ahishat', 'Pelumi'])     
# students.insert(0, 'Doc')    
# students.insert(1, 'Dara')

# print(students)



# arr = [
#     ['Banana', 'Apple', 'Orange'],
#     ['Rice', 'Beans'],
#     ['Yam', 'Plantain']
# ]
# # print(arr)
# print(arr[0])


# Removing Element

# students.remove('ope')  
# students.pop(2)         
# students.clear()      
# print(students)

# For loop
# student = []
# student_name = input('Enter student name: ')
# reg_st = int(input('Number of student: '))
# for student in range(reg_st):
#     print(student_name)

# student = input('Enter student name: ')
# for i in range(10):
#     print(student)


# name = 'Fatimah'
# print('This are the letter that makes up Fatimah: ')
# for letter in name:
#     print(letter)
    
# li_operator = ['*']
# operator = input('Enter your operator: ')
# if operator in li_operator and operator == '*':
#     for x in range(1, 13):
#         print(f'Multiplication Table of {x}')
#         for y in range(1, 13):
#             print(f'{x} x {y} = {x*y} ')
# else:
#     print('Invalid operator')
# num_student = int(input('Enter the number of student: '))
# students =str( input('student name: '))
# Question = ['How many  color are there in the flag of Nigeria, \n (a) Green and white (b) Green white green',
#             'How many state are there in Nigeria, (a) 36 states (b) 12 states'
#             ]
# Answer =   ['b',
#             'a'
#             ]
# for i in range(num_student):  
#     for each_question, each_ans in zip(Question, Answer):
#         print(each_question)
#         students_ans = input('Enter your answer:  ')
#         if students_ans == each_ans:
#             print('correct')
#         else:
#             print('Wrong')
        
# food_lis = ['Beans', 'Rice', 'Buead', 'cake', 'Amala', 'Burger' ]
# price = [1500, 2000, 1000, 3500, 900, 5000, 15000 ]
# print('Food Item and cost are:')
# for each_food, each_price in zip(food_lis, price):
#     print(f'{each_food} ${each_price}')


# Assignment

     # 1. Build a simple quiz application using the zip class approach
     # 2. ask the user to input their name and take the text
     # 3. display the result of the test for each student 
    #   4. find the student with min scores
     #   5. fin the student with the max score
    #   6. calculate the average score.
    # Add grading system to show student that pass and the one that failed













# for each_student in students:
#     print('Welcome,', each_student)
#     


# for x in range(20):
#     print(x)

# 1 Print the first and last fruit
# 2 remove one fruit
# 3 Add a new fruit
# 4 expand the fruit list
# 5 Loop to print all fruits one by one


# info = []

# for x in range(5):
#     name = input(f'Name{x + 1}: ')
#     info.append(name)

# print(info)

# for each in info:
#     print(each, 'is a member.')


# students = ['Ayo', 'Dele', 'Ade']
# scores = [21, 23, 44]

# sum_score = sum(scores)
# length = len(scores)
# avg_score = sum_score/length
# print('Average score is', avg_score)

# print(min(scores))
# print(max(scores))

# for student, score in zip(students, scores):
#     print(f'{student} scored {score}')

# questions = [
#     '1. what is the capital of nigeria a.) accra b.) lagos',
#     '2. what is the capital of ghana a.) accra b.) lagos',
# ]

# answers =  [
#     'b',
#     'a'
# ]

# for quest, ans in zip(questions, answers):
#     print(quest)
#     answer = input('Answer: ')
#     if answer.lower() == ans:
#         print("correct")
#     else:
# #         print('wrong')

# QUest.('3.What is the capita of kenya a.) Paris b.) Nairobi')

# tuple: immutable or unnchangeable, can be indexed, allows duplicate values, ordered
# tuple() 

fruits = ('Banana', 'Orange', 'Apple' , 'Orange')
# print(fruits)
# # print(fruits[0:3])
# fruits[0] = 'watermelon'


# questions = [
#     '1. what is the capital of nigeria a.) accra b.) lagos',
#     '2. what is the capital of ghana a.) accra b.) lagos',
# ]

# QUest = list([
#     '1. what is the capital of nigeria a.) accra b.) lagos'])

# QUest.append('3. What is the capital of kenya a.) Odeolowo b.) Nairobi')

# print(QUest)


# new = list(fruits)
# new[0] = 'watermelon'
# print(new)
# fruits = tuple(new)
# print(fruits)


# unpacking
# fruits = ('Banana', 'Grapes', 'Apple' , 'Orange')
# # print(fruits[0])
# first_fruits, last_fruits, *remaining = fruits
# print(last_fruits)
# print(fruits)

# bio_data = ('Adewumi, 15, Nigerian')
# var = bio_data.split(',')
# name, age, country = var
# print(name, age + ' '.join(country))

# print(fruits.count('Orange'))
# print(fruits.index('Apple'))

# list of tuple 

# ques_and_ans = [
#     ( '1. what is the capital of nigeria a.) accra b.) lagos', 'b'),
#     ( '2. what is the capital of ghana a.) accra b.) lagos', 'a')
# ]

# for quest, ans in ques_and_ans:
#     print(quest)
#     print(ans)



# Set : immutable/unchangeable, can't be indexed, not ordered, it doesn't accept duplicate value
# set() or {}

fruits = {'Banana', 'mango', 'apple', 'apple', 'cherry', 'Banana'}
# print(len(fruits))
# print(fruits)

fruits.add('pineapple')
# print(fruits)
fruits.update(['tomato', 'watermelon'])
# fruits.remove('grapes')
# fruits.discard('grapes]')
# fruits.clear()
# print(fruits)



# set operations

setA = {1, 3, 6, 7, 3, 4, 2, 5, 9, 0, 8}
setB = {12, 13, 2, 1 , 11}
setC = { 3, 4}


# print(setA.union(setB))
# print(setA.intersection(setB))
# print(setB - setA)
# print(setB.difference(setA))
# print(setA.symmetric_difference(setB))



# print(setA.issuperset(setC))
# print(setB.issubset(setA))
# print(setB.isdisjoint(setC))

# Assignment

     # 1. Build a simple quiz application using the zip class approach
     # 2. ask the user to input their name and take the text
     # 3. display the result of the test for each student 
    #   4. find the student with min scores
     #   5. fin the student with the max score
    #   6. calculate the average score.
    # Add grading system to show student that pass and the one that failed



# Dictionary: ordered, changeable, it doesn't allow duplicate 
# dict(key=value) or {key:value}

# phone = {
#     'model':'Iphone16',
#     'color':'Black',
#     'rom': '128gb',
#     'version':'ios 18',
#     'owner':{
#         "name":'john doe',
#         'address':'Lagos'
#     }
# }

#
# phone['model'] = 'Iphone18' 
# phone['sold'] = True
# print(phone['owner']['name'])
# print(phone)
# 
# print(type(phone.keys()))
# print(list(phone.keys()))

# for k, v in phone.items():
#     print(k,v)
# students = {}
# student_scores = {}
# ques_ans = {
#     'Whats the capital of Osun state \n a) Osogbo  b) Ilesha' : 'a',
#     'Whats the capital of Oyo state  \n a) Oyo' 'b) Ibadan'  :  'b'
# }
# # cross_ref = f"{['name']} {['matric_no']}"
# # student_data[cross_ref] = students

# student_num = int(input('Enter the number of students taking the quiz: '))
# for i in range(student_num):

#     student_data = {
#         'name' : input('Enter student name : '),
#         'Age' : input('Enter student Age : '),
#         'Matric_no' : input('Enter student Matric_no : ')
#     }
#     students.update(student_data)
#     score = 0
#     for Question, answer in ques_ans.items():
#         print(Question)
#         student_answer = input('Enter your answer: ')
#         if student_answer.strip().lower() == answer.lower():
#             print('Correct!!!')
#             score += 1
#         else:
#             print("wrong")

#     # print(students)
    






# print(phone.values())
# for val in phone.values():
#     print(val)

# print(phone.items())



# ques_and_ans = {
#     '1. what is the capital of nigeria a.) accra b.) lagos':'b',
#     '2. what is the capital of ghana a.) accra b.) lagos':'a'
# }

# for ques, ans in ques_and_ans.items():
#     print(ques)
#     user = input('answer ').strip()
#     if user.lower() == ans:
#         print('Correct')
#     else:
#         print('Wrong')


# print(phone['models'])
# print(phone.get('models'))

# phone.update({'sold':True})
# phone.pop('owner')
# print('its working')

# print(phone)



# user_db = []
# user = int(input('No of users: '))
# for x in range(user):
#     name = input(f'Name {x+1}: ')
#     user_db.append(name)

# print(user_db)


# {
#     1:('ade', 23),
#     2:('wumi', 24)
# }


# user_db = {}
# user = int(input('No of users: '))
# for x in range(user):
#     name = input(f'Name {x+1}: ')
#     age  = int(input('Age: '))
#     user_db.update({x+1:(name, age)})

# print(user_db)

# to extract the age of the second user

# print(user_db[2][1])


# [
#     {
#         'firstName':'Ola',
#         'lastName':'Ojo',
#         'email':'olaojo@gmail.com',
#         'password':'1234'
#     },

# ] 

# user_db  = []
# user = int(input('No of users: '))
# for x in range(user):
#     user = {
#         'firstname': input('Firstname: '),
#         'lastname': input('Lastname: '),
#         'email': input('Email: '),
#         'password': input('Password: ')
#     }

#     user_db.append(user)

# print(user_db)
# Total_card = 10
# age = 18
# while True:
#     name = input('Enter your name: ')
#     age =  int(input('Enter your age: '))
#     if age >= 18:
#         print('''
#         1. Register
#         2. check available card
#         3. Replace.
#         4. Check if card is available.
#         5. Exit
#     ''')
#         choice = input('Enter choice: ')
#         if choice == '1':
#             print(f'{name} successfully registered ')
#             Total_card -= 1
#         elif choice == '2':
#             print(f'{Total_card} available, hurry before it finishes.')
#         else:
#             print('wrong input ')
#     else:
#         print('Wait till you are 18.')

#   Todo_list
# tasks = []
# print('______WELLCOME TO TODO APP_')
# while True:
#     print('''
#     1. Create task
#     2. View task
#     3. Delete task
#     4. Edit task
#     5. Exit

#         ''')
#     choice = int(input('Input your Choice: '))
#     if choice == 1:
#         task = {
#             'Activity': input('Enter Activity: '),
#             'TIme'    : input('TIme of Activity: ')
#         }
#         tasks.append(task)
#         print(f'You have successfully created {tasks}')
#     elif choice == 2:
#         for each_task, eachtime in enumerate(tasks, 1):
#             print(f'{each_task} : {eachtime} ')
            
#     elif choice == 3:
#         for each_task, eachtime in enumerate(tasks, 1):
#             print(f'{each_task} : {eachtime} ')
#         act_remove =int( input('Enter Actvity to remove: '))
#         delete_task = tasks.pop(act_remove -1)
#         print(f'this is the remaining task {tasks}')







# x= 10
# while x>1:
#     print('Yo', x) 
#     x -= 1

# students = []
# user = input('insert student name, press 1 to stop or enter to continue: ')
# while user != '1':
#     user = input('Insert Name or 1 to stop: ')
#     students.append(user)

 
# print(students)


# x = 10

# while x > 1:

#     print('Yo', x)
#     x -= 1

# x = 0
# while x < 10:
#     print('Yo', x)
#     x += 1

# users = []
# slot = 5
# while slot > 0:
#     user = input('Name: ')
#     users.append(user)
#     slot -= 1
# else:
#     print('No more slot')


# ticket = 10


# while ticket > 0:
#     print(f"Tickets remaining: {ticket}")
#     age = int(input('Age: '))
#     if age < 18:
#         print('Sorry, you are not eligible for a ticket')
#         # continue
#         # break
#     else:
#         ticket -= 1
# else:
#     print('No more tickets available')


# users = []
# while True:
#     user = {
#         'firstname': input('Firstname: '),
#         'lastname': input('Lastname: '),
#         'email': input('Email: '),
#         'password': input('Password: ')
#     }
#     users.append(user)
#     option = input('press 1 to stop or enter to continue: ')
#     if option == '1':
#         break
#     else:
#         continue
        

# print(users)


# Building a TODO App 
# 1. collecting users todo
# ['eat', 'sleep'] 
# {
#     'user':'Ope',
#     'todo': 'eat',
    # 'done': False,
#     'created_at': '2022-01-01',
# }

# 2. display todo
# 3. mark todo as done
# 4. edit a todo
# 5. delete a todo



# parametized function and unparametized function

# def call_my_name():
#     print('My name is Damilare')

# call_my_name()


# def call_my_name(name):
#     print(f'My name is {name}')

# call_my_name('Dami')
# val_1 = float(input('Enter val: '))
# val_2 = float(input('Enter val: '))
# while True:     
#     print('''
#     1. Add
#     2. sub
#     3. Div
#     4. Exit
# ''')
#     def add():
#         print(val_1 + val_2)
#     def sub():
#         print(val_1 - val_2)
#     def div():
#         print(val_1 / val_2)
#     choice = input('Enter choice: ')
#     if choice == '1':
#         add()
#     elif choice == '2':
#         sub()
#     elif choice == '3':
#         div()
#     elif choice == '4':
#         exit()
#     else:
#         print('Invalide Input')





#   Todo_list
# tasks = []
# print('______WELLCOME TO TODO APP_')
# while True:
#     def home():
            
#         print('''
#         1. Create task
#         2. View task
#         3. Delete task
#         4. Edit task
#         5. Exit

#             ''')
#         choice = int(input('Input your Choice: '))
#         if choice == 1:
#             create_task()
#         elif choice == 2:
#             view_task()     
#         elif choice == 3:
#             delete_task()
#         elif choice == 5:
#             exit()

#     def create_task():
#         task = {
#             'Activity': input('Enter Activity: '),
#             'TIme'    : input('TIme of Activity: ')
#         }
#         tasks.append(task)
#         print(f'You have successfully created {tasks}')
#     def view_task():
#         for each_task, eachtime in enumerate(tasks, 1):
#             print(f'{each_task} : {eachtime} ')
#     def delete_task():
#         view_task()
#         act_remove =int( input('Enter Actvity to remove: '))
#         delete_task = tasks.pop(act_remove -1)
#         print(f'this is the remaining task {tasks}')
#     home()

# name = input('Enter name: ')
# def greet(name):
#     return f'Hello, {name}'
# print(greet('dami'))
# import random
# student_data = []

# while True:
#     def Home():
#         print('''_______SXC SCHOOL MANAGEMENT_______
#               1.Register
#               2. Take Test.
#               3. Check Result.
#               4. Exit
#               ''')
#         choice = input('Enter choice:  ')
#         if choice == '1':
#             Register()
#         elif choice == '2':
#             Take_test()
#         elif choice == '3':
#             Check_Result()
#         elif choice == '4':
#             exit()
#         else:
#             print('Invalid input')
#     def Register():
#         user = {
#             'name' : {
#                 'first name': input('Enter First name: '),
#                 'last name': input('Enter last name: ')},
#             'age' : input('Enter your Age: '),
#             'email' : input('Enter Your Email: ')

#         }
#         if user:
#             matric_no = random.randint(10000, 999999) 
#             print(f'{user['name']}Welcome, your matric no is {matric_no}')
#             user.update({'matric_no': matric_no})
#             student_data.append(user)
#     def Take_test():
#         user_name = input('Enter your fullname: ').strip().lower()
#         matric_no = int(input('Enter your matric no: ')).strip().lower()
#         for each_student in student_data:
#             fullname = f'{each_student['name']['first name']} {each_student['name']['last name']}'.strip().lower()
#             if user_name == fullname and matric_no == student_data['matric_no']:
#                 print(f'You are eligible to take the test {each_student['name']}')

    
#     def Check_Result():
#         user = {
#             'name' : {
#                 'first name': input('Enter First name: '),
#                 'last name': input('Enter last name: ')},
#             'age' : input('Enter your Age: '),
#             'email' : input('Enter Your Email: ')

#         }
#         if user:
#             matric_no = random.randint(10000, 999999) 
#             print(f'{user['name']}Welcome, your matric no is {matric_no}')
#     Home()






# global and local variables
# import random
# balance = 0
# User = []
# while True:
#     def landing_page():
#         print('''
#             ______WELCOME TO SQI BANK_______
#             1. Create Accont
#             2. Log in
#         ''')
#         choice = input('Enter choice:  ')
#         if choice == '1':
#             create_acct()
#         elif choice == '2':
#             log_in()
#     def create_acct():
#         user = {
#           'name' : input('Enter name: '),
#           'Email' : input('Enter email: '),
#           'password': input('Enter password:  '),
#           'confirm password': input('Confirm Password: ')
#         }
#         User.append(user)
#         if user:
                
#             account_no = random.randint(100000, 999999)
#             print(f'Welcome {user['name']}, Your account Number is {account_no}')
#             pin = {'pin': int(input('Create Pin: '))}
#             if len(pin)== 4:
#                 user.update(pin)
#                 User.append(user)
#                 print(f'Welcome, {user["name"]}, your account number is: {account_no}, and pin is {pin}')
#                 log_in()

#     def log_in():
#         print('______LOG_IN_______')
#         email = input('Enter email: ')
#         password = input('Enter Password')
#         for user in User:
#             if email == user['Email'] and password == user['password']:
#                 print(f'Welcome {user['name']}')
#                 dashboarb()
#             # elif email == user['Email'] and password != user['password']:
#             #     print('Invalid Credentials')
#             # elif email != user['Email'] and password != user['password']:
#             #     print('Kindly create an account')
#             #     create_acct()
#             # else:
#             #     print('Invalid Input')



# def dashboarb():
            
#         print('''
#             ______WELCOME TO SQI BANK_______
#             1. Deposit
#             2. Withdraw
#             3. Check_balance
#             4. Transfer
#             5. Exit
#         ''')
#         choice =  input('Enter your activity: ')
#         if choice == '1':
#             Deposit()
#         elif choice == '2':
#             Withdraw()
#         elif choice == '3':
#             check_balance()
#         # elif choice == '4':
#         #     Transfer()
#         elif choice == '5':
#             exit()
#         else:
#             print('Invalid input')
# def Deposit():
#         global balance
#         amount = int(input('Enter amount to deposit: '))
#         if amount <= 0:
#             print(' amount must be greater than 0')
#         else:
#             balance += amount
#             print(f'Deposit successful your balance is {balance}')
#             landing_page()
# def Withdraw():
#         global balance
#         amount = int(input('Enter amount to withdraw: '))
#         if amount > balance:
#             print(' insufficient balance')
#         else:
#             balance -= amount
#             print(f' successfully withdrawn {amount} your balance is {balance}')
# def check_balance():
#         global balance
#         print(f'Your balnce is {balance}')

#     landing_page()



# defualt parameter
# def call_my_name(name='Damilare'):
#     print(f'My name is {name}')

# call_my_name('Mercy')

# def addition(value3, value2=10, value1=10):
#     print(f'Answer = {value1 + value2}')

# addition(value1=23, value2= 33, value3=20)
# addition(20)

# return function 

# def get_percent(score:float|int, total_score:int|float = 100) -> float|int:
#     '''
#     It returns the score in percentage\n
#     parameter score is required\n
#     parameter total score has a defualt of 100

#     '''
#     score_in_percent = (score/total_score) * 100
#     return score_in_percent

# def check_grade():
#     score = float(input('Score: '))
#     total_score = int(input('Total score'))
#     score_in_percent = get_percent(score, total_score)
#     print(f'{score_in_percent}%')
#     if score_in_percent > 70:
#         print(f'Grade: A\nscore:{score_in_percent}%')
#     elif score_in_percent > 64 and score_in_percent < 70:
#         print('Grade: B')

# check_grade()


# types of variables => global and local variable

# val1 = 10
# val2 = 10

# def add():
#     global val2
#     val2 = 20
#     print(val1 + val2)


# def sub():
#     print(val2)

# # add()
# # sub()   


# account_balance = 100

# def dashboard():
#     print('''
#     1. withdraw
#     2. deposit
#     3. check balance
#     4. exit
#     ''')

#     option = input('option: ')
#     if option == '1':
#         withdraw()
#     elif option == '2':
#         pass
#     elif option == '3':
#         check_balance()
#     elif option == '4':
#         exit()
#     else:
#         print('Invalid option, try again!')
#         dashboard() #recursive function


# def withdraw():
#     global account_balance

#     amount = float(input('Amount: '))
#     if amount > account_balance:
#         print('Insufficient fund')

#     else:
        
#         account_balance -= amount
#         print(f'Youve successfully withdraw #{amount}, account balance is #{account_balance}')

#     option = input('Press 1 to go back to dashboard or enter to retry: ')
#     if option == '1':
#         dashboard()
#     else: 
#         withdraw()  


# def check_balance():
#     print(f'Your account balance is {account_balance}')



# # dashboard()



# all_todo = []

# def dashboard():
#     print(
#     '''
#     Welcome to myTodo App

#     1. Create a todo
#     2. Edit a todo
#     3. delete a todo
#     4. view todo
#     #. exit
    
#     '''
#     )
#     option = input('Option: ')
#     if option == '1':
#         createTodo()


# def createTodo():
#     while True:
#         todo = input('Todo: ')
#         all_todo.append(todo)
#         option = input('press 1 to stop or enter to continue adding todo: ')
#         if option == '1':
#             dashboard()
#         else:
#             continue



# # user = 2 
# # all_todo[user - 1] = 'code'

# # all_todo.pop(user-1)
# # # dashboard()

# # allTodo = ['eat', 'sleep', 'Bath']
# # x=1
# # for todo in allTodo:
# #     print(f'{x}. {todo}')
# #     x+=1


# # print('Yes'if x==1 else 'no')

# # OOP -> object oriented programming


# class
# properties
# methods
# objects
# instantiation
# constructor
# inheritance
# enscapulation


# class car:
#     brand = 'Toyota'
#     model = 'Camry'
#     color = 'Black'
#     year = 2020
#     def drive(self):
#         print(f'The {self.color} {self.brand} {self.model} is driving')
# mycar = car()
# mycar.brand = 'Benz'
# mycar.color = 'White'
# mycar.drive()
# # print(mycar.brand)

# class calculator:
#     def __init__(self, brand, color):
#         self.brand = brand
#         self.color = color
#     def on(self):
#         print(f'''
#         calculator brand {self.brand} with {self.color} color is now on

#         1. Addition
#         2. subtraction
#         3. multiplication
#         4. division
#         5. Exit
#                 ''')
#         choice = input('Enter choice:')
#         if choice == '1':
#             self.addition()
#         elif choice == '2':
#             self.subtraction()
#         elif choice == '3':
#             self.multiplication()
#         elif choice == '4':
#             self.division()
#         elif choice == '5': 
#             exit()
#         else:
#             print('Invalid input')
#             self.on()
#     def addition(self):
#         val1 = int('Enter value 1: ')
#         val2 = int('Enter value 2: ')
#         return val1 + val2
#     def subtraction(self):
#         val1 = int('Enter value 1:')
#         val2 = int('Enter value 2:')
#         return val1 - val2
#     def multiplication(self):
#         val1 = int('Enter value 1: ')
#         val2 = int('Enter value 2:')
#         return val1 * val2
#     def division(self):
#         val1 = int('Enter value 1:')
#         val2 = int('Enter value2: ')
#         return val1 / val2
# mycalc = calculator('Casio', 'Black')
# mycacl2 =calculator('poprpo', 'White')
# mycacl2.on()
# # mycalc.on()
# tasks = []
# class Todo:
#     def __init__(self, tasks):
#         self.tasks = tasks
#     def menu(self):
#         print('''
#         1. Create task
#         2. View task
#         3. Delete task
#         4. Edit task
#         5. Exit    
#         ''')
#         choice = int(input('Input your Choice: '))
#         if choice == 1:
#             self.create_task()
#         elif choice == 2:
#             self.view_task()
#         elif choice == 3:
#             self.delete_task()
#         elif choice == 4:
#             self.edit_task()
#         elif choice == 5:
#             exit()
#         else:
#             print('Invalid input')
#             self.menu()
#     def create_task(self):
#         task = input('Enter task: ')
#         self.tasks.append(task)
#         print(f'Task {task} sucessfully added')
#         self.menu()
#     def view_task(self):
#         for each_task in enumerate(self.tasks, 1):
#             print(f'{each_task}')
#         self.menu()
#     def delete_task(self):
#         self.view_task()
#         act_remove = int( input('Enter Actvity to remove: '))
#         delete_task = tasks.pop(act_remove -1)
#         print(f'this is the remaining task {tasks}')
#         self.menu()
#     def edit_task(self):
#         self.view_task()
#         act_edit = int( input('Enter Actvity to edit: '))
#         new_task = input('Enter new task: ')
#         self.tasks[act_edit - 1] = new_task
#         print(f'Task successfully updated to {new_task}')
#         self.menu()

# mytodo = Todo(tasks)
# mytodo.menu()


# OOP
# class, constructor, properties, methods, objects

# class Car:
#     def __init__(self, brand, model, yop, color):
#        self.Brand = brand
#        self.Model = model
#        self.prod_year = yop
#        self.Color = color

#     def drive(self):
#         print(f'This car {self.Brand}, {self.Model}, build in {self.prod_year} year of {self.Color} is moving')

# mycar = Car('Toyota', 'camry', '2025', 'black')
# mycar2 = Car('Benz', 'GLE', '2025', 'Black')
# # print(mycar.brand)
# mycar2.drive()


# class Father:
#         def __init__(self, Sname, Lname, age, phone):
#             self.surname = Sname
#             self.Lastname = Lname
#             self.age =  age
#             self.phone_number = phone

#         def details(self):
#             print(f'The father name is {self.surname} {self.Lastname}, he is {self.age} years old, and his mobile contact is {self.phone_number}')
# myfather = Father('Adewoye', 'Adeoye', 50, '09135618462')
# myfather.details()

# class child(Father):
#         def __init__(self):
#             super().__init__('Ade', 'ola', 30, '080222352332')
#             self.surname = 'Ayomide'
#             self.Lastname = 'Adeniyi'
#             self.age = 25
#             self.phone_number = '081222333444'
            
#         def details(self):
#                 print(f'The child name is {self.surname} {self.Lastname}, he is {self.age} years old, and his mobile contact is {self.phone_number}')

# mychild = child()
# mychild.details()



#  enscapulation

# class Father:
#         def __init__(self, name, age):
#             self.__name = name
#             self.__age =  age
            
#         def details(self):
#             print(f'The name of the man is {self.__name}, and he is  {self.__age} years old')
        
#         def changedetails(self, new_name, new_age):
#              self.__name = new_name
#              self.__age = new_age
#              print(f'My father name has been changed to {self.__name} and age to {self.__age}')

# new_name = 'sola'
# new_age = 55
# myfather = Father('Tunde', '40')
# # myfather.details()
# # new_name = 'sola'
# myfather.changedetails(new_name, new_age)   
# # myfather.__name = 'sola'
# # print(myfather.__name)


# protected
# class Father:
#     def __init__(self, name, age):
#         self._name = name
#         self._age  = age
#     def details(self):
#         print(f'My father name is {self._name}, and he is {self._age} years old')

# myfather = Father('Ade', '40')

# # print(myfather.name)
# myfather._name = 'Israel'
# # myfather._name = 'seun'
# myfather.details()

# protected
# private
# public
# import random
# Database = []
# class BankApp:
#     def __init__(self, bankName, balance):
#         self.__bankName = bankName
#         self.__balance = balance
#     def home(self):
#             print(f' Welcome to {self.__bankName}, your balance is {self.__balance}')
#             print('''
#             1. Register
#             2. Deposit
#             3. Withdraw
#             4. Checkbalance
#             5. Exit
#                 ''')
#             choice = input('Enter your choice: ')  
#             if choice == '1':
#                 self.Register()
#             elif choice == '2':
#                 pass
#             elif choice == '3':
#                 pass
#             elif choice == '4':
#                 pass
#             elif choice == '5':
#                 exit()
#     def Register(self):
#          self.user = input('Enter name: ')
#          self.account_number = random.randint(1000000000, 9999999999)
#          self.email = input('Enter Email: ')
#          self.phone_number = input('Phone_number: ')
#          print(f"Registration successful, your details are: \n name:  {self.user} \n account_number: {self.account_number} \n email: {self.email} \n phone_number: {self.phone_number} ")
#         #  Database.append(Register())
#          self.home()
# mybankapp = BankApp('Aiyegbaju Bank', 0.0 )
# mybankapp.home()




# modularisation

# python script
# modularisation
# module
# script
# library
# framework

#               
# mychild = child
# print(mychild.age)

# myfather = Father
# myfather.details()
    


# enscapulation and inheritance
# private, static, protected

# class Father:
#     def __init__(self, surname, firstname, age, occupation):
#         self.surname = surname
#         self.firstname = firstname
#         self.age = age
#         self.occupation = occupation
#     def introduce(self):
#         print(f'My name is {self.firstname} {self.surname}, I am {self.age} years old and I am a {self.occupation}')

# class  child(Father):
#     def __init__(self, surname, firstname, age, occupation):
#         super().__init__(surname, firstname, age, occupation)
#     def introduce(self):
#         print(f'Hello everyone, My name is {self.firstname} {self.surname}, I am {self.age} years old and I am a {self.occupation}')
# Mychild = child('Ayomide', 'Adewumi', 30, 'Engineer')
# Mychild.introduce()
        

# mycar = car()
# mycar.drive()
 
# class Father:
#     def __init__(self, sname, lname, age, occupation):
#         self.surname = sname
#         self.lastname = lname
#         self.age     =   age
#         self.occupation = occupation

#     def work(self):
#         print(f'The name of the man is : {self.surname} {self.lastname}, He is {self.age} years old, he works as a {self.occupation} ')
# myfather = Father('Adewoye', 'Adeola', '58', 'Lawyer')
# myfather.work()

# class Father:
#     def __init__(self):
#         self.surname = 'Adewoye'
#         self.lastname = 'Adewumi'
#         self.age     =   25
#         self.occupation = 'Lawyer'

#     def work(self):
#         print(f'The name of the man is : {self.surname} {self.lastname}, He is {self.age} years old, he works as a {self.occupation} ')
# class child(Father):
#     def __init__(self):
#             super().__init__()
#             self.lastname = 'Adeola'
#             self.age      =    25
#             self.occupation = 'student'
          

# myfather = Father()
# myfather.work()
# mychild = child()
# mychild.work()
# 



#     def __init__(self, name):
#         self.name = name
        
#     def introduce(self):
#         print(f'My name is {self.name}')


# # name = input('Name: ')
# # Ayo = Human(name)
# # Ayo.introduce()

# class Human:
#     def __init__(self):
#         self.name = input('Name: ')

#     def introduce(self):
#         print(f'My name is {self.name}')


# # name = input('Name: ')
# # Ayo = Human()
# # Ayo.introduce()



# class PhoneTemplate:
#     # state the properties and function
#     def __init__(self):

#         self.model = 'Iphone XR'
#         self.color = 'Blue'
#         self.state = True

#     def home(self):
#         if self.state:

#             user = input('''
#                 1. make a call
#                 2. switch on/off
#             ''')
#             if user == '1':
#                 self.make_a_call()
#             elif user == '2':
#                 self.switch_off_or_on()
#             else:
#                 print('Error')
#                 self.home()

#         else:
#             user = input('The phone is off. press 1 to switch on: ')
#             while user != '1':
#                 user = input('The phone is off. press 1 to switch on: ')
#             else:
#                 self.switch_off_or_on()

#     def make_a_call(self):
#         print(f'The {self.model} can make calls')

#     def switch_off_or_on(self):
#         if self.state:
#             print('switching off...')
#             self.state = False
#         else:
#             print('switching on...')
#             self.state = True
#         self.home()

# phone1 = PhoneTemplate()
# phone2 = PhoneTemplate()

# phone1.model = 'Iphone 15'
# print(phone1.model)
# print(phone2.model)

# phone1.home()

# print(type(phone2))


# class Calculator:
#     def __init__(self):
#         self.name = 'Casio'

#     def calculate(self):
#         self.value1 = float(input('Value1: '))
#         self.value2 = float(input('Value2: '))
#         option = input(
#             """
#                 1. addition
#                 2. subtraction
#                 3. exit
#             """
#         )

#         if option == '1':
#             self.addition()

#     def addition(self):
#         print(f'Answer: {self.value1 + self.value2}')
#         user = input('press 1 to exit or enter to continue')
#         if user == '1':
#             exit()
#         else:
#             self.calculate()

#     def subtraction(self):

#         print(f'Answer: {self.value1 - self.value2}')
#         user = input('press 1 to exit or enter to continue')
#         if user == '1':
#             exit()
#         else:
#             self.calculate()


# # mycalc = Calculator()
# # mycalc.calculate()



# # Parametized function

# class Calculator:
#     def __init__(self):
#         self.name = 'Casio'

#     def calculate(self, value1:float, value2:float):
#         self.value1 = value1
#         self.value2 = value2
#         option = input(
#             """
#                 1. addition
#                 2. subtraction
#                 3. exit
#             """
#         )

#         if option == '1':
#             self.addition()

#     def addition(self):
#         print(f'Answer: {self.value1 + self.value2}')
#         user = input('press 1 to exit or enter to continue')
#         if user == '1':
#             exit()
#         else:
#             self.calculate()

#     def subtraction(self):
#         print(f'Answer: {self.value1 - self.value2}')
#         user = input('press 1 to exit or enter to continue')
#         if user == '1':
#             exit()
#         else:
#             self.calculate()


# # mycalc = Calculator()

# # val1 = float(input('value 1: '))
# # val2 = float(input('value 2: '))
# # mycalc.calculate(val1, val2)


# # parametized class

# class Human:
#     def __init__(self, name):
#         self.name = name
        
#     def introduce(self):
#         print(f'My name is {self.name}')


# # name = input('Name: ')
# # Ayo = Human(name)
# # Ayo.introduce()

# class Human:
#     def __init__(self):
#         self.name = input('Name: ')

#     def introduce(self):
#         print(f'My name is {self.name}')


# # name = input('Name: ')
# # Ayo = Human()
# # Ayo.introduce()

# OOP and Component of OOP
# Modularization
# Script, Modules, Library & Frameworks
# Introduce some Inbuilt Modules & Libraries








# # Inheritance

# class Parent:
#     def __init__(self) -> None:
#         self.surname = 'Tinubu'
#         self.firstname = 'Ahmed'
#         self.hobby = 'playing golf'

#     def introduce(self):
#         return f'My name is {self.firstname} {self.surname}. I love {self.hobby}'


# # Father = Parent()
# # Father.introduce()

# class Child(Parent):
#     def __init__(self) -> None:
#         super().__init__()
#         self.firstname = 'Seyi'
#         self.occupation = 'politician'

#     def introduce(self):
#         # print(f'Helloo everyone, My name is {self.firstname} {self.surname}, I am a {self.occupation}')
#         # return super().introduce()

#         info = super().introduce()
#         print(f'{info}. I am also {self.occupation}')
     

#     def run(self):
#         print(f'{self.firstname} can run very fast')
#         # info = super().introduce()

# # child1 = Child()
# # child1.introduce()
# # child1.run()



# class User:
#     def __init__(self, lastname, firstname, email, password) -> None:
#         self.lastname = lastname
#         self.firstname = firstname
#         self.email = email
#         self.password = password

#     def info(self):
#         return (f'Name: {self.firstname} {self.lastname}\nEmail: {self.email}')



# class Staff(User):
#     def __init__(self, lastname, firstname, email, password, staff_id, account_no) -> None:
#         super().__init__(lastname, firstname, email, password)
#         self.staff_id = staff_id
#         self.account_no = account_no

    
#     def info(self):
#         detail = super().info()
#         print(f'Staff ID: {self.staff_id}\n{detail}\nAccount no: {self.account_no}')


# Ade = Staff('OLatunji', 'Adetunji', 'olaade@gmail.com', '1234', '002', '123456789')
# Ade.info()

# register student
# take test 
# view result


# quest_ans = {
#     '1. What is the capital of Nigeria a. Tokyo b. Abuja c. Accra':'b',
#     '2. What is the capital of Japan a. Tokyo b. Abuja c. Accra': 'a',
#     '3. What is the capital of Ghana a. Tokyo b. Abuja c. Accra': 'c'
# }

# student_db = []

# def registerStudent():
#     global student_db

#     while True:
#         info = {
#             'fullname':input('Fullname: '),
#             'score':0
#             }
#         student_db.append(info)
#         user = input('Press 1 to stop or enter to continue ')
#         if user == '1':
#             break
#         else:
#             continue

#     print('Registration successfull...')
#     print(student_db)
#     dashboard()


# def dashboard():
#     print('''
#     Welcome to myCBT APP

#     1. Register Student
#     2. View Result 
#     3. Take Test
#     #. Exit

#     ''')
#     option = input('Option: ')
#     if option == '1':
#         registerStudent()
#     elif option == '2':
#         resultStatistic()
#     elif option == '3':
#         takeTest()
#     elif option == '#':
#         exit()
#     else:
#         print('error')
#         dashboard()

# def resultStatistic():
#     # [
#     #     {'fullname': 'Ola', 'score':20},
#     #     {'fullname': 'Ope', 'score':25}
#     # ]

#     scores = []

#     if not student_db:
#         print('No student found kindly register students...')
#         registerStudent()
    
#     print('Student Result...')
#     for student in student_db:
#         print(f"fullname: {student['fullname']}\nScore: {student['score']}\n")
#         scores.append(student['score'])

#     max_score = max(scores)
#     index_maxScore = scores.index(max_score) # 1
#     max_student =  student_db[index_maxScore] # {'fullname': 'Ope', 'score':25}
#     print(f"{max_student['fullname']} got the highest score ")

#     min_score = min(scores)
#     index_minScore = scores.index(min_score) # 1
#     min_student =  student_db[index_minScore] # {'fullname': 'Ope', 'score':25}
#     print(f"{min_student['fullname']} got the lowest score ")

#     print(f"The avarage score is {sum(scores)/len(scores)}")



# def takeTest():
#     global student_db
#     if quest_ans:
#         print('Questions are available')

#         if student_db:
#             print('Time to take the test...')
#             for student in student_db:
#                 print(f"{student['fullname']} its time for your test...")
#                 for ques, ans in quest_ans.items():
#                     print(ques)
#                     user_ans = input('Answer: ')
#                     if user_ans.strip().lower() == ans:
#                         print('correct')
#                         student['score'] += 5
#                     else:
#                         print('wrong')

#                 print(f"Test completed. Score = {student['score']}")

#             print(student_db)
#             dashboard()

#         else:
#             print('No student found kindly register students...')
#             registerStudent()
    
#     else:
#         print('No question avaliable..')
#         dashboard()


# # dashboard()



# class Exam:
#     def __init__(self) -> None:
#         self.quest_ans = {
#             '1. What is the capital of Nigeria a. Tokyo b. Abuja c. Accra':'b',
#             '2. What is the capital of Japan a. Tokyo b. Abuja c. Accra': 'a',
#             '3. What is the capital of Ghana a. Tokyo b. Abuja c. Accra': 'c'
#             }

#         self.student_db = []

#     def dashboard(self):
#         print('''
#         Welcome to myCBT APP

#         1. Register Student
#         2. View Result 
#         3. Take Test
#         #. Exit

#         ''')
#         option = input('Option: ')
#         if option == '1':
#             self.registerStudent()
#         elif option == '2':
#             self.resultStatistic()
#         elif option == '3':
#             self.takeTest()
#         elif option == '#':
#             exit()
#         else:
#             print('error')
#             self.dashboard()

#     def registerStudent(self):
    

#         while True:
#             info = {
#                 'fullname':input('Fullname: '),
#                 'score':0
#                 }
#             self.student_db.append(info)
#             user = input('Press 1 to stop or enter to continue ')
#             if user == '1':
#                 break
#             else:
#                 continue

#         print('Resgistration successfull...')
#         print(self.student_db)
#         self.dashboard()

    
#     def takeTest(self):
    
#         if self.quest_ans:
#             print('Questions are available')

#             if self.student_db:
#                 print('Time to take the test...')
#                 for student in self.student_db:
#                     print(f"{student['fullname']} its time for your test...")
#                     for ques, ans in self.quest_ans.items():
#                         print(ques)
#                         user_ans = input('Answer: ')
#                         if user_ans.strip().lower() == ans:
#                             print('correct')
#                             student['score'] += 5
#                         else:
#                             print('wrong')

#                     print(f"Test completed. Score = {student['score']}")

#                 print(self.student_db)
#                 self.dashboard()

#             else:
#                 print('No student found kindly register students...')
#                 self.registerStudent()

#     def resultStatistic(self):
#         scores = []

#         if not self.student_db:
#             print('No student found kindly register students...')
#             self.registerStudent()
        
#         print('Student Result...')
#         for student in self.student_db:
#             print(f"fullname: {student['fullname']}\nScore: {student['score']}\n")
#             scores.append(student['score'])

#         max_score = max(scores)
#         index_maxScore = scores.index(max_score) # 1
#         max_student =  self.student_db[index_maxScore] # {'fullname': 'Ope', 'score':25}
#         print(f"{max_student['fullname']} got the highest score ")

#         min_score = min(scores)
#         index_minScore = scores.index(min_score) # 1
#         min_student =  self.student_db[index_minScore] # {'fullname': 'Ope', 'score':25}
#         print(f"{min_student['fullname']} got the lowest score ")

#         print(f"The avarage score is {sum(scores)/len(scores)}")

#         self.dashboard()


# test1.quest_ans.update({'4. What is the capital of Turkey a. Ankara b. Lace c. Buba': 'a'})
# test1.quest_ans = {'4. What is the capital of Turkey a. Ankara b. Lace c. Buba': 'a'}
# print(test1.quest_ans)

# test1.dashboard()



# test2 = Exam()
# print(test2.quest_ans)


# 1. python Scripts - This just a python(.py) file with bunch of python syntax
# 2. python module - This is pyhton file that contains exportable functions, variables or class
# 3. python library - This is a folder that contains one or more python modules

# import datetime as dt
# from datetime import date
# import time
# import calendar
# from colorama import just_fix_windows_console
# just_fix_windows_console()
# from colorama import init, Fore, Back, Style
# init()
# import pandas, numpy
# import random


# mydate = date.today()
# print('Loading...')
# time.sleep(2)
# print(mydate)

# year = calendar.calendar(2024)
# print(Fore.GREEN + Style.DIM +  calendar.month(2024,10))

# val = random.randint(2100000000, 2199999999)
# val = random.randint(2348100000000, 2348199999999)
# print(f'+{val}')

# Fruits = ['Orange', 'Pineapple', 'Cherry', 'Mango', 'Watermelon']
# print(random.sample(Fruits, 3))
# print(random.choice(Fruits))
# random.shuffle(Fruits)
# print(Fruits)

# numbers = list(range(0, 100))
# print(random.sample(numbers, 10))




# databasemanagent system



# Crud, create, read, update and delete
# types of sql queries
# DDL = data definition languege e.g Create, Alter, Drop, Truncate
# DML = data manipulation languge e.g insert, update, delete
# DQL = data query languauge e.g SELECT
# Database - Tables
# Table relationships
# perform all the sql queries on xammp

# import mysql.connector as sql
# con = sql.connect(
    #  host = 'Localhost'
    #  port = '3306'
#      user = 'root',
#      password = 'password'
# Database = oct_coohort
# )
# x = 10
# y = 5

# operation = x > y
# if operation:
    #  print('true')

# import mysql.connector as sql

# con = sql.connect(
#     host = 'localhost',
#     user = 'root',
#     port =  '3306',
#     password = '',
#     database = 'oct_coohortdb'

# )
# print('database successfully connected')
# mycursor = con.cursor()
# query = 'SHOW DATABASES'
# mycursor.execute(query)
# database = mycursor.fetchall()
# print(database)


# solid principle
# data structure and algorithm

# functional requirement
# non functional requirement
# design patterns

# mycursor = con.cursor()
# query = 'SHOW TABLES'
# mycursor.execute(query)
# database = mycursor.fetchall()
# print(database)

# mycursor = con.cursor()
# query = 'DROP DATABASE oct_coohortdb'
# query = '''CREATE TABLE user_table(  
#             id INT PRIMARY KEY AUTO_INCREMENT,
#             fullname VARCHAR(50),
#             email    VARCHAR(50) UNIQUE,
#             account_no VARCHAR(50) UNIQUE,
#             account_bal DECIMAL(10,2) DEFAULT 0.0,
#             address  VARCHAR(50),
#             date_created DATETIME DEFAULT CURRENT_TIMESTAMP
# )
# '''
# query = 'ALTER TABLE user_table DROP COLUMN account_bal;'
# query = 'ALTER TABLE user_table ADD COLUMN matric_no VARCHAR(6);'
# query = 'ALTER TABLE user_table CHANGE COLUMN matric_no  matric_number VARCHAR(6);'
# query = 'RENAME TABLE user_table TO myuser_table'
# query = 'DROP TABLE oct_coohortdb'
# mycursor.execute(query)
# query = 'ALTER TABLE Customer_table CHANGE account_bal account_balance DECIMAL(10, 2) DEFAULT 0.0'
# mycursor.execute(query)
# query = 'ALTER TABLE myuser_table Add password VARCHAR(50)'
# mycursor.execute(query)

# mycursor = conn.cursor()

# # query = 'SHOW DATABASES'
# query = 'DROP DATABASE august_db'
# query = 'CREATE DATABASE august_db'

# query = ''''  CREATE TABLE customer_table(
# id INT PRIMARY KEY AUTO_INCREMENT,
# fullname varchar(50),
# email     VARCHAR(50)
# )


# '''

# mycursor.execute(query)
# print(list(mycursor))
# SQL 1
# ''' 

# connecting our sql to our code
# 1. import mysql.connector
# 2. pass all the database properties as attributes
# 3.  
# DBMS -> Database management system
# Two basic types of DBMS
# 1. Relational DBMS (RDBMS) 
# - SQL(Structured Query Language)
# Tables (row and columns)
# e.g 
# mySchool Database
# - student table
# - teachingStaff table
# - nonTeachingStaff table
# - expenditure table
# - revenue table

# # Application
# - mySQL, postgreSQL, Oracle, MicrosoftSQL, SQLlite e.t.c



# 2. Non-relational DBMS (NoSQL)
# - Cluster - Group of Databases
# - Database - e.g mySchool Database
# - Collection - Group of Document
#     e.g studentCollection
#     [
#         {
#             studentName: Ope,
#             age: 
# 30
#         },

#         {
#             studentName: Ayo,
#             age: 30
#         }

    
#     ]

# - Document - The Information Itself
    
#     e.g {
#             studentName: Ope,
#             age: 30
#         }

# # Application
# - MongoDB, Cassandra, Redis, Couchbase e.t.c

# types of relationship
# one to one relationship e.g relation between user_table and profile_table
#     user table                                          profile table
# user_id      email       password                    profile_id          phone       fullname        NIN      user_id   
# 1       ope@gmail   123456                      1                   0801234567          ayo         23234          2
# 2       ayo@gmail   123456                      2                   0801234567          ope         87645          1

# one to many relationship e.g relation between user_table and transaction_table

# user table                                                  transaction table

# user_id      fullname            |         transaction_id          amount          type        user_id
# 1            Ope                 |          1                        1000          credit       1
#                                             2                        2000          debit        1

# error handling

# user = list(range(4))
# for i in user:
#     if user == 10:
#         print('successful')
#     else:
#         print('unsuccessful')
# name =  'ade'
# print(name

# runtime

# runtime error
# compile error
# try
# except
# finally
# else

# try, except, else, finallyerr
# ValueError, IndexError, KeyError,NameError,SyntaxError, TypeError, ZeroDivisionError, ConnectionError
# 
# try:
#     name = int(input('input age: '))
# except ValueError as v:
#     print(f'error: {v} your input should be numerical or integer')
# except NameError as n:
#     print(f' error : {n}, pls fill missing spot')
# else:
#     print(f'you are {name} years old')
# num  = int(input('enter num:'))
# num = list(range(5))
# print(num)
# num = list(range(5))
# try:
#             x = num['r']
# except IndexError as id:
#         print(f'error: {id}, number {num} is out of range')
# except TypeError as t:
#         print(f' error:  {t} The number should be an integer')
# else:
#         print(f'number {x} foun')
    # else:
    #     print(f'number found, your number is {num}')



# print('Registration')
# def registratio():
#     try:
#         name =  int(input('input age: '))
#     except ValueError:
#         return 'pls input an integer.'
# registratio()
# num = list(range(4))
# try:
#     x = num[3]
# except IndexError as id:
#     print(id)
# except NameError as ne:
#     print(ne)
#     # print(f'input number in the range of {num[-1]}')
# else:
#     print(x)

# file handling
# r = read
# w = write
# a = append
# x = create
# file = open('file.csv','w')
# file.write('oh happy day')
# import json
# import os

# os.remove('file.json')
# data = {
#     'name' : 'ade',
#     'age'  : 23
# }
# with open('data.json', 'w') as f:
#     json.dump(data, f)
# print(f)
# x = open('file.bin', 'rb')
# print(x.read())
# # with open('data.bin', 'rb') as f:
#     x = f.read()
#     print(x)
# print(file.read())
# file = open('bankconfig.py', 'rb')
# print(file.read())
# file = open('file.json', 'a')
# file.write('oh happy day')
# import json
# import json
# data = {"name": "Israel", "age": 22}

# with open("user.json", "w") as f:
#     json.dump(data, f)
# import  os
# import re
# DateTime
# import datetime  as dt

# time = dt.datetime.today()

# formatted_time = time.strftime('%Y/%m/%d  %I/%M/%S')
# print(time,    formatted_time)
# iso = time.isoformat()
# print(time)
# print(iso)
# time = dt.datetime.now()
# print(time.strftime('%I:%M %p'))
# user_date = '3/12/2025'
# d_t = dt.datetime.strptime(user_date, '%d/%m/%Y')
# print(d_t)
# ow = dt.datetime.now()
# alarm_time = dt.datetime(2025, 12, 9, 11, 10, 0)
# print(ow, alarm_time)

# Code	Meaning	Example
# %Y	Full year	2025
# %m	Month (01–12)	12
# %d	Day of month	03
# %H	Hour (00–23)	14
# %M	Minute (00–59)	07
# %S	Seconds	59
# import re

# regex

import re

# password = r'\d{8}'
# pas = input('Enter password: ')
# find = re.match(password, pas)
# if find:
#     print('Valid password')
# else:
#     print(ValueError, ' password be  atleast digits')
# israel12ade@gmail.com

def email_auntenticator():
    auntentic_email = r'^[\w\.\-\_]+\@+[\w]+\.+[\w]+$'
    email = input('Enter mail: ')
    matc = re.match(auntentic_email, email)
    if matc:
        print('Valid email address')
    else:
        print('email not vALID')
email_auntenticator()

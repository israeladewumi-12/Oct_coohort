

# open command prompt from windows search
# mkdir create - create dir
# rmdir createcd.. -remove dir
# cd helpcd\
# dir- see content inside your folder
# cls - clear
# code . -go to vs code
# cd..
# cd\
# cd python- enter yout folder
# python first_class.py
# exit()


# print('My name is'+ ' Tolu')
# 
# versatile
# open source
# high level language





# python
# ipython
# sql 1
# git 2 remote

# fintech application
# ussd software
# game application

# python software developer
# machine learning engineer




# Python Variables

# Variable NameError
# Assignment operator
# content

# no space in Variables
# only underscore or letter in Variable
# no numbers in variable

# snake casing
# pascal casing
# camel casing
# Python Operators
# Arithmetic operators: These are used to perform mathematical calculations, such as addition (+), subtraction (-), multiplication (*), division (/), modulus (%), exponentiation (**), and floor division (//).
# Example:

# x = 10
# y = 3
# print(x + y) # prints 13
# print(x - y) # prints 7
# print(x * y) # prints 30
# print(x / y) # prints 3.3333333333333335
# print(x % y) # prints 1
# print(x ** y) # prints 1000
# print(x // y) # prints 3

# Comparison operators: These are used to compare values and return a Boolean value (True or False). Examples include equal to (==), not equal to (!=), less than (<), less than or equal to (<=), greater than (>), and greater than or equal to (>=).
# Example:

# x = 10
# y = 3
# print(x == y) # prints False
# print(x != y) # prints True
# print(x < y) # prints False
# print(x <= y) # prints False
# print(x > y) # prints True
# print(x >= y) # prints True

# Logical operators: These are used to combine Boolean expressions and return a Boolean value. Examples include and, or, and not.
# Example:

# x = 10
# y = 3
# z = 5
# print(x > y and x > z) # prints True
# print(x > y or x > z) # prints True
# print(not(x > y)) # prints False

# Assignment operators: These are used to assign values to variables. Examples include =, +=, -=, *=, /=, %=, **=, and //=.
# Example:

# x = 10
# x += 3 # equivalent to x = x + 3
# print(x) # prints 13
# x *= 2 # equivalent to x = x * 2
# print(x) # prints 26

# Bitwise operators: These are used to perform bitwise calculations on integers. Examples include & (and), | (or), ^ (xor), ~ (not), << (left shift), and >> (right shift).
# Example:

# x = 60 # binary: 111100
# y = 13 # binary: 00001101
# print(x & y) # binary: 00000000, decimal: 0
# print(x | y) # binary: 11111101, decimal: 127
# print(x ^ y) # binary: 11111101, decimal: 127
# print(~x) # binary: -111101, decimal: -61
# print(x << 2) # binary: 11110000, decimal: 240
# print(x >> 2) # binary: 00111100, decimal: 15

# Membership operators: These are used to test whether a value or variable is found in a sequence (such as a string, list, or tuple). Examples include in and not in.
# Example:

# x = 'hello'
# print('l' in x) # prints True
# print('z' not in x) # prints True

# Identity operators: These are used to compare the objects, not if they are equal, but if they are actually the same object, with the same memory location. Examples include is and is not.
# Example:

# x = [1, 2, 3]
# y = [1, 2, 3]
# z = x
# print(x is z) # prints True
# print(x is y) # prints False
# print(x == y) # prints True
# print(x is not z) # prints False

# Operator precedence describes the order in which operations are performed. If two operators have the






# bottle = 'Water'
# print(bottle)

# bottle = 'wINE'
# print(bottle)

# first_name_of_student = 'Damilare' 
# FirstNameofstudent = ''
# FirstNameofstudent = ""

# first_name = 'Damilare'
# last_name = 'Arise'
# age = 10
# height = 5.7


# print('My name is ' + first_name)
# print('My name is' , first_name)

# first_name = 'Damilare'
# last_name = 'Arise'
# age = 10
# height = 5.7

# print('My name is ' + first_name)
# print('My name is' , first_name)

# different concatonation methods
# 1. Using the + Operator
# first_name = "Adebimpe"
# last_name = "Adeboyejo"
# full_name = first_name + " " + last_name
# print(full_name)

# 2. Using join() Method
# words = ["Python", "is", "awesome"]
# sentence = " ".join(words)
# print(sentence)


# 3. using the f-string method
# age = 46
# # print (f'welcome to class (first_name) (last_name), you are (age) years old.')

# 4. Using format() Method
# name = "Adebimpe"
# language = "Python"
# message = "My name is {} and I love {}.".format(name, language)
# print(message)

# With positional or named placeholders:

# "{1} loves {0}".format("Python", "Adebimpe")
# # Output: Adebimpe loves Python

# "{name} loves {lang}".format(name="Adebimpe", lang="Python")
# # Output: Adebimpe loves Python

# 5. Using % Operator (Old Style Formatting)
# "%s %d" % (string, number) 
# name = "Adebimpe"
# age = 25
# message = "My name is %s and I am %d years old." % (name, age)
# print(message) 

# 6. Using String Multiplication
# word = "Hi! "
# repeat = word * 3
# print(repeat)

# 7. Using Commas in print() 
# first = "Hello"
# second = "World"
# print(first, second)

# 8. Using Template Strings (from string module)
# t = Template("Hello, my name is $name and I love $lang.")
# message = t.substitute(name="Adebimpe", lang="Python")
# print(message)



# f string
# first&second error
# first = "Hello"
# second = "World"
# print(first & second)

# variable name alphanumerical only
# Variable Naming Rules in Python
# 1. Variable names can contain: Letters (A–Z, a–z), Numbers (0–9), Underscores (_). These are called alphanumeric characters (letters + numbers).


# firstname = 'Tolu'
# print ('Welcome to class ' + 'firstname') 
# concatonation using + or ,
# age = 20
# print('welcome to class ' + age) error dont add string to integer
# age = 20 or print ('Welcome to class' + str(age))
# using the f-string method
# print (f'welcome to class (first_name) (last_name), you are (age) years old.')
# using the str. formatprint ('My name is {}{}'.format(first_name,last_name))


# object- anything that has a property amd can perform a function
# print is a function
# check the data type of any object with class type
# Python datatype
# text type- string
# number,float-decimal,integer,complex numbers(1+1j)((number types)), string, 
# list tuple,list ([]) or list()(*the list object), tuple(sequnce type), or 
# PYTHON COLLECTIONS (list,tuple,set,dictionaries make work easier for us, they have their own different properties and functions)
# Properties of class list
# It is ordered, it is changeable or mutable, it allows duplicate values, it can be indexed
# range
# mapping type - pyhton dictionary key value aim
# set type uses{}
# list has its own unique functions
# tuple
# binary
# Python operators

# car = ('Lexus')
# print(type(car))

# # Convert a number type to string
# car = ('Lexus')
# value = str(67)
# print(type(car))

# val = 45
# print(type(val))

# # Convert to a float
# val = 45.6
# print(type(val))

# Convert to a complex
# val = 45.6  + 1j
# print(type(val))

# Convert from integer to a float
# val = str()
# print(type())

#convert to an integer

# convert complex to an integer error

#convert from complex to float
# val = float (type(9.6 + 0j))

# val = True
# print(type(val))
# index 1-6 object positions in list, -1 to -6
# list_python_student = ['Tuminu', 'Joshua', 'Habeeb', 23, 565.5, True, ['yam', 'rice']]
# print(type(list_python_student))
# print(list_python_student)
# print(list_python_student[6])
# print(list_python_student[6][0])
# print(list_python_student[-1][-1])


# | Method                         | Description                          | Example                     |
# | ------------------------------ | ------------------------------------ | --------------------------- |
# | `.union(other)`                | Combines all elements from both sets | `A.union(B)`                |
# | `.intersection(other)`         | Common elements between sets         | `A.intersection(B)`         |
# | `.difference(other)`           | Elements in A but not in B           | `A.difference(B)`           |
# | `.symmetric_difference(other)` | Elements in A or B, but not both     | `A.symmetric_difference(B)` |

# | Method                                | Description                    | Example                            |
# | ------------------------------------- | ------------------------------ | ---------------------------------- |
# | `.intersection_update(other)`         | Keeps only common elements     | `A.intersection_update(B)`         |
# | `.difference_update(other)`           | Removes common elements        | `A.difference_update(B)`           |
# | `.symmetric_difference_update(other)` | Keeps only non-common elements | `A.symmetric_difference_update(B)` |


# | Method               | Description                                              | Example           |
# | -------------------- | -------------------------------------------------------- | ----------------- |
# | `.issubset(other)`   | Returns `True` if A ⊆ B                                  | `A.issubset(B)`   |
# | `.issuperset(other)` | Returns `True` if A ⊇ B                                  | `A.issuperset(B)` |
# | `.isdisjoint(other)` | Returns `True` if A and B have **no elements in common** | `A.isdisjoint(B)` |


#  Python function stages 

# # Declaration stage
# # Definition stage
# # Invokation satge


# def drink():   #declaration
#     # define
#     print('Drinking')
    
# # drink()  #invokation


# # return statement
# def get_water():
#     return 'Water'

# # result = get_water()
# # print(result)


# # Parametized function

# def get_water(litres):
#     return f'{litres}ltrs of water'

# # result = get_water(20)
# # print(result)


# def get_water(litres=1):
#     return f'{litres}ltr(s) of water'

# # result = get_water(10)
# # print(result)


# def get_water(type, litres=1):
#     return f'{litres}ltr(s) of {type} water'

# # result = get_water('holy', 2)
# # print(result)


# # ussd code

# def home():
#     print('Welcome to USSD APP\n')
#     ussd = input('USSD: ')
#     while ussd != '*312#':
#         user = input('Invalid ussd code! \nPress enter to Try again or 1 to exit: ').strip()
#         if user == '1':
#             exit()
            
#         ussd = input('USSD: ')
        
#     else:
#         dashboard() 
        
# def dashboard():
#     print("""
#        1. Data plan
#        2. Check balance
#        #. exit   
#     """)
    
#     user = input('Choice: ').strip()
#     if user == '1':
#         dataPlan()
#     elif user == '2':
#         checkBalance()
#     elif user == '#':
#         exit()
#     else: 
#         print('Invalid input\n')
#         dashboard() #recursive function 

# def dataPlan():
#     print("""
#         1. daily plan
#         2. weekly plan
#         3. monthly plan
#         # exit
#         0. go back
        
#         """)
#     dashboard()
    
# def checkBalance():
#     print('Your balance is 1000')
#     dashboard()

# # home()



# # global and local variables

# val1 = 10  # global variable

# def add():
#     global val3
    
#     val2 = 5  # local variable
#     val3 = 2 
#     val4 = val3 + val1
    
#     return val4 + val2

# def subtract():
#     val2 = 5
#     return val1 - val2

# def aggregate():
#     # agg = add() * subtract() * val3
#     # print(agg)
#     print(add())
#     print(subtract())

# # aggregate()
# # print(subtract())



# balance = 10
 
# def dammie():
#     global balance 
    
#     balance = balance - 2.5
#     return balance

# def kenny():
#     global balance
    
#     balance = balance - 2.5
#     return balance
    
# def temi():
#     global balance
    
#     balance = balance - 2.5
#     return balance
    
# def dami():
#     global balance 
    
#     balance = balance - 2.5
#     return balance
    
# def process_payment():
#     dammie()
#     kenny()
#     temi()
#     dami()
    
#     print(balance)
# process_payment()



# Assignment
# Build a simple Banking app that does the following using python function alone
# 1. Deposit
# 2. withdraw
# 3. checkbalance

# convert your todoApp & contact App to function based


































# print("Hello World.")
# print(20 + 20 )
# print("Hello Class")
# print(20)



# print(
#     ''' typr of comment
# 1. single line comment
# 2. multiline comment
# '''
# )

# Core concepts about 
# 1. It is a high level pragramming language
# 2. it is versatile
# 3. it is open source
# 4. it is object oriented

# Commenting
# 1. For documentation
# 2. For debugging
# ''' typr of comment
# 1. single line comment
# 2. multiline comment
# '''
# block comment
# line comment
# """
#     I am a student of SQI in the department 
#     of AI
# """

# print("""
      
#     Welcome to class Damilare
#     1. sign in
#     2. sign up
      
#     """)






# firstName = 'pelumi'
# print(firstName)


# Indentation
# print("Hello")

# def run():
#     print('I am running')

# run()



# python varaibles
# variables are symbolic names that acts as containers for storing values
# i. variable name
# ii. assignment operation (funnel)
# iii. value
# box = "cloths"
# box = "Water"
# print(box)

# firstname, Lastname, middle_name, maiden_name = 'Damilare', 'Arise', 'Oluwadamilare', 'Adebimpe'
# print(firstname, Lastname, middle_name, maiden_name)

# x , y, z = 25, 25, 25
# print(x, y, z)
# Rules guiding python variable declarations
# 1. You don't start a variable name with any symbols aside _ or alphabet
# 2. You don't include spaces during variable declaration. You use either camel casing, pascal casing or snake casing 
# 3. You don't use python's special keywords
# 4. your varaible name should be descriptive enough 


# first_name = 'Damilare' # snake casing
# FirstName = 'Damilare' # pascal casing
# firstName = 'Damilare' # Camel casing

# types of variable declaration
# 1. single variable to single value declaratrion 
# first_name = 'Damilare'

# 2. single variable  to multiple values declaration
# students = ('raji', 'precious', 'emmanuel')
# print(students)

# 3. multiple variable single value 
# x, y, z = 10, 12, 15
# print(x,y,z)
# z = z + 2
# print(x)

# 4. multiple variables multiple values
# x, y, z = 10, 11, 12
# print(z)

# first_name = input('First name: ')
# last_name = input('Last name: ')
# age = (input('Age: '))
# course = input('Course: ')

# # print( 'My name name is' + ' '+  first_name, last_name, 'I am ' + ' '+ age +  ' ' + 'years old','Studying ' + ' '+ course)
# print(f'My name is {first_name}, {last_name}, I am {age} and I am currently studying {course}, at SQI collge.')

# Assignment
# Name
# DOB
# gender
# blood group
# occupation
# Marital status
# phone number
# next of kin
# # insurance  = true/ false

# 1. create a registration form that captures the following details:
# 2. print the details in a well formatted manner using f-string concatenation
# if the user has insurance
# give the user options of choosing between 3 insurance plans:
# NHIS, OHIS, HMO
# 3. capture the insurance plan the user chose and print with the user details.

# print('concatination')
# print ('concatination'  + ' '  'is' + ' ' +  'joining'+ ' ' +  ' ' + 'two'+ 'or' + 'more' + 'strings'  + 'together')
# Dynamic variable
# name = input('Your name: ')
# age = input('Age: ')
# dept = input("Department: ")
# print(f'Registration sucessful, your name is: {name}, age: {age} and you are from {dept} department ')



# Concatenation -> joining two strings together
# print("I am " + "Happy " + "100")

# print("Welcome",100)
# print("My name is "+name+" I am "+age+"Years old. I am in the department of "+dept+". Thank you")

# f-string 
# print(f"My name {name}, I am {age}years old. I am in the department of {dept}. Thank you.")

# python datatypes
# python operators
# conditional statement


# python datatypes
# var = 'welcome ' ---> str
# var = 100 ---> int
# var = 10.5 ---> float
# var = 1 + 2j ---> complex
# var = True ---> bool

# text = 'My name is Israel Olaniyan'
# print(text[0:10])
# # print(text.lower())
# # print(text[0:1]) 
# print(text.upper())
# print(text.title())



# if val == 10:
#     print('True')
# else:
#     print('False')
# score =  5
# que =  input('Pelumi is a boy?: ')
# if que == 'yes':
#     print('wrong')
#     score -= 1
# elif que == 'no':
#     print('correct')
#     score += 1
# else:
#     print('Wrong Input.')
# print(score)

# print('Welcome to simple calculator')
# val1 = int(input('Enter num1: '))
# val2 = int(input('Enter num2: '))
# options = print(
#     '''
#     1. Add
#     2. Sub
#     3. Div
#     4. mul
#     5. Exp
#     6. Exit
#     '''
# )

# choice = input('Enter your operation: ')
# if choice == '1':
#     print(val1 + val2)
# elif choice == '2':
#     print(val1 - val2)


# Assignment
# build a ussd application





# python operators
# arithemetic operators : +, -, *, /, %, **, //
# assignment operators : =, +=, -=, *=, /=, %=


# num = '10' + '10'
# print(num)


 # PYTHON STRINGS
# text = 'Hello, welcome to python class.'
# print(len(text))
# print(text[0])
# print(text[-1])
# print(text[0:10])


# text[0] = 'Y' error. str is immutable
# print(text)

# print(text.lower())
# print(text.upper())
# print(text.capitalize())

# condition statement

# x = 5
# if x == 5:
#     print('x is 5')
# elif x==10:
#     print('x is 10')
# elif x ==3:
#     print('x is 4')
# else:
#     print('x is not 5')

# Build a simple alata calculator

# val1 = int(input('Enter num: '))
# val2 = int(input('Enter num: '))
# print(
#     ''''
#     1. Add.
#     2. Sub
#     3. Div
#     '''
# )

# choice = input('Enter your operation: ')
# if choice == '1':
#     print(val1 + val2)
# elif choice == '2':
#     print(val1 - val2)
# elif choice == '3':
#     print('Null')
# else:
#     print('Out')



# OOP -> Object oriented programming
# Modularization


# class Human():
    
#     def __init__(self):
#         self.complexion = 'dark'
#         print('helloo')
    
#     def introduce(self, name):
#         print(f'My name is {name} I am {self.complexion} in complexion')
        
        

# ade = Human()
# print(ade.complexion)
# ade.introduce('Ade')

# tolu = Human()
# tolu.complexion = 'Light'
# print(tolu.complexion)


# print(type(ade))

# basket = list()
# basket.
# name = str()
# name.
# print(type(basket))




# class Car():
#     color = ''
#     brand = ''   

#     def __init__(self, color, brand):
#         self.color = color
#         self.brand = brand
#         # print('Welcome..')
    
    
#     def drive(self, speed):
#         print(f'Driving a color {self.color} {self.brand} at {speed}km/hr')

#     def reverse(self):
#         print('Reverse mode activated')
        

# benz = Car('black', 'Benz')
# print(benz.color)
# benz.drive(100)
# benz.reverse()
# print(type(benz))


# CBT

# class CBT():
#     database = []
#     school_name = ''
    
#     def __init__(self, school):
#         self.school_name = school
        
        
#     def home(self):
#         print(f''' 
#         Welcome to {self.school_name}
        
#         1. Register
#         2. Student Portal
#         3. Staff Portal
#         4. exit 
        
#         ''')
#         user = input('Choice: ').strip()
#         if user == '1':
#             self.register()
#         elif user == '2':
#             self.studentPortal()
#         elif user == '3':
#             self.staffPortal()
#         elif user == '4':
#             exit()
#         else:
#             print('Invalid Option..')
#             self.home()
        
    
#     def register(self):
#         student = {
#             'name': input('Name: ').strip(),
#             'email': input('Email: ').strip(),
#             'password': input('Password: ').strip(),
#             'score': 0
#         }
        
#         self.database.append(student) 
#         print('Registration successful') 
#         self.studentPortal()
        
        
#     def studentPortal(self):
#         # print(f"\n{self.database}")
#         print('Student Portal') 
         
#         email = input('Email: ').strip()
#         password = input('Password: ')
        
#         for student in self.database:
#             if student['email'] == email and student['password'] == password:
#                 self.dashboard(student)
            
#         print('Invalid credentials')
        
#         self.home()
        
        
#     def dashboard(self, student):
#         print(f"welcome {student['name']} \n")
        
#         print(f'''
#             Welcome {student['name']}
            
#             1. Take test
#             2. Check result
#             3. go back to home      
#         ''')
        
        
#     def staffPortal(self):
#         pass     
        
        
# kennySch = CBT('Kenny\'s group of schools')
# dammieSch = CBT('Dammie\'s group of schools')
# dammieSch.home()


# kennySch.home()


# component of OOP
# 1. Inheritance
# 2. Encapsulation




# print('Welcome to python class...')

# Types of commenting
# 1. This is a single line comment
# """
# 2. This is a multiline comment
# """

# print(''' 

#     My name is Damilare.
#     I am a python dev;  
#     ''')

# Python variable

# person = "Mr Sayo"
# occupation = "Python Dev"
# amount = 5000

# newAmount = amount + 2000

# value1 = 20
# value2 = 30
# print(value1 + value2)

# concatenation -> process of joining two or more strings together
# print(person + occupation)
# print(person,occupation)

# print(person +' has upto #'+str(newAmount))
# print(f"{person} has upto #{newAmount}")
# rules guiding variable declaration
# """
# 1. A variable name must be descriptive
# 2. It can only start with alphabet or underscore,
# 3. It does not allow space inbetween words, rather you can use;
#     i. snake casing e.g the_first_child_in_the_family
#     ii. camel casing e.g theFirstChildInTheFamily
#     iii. pascal casing e.g TheFirstChildInTheFamily
# 4. A variable name only allows alphabet, underscore and number
# 5. Don't use python key Words
# """

# # first_name = input("Firstname: ")
# # print(f"Welcome {first_name}")

# # Types of variable declaraton
# # 1. Single variable single value declaration
# x = 10
# # 2. single variable multiple value
# x = 10, 20, 30, 40, 50
# # print(x)
# # 3. multiple variable single value declaration
# x = y = z = 20
# # 4. multiple variable multiple value declaration
# # x, y, z = 10, 20, 30
# firstname, lastname, age = 'Damilare', 'Arise', 20
# # print(f'My name is {firstname} {lastname}. I am {age}years old.')


# # Python data types
# """
# 1. Strings  str() e.g "Hello, world"
# 2. Number Type;
#     i. integers int() e.g 10, 20, 30
#     ii. float float() e.g 10.5, 20.5, 30.5
#     iii. complex complex() e.g 10+20j, 20+30j
# 3. Sequence Type;
#     i. list list() e.g [1, 2, 3, 4, 5]
#     ii. Tuple tuple() e.g (1, 2, 3, 4, 5)
#     iii. range range() e.g range(1, 10)
# 4. Boolean Type bool() e.g True, False
# 5. Mapping Type; dict() e.g {'name': 'Damilare', 'age': 20}
# 6. Set type; set() e.g {'Ade',  'Segun'}
# 7. binary type; byte, bytearray, memoryview
# """

# # num = 10 + 3j
# # print(type(num))

# basket = ('Pepper', 'fish', 'rice')
# # print(basket[-1])
# # print(type(basket))

# # range10 = range(1, 10, 3)
# # print(list(range10))

# # isMarried = False
# # print(type(isMarried))

# student = {
#     "name": 'Damilare',
#     'course': 'Datascience',
#     'isGraduate': True,
#     'grade': 4.0,
#     'amount': 40000
# }
# # print(student['grade'])
# # print(f'Amount is #{student['amount']}')


# # if student['grade'] > 3:
# #     print('You are a good student')
# # else:
# #     print('You are a bad student')

# # student = {'ade', 'segun', 'lola', 'femi'}
# # score = {12, 13, 14, 11, 15}
# # print(score)

# # print(ord('o'))
# # print(chr(97))

# # var = 'Hello' # ['H', 'e' , 'l' , 'l', 'o']
# # print(var[-1])

# # var = bytes([72, 101, 108, 108, 111])
# # print(var)

# students = ['Yemi', 'Dare'] # [['Y', 'e', 'm', 'i'], ['D', 'a', 'r', 'e']]
# # print(students[0][3])


# # Python Operators
# '''
# 1. Arithmetic Operator: +, -, *, /, %, //, **
# 2. Assignment operator: =, +=, -=, *=, /=, %=, //=, **=
# 3. Comparison Operator: ==, !=, >, <, >=, <=
# 4. Logical Operator: and, or, not
# 5. Identity Operator: is, is not
# 6. Membership Operator: in, not in


# AND Operator
# A ____ B _____Output
# T ____ T _____ T
# T ____ F _____ F
# F ____ T _____ F
# F ____ F _____ F

# OR Operator
# A ____ B _____Output
# T ____ T _____ T
# T ____ F _____ T
# F ____ T _____ T
# F ____ F _____ F

# Not Operator
# A ____ Output
# T ____ F
# F ____ T

# '''
# print(5 ** 2)

# x = 4
# x-=1 
# print(x <= 5)

# conditional statement

# if x > 5:
#     print('Yes')
# elif x == 5:
#     print('x is equal 5')
# else:
#     print('No')

# '''
# 0 - 39 -> F
# 40 - 44 -> E
# 45 - 49 -> D
# 50 - 59 -> C
# 60 - 69 -> B
# 70 - 100 -> A

# '''

# score = int(input('Input your score: '))
# if score >= 70 and score <=100:
#     print('A')
# elif score >=60 and score <=69:
#     print('B')
# elif score >= 50 and score <= 59:
#     print('C')
# elif score >= 45 and score <= 49:
#     print('D')
# elif score >= 40 and score <= 44:
#     print('E')
# elif score >= 0 and score <= 39:
#     print('F')
# else:
#     print('Invalid score')
    
    
# print('Welcome to MyCalc App')
# value1 = float(input('First Value: '))
# value2 = float(input('Second Value: '))
# print('''
#       1. Addition
#       2. Subtraction
#       3. Multiplication
#       4. Division
#       #. Exit
#     ''')
# user_choice = input('Enter your choice: ')
# if user_choice == '1':
#     result = value1 + value2
#     print(f'Your answer is {result}')
# elif user_choice == '2':
#     result = value1 - value2
#     print(f'Your answer is {result}')

# else:
#     print('Invalid choice')
    
    
# val = 5
# val2 = 4
# print(val is not val2)

# fruits = ['Banana', 'Mango', 'Orange']
# print('banana' not in fruits)


# balance = 20
# if balance > 0:
#     option = input('press 1 to play game or # to exit: ')
#     if option == '1':
#         print('playing game...')
        
#     elif option == '#':
#         print('goodbye...')
#         exit()
#     else:
#         print('invalid option')
# else:
#     print('Insufficient balance')
    
# print('I am still here')


# food_available = [
#     'Rice',
#     'Beans',
#     'Yam Porridge',
#     'Amala',
#     'Fufu'
# ]

# compliment = [
#     'Fish',
#     'Egg',
#     'Meat'
# ]

# user_food = input(f'''
#              Avaliable foods :-> {food_available} 
             
#              Place order; ''')

# user_compliment = input(f'''
#              Avaliable compliments :-> {compliment} 
             
#              Place order; ''')

# if user_food in food_available and user_compliment in compliment:
#     print('Proceed to make payment, Order available.')
# elif user_food in food_available:
#     print('Compliment ordered not avaliable. Choose another or cancel order')
# elif user_compliment in compliment:
#     print('Food ordered not avaliable. Choose another or cancel order')
# else:
#     print('Order not avaliable')


# Python Strings
# var = 'Hello, Welcome to the to 2nd week, in python class.'
# name = '123'
# print(type(var))
# print(len(var))
# print(var.upper())
# print(var.lower())
# print(name.capitalize())
# print(var.title())

# print(var[10:20]) #slicing 

# list_var = var.split(',')
# print(len(list_var))
# print(list_var)

# list_item = ['Apple', 'Orange', 'Tomato']
# print(' is '.join(list_item))

# print(name.startswith('D'.lower()))
# print(var.endswith('class.'))

# print(var.count('to'))
# print(var.find('to', 10, -1))

# print(name.isnumeric())



# score = 0
# question1 = input('What is the capital of Osun state a. Abeokuta b. Ibadan c. Osogbo : ')
# if question1.strip().upper() == 'C':
#     print('Correct') 
#     score +=5
# else:
#     print('Wrong')
    
# print(f'score is {score}/5')


# Word counter
# expression = input('Input your sentence: ')
# list_exp = expression.strip().split()
# print(f'The word count is {len(list_exp)}')
# print(len(expression))

# escape characters
# '''
# \n -> next line
# \t -> tab
# \r -> return
# \\ -> backslash
# \' -> single quote

# '''

# text = r'Hello, my name is \t\tJohn Doe. it\'s mine'
# print(text, end='\t')

# path = r'E:\All_Python\novemberCohort\index.py'
# # r -> raw string
# print(path)


# Python Collections/Array
# 1. LIST: list() or []. a list object is ordered, changeable/immutable, indexed, and allows duplicate value

# students = [
#     'Ade Thomas',
#     'Ola Kings',
#     'John Doe',
#     'Femi Badmus',
#     'John Adams'
# ] 

# print(students[0])
# print(students[-3])
# print(students[0:3]) #slicing
# print(students[::-1]) #reverse order

# students[0] = 'Adeola'
# print(students)


# students.append('Shola')
# students.extend(['Shola', 'Dami']) 
# students.insert(0, 'Shola')

# students.pop(2)
# students.remove('john')
# students.clear()
# del students[0]

# numbers = [3, 2, 5, 6, 4, 7, 8, 1, 9]

# numbers.sort(reverse=True)
# print(numbers)

# students.sort(key=len)
# print(students)  # sort by length of names


# for loop

# print(f'{students[0]} is a student ')
# print(f'{students[1]} is a student ')
# print(f'{students[2]} is a student ')
# for stud in students:
#     print(f'{stud} is a student ')


# register students
# students = []
# user = int(input('No of students: '))

# for i in range(user):
#     name = input(f'Student{i+1} Name: ')
#     students.append(name)

# print(students)

# for i in range(1 ,11):
#     print(i)
#     print('_______')

# # [1, 2, 3...,10]

# questions = [
#     'What is the capital of Osun state a.) Ibadan b.) Oshogbo',
#     'What is the capital of Oyo state a.) Ibadan b.) Oshogbo',
#     'What is the capital of Lagos state a.) Ibadan b.) Ikeja'
# ]

# answers = [
#     'b',
#     'a',
#     'b'
# ]
# score = 0

# for ques, ans in zip(questions, answers):
#     print(ques)
#     user = input('Answer: ')
#     if user.strip().lower() == ans:
#         score += 1
#         print('Correct✅')
#     else:
#         print('Wrong❌')
    
    
# print(f'You scored {score}/{len(questions)}')


# numbers = [3, 2, 5, 6, 4, 7, 8, 1, 9]
# print(max(numbers))
# print(min(numbers))
# print(sum(numbers))

# mean = sum(numbers)/len(numbers)
# print(mean)

# items = [
#     'Toothpaste',
#     'Milk',
#     'Bath Soap'
# ]

# prices = [
#     100,
#     200,
#     150
# ]


# for item, price in zip(items, prices):
#     print(f'{item} is sold for #{price}')

# students = [
#     'Ade Thomas',
#     'Ola Kings',
#     'John Doe',
#     'Femi Badmus',
#     'John Adams'
# ] 

# questions = [
#     'What is the capital of Osun state a.) Ibadan b.) Oshogbo',
#     'What is the capital of Oyo state a.) Ibadan b.) Oshogbo',
#     'What is the capital of Lagos state a.) Ibadan b.) Ikeja'
# ]

# answers = [
#     'b',
#     'a',
#     'b'
# ]

# marks = [
#     2,
#     3, 
#     1
# ]



# for student in students:
#     print(f'{student} it is time for your exam.! \n')
#     score = 0
#     for ques, ans, mark in zip(questions, answers, marks):
#         print(ques)
#         user = input('Answer: ')
#         if user.strip().lower() == ans:
#             score += mark
#             print('Correct✅')
#         else:
#             print('Wrong❌')
    
    
#     print(f'{student} scored {score}/{len(questions)} \n\n')
    
    
# Assignment 
# '''
# # Build a CBT application that would perform the following functionality;
# # 1. Ask the user for the amount of student taking the test
# # 2. register all the student
# # 3. ask the user for the number of questions
# # 4. allow the user to create the queestions and the equivalent answers base n the number of questions
# # 5. call the students one after the other to take the test
# # 6. print out the student with the highiest score and lowest score
# # 7. print out the mean score.
# '''

# 2. Tuple: () or tuple(). It is a collection method that is  ordered, indexed, allows duplicate value but unchangeable/mutable

# emails = (
#     'femi@gmail.com',
#     'john@gmail.com',
#     'john@gmail.com',
#     'mercy@gmail.com'
# )
# # print(emails[0:2])

# emails[0] = 'ade@gmail.com' #'tuple' object does not support item assignment
# print(emails.count('john@gmail.com'))
# print(emails.index('femi@gmail.com'))

# emails_list = list(emails)
# emails_list[0] = 'ade@gmail.com'
# print(emails_list)

# emails = tuple(emails_list)
# print(emails)

# unpacking
# *all, = emails
# print(all)

# first, *all, last = emails
# print(all)


# questions_answers = [
#     ('What is the capital of Osun state a.) Ibadan b.) Oshogbo', 'b', 5),
#     ('What is the capital of Oyo state a.) Ibadan b.) Oshogbo', 'a', 10),
# ]

# score = 0
# for quest, ans, other in questions_answers:
#     print(quest)
#     user = input('answer: ')
#     if user == ans:
#         score += other
        


# 3, set: {}, set(): It is a collection method that is unordered, unindexed, no duplicate value and mutable

# names = {
#     'femi',
#     'john',
#     'john',
#     'mercy',
#     'ola',
#     'ade'
# }

# *all, = names
# print(all)


# names.add('ola')
# names.update(['ola', 'yemi'])
# names.remove('John') 
# names.discard('John')
# print(names.pop())
# print(names)

# names = [
#     'femi',
#     'john',
#     'mercy',
#     'ola',
#     'ade'
# ]
# for num, name in enumerate(names, start=1):
#     print(f"{num}.) {name}")

# x = 16
# for name in names:
#     print(x, name)
#     x+=1
    

# guess = set(names).pop()
# user = input('Your guess: ')
# if user == guess:
#     print('You won')
# else:
#     print('You lost')
    


# numbers_str = [ str(num) for num in range(100)]
# for num in range(100):
#    numbers_str.append(str(num))

# print(set(numbers_str))

# random_numbers = []
# set_numbers_str = set(numbers_str)
# for x in range(10):
#    random_numbers.append(set_numbers_str.pop())    
   
# print(random_numbers)

# print('Guess 3 numbers that would be part of our selected numbers between 0-100')
# user_guesses = []
# for i in range(3):
#     user = input('Your guess: ')
#     user_guesses.append(user)
    
    
# print(random_numbers)
# print(user_guesses)

# if set(user_guesses).issubset(set(random_numbers)):

# if any([guess in random_numbers for guess in user_guesses ]):
#     print('You won')
# else:
#     print('You lost')





# print(any([0 , False, None]))


# numbers = [i for i in range(5) ]  #List Comprehension
# for i in range(5):
#     numbers.append(i)
    
# print(numbers)


# names = [ input(f'Name{i}: ') for i in range(3) ]

# for i in range(3):
#     name = input('Name: ')
#     names.append(name)
# print(names)



# setA = {3, 4, 2, 1, 6, 7, 9, 8, 0, 5}
# setB = {3, 4, 7, 0}
# setC = {11, 14, 12, 10, 3, 5}

# new_set =  setA.union(setC)
# new_set =  setA.intersection(setC)
# new_set =  setA.difference(setC)
# new_set =  setA.symmetric_difference(setC)
# print(new_set)

# setA.intersection_update(setB)
# setA.difference_update(setB)
# print(setA)

# setA.update(setC)
# print(setA)

# print(setA.issuperset(setB))
# print(setB.issubset(setA))
# print(setA.isdisjoint(setC))


# students = [
#     'ade',
#     'ola',
#     'femi'
# ]

# scores = [
#     23,
#     34,
#     12
# ]

# max_score = max(scores)
# ind_max_score = scores.index(max_score)

# student_max = students[ind_max_score]


# 4. Dictionary: {key:value}, dict(key=value); it is ordered, it doesnt allow duplicate key, it is changeable.
 
# car = {
#     'brand': 'Toyota',
#     'model': 'Camry',
#     'year': 2015,
#     'color': 'blue',
#     'owner': {
#         'name': 'John',
#         'age': 30,
#         'address': {
#             'street': '123 Main St',
#             'city': 'New York',
#             'state': 'NY'
#         }
#     }
# }


# print(car['color'])
# car['years'] = 2018
# print(car)

# print(car['owner']['address']['city'])

# for key in car.keys():
#     print(key)

# print(car.values())
# print(car.items())

# for key , value in car.items():
#     print(f'{key} => {value}')


# questions = {
#     'What is the capital of Osun state a.) Ibadan b.) Oshogbo' :'a',
#     'What is the capital of Oyo state a.) Ibadan b.) Oshogbo' : 'b',
#     'What is the capital of Lagos state a.) Ibadan b.) Ikeja' : 'b'
# }

# for ques, ans in questions.items():
#     print(ques)
#     user = input('Answer: ')
#     if user == ans:
#         print('Correct')
#     else:
#         print('Wrong')

# print(car.get('model', 'Invalid key') )
# car.update({'registered': False})
# print(car.pop('years', 'Invalid key'))
# car.clear()
# car['model'] = 'Benz'
# print(car)

# []

# [
#     {},
#     {}
# ]

# students = []
# for i in range(3):    
#     student = {
#         'name': input('Name: '),
#         'matNo': input('Matric No: '),
#         'score': 0
#     }
#     students.append(student)

# print(students)

# {
#     'id1':{},
#     'id2': {}
# }

# students = dict()

# for i in range(3):
#     student = {
#         'name': input('Name: '),
#         'score': 0
#     }
#     # students.update({f'00{i+1}': student})
#     students[f'00{i+1}'] = student
    
# print(students)

# JSON -> JavaScript Object Notation
# [],
# {},
# [{}]
# API -> Application Programming Interface

# import requests

# url = "https://fakestoreapi.com/products/"
# response = requests.get(url)
# data = response.json()
# print(data[0])
# for key, value in data[0].items():
#     print(f'{key} => {value}')

# product_names = []
# product_prices = []
# names_prices_obj = {}
# for each in data:
    # print(each['title'])
    # product_names.append(each['title'])
    # product_prices.append(each['price'])
    # names_prices_obj[each['title']] = each['price']
    
# ind_max = product_prices.index(max(product_prices)) 
# print(product_names[ind_max], product_prices[ind_max])

# print(max(names_prices_obj, key=names_prices_obj.get))

# data = {
#     'ade': 20,
#     'ola': 30,
#     'femi': 40
# }
# print(max(data, key=data.get))



# While loop 

# x = 10
# while x > 0:
#     print(x)
    
#     x-=1

# x = 0
# while x < 10:
#     print(x)
#     x+=1

# x = 5

# while x > 0 and x < 15:
#     print(x)
#     x-=1


# ticket =  10
# while ticket > 0:
#     age = int(input('Age: '))
#     if age < 18:
#         print('You are not eligible!')
#         continue
    
#     ticket-=1
#     print('Total ticket is ', ticket)


# students = []

# while True:
#     student = {
#         'fullname': input('Enter your name: '),
#         'matNo': input('Enter your matric no: ')
#     }
#     students.append(student)
#     user = input('Press enter to continue registration or 1 to stop: ')
#     if user != '1':
#         continue
#     else:
#         break
    
# print(students)


# ussd = input('ussd code: ')
# while ussd != '*312#':
#     print('Invalid ussd code')
#     ussd = input('ussd code: ')
#     continue

# print('Valid ussd code')


# PYTHON FUNCTION
# '''
# 1. Declaration  Stage (Naming)
# 2. Definition Stage (performance)
# 3. Invocation Stage (calling)

# '''
# def dance():
#     print('I am dancing')

# dance()


# def addition():
#     val1 = float(input('Value 1: '))
#     val2 = float(input('Value 2: '))
#     result = val1 + val2
#     print(f'Ans = {result}')
#     proceed()
    
# def subtraction():
#     val1 = float(input('Value 1: '))
#     val2 = float(input('Value 2: '))
#     result = val1 - val2
#     print(f'Ans = {result}')
#     proceed()
    
# def multiply():
#     val1 = float(input('Value 1: '))
#     val2 = float(input('Value 2: '))
#     result = val1 * val2
#     print(f'Ans = {result}')
#     proceed()
    
# def proceed():
#     user = input('Press enter to continue or 1 to exit: ')
#     if user != '1':
#         home()
#     else:
#         print('Exiting...')
#         exit()
    
# def home():
#     print('''
#         My Calculator
        
#         1. Addition
#         2. Subtraction
#         3. Muplication
#         #. Exit
#     ''')
#     user = input('Input your choice: ').strip()
#     if user == '1':
#         addition()
#     elif user == '2':
#         subtraction()
#     elif user == '3':
#         multiply()
#     elif user == '#':
#         print('Exit')
#         exit()
#     else:
#         print('Invalid choice')
#         home() #Recurssive function

# home()

# unparametized function
# def callme():
#     print('Hello Damilare')

# callme()

# Parametized function
# def callme(name):
#     print(f'Hello {name}')

# callme('Damilare')


# Default parameter
# def add(val1, val2 =6, val3 = 45):
#     print(val1 + val2)
    
# add(23, 40)


# GLobal and local variable

# val = 5 #global variable

# def add():
#     global val1 
#     val1 = 10 #local variable
#     print(val1 + val)
    
#     sub()

# def sub():
#     print(val1 - val)

# add()

# CRUD => Create, Read, Update, Delete
# all_student = []
# question_answer = []

# def home():
    
#     print('''
#         1. Add student
#         2. Add question and answer
#         3. View students
#         4. View questions and answers
#         5. Take Test
#         6. Edit student info
#         7. Edit question
#         8. Remove student
#         9. Remove question
#         #. Exit
    
#     ''')
#     user = input('Choice: ')
#     if user == '1':
#         add_student()
#     elif user == '2':
#         add_quest_ans()
#     elif user == '3':
#         view_student()

# def add_student():
#     global all_student
    
#     while True:
#         student = {
#             'name': input('Name: '),
#             'matno': input('Matric No: '),
#             'score': 0
#         }
#         all_student.append(student)
        
#         print('''
#             1. Stop 
#             2. Continue
#         ''')
        
#         user = input('Choice: ')
#         if user == '2':
#             continue
#         elif user == '1':
#             break
#         else:
#             print('Invalid option')
        
#     action()
     
# def view_student():
#     print('All students: ',all_student)
#     action()    

# def add_quest_ans():
#     pass

# def action():
#     user = input('Press enter to go back to home or 1 to exit app: ')
#     if user == '1':
#         print('Goodbye...')
#         exit()
#     else: 
#         home()

# # home()


# # return function

# def greet():
#     return 'Hello'

# var = greet()
# # print(var)

# # arr = ['yellow', 'green']
# # print(arr.pop())
# # print(arr)


# def evaluate(val:int | float = 0) -> int | float:
#     '''
#     This function evaluates the value of the input
#     '''
    
#     result = add(val) ** multiply(val)
#     return result
    
# def add(val):
#     return 10 + val

# def multiply(val):
#     return 10 * val


# # print('Evaluated Value: ', evaluate(2))

# # Lambda/anonymous function
# # add = lambda: 'Hello' 
# # add = lambda name: 'Hello ' + name 
# # add = lambda x, y: x + y
# # print(add('Dami'))


# # def var(item_name, *extras, **properties):
# #     print(item_name)
# #     print(extras)
# #     print(properties)

# # var('shoe', 'shoe lace', 'shoe box', color='red', size=10, price=2000)

# # Todo App


# task = []
# def home():
#     print('''
#         Welcome to Todo App
        
#         1. Add Task
#         2. View Task
#         3. Edit Task
#         4. Remove Task
#         5. Exit
#     ''')
#     user = input('Choice: ')
#     if user == '1':
#         add_task()
#     elif user == '2':
#         view_task()
#     elif user == '3':
#         edit_task()
#     elif user == '4':
#         remove_task()
#     elif user == '5':
#         print('Goodbye...')
#         exit()
#     else:
#         print('Invalid choice')
#         home()
        
# def add_task():
#     global task
#     while True:
#         task_name = input('Enter task name: ')
#         task.append(task_name)
        
#         print('''
#             Task added successfully  
              
#             1. Stop 
#             2. Continue
#         ''')
        
#         user = input('Choice: ')
#         if user == '2':
#             continue
#         elif user == '1':
#             break
#         else:
#             print('Invalid option')
#     home()

# def view_task(for_operations=False):
    
#     for num, each in enumerate(task, start=1):
#         print(f'{num}. {each}')
#     if for_operations:
#         return
#     home()

# def edit_task():
#     global task
    
#     view_task(for_operations=True)
#     user = int(input('Enter the number of the task you want to edit: '))
#     new_task = input('Enter the new task name: ')
#     task[user-1] = new_task
#     print('Task updated successfully')
#     home()
    
# def remove_task():
#     global task
    
#     view_task(for_operations=True)
#     user = int(input('Enter the number of the task you want to remove: '))
#     task.pop(user-1)
#     print('Task removed successfully')
#     home()
      
    
# home()


# question_answer = [
#     {'what is my name': 'Damilare'},
#     {'what is my age': 20}
# ]
# x = 1
# for ques in question_answer:
#     for key, value in ques.items():
#         print(f'{x}. {key}')
#         x +=1














# ✅ PYTHON FULL LESSON PLAN (MODULE 1 & 2)
# For Beginners — Practical & Engaging
# 🎯 MODULE 1 — INTRODUCTION TO PYTHON
# 1. Lesson Objectives

# By the end of Module 1, students should be able to:

# Understand what Python is and why it's popular

# Install Anaconda and set up VS Code

# Run Python code in different environments

# Use comments correctly

# Understand indentation rules

# Declare and use variables

# Understand variable naming rules

# Handle user input using input()

# Perform basic text concatenation

# Solve simple activities

# 2. Lesson Duration Breakdown
# Topic	Time
# Introduction to Python	10 mins
# Installing Anaconda + VS Code	10 mins
# Running Python Code	15 mins
# Comments	10 mins
# Indentation	10 mins
# Variables	20 mins
# input()	15 mins
# Concatenation	10 mins
# Class Activity	15–20 mins
# Total: ~2 hrs	
# 🔵 SECTION 1: What is Python?
# ❗ Teacher Script (Say This)

# “Python is a programming language used to build apps, websites, AI models, automations, games, and even robots.
# It is simple, readable, and beginner-friendly — that’s why it's one of the most used languages in the world.”

# Real-life Examples

# Instagram uses Python

# Google uses Python

# Netflix recommendation engine uses Python

# ChatGPT uses Python

# Quick Demo:
# print("Hello Python!")

# 🔵 SECTION 2: Installing Anaconda & VS Code
# Explain Why Anaconda:

# Comes with Python

# Comes with Jupyter Notebook

# Comes with data science tools

# Show students:

# How to download Anaconda

# How to verify installation:

# python --version

# Connect VS Code to Anaconda:

# Install Python extension

# Select interpreter

# Add folder

# Create first Python file:
# lesson1.py

# 🔵 SECTION 3: Running Python Code

# Teach 3 methods:

# Method 1: Anaconda Prompt
# python lesson1.py

# Method 2: VS Code Run Button
# Method 3: Jupyter Notebook

# print()

# Variables

# Step-by-step execution

# 🔵 SECTION 4: Python Comments
# Explain:

# Comments are notes for humans

# Python ignores them

# Single-line comment
# # This is a single line comment

# Multi-line comment
# """
# This is a block comment
# Spanning multiple lines
# """

# Activity:

# Students describe themselves using comments.

# 🔵 SECTION 5: Python Indentation

# ❗ Explain like this:
# “Indentation is Python’s way of knowing which code belongs together.”

# Example:

# if True:
#     print("This is inside the block")
# print("This is outside")


# Wrong indentation:

# if True:
# print("Error!")

# 🔵 SECTION 6: Python Variables
# Teacher Script:

# “Variables are containers that store information.”

# Example:
# name = "Israel"
# age = 25
# height = 1.75

# Rules of Variable Declaration

# Must start with a letter or underscore

# Cannot start with a number

# Cannot contain spaces

# Cannot use special characters

# Are case-sensitive

# Good:
# student_name = "Ada"
# _age = 30

# Bad:
# 2name = "error"
# full name = "error"

# 🔵 SECTION 7: Types of Variable Declaration
# 1. String variable
# school = "SQI"

# 2. Integer variable
# score = 85

# 3. Float variable
# cgpa = 4.56

# 4. Boolean variable
# is_active = True

# 🔵 SECTION 8: Dynamic Variable Using input()

# Explain:

# input() collects data from the user

# Input is always converted to string unless casted

# Example:
# name = input("Enter your name: ")

# Convert to number:
# age = int(input("Enter your age: "))

# 🔵 SECTION 9: Concatenation

# Using +

# name = "Israel"
# greet = "Hello " + name
# print(greet)


# Using f-strings:

# print(f"Hello {name}, welcome!")

# 🟢 CLASS ACTIVITY (Module 1)
# Activity 1 — Bio Data App

# Ask students to build this:

# Enter your name:
# Enter your age:
# Enter your school:
# Enter your hobby:


# Then print:

# Hello John, you are 20 years old, you school at SQI and you love coding.

# Activity 2 — Simple Greeting Machine
# Activity 3 — Collect Phone Number & Address
# Activity 4 — Identify and Fix Wrong Variable Names
# 🎯 MODULE 2 — PYTHON DATATYPES & OPERATORS
# 🔵 SECTION 1 — Datatypes Overview

# Explain:

# “Datatypes are the kinds of values Python can store.”

# Show them:

# print(type(23))
# print(type("Hello"))
# print(type(True))

# 🔵 SECTION 2 — Number Types
# 1. Integer (int)
# age = 25

# 2. Float
# pi = 3.14

# 3. Complex
# z = 3 + 4j

# 🔵 SECTION 3 — Text Type
# name = "Israel"


# Teach:

# Indexing

# Slicing

# String methods

# Example:

# course = "Python"
# print(course[0])
# print(course[2:5])

# 🔵 SECTION 4 — Boolean Type
# is_active = True
# print(5 > 2)
# print(4 == 10)

# 🔵 SECTION 5 — Sequence Types
# 1. List
# fruits = ["apple", "banana", "orange"]


# Teach:

# Append

# Remove

# Index

# 2. Tuple
# colors = ("red", "blue", "green")


# Explain immutability.

# 3. Range
# for i in range(1, 6):
#     print(i)

# 🔵 SECTION 6 — Mapping Type
# Dictionary
# person = {"name": "Israel", "age": 20}

# 🔵 SECTION 7 — Set Type
# names = {"Israel", "Ada", "Ayo"}


# Teach:

# No duplicates

# No indexing

# 🔵 SECTION 8 — Binary Types
# 1. bytes
# b = b"Hello"

# 2. bytearray
# x = bytearray(5)

# 3. memoryview
# mv = memoryview(b"Python")

# 🔵 SECTION 9 — NoneType
# x = None

# 🔵 SECTION 10 — Datatype Conversion
# int("123")
# float("23.5")
# str(100)
# list("python")
# tuple([1,2,3])
# set([1,1,1,2])

# 🎯 OPERATORS
# 1. Arithmetic
# +, -, *, /, //, %, **

# 2. Assignment
# =, +=, -=, *=, /=

# 3. Comparison
# ==, !=, >, <, >=, <=

# 4. Logical
# and, or, not

# 5. Identity
# is, is not

# 6. Membership
# in, not in

# 7. Bitwise

# For advanced students.

# 🟢 CLASS ACTIVITIES (Module 2)
# 1. Build a USSD App Simulation
# Enter 1 for Data
# Enter 2 for Airtime
# Enter 3 for Check Balance

# 2. CBT App

# List of questions

# Score calculation

# 3. Calculator App

# Using operators

# 4. Grading System
# Score >= 70 → A
# Score >= 60 → B
# ...

# 🟣 Bonus Teacher Tips

# Always start class with a 5-minute recap

# Use relatable examples (food, school, phones)

# Let students type along with you

# Give at least 2 micro-challenges per topic

# End with a real-world mini-project

# If you'd like, I can now:

# ✅ Convert this entire lesson plan into a PDF
# or
# ✅ Continue with Module 3–6
# or
# ✅ Add worksheets, slides, quizzes, classroom assignments, take-home tasks, or code templates.

# Just tell me.
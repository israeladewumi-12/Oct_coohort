# # print('____________Simple Calculator____________')
# # operators =  ['Add', 'Subtract', 'Multiply']
# # operation = input(f'Choose operation {operators}: ')
# # num1 = int(input('Enter number: '))
# # num2 = int(input('Enter number: '))

# # if operation in operators:
# #     if operation == 'Add':
# #         print(f'{num1} + {num2} = {num1 + num2}')
# #     elif operation == 'Subtract':
# #         print(f'{num1} - {num2} = {num1 - num2}')
# #     elif operation == 'Multiply':
# #         print(f'{num1} * {num2} = {num1 * num2}')
# # else:
# #     print('Wrong operation')


# # operation = print('''
# #       Welcome to calculator app
# #     1. Addition
# #     2. Substraction
# #     3. Division
# #     4. Multiplication.
# #     5. Exit
      
# # ''')


# # choice = int(input('Enter your operation: '))
# # if choice in [1, 2, 3, 4, 5]:
# #     print('________Perfrom your Operation___________')
# #     val1 = int(input('Enter your first value:  '))
# #     val2 = int(input('Enter second value: '))
# #     if choice == 1:
# #         print(val1 + val2)
# #     elif choice ==  2:
# #         print(val1 - val2)
# #     elif choice == 3:
# #         print(val1/val2)
# #     elif choice == 4:
# #         print(val1 * val2)
# #     else: 
# #         exit()
# # else:
# #     print('Invalid input')

# balance = 1000
# MTN_Codes = ['*312#', '*121#', '310#']
# print('_________Welcome To my USSD App.__________')
# Ussd = input('Enter Ussd Code: ')
# if Ussd in MTN_Codes and Ussd == '*312#':   
#     print('''
# 1. Daily Palns.
# 2. Weekly Plans.
# 3. Monthly Plans.
# 4. Borrow Credit.
# 5. Recharge.
# ''')
#     choice = input('Enter Choice: ')
#     if choice == '1':
#         print('''

#             1. Buy 100MB for 100.
#             2. Buy 200MB for 200.
#             3. Buy 2GB for   500.
#             4. Buy 1GB for  300.
#             5. Buy #50 Social Bundle. 

#             ''')
#         choice2 = input('Enter Choice: ')
#         if choice2 == '1' and balance > 100:
#             balance -= 100
#             print(f'You have successfully subscribed to 100MB data plan, Your new balance is {balance}')
#             if choice2 == '1' and balance < 100:
#                  print('Insufficient Balance')
#             else:
#                  print('Wrong Input')
#         elif  choice2 == '2' and balance > 200:
#             balance -= 200
#             print(f'You have successfully subscribed to 100MB data plan, Your new balance is {balance}')
#             if choice2 == '1' and balance < 200:
#                  print('Insufficient Balance')
#             else:
#                  print('Wrong Input')
             
          
    
        
#     elif  choice == '2':
#                 print('''

#             1. Buy 1GB for 1000.
#             2. Buy 2GB for 1500.
#             3. Buy 14GB for 2000.
#             4. Buy 16GB for 3000.
#             ''')
    
# elif Ussd in MTN_Codes and Ussd == '*121#':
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
   
# elif Ussd in MTN_Codes and Ussd == '310':
#     print(
#         '''
#           1. Check balance
#           2. Back 

#             '''
#             )
#     choice = input('Enter Choice: ')
#     if choice == '1':
#         print(f'Your balance is: {balance}')

# scores = []
# students = []


# Questions = ['How many  color are there in the flag of Nigeria, \n (a) Green and white (b) Green white green',
#             'How many state are there in Nigeria, (a) 36 states (b) 12 states'
#             ]
# Answers =   ['b',
#             'a'
#             ]

# print('_____WELCOME TO CBT QUIZ_________')
# student_no = int(input('How many student are taking the quiz: '))
# for i in range(student_no):
#     student_name = input('Register your name: ')
#     students.append(student_name)
#     for each_question, each_answer in zip(Questions, Answers):
#         print(f'Welcome {student_name} take your test\n {each_question}')
#         student_ans = input('Enter your Answer:  ')
#         if student_ans.lower().strip() == each_answer:
#             score = 0
#             print('You picked the correct option')
#             score =+ 1
#             scores.append(score)
#         else:
#             print(f'Wrong, the correct answer is: {each_answer}')
#         print(f'Welldone, {student_name}, you score {score} out {len(Questions)} Questions')

        
# HAT A FULL CBT APP SHOULD ENTAIL
# 1️⃣ User Management System

# Handles registration, authentication, and access control.

# ✅ Login & Logout (students, admins)

# ✅ Registration form (name, email, class, ID, password)

# ✅ Password reset

# ✅ Session tracking (logged in or out)

# ✅ Role management (student, teacher, admin)

# 2️⃣ Question Bank System

# Stores and manages all exam questions.

# ✅ Subject-wise or Topic-wise organization

# ✅ Question types:

# Multiple choice (A, B, C, D)

# True/False

# Fill in the blanks

# Short answer

# Matching (optional advanced)

# ✅ Question difficulty level (easy/medium/hard)

# ✅ Randomized question order per student

# ✅ Option to import/export questions via CSV or Excel

# 3️⃣ Test/Exam Management

# Controls the exam setup and execution.

# ✅ Create exams (title, subject, duration, date)

# ✅ Assign questions automatically or manually

# ✅ Timer per test

# ✅ Auto-submit when time elapses

# ✅ Shuffle questions and options

# ✅ One-question-per-screen or full-paper view

# 4️⃣ User Interface (Front-End)

# Clean, minimal, and responsive design for clarity and speed.

# ✅ Login page

# ✅ Dashboard (student sees active/past tests, scores)

# ✅ Test interface (questions, options, navigation)

# ✅ Timer display

# ✅ Progress bar

# ✅ Submit button with confirmation prompt

# ✅ Results screen with performance summary

# 5️⃣ Answer & Scoring System

# Automatically checks answers and records scores.

# ✅ Stores student’s responses

# ✅ Auto-grades objective questions

# ✅ Assigns marks (e.g. 1 point per correct answer)

# ✅ Calculates percentage and grade

# ✅ Saves attempt data (for analytics)

# 6️⃣ Feedback & Analytics

# Provides feedback and performance reports.

# ✅ Per-question feedback (correct/incorrect)

# ✅ Result summary: score, time taken, accuracy

# ✅ Student progress tracking (compare past exams)

# ✅ Teacher dashboard: class performance analytics (charts)

# 7️⃣ Admin Panel

# For managing the whole system.

# ✅ Manage users (add/edit/delete)

# ✅ Manage exams

# ✅ Upload or delete questions

# ✅ View analytics (student stats, question stats)

# ✅ Backup data

# 8️⃣ Data Storage

# A proper database schema for reliability.

# 🗃️ Tables (SQL or JSON if local):

# users

# questions

# exams

# results

# responses

# subjects

# 🔐 Security:

# Hash passwords (e.g. bcrypt)

# Prevent multiple logins

# Auto logout after inactivity

# 9️⃣ Advanced Features (Optional but Realistic)

# For a truly professional CBT system:

# ✅ Adaptive Testing (questions get harder/easier based on performance)

# ✅ Audio & Image-based questions (for listening tests)

# ✅ Admin can schedule tests for specific times

# ✅ AI-proctoring (via webcam or keystroke monitoring)

# ✅ Offline mode (for local network CBT centers)

# ✅ Export reports to PDF or Excel

# ✅ Integration with SMS/email for result notifications




# tuples 
# unpacking.
# details = ('Pelumi, 21, Nigerian')
# new_details = name, age, country = details.split(',')
# new_details = tuple(new_details)
# print(new_details)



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
# dicts
# keys = list(phone.keys())
# print(phone[keys[0]])

# Assignment

     # 1. Build a simple quiz application using the zip class approach
     # 2. ask the user to input their name and take the text
     # 3. display the result of the test for each student 
    #   4. find the student with min scores
     #   5. fin the student with the max score
    #   6. calculate the average score.
    # Add grading system to show student that pass and the one that failed

# Question_Answer =  {
#  '1. what is the capital of nigeria a.) Abuja b.) lagos':'a',
# '2. what is the capital of ghana a.) accra b.) lagos':'a',
# '3. What is the capital of Kenya a.)Abuja b.) Nairobi': 'b'
# }

# students = []
# scores = []
# Student_no = int(input('Enter the nuber of student taking the Quize: '))
# for i in range(Student_no):
#         student_name = input('Enter the name of student: ')
#         students.append(student_name)
#         print(f'Welcome{student_name}')
#         score = 0
#         for each_question, each_answer in Question_Answer.items():
#             print(each_question)
#             student_ans = input('Answer your question: ')
#             if student_ans.lower().strip() == each_answer:
#                 print('Correct!')
#                 score += 1
#             else:
#                 print(f'Wrong, correct answer is {each_answer}')
#         scores.append(score)
#         print(f'{student_name} your total score is{score}')
# min_score = min(scores)
# print(f'The minumum score is {min_score}')
# max_score = max(scores)
# print(f'The maximum score is {max_score}')
# for each_student, score in zip(students, scores): 
#     print(f'{each_student}, scores {score}')
#     Ave_score = score / len(scores)
#     print(f'The Average score of {each_student} is {Ave_score}')
#     highest_score = max(scores)
#     if score == highest_score:
#         print(f'The student with the highest score is {each_student} with {highest_score} ')
#     elif score == min_score:
#         print(f'The student with the highest score is {each_student} with {min_score} ')
# Question_Answer =  {
#  '1. what is the capital of nigeria a.) Abuja b.) lagos':'a',
# '2. what is the capital of ghana a.) accra b.) lagos':'a',
# '3. What is the capital of Kenya a.)Abuja b.) Nairobi': 'b'
# }

# dict_list = {
#     "First name" : "Adebayo",
#   "lastname" : "Falana",
#   "age" : 25,
#   "email" : "falanala@gmail.com",
#   "address": {
#     "street" : "123 Main st",
#     "City" : "New York",
#     "State" : "NY",
#     "Country" : "USA"

# }}
# scores = {}

# print(dict_list["First name"])
# print(dict_list.values())
# for index, (key, values ) in enumerate( dict_list.items()):
#     if index == 0:
#         print(f' {key} {values}')
# dict_list.update({'class' : 'Upper'})
# print(dict_list.get('Address', 'Not found'))
# print(dict_list)
# for index, (key, values ) in enumerate( dict_list.items()):
#     if index == 0:
# for key, value in dict_list.items():
#         print(f' {key} {value}')

# Reg_student = int(input('How many student are taking the quiz: '))
# student_name = {
#     'name' : input("Enter Your first and Last name: "),
#     'Password': int(input('Enter password: '))}

# for each_student in  range(Reg_student):
#         if student_name["name"] in dict_list and student_name["Password"] == dict_list['age']:
#             print(f'Welcome, {dict_list["First name"]}')
#             for question, answer in Question_Answer.items():
#                 print(question)
#                 score = 0
#                 student_answer = input('Choose from the options: ')
#                 if student_answer.lower().strip() == answer:
#                     print('Correct Answer!')
#                     score =+ 1
#                     scores.update(score)
#                 else:
#                     print(f'Wrong the correct response is {answer}')
#             print(f'{each_student} scores {score}')
#             for score in scores:
#                 print(f'{each_student} scores {score}')
#                 if each_student == min(scores):
#                     print(f'the student with the minimum score is{each_student} ')
#                 elif each_student == max(scores):
#                     print(f'the student with the maximum score is{each_student} ')



 # 1. Build a simple quiz application using the zip class approach
     # 2. ask the user to input their name and take the text
     # 3. display the result of the test for each student 
    #   4. find the student with min scores
     #   5. fin the student with the max score
    #   6. calculate the average score.
    # Add grading system to show student that pass and the one that failed


# # Sample data
# dict_list = {
#     "First name": "Adebayo",
#     "lastname": "Falana",
#     "age": 25,
#     "email": "falanala@gmail.com"
# }

# Question_Answer = {
#     "What is 2 + 2? ": "4",
#     "What is the capital of France? ": "paris",
#     "What color is the sky on a clear day? ": "blue"
# }

# # Register students
# Reg_student = int(input("How many students are taking the quiz?:  "))

# # Dictionary to store scores
# scores = {}

# for i in range(Reg_student):
#     print(f"\n--- Student {i + 1} ---")
#     student_name = input("Enter your first and last name: ")
#     password = int(input("Enter password: "))
    
# # def take_test():
#     # Simple authentication
#     if student_name == dict_list["First name"] + " " + dict_list["lastname"] and password == dict_list["age"]:
#         print(f"Welcome, {dict_list['First name']}!\n")
    
#         score = 0
#         for question, answer in Question_Answer.items():
#             print(question)
#             student_answer = input("Your answer: ").lower().strip()
#             if student_answer == answer:
#                 print(" Correct Answer!")
#                 score += 1
#             else:
#                 print(f" Wrong! The correct answer is {answer}\n")

#         scores[student_name] = score
#         print(f"{student_name} scored {score} out of {len(Question_Answer)}")
#     elif student_name not in dict_list and password not in dict_list:
#         print('Invalid login Details \n Register now')
#         for i in  range(Reg_student):
                
#             data =  {
#         "firstname" : input(f'Firstname {i+1}:').strip(),
#         "lastname" : input(f'Lastname {i+1}:').strip(),
#         "age" : input(f'age {i+1}:').strip(),
#         "email" : input(f'email {i+1}:').strip(),}
#             dict_list.update(data)
#         score = 0
#         for question, answer in Question_Answer.items():
#             print(question)
#             student_answer = input("Your answer: ").lower().strip()
#             if student_answer == answer:
#                 print(" Correct Answer!")
#                 score += 1
#             else:
#                 print(f" Wrong! The correct answer is {answer}\n")

#         scores[student_name] = score
#         print(f"{student_name} scored {score} out of {len(Question_Answer)}")


# # === CLASS PERFORMANCE SUMMARY ===
# if scores:
#     print("\n========= CLASS PERFORMANCE =========")
#     highest_score = max(scores.values())
#     lowest_score = min(scores.values())

#     # Find top and lowest scoring students
#     top_students = []
# for name, s in scores.items():
#     if s == highest_score:
#         top_students.append(name)
#     print(f" Highest Score: {highest_score} by {', '.join(top_students)}")
#     # print(f" Lowest Score: {lowest_score} by {', '.join(low_students)}")

#     average_score = sum(scores.values()) / len(scores)
#     print(f" Class Average: {average_score:.2f}")
#     print("=====================================")


# condition = 1
# while condition <= 5:
#     print('True')
#     condition += 1
# TIcket = 10
# name = input('ENter Name: ')
# age = int(input('Age: '))
# while TIcket > 0 and age >= 18:
#     print(f'Welcome user,{name} your Ticket is ready!!!')
#     TIcket -= 1
#     print(f'user, {name} purchased one ticket, {TIcket} reamaining')
#     break
# students = {}

# Student_Reg = int(input('How many student dey do the exam: '))
# for i in range(Student_Reg):
#         data =  {
#         "firstname" : input(f'Firstname :').strip(),
#         "lastname" : input(f'Lastname :').strip(),
#         "age" : input(f'age : ').strip(),
#         "email" : input(f'email :').strip(),
#         "address": {
#             "street" : input(f'street :').strip(),
#             "City" : input(f'city :').strip(),
#             "State" : input(f'state :').strip(),
#             "country" : input(f'Country :').strip(),
#         }} 
#         students.update(data)
# print(students)
# 
# students = {}
# student_scores = {}
# ques_and_ans = {
#     '1. what is the capital of nigeria a.) accra b.) lagos':'b',
#     '2. what is the capital of ghana a.) accra b.) lagos':'a'
# }
# Student_range = int(input('Enter the number of the student taking the test: '))
# for i in range(Student_range):

#        data =  {
#         "firstname" : input(f'Firstname :').strip(),
#         "lastname" : input(f'Lastname :').strip(),
#         "age" : input(f'age : ').strip(),
#         "email" : input(f'email :').strip(),
#         "address": {
#             "street" : input(f'street :').strip(),
#             "City" : input(f'city :').strip(),
#             "State" : input(f'state :').strip(),
#             "country" : input(f'Country :').strip(),}}
        
    
#        students.update(data)
#        print(students)
#        full_name = f"{data['firstname']} {data['lastname']}"
#        students[full_name] = data
#        score = 0
#        for ques, ans in ques_and_ans.items():
            
#               print(ques)
#               student_answer = input('Enter your Answer: ')
#               if student_answer == ans:
#                      print('Correct! ')
#                      score += 1
#               else:
#                      print('wRONG!!!')
#               student_scores[full_name] = score
#               for student, score in student_scores.items():
#                      print(f'{student}: {score}')
# Ticket = 10
# name = input('Enter name: ')
# age = int(input('Age: '))
# if age >= 18:
#     print(f'Welcome {name}')

#     while True:

#         print('''
#     1. Purchase Ticket
#     2. Check remaining Tickets
#     3. Exit
#     ''')
            
#         choice = input('Enter your choice: ')
#         if choice == '1':
#             if Ticket > 0:
#                 print('Purchase Your Ticket')
#                 condtion = input('Are you ready to purchase Ticket now, yes/no: ')
#                 if condtion  == 'yes':
#                     Ticket -= 1
#                     print(f'{Ticket}, Tickets Remaining.........')
#             else:
#                 print('Ticket exhausted.........')
#         elif choice == '2':
#             print(f'We have {Ticket} Tickets remaining')
#         elif choice == '3':
#             break

# else:
#     print('You are not up to 20 years')
# while True:
#     ussd = input('Enter Ussd Code: ')
#     if ussd == '*312#':
#         print('''
#         1. Daily plan
#         2. Weekly Plan
#         3. Monthly Plan
#         4. Exit
#     ''')
#         choice = input('Enter choice: ')
#         if choice == '1':
#             print('Daily plan')
#         if choice == '2':
#             print('Daily plan')
#         if choice == '3':
#             print('Daily plan')
#         elif choice == '4':
#             break

# tasks = {}

# print('______MY TODO APP______')
# while True:
#     print('''
#     1. Add Task
#     2. View task
#     3. Delete Task
#     4. 


#     ''')
#     choice = input('Enter Choice: ')
#     if choice == '1':
#         print('Add task')
#         task = {
#             'task': input('Insert task: '),
#             'time': input('Insert Time: ')            
#         }
#         tasks.update(task)
#         print(tasks)
#     elif choice == '2':
#         for task in enumerate(tasks, 1):
#             print(task, tasks)

# def greet():
#     name = input('ENter name: ')
#     if name:
#         print(f'{name} welcome')
#     else:
#         print('Enter name.')
# greet()
# def home():
        
#     val_1 = int(input('Enter the first value: '))
#     val_2 = int( input('Enter the second value: '))
#     print('''
#     1. add
#     2. sub.
#     3. div
#     ''')
#     def add():
#         print(val_1 + val_2)
#     def sub():
#         print(val_1 - val_2)
#     def div():
#         print(val_1 / val_2)

#     operation = input('Enter operation')
#     if operation == '1':
#         add()
#     elif operation == '2':
#         sub()
#     elif operation == '3':
#         div()
#     else:
#         print('Wrong Input')
# home()
# import random
# Balance = []
# balance = 0
# while True:
#     def landing_page():
#         print('''______ SQI BANK ______
#             1. Create Account.
#             2. Login.
#             ''')
#         choice = input('Enter Choice: ')
#         if choice == '1':
#             user = {
#                 'name ': input('Enter name: '),
#                 'email': input('Enter email'),
#                 'password': input('Enter password') }
#             if user:
#                 account_no = random.randint(1000000, 9999999)
#                 print(f'{user["name "]} this is your number {account_no}')
            
#     def dashboard():
            
#         print('''______ SQI BANK ______
#             1. Deposit.
#             2. Withdraw.
#             3. Check balance.
            
#             ''')
#         choice = input('Enter Choice: ')
#         if choice == '1':
#             Deposit()
#         elif choice == '2':
#             withdraw()
#         elif choice == '3':
#             check_balance()
#     def Deposit():
#         global balance
#         amount = float(input('Enter the amount to deposit: '))
#         if amount > 0:
#             balance += amount
#             Balance.append(balance)
#             print(f'Deposit sucessfully done, your balance {balance}')
#     def withdraw():
#         global balance
#         amount = float(input('Enter amount to withdraw'))
#         if balance < amount:
#             print('Insufficient balance')
#         elif balance >= amount:
#             balance-= amount 
#             Balance.append(balance)
#             print(f' you withdraw {amount}, balance: {balance}')
#     def check_balance():
#         print(f'{balance}')

#     landing_page()

# Object-Oriented Programming (OOP) is a way of writing programs where we group data (called properties or attributes) and functions (called methods) together into classes — so that we can easily reuse, organize, and manage our code.

# class Car:
#     # properties
#     brand = 'Toyota'
#     model = 'Corolla'
#     year = 2020
#     color = 'White'

#     def start_engine(self):
#         print('Engine started')
# myCar = Car()
# myCar.start_engine()
# print(type(myCar))



# class car:
#     def __init__(self, brand, model, color): 
#         self.brand = brand
#         self.model = model
#         self.color = color

#     def drive(self):
#         print(f'the {self.brand} {self.model} {self.color} is now driving')

# car1 = car('corrola', 'toyota', 'white')
# # car1.drive()

# class owner(car):
#     def __init__(self, name, age, address):
#         super().__init__(self.brand, self.model, self.color)
#         self.name = name
#         self.age = age
#         self.address = address
#     def owner_info(self):
#         print(f'Owner name: {self.name}, Age: {self.age}, Address: {self.address} drives a {self.color} {self.brand} {self.model}')
# owner1 = owner('john doe', 30, 'Lagos')
# owner1.owner_info()

# class calculator:
#     # brand = 'Casio'
#     # model = 'fx-991EX'
#     # color = 'Black'
#     brand = None
#     model = None

#     def __init__(self, my_brand, my_model):
#         self.brand = my_brand
#         self.model = my_model

#         print(f'Welcome to {self.brand} {self.model} calculator')

#     def on(self):
#         print(f'''
#         {self.brand} {self.model} is now ON
#         1. Add
#         2. Subtract
#         3. Multiply
#         4. Divide
#         #. Exit
#         ''')
#         choice = input('Enter choice: ')
#         if choice == '1':
#             self.add()
#         elif choice == '2':
#             pass
#         elif choice == '3':
#             pass
#         elif choice == '4':
#             pass
#         elif choice == '#':
#             exit()
#     def add(self):
#         val1 = int(input('Enter first value: '))
#         val2 = int(input('Enter second value: '))
#         print(f'{val1} + {val2} = {val1 + val2}')
#         self.on()
# my_calc = calculator('porpo', 'Black')
# my_calc.on()

# class Todo:
#     def __init__(self):
#         self.tasks = []
#         self.menu()
#     def menu(self):
#         while True:
#             print('''

#             _______TODO APP_______
#             1. Add Task
#             2. View Task
#             3. Delete Task
#             4. Exit
#                 ''')
#             choice = input('Enter choice: ')
#             if choice == '1':
#                 self.add_task()
#             elif choice == '2':
#                 self.view_task()
#             elif choice == '3':
#                 self.delete_task()
#             elif choice == '4':
#                 exit()
#     def add_task(self):
#         task = {
#             'task': input('Enter task: '),
#             'time': input('Enter time: ')
#         }
#         if task:
#             self.tasks.append(task)
#             print(f'Task {task} added successfully')
#         self.menu()
# todo = Todo()

# class calculator:
#     def __init__(self, brand, model):
#         self.brand = brand
#         self.model = model
    
#         print(f'''Welcome to {self.brand} {self.model} calculator
              
#               1. Add
#               2. Subtract
#               3. Multiply
#               4. Divide
#               5. Exit
#               ''')
#         choice = input('Enter choice: ')
#         if choice == '1':
#             val1 = int(input('Enter first value: '))
#             val2 = int(input('Enter second value: '))
#             print(f'{val1} + {val2} = {self.add(val1, val2)}')
#         elif choice == '2':
#             val1 = int(input('Enter first value: '))
#             val2 = int(input('Enter second value: '))
#             print(f'{val1} - {val2} = {self.subtract(val1, val2)}')
#         elif choice == '3':
#             val1 = int(input('Enter first value: '))
#             val2 = int(input('Enter second value: '))
#             print(f'{val1} * {val2} = {self.multiply(val1, val2)}')
#         elif choice == '4':
#             val1 = int(input('Enter first value: '))
#             val2 = int(input('Enter second value: '))
#             print(f'{val1} / {val2} = {self.divide(val1, val2)}')
#         elif choice == '5':
#             exit()


#     def add(self, val1, val2):
#         return val1 + val2

#     def subtract(self, val1, val2):
#         return val1 - val2

#     def multiply(self, val1, val2):
#         return val1 * val2

#     def divide(self, val1, val2):
#         if val2 != 0:
#             return val1 / val2
#         else:
#             return "Error: Division by zero"
# mycalc = calculator('Casio', 'fx-991EX')

# class Todo:

#     def __init__(self):
#         self.tasks = []
#         self.menu()
#     def menu(self):
#         while True:
#             print('''

#             _______TODO APP_______
#             1. Add Task
#             2. View Task
#             3. Delete Task
#             4. Exit
#                 ''')
#             choice = input('Enter choice: ')
#             if choice == '1':
#                 self.add_task()
#             elif choice == '2':
#                 self.view_task()
#             elif choice == '3':
#                 self.delete_task()
#             elif choice == '4':
#                 exit()

#     def add_task(self):
#         # task_work =  input('Enter task: ')
#         # task_time = input('Enter time: ')
#         task = {
#             'task': input('Enter task: '),
#             'time': input('Enter time: ')
#         }
#         if task:
#             self.tasks.append(task)
#             print(f'Task {task} added successfully')
#         self.menu()
# todo = Todo()

        

# class parent:
#     surname = 'Adeyemi'
#     firstname = 'Adewale'
#     age = 50
#     occupation = 'Engineer'

#     def __init__(self):
#         print(f'Welcome {self.firstname} {self.surname}, Age: {self.age}')
#     def work(self):
#         print(f'{self.firstname} is working as an {self.occupation}')

# class child(parent):
#     def __init__(self):
#         self.firstname = 'Adewale Junior'
#         self.age = 20

#         super().__init__()
#         # print(f'Welcome {self.firstname} {self.surname}, Age: {self.age}')
# child1 = child()


# import random
# class user:
    # def __init__(self, name, address, email, phone_number ):
        # self.name = name
        # self.address = address
        # self.email  = email
        # self.phone_number = phone_number
#     def __init__(self):
#         self.name = 'Adeola Adewoye'
#         self.address = 'Maryland Osogbo'
#         self.email  = 'is@gmail.com'
#         self.phone_number = '09135232644'

#     def details(self):
#         Unique_ID = random.randint(10000, 99999)

#         print(f'Registration successful: your details are, name: {self.name}, address: {self.address}, email: {self.email}, phone_number: {self.phone_number}, unique_ID: {Unique_ID}')
    
# class student(user):
#     def __init__(self):
#         super().__init__()
#         self.email = 'tutu@gmail.com'
#         self.phone_number = '08123456789'
    # def __init__(self, name, address, email, phone_number):
    #     super().__init__(name, address, email, phone_number)

# name = input("Enter your full name: ")
# address = input("Enter your home address: ")
# email = input("Enter your email address: ")
# phone_number = input("Enter your phone number: ")

# student1 = student(name, address, email, phone_number)
# student1 = student()
# student1.details()

# Student1 = student('Adeola Adewoye', 'Maryland Osogbo', 'is@gmail.com', '09135232644')

# class Bank:
#     def __init__(self, Bname):
#         self.__balance = 10
#         self.__Bank_name = Bname
#     @staticmethod
#     def welcome(Bank_name):
#         print(f'Welcome to {Bank_name} Bank')
#     def home(self):
#         print('''
#         1. Deposit
#         2. Withdraw
#         3. Check Balance
#         4. Exit
#         ''')
#         choice = input('Enter choice: ')
#         if choice == '1':
#             self.deposit()
#         elif choice == '2':
#             self.withdraw()
#         elif choice == '3':
#             self.check_balance()
#         elif choice == '4':
#                 exit()  
#     def deposit(self):
#         amount = float(input('Enter amount to deposit: '))
#         if amount > 0:
#             self.__balance += amount
#             print(f'Deposit successful, your balance is {self.__balance}')
#             self.home()
#         else:
#             print('Invalid amount')
#             self.home()
#     def withdraw(self):
#         amount = float(input('Enter amount to withdraw: '))
#         if self.__balance < amount:
#             print('Insufficient balance')
#         elif self.__balance >= amount:
#             self.__balance -= amount
#             print(f'You withdrew {amount}, balance: {self.__balance}')
#             self.home()
#     def check_balance(self):
#         print(f'Your balance is: {self.__balance}')
#         self.home()
# mybank = Bank('Aiyegbaju bank')
# mybank.welcome('Aiyegbaju bank')
# mybank.home()
# # mybank.display()
# mybank.__balance = 5000
# mybank.welcome()
# mybank.display()
# import random
# class BankAPP:
#     def __init__(self, bank ):
         
#          self.__balance = 10
#          self.__bankName = bank

#     def home(self):
#         print(f'''
#               welcome to {self.__bankName}
#         0. Register
#         1. Deposit
#         2. Withdraw
#         3. Checkbalance
#         4. Exit
#                 ''')
#         choice = input('Enter choice:  ')
#         if choice == '0':
#             self.Register()
#         elif choice == '1':
#             self.Deposit()
#         elif choice == '2':
#             self.withdraw()
#         elif choice == '3':
#             self.check_balance()
#         elif choice == '4':
#             exit()
#         else:
#             print(' invalid input')
#     def Register(self):
#          self.user = input('Enter name: ')
#          self.account_number = random.randint(1000000000, 9999999999)
#          self.email = input('Enter Email: ')
#          self.phone_number = input('Phone_number: ')
#          print(f"Registration successful, your details are: \n name:  {self.user} \n account_number: '046'{self.account_number} \n email: {self.email} \n phone_number: {self.phone_number} ")
#          self.home()
    
#     def Deposit(self):
#         amount = int(input('Enter amount: '))
#         if amount <= 0:
#             return 'invalid amount'
#         elif amount > 0:
#             self.__balance += amount
#             print(f'Deposit suceesfull your balance is {self.__balance}')
#             self.home()
#         else: 
#             print('invalid amount')

#     def withdraw(self):
#         amount = int(input('Enter amount to withdraw: ')) 
#         if amount <= self.__balance:
#             self.__balance -= amount
#             print(f'Withdrawal of {amount}, successful, your balance is {self.__balance}')
#             self.home()
#         elif amount > self.__balance:
#             print('Insufficient funds')
#         else:
#             print('Invalid Input')
#             self.withdraw()
        
#     def check_balance(self):
#         return f'your balance is {self.__balance}'

# mybankApp = BankAPP('Aiyegbaju Bank')
# mybankApp.home()

# from config.bankconfig import shout

# shout()
# modularisation
# module
# script
# library
# framework

# python package manager
# class, attribute, constructor, method, object
from cbtconfig import cbtConfig

class CbtApp(cbtConfig):
    # def __init__(self, School_name):
    #     super().__init__(School_name)
    def __init__(self, School_name, db_name, db_pass):
        super().__init__(School_name, db_name, db_pass)

    def Home(self):
        print(f'''The name of the school is {self.GetschoolNAme()}

            1. Register
            2. Sign In
            3 Exit
''')
        choice = input('Enter Your choice: ')
        if choice == '1':
            self.Register()
        elif choice == '2':
            self.SignIn()
        elif choice == '3':
            exit()
        else:
            print('Invalid Choice ')

    def Register(self):
        fullname = input('Enter Fullname: ')
        email   = input('Enter Email: ')
        password = input('Enter password:  ')

        result = self.CreateAccount( fullname, email, password)
        print(result['Message'])
        if result['Status']:
            self.SignIn()
        else:
            self.Home()
    def SignIn(self):
        email = input('enter Email: ')
        password = input('enter password: ')

        result = self.LogIn(email, password)
        if result['Status']:
            print(result['Message'])
            user = result['Data']
            print(user)
            self.Dashboard(user)
        else:
            print(result['Message'])
        
        

    def Dashboard(self, user):
        print(f'''
        welcome {user['fullname']}
        1. Take_test
        2. Display Result.
        3. Exit
''')
        choice = input('Enter choice: ')
        if choice == '1':
            pass


        




school = CbtApp("Sunshine Primary School", "oct_coohortdb", "")
school.Home()
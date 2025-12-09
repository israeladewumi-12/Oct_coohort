from random import randint as rd
import mysql.connector as sql
# from mysql.connector import Error

class cbtConfig:
    # __database = []
    __School_name = None
    __host = 'localhost'
    __user = 'root'
    __port =  '3306'
    __password = ''
    __database = None
    __cursor = None
    __con = None

    def __init__(self, School_name, db_name, db_pass):
        self.__School_name = School_name
        self.__database = db_name
        self.__password = db_pass
        try:
            self.__con = sql.connect(
                    host = self.__host,
                    user = self.__user,
                    port = self.__port,
                    password = self.__password,
                    database = self.__database
        )         
            self.__con.autocommit = True
            self.__cursor = self.__con.cursor()
        except sql.Error as e:
            print(f'connection not successful {e}')
    
    def CreateAccount(self,  fullname,  email, password):

        matric_no = rd(100000, 999999)

        # user = {
        #     'fullname' : fullname,
        #     'email'     : email,
        #     'matric_no' : matric_no,
        #     'password' : password
        # }
        # self.__database.append(user)
        try:
                
            query = 'INSERT INTO myuser_table(fullname, email, matric_number, password)VALUES(%s, %s, %s, %s)'
            user = (fullname, email, matric_no, password)
            self.__cursor.execute(query, user)

        except  sql.IntegrityError  as v:
            # print(f'{v}')
            return {
                       'Status' : False, 
                       'Message' : f'{v} invalid email or password already exist'
                    } 
        else:
            return{
                    'Status' : True,
                    'Message' : 'Registration Successful.'
                }

    def adminportal(self,  fullname,  email, password, question):


        user = {
            'fullname' : fullname,
            'email'     : email,
            'password' : password
        }
        self.__database.append(user)
        questions_Answers = {
            'Question' : question,
            'OptionA'     : email,

            'password' : password
        }
        self.__database.append(user)

        return{
                'Status' : True,
                'Message' : 'Registration Successful.'
            }
    

    def LogIn(self, email, password):
        for user in self.__database:
            if user['email'] == email and user['password'] == password:
                
                return{

                'Status' : True,
                'Message' : 'Login Successful.',
                'Data'    : user}
        
        {
                  'Status' : False,
                  'Message' : "Invalid Details. "
        }
    def GetschoolNAme(self):
        return self.__School_name


    
        
 
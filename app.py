import sys
from dbhelper import DBhelper
class Flipkart:
    def __init__(self):
        self.db=DBhelper()
        self.menu()
    def menu(self):
        user_input=input("""
        1.Enter 1 to register
        2.Enter 2 to login
        3.Enter 3 to exit
        """)
        if user_input=="1":
            self.register()
        elif user_input=="2":
            self.login()

        else:
            sys.exit(1000)


    def register(self):
        name=input("Enter your name: ")
        email=input("Enter your email: ")
        password=input("Enter your password: ")

        response=self.db.register(name,email,password)
        if response:
            print("Reg Successful")
        else:
            print("Registration Failed")

        self.menu()


    def login(self):
        email=input("Enter your email: ")
        password=input("Enter your password: ")

        data=self.db.search(email,password)
        if len(data)==0:
            print("Login Failed")
            self.menu()

        else:
            print("Login Successful \n Hellow",data[0][1])





obj=Flipkart()

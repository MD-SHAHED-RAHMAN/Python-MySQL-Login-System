import mysql.connector

class DBhelper:

    def __init__(self):
        try:
            self.conn = mysql.connector.connect(host="localhost", user="root", password="", database="hit-db-demo")
            self.mycursor = self.conn.cursor()
        except:
            print("Some error occured.Could not connect to database")

        else:

            print("Connected to Database")

    def register(self, name, email, password):
        try:
            sql_query = "INSERT INTO users (id, name, email, password) VALUES (NULL, %s, %s, %s)"
            val = (name, email, password)
            self.mycursor.execute(sql_query, val)
            self.conn.commit()
        except:
            return -1
        else:
            return 1



    def search(self,email,password):
        self.mycursor.execute("""
        select * from users where email like "{}" and password like "{}"
        """.format(email,password))
        data=self.mycursor.fetchall()
        return(data)


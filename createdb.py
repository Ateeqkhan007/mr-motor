import mysql.connector


my = mysql.connector.connect(
    host="localhost",
    user="root",
    password='Comeds@1t'
)


class Admin(my.Model):
    id = my.Column(my.Integer, primary_key=True)
    name = my.Column(my.String(250))
    password = my.Column(my.String(250))
    email = my.Column(my.String(250))


mycursor = my.cursor()

mycursor.execute("CREATE DATABASE motordatabase")

mycursor.execute("SHOW DATABASES")

for db in mycursor:
    print(db)

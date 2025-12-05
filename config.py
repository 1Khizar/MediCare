import mysql.connector

def get_db_connection():
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='KhizaR!@12#@#!',
        database='Patient_Registration_System'
    )
    return conn


# import pymysql

# def get_db_connection():
#     conn = pymysql.connect(
#         host='localhost',
#         user='root',
#         password='KhizaR!@12#@#!',
#         database='Patient_Registration_System'
#     )
#     return conn



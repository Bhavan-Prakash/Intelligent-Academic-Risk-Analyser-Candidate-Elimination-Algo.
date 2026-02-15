import pymysql

def connect():
    conn = pymysql.connect(
        host="localhost",
        user="root",
        password="Nandan@123"
    )
    return conn
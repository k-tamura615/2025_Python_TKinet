import MySQLdb

# def insert_takahashi():
#     connection = MySQLdb.connect(
#         user="root",
#         passwd="6015",
#         host="localhost",
#         database= 'python_sample'
#     )
#     cursor = connection.cursor()    
#     sql = "INSERT INTO sample_users (name, age, register_date) VALUES ('takahashi', 30,'2025-9-24')"
    
#     cursor.execute(sql)
    
#     connection.commit()
#     cursor.close()
#     connection.close()
def get_connection():
    connection = MySQLdb.connect(
        user="root",
        passwd="6015",
        host="localhost",
        database= 'python_sample'
    )   
    return connection
    
def insert_user(name,age,register_date):
    connection = get_connection()
    cursor = connection.cursor()
    sql = "INSERT INTO sample_users (name, age, register_date) VALUES (%s, %s, %s)"
    cursor.execute(sql, (name, age, register_date))
    
    connection.commit()
    cursor.close()
    connection.close()
    
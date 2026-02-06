import MySQLdb

def get_connection():
    connection = MySQLdb.connect(user='root',
                                password='6015',
                                host='localhost',
                                database='users')
    return connection

def select_users():
    
    connection = MySQLdb.connect(user='root',
                                password='6015',
                                host='localhost',
                                database='users')
    cursor = connection.cursor()
    
    sql = "SELECT * FROM kadai2_users"
    
    cursor.execute(sql)
    rows = cursor.fetchall()
    
    connection.commit()
    
    cursor.close()
    connection.close()
    return rows
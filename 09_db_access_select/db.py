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
    
def db_access_method():
    connection = get_connection()
    cursor = connection.cursor()
    
def select_users():
    connection = get_connection()
    cursor = connection.cursor()
    sql = 'SELECT * FROM sample_users' # SQL を用意
    cursor.execute(sql) # SQL を実行
    rows = cursor.fetchall() # cursor からデータを取得
    cursor.close()
    connection.close()
    return rows


def select_user_by_id(id):
    connection = get_connection()
    cursor = connection.cursor()
    sql = 'SELECT * FROM sample_users where id = %s' # SQL を用意
    cursor.execute(sql, (id,)) # SQL を実行
    rows = cursor.fetchone() # cursor からデータを取得
    cursor.close()
    connection.close()
    return rows
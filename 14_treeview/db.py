import MySQLdb

def get_connection():
  connection = MySQLdb.connect(user='root',
                               password='6015',
                               host='localhost',
                               database='python_sample')
  return connection

def insert_takahashi():
  connection = get_connection()
  cursor = connection.cursor()

  sql = "INSERT INTO sample_users(name, age, register_date) VALUES('takahashi', 30, '2024-10-23')"

  cursor.execute(sql)

  connection.commit()

  cursor.close()
  connection.close()

def insert_user(name, age, register_date):
  connection = get_connection()
  cursor = connection.cursor()

  sql = "INSERT INTO sample_users(name, age, register_date) VALUES(%s, %s, %s)"

  cursor.execute(sql, (name, age, register_date))

  connection.commit()

  cursor.close()
  connection.close()

def select_users():
  connection = get_connection()
  cursor = connection.cursor()

  sql = 'SELECT * FROM sample_users'
  cursor.execute(sql)

  rows = cursor.fetchall()

  cursor.close()
  connection.close()

  return rows

def select_user_by_id(id):
  connection = get_connection()
  cursor = connection.cursor()

  sql = 'SELECT * FROM sample_users WHERE id = %s'
  cursor.execute(sql, (id,))

  rows = cursor.fetchone()

  cursor.close()
  connection.close()

  return rows
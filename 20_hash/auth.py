import random
import hashlib
import MySQLdb

def get_salt():
  random_source = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
  salt = ''
  for i in range(16):
    salt += random.choice(random_source)

  return salt

def get_hashed_password(plain_pw, salt):
  hashed_pw = hashlib.pbkdf2_hmac('sha256',
                      plain_pw.encode(),
                      salt.encode(),
                      19720).hex()

  return hashed_pw

def get_connection():
    connection = MySQLdb.connect(user='root', password='6015', host='localhost', database='sample_login')
    
    return connection

def insert_user(name, email, pw):
  salt = get_salt()   # saltを生成
  hashed_pw = get_hashed_password(pw, salt)   # PWをハッシュ

  connection = get_connection()
  cursor = connection.cursor()
  sql = 'INSERT INTO users (name, email, salt, password, created_at, updated_at) VALUES(%s, %s, %s, %s, now(), now())'

  cursor.execute(sql, (name, email, salt, hashed_pw))

  connection.commit()
  cursor.close()
  connection.close()
    
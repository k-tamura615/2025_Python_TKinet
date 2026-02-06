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
    
def get_acount_by_email(email):
  connection = get_connection()
  cursor = connection.cursor()
  sql = 'SELECT id, name, email, salt, password FROM users WHERE email = %s'
  
  cursor.execute(sql,(email,))
  account = cursor.fetchone()
  cursor.close()
  connection.close()
  
  return account

def login(email, input_pw):
  account = get_acount_by_email(email)
  
  #アカウント情報が取得できない場合はログイン失敗
  if account is None:
    return None #ログイン失敗
  
  hashed_db_pw = account[4]
  salt = account[3]
  hashed_input_pw = get_hashed_password(input_pw, salt)
  
  if hashed_db_pw == hashed_input_pw:
    return account #ログイン成功
  else:
    return None #ログイン失敗
  

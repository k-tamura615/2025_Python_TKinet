import random
import hashlib
import MySQLdb

# ソルト生成（64文字のランダム文字列）
def get_salt():
    random_source = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
    salt = ''.join(random.choice(random_source) for _ in range(64))  # ソルトを64文字に修正
    return salt

# パスワードをハッシュ化（pbkdf2_hmacを使用）
def get_hashed_password(plain_pw, salt):
    hashed_pw = hashlib.pbkdf2_hmac(
        'sha256', 
        plain_pw.encode(), 
        salt.encode(), 
        19720  # ストレッチング回数を設定
    ).hex()
    return hashed_pw

# データベース接続
def get_connection():
    connection = MySQLdb.connect(user='root', password='6015', host='localhost', database='create_login')
    return connection

# ユーザー登録
def insert_user(name, email, pw, role):
    salt = get_salt()   # saltを生成
    hashed_pw = get_hashed_password(pw, salt)   # PWをハッシュ

    connection = get_connection()
    cursor = connection.cursor()
    sql = '''INSERT INTO users (name, password, salt, authority, created_at, updated_at) 
             VALUES(%s, %s, %s, %s, now(), now())'''
    cursor.execute(sql, (name, hashed_pw, salt, role))

    connection.commit()
    cursor.close()
    connection.close()

# メールからアカウント情報を取得
def get_account_by_email(email):
    connection = get_connection()
    cursor = connection.cursor()
    sql = 'SELECT id, name, password, salt, authority FROM users WHERE name = %s'
    cursor.execute(sql, (email,))
    account = cursor.fetchone()
    cursor.close()
    connection.close()
    return account

# ログイン処理
def login(email, input_pw):
    account = get_account_by_email(email)

    if account is None:
        return None  # ログイン失敗

    hashed_db_pw = account[2]
    salt = account[3]
    hashed_input_pw = get_hashed_password(input_pw, salt)

    if hashed_db_pw == hashed_input_pw:
        return account  # ログイン成功
    else:
        return None  # ログイン失敗

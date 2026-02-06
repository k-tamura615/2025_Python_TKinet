import db

# db.insert_takahashi()
name = input("名前を入力してください:")
age = int(input("年齢を入力してください:"))
register_date = input("登録日を入力してください(例:2025-9-24):")
db.insert_user(name, age, register_date)
print("実行完了")
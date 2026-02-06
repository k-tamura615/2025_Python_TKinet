import db

users = db.select_users()
print(users)

print(users[0])
print(users[0][1]) 
print(users[1][2])

print(users[1][3])

id = int(input())
user = db.select_user_by_id(id)
print(user[9])
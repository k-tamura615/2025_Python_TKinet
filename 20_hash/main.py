import hashlib

pw = input()

hashed_pw = hashlib.sha256(pw.encode()).hexdigest()

print(hashed_pw)
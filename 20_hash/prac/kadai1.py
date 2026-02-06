import tkinter as tk
from tkinter import messagebox
import hashlib

def insert_user(user_id, password, name):

    salt = user_id.encode('utf-8')
    hashed_pw = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 5000).hex()
    return hashed_pw


class RegisterUser(tk.Frame):
    def __init__(self, master):
        super().__init__(master, width=400, height=400)
        self.pack()
        
        master.geometry('400x400')
        master.title('ユーザー登録アプリ')
        
        self.create_widgets()
        
    def create_widgets(self):
        self.id_label = tk.Label(self, text='ID:')
        self.id_label.place(x=100, y=50)
        self.pw_label = tk.Label(self, text='PW:')
        self.pw_label.place(x=100, y=90)
        self.name_label = tk.Label(self, text='名前:')
        self.name_label.place(x=100, y=130)
        
        self.id_entry = tk.Entry(self)
        self.id_entry.place(x=160, y=50)
        self.pw_entry = tk.Entry(self, show="*")
        self.pw_entry.place(x=160, y=90)
        self.name_entry = tk.Entry(self)
        self.name_entry.place(x=160, y=130)
        
        self.register_button = tk.Button(self, text='登録', command=self.register_user)
        self.register_button.place(x=180, y=170)
    
    def register_user(self):
        user_id = self.id_entry.get()
        password = self.pw_entry.get()
        name = self.name_entry.get()
        
        
        hashed_pw = insert_user(user_id, password, name)
        
        messagebox.showinfo(
            f"{name}さんのハッシュ値", 
            hashed_pw
        )
        
        
if __name__ == '__main__':
    root = tk.Tk()
    app = RegisterUser(master=root)
    app.mainloop()

import tkinter as tk
from auth import insert_user

class RegisterUser(tk.Frame):
    def __init__(self, master):
        super().__init__(master, width=400, height=400)
        self.pack()
        
        master.geometry('400x400')
        master.title('Hello Tkinter')
        
        self.create_widgets()
        
    def create_widgets(self):
        self.name_label = tk.Label(self, text='Name:')
        self.name_label.place(x=120, y=20)
        self.email_label = tk.Label(self, text='email:')
        self.email_label.place(x=120, y=50)
        self.pw_label = tk.Label(self, text='PW:')
        self.pw_label.place(x=120, y=80)
        
        self.name_entry = tk.Entry(self)
        self.name_entry.place(x=160, y=20)
        self.email_entry = tk.Entry(self)
        self.email_entry.place(x=160, y=50)
        self.pw_entry = tk.Entry(self)
        self.pw_entry.place(x=160, y=80)
        
        self.register_button = tk.Button(self, text='登録', command=self.register_user)
        self.register_button.place(x=180, y=110)
        
        self.return_button = tk.Button(self, text='戻る', command=self.return_event)
        self.return_button.place(x=160, y=170)
        
        self.message_label = tk.Label(self, text='')
        self.message_label.place(x=160, y=170)
    
    def register_user(self):
        name = self.name_entry.get()
        email = self.email_entry.get()
        pw = self.pw_entry.get()
        insert_user(name, email, pw)
        self.message_label.configure(text='登録に成功しました。', bg='skyblue')
        
    def return_event(self):
        from login import Application
        self.destroy()
        Application(self.master)
        
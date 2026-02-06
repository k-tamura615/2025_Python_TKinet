import tkinter as tk

class Menu(tk.Frame):
    def __init__(self, master, account):
        super().__init__(master, width=400, height=400)
        self.master = master
        self.account = account
        self.pack()
        
        master.geometry('400x400')
        master.title('menu ')
        
        self.create_widgets()
        
    def create_widgets(self):
        welcom_massage = 'ようこそ' + self.account[1] + 'さん'
        self.label = tk.Label(self, text=welcom_massage)
        self.label.place(x=160, y=20)
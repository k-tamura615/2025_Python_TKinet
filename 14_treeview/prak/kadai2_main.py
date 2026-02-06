import tkinter as tk
from tkinter import ttk
import kadai2_db

class Application(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.pack()
        master.geometry('400x400')
        master.title('hello tkinter')
        self.create_widgets()
    def create_widgets(self):
        self.treeview = ttk.Treeview(self, show='headings',height=10)
        self.treeview.pack()
        header =('id', 'name', 'age', 'gender')
        self.treeview.configure(columns=header)
        
        self.treeview.heading('id', text='ID')
        self.treeview.heading('name', text='名前')
        self.treeview.heading('age', text='年齢')
        self.treeview.heading('gender', text='性別')
        
        self.treeview.column('id', width=70)
        self.treeview.column('name', width=150)
        self.treeview.column('age', width=40)
        self.treeview.column('gender', width=60)
        
        rows = kadai2_db.select_users()
        
        for row in rows:
            self.treeview.insert('',index='end',values=row) 
            
            
if __name__ == '__main__':
    root = tk.Tk()
    app = Application(root)
    root.mainloop()
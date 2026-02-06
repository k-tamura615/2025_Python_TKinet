import tkinter as tk
from tkinter import ttk
import db

class Application(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.pack()

        master.geometry('400x400')
        master.title('Hello Tkinter')

        self.create_widgets()


    def create_widgets(self):
        self.label = tk.Label(self, text='Treeview Sample')
        self.label.pack()

        self.treeview = ttk.Treeview(self, show='headings', height=5)
        self.treeview.pack()

        header = ('id', 'name', 'age', 'register')
        self.treeview.configure(columns=header)

        self.treeview.heading('id', text='ID')
        self.treeview.heading('name', text='名前')
        self.treeview.heading('age', text='年齢')
        self.treeview.heading('register', text='登録日')

        self.treeview.column('id', width=30)
        self.treeview.column('name', width=100)
        self.treeview.column('age', width=40)
        self.treeview.column('register', width=100)

        # data1 = (12, 'takahashi', 30, '2024-11-11')
        # data2 = (32, 'hosokawa', 35, '2024-11-14')
        # self.treeview.insert('', index='end', values=data1)
        # self.treeview.insert('', index='end', values=data2)
        rows = db.select_users()

        for row in rows:
            self.treeview.insert('', index='end', values=row)


        self.button = tk.Button(self, text='表示', command=self.buttonclick)
        self.button.pack()
        
    def buttonclick(self):
        selected_row_id = self.treeview.selection()
        
        if len (selected_row_id) == 1:
            selected_row_data = self.treeview.item(selected_row_id, option='values')  
            
            print(selected_row_data)
            print(selected_row_data[1])
        else:
            print()    

if __name__ == '__main__':
    root = tk.Tk()
    app = Application(master=root)
    app.mainloop()
import tkinter as tk
from tkinter import messagebox
class Application(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.pack()
        master.geometry('400x400')
        master.title('hello tkinter')
        self.create_widgets()
    def create_widgets(self):
        self.label = tk.Label(self, text='登録フォーム' ,anchor="center")
        self.label.grid(row=0, column=1)
        self.label= tk.Label(self, text='ID：')
        self.label.grid(row=1, column=0)
        self.id_entry = tk.Entry(self, width=30)
        self.id_entry.grid(row=1, column=1)
        self.label = tk.Label(self, text='name：')
        self.label.grid(row=2, column=0)
        self.name_entry = tk.Entry(self, width=30)
        self.name_entry.grid(row=2, column=1)
        self.label = tk.Label(self, text='age：')
        self.label.grid(row=3, column=0)
        self.age_entry = tk.Entry(self, width=30)
        self.age_entry.grid(row=3, column=1)
        self.button = tk.Button(self, text='登録', command=self.buttonAction)
        self.button.grid(row=4, column=1, sticky="e")
        
    def buttonAction(self):
        id = self.id_entry.get()
        name = self.name_entry.get()
        age = self.age_entry.get()
        
        response=messagebox.askyesno('登録しますか？', f"ID:{id}\nNAME:{name}\nAGE:{age}\n")
        if response:
            messagebox.showinfo('','登録しました')
        else:
            messagebox.showerror('','キャンセルしました')

        
if __name__ == '__main__':
    root = tk.Tk()
    app = Application(root)
    root.mainloop()